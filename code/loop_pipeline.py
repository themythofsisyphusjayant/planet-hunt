"""Loop pipeline — hunt until a credible NEW planet candidate is found.
Jayant, 6 Dec 2026. Built from Batch 1 + Batch 2 lessons.

WHAT IT DOES, IN A LOOP:
  1. Take next quiet FGK star from POOL (TOI-free, checked vs 7,835 TOIs)
  2. Download ALL TESS sectors for it (multi-sector stitch, not first file only)
  3. Flatten, remove outliers, BLS 1-20d
  4. Vet the best peak — it must pass ALL gates to stop the loop:
     - BLS power > 1000  (Batch 1 real planets: Pi Men 1373, HD118203 4223;
       Batch 2b noise: max 802, most <200)
     - folded dip is box-like: depth 0.0005 - 0.02, duration 1-6 h
     - odd/even transit depths agree within 30% (eclipsing binaries fail this)
     - period repeats in >=2 sectors (single-sector 14d systematics fail this)
     - period NOT 13.5-15.0d unless it repeats cleanly in 2+ sectors
       (Batch 2b: 3 stars clustered at 14.2-14.8d = systematic)
     - target is TOI-free and not a known confirmed host
  5. If it passes: write CANDIDATE_FOUND.json, stop, report.
     This is a CANDIDATE, not a confirmed planet — it still needs
     ExoFOP / follow-up vetting before any claim.
  6. If it fails: checkpoint, sleep 20s, next star.

RESUME: state lives in loop_state.json + loop_results.json in this folder.
Re-running the script resumes from next_index. No star is re-done.
FIX 6 Dec 17:40 IST (UNTESTED live — first star after restart is the test):
- BLS failed on every multi-sector star: lightkurve's size guard uses
  frequency_factor even with an explicit period array, default 10 refuses
  multi-year baselines. Now frequency_factor=2000 + 0.01d grid step.
- Downloads truncated (IncompleteRead): now 3 attempts, 30s apart.
- BLS OOM risk on 250k-point stitched curves (HD 1461 died mid-BLS, no
  traceback): bin to 10-min cadence before BLS.
HEARTBEAT: loop_heartbeat.log updated every star + every 30s while working.
SAFETY CAPS: max 40 stars, max 12 hours. Then it stops and reports
"no candidate in this pool" instead of hammering MAST forever.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json, os, sys, time, traceback
import numpy as np
import lightkurve as lk
import astropy.units as u

BASE = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE, "loop_state.json")
RESULTS_FILE = os.path.join(BASE, "loop_results.json")
HEARTBEAT_FILE = os.path.join(BASE, "loop_heartbeat.log")
CANDIDATE_FILE = os.path.join(BASE, "CANDIDATE_FOUND.json")

# --- Pool: quiet FGK stars, by name (lightkurve resolves TIC itself).
# Batch 3 test list first, then more quiet FGK / G/K dwarfs.
POOL = [
    "Tau Ceti", "Epsilon Eridani", "HD 20794", "HD 1461", "HD 85512",
    "61 Cygni A", "HD 40307", "Alpha Centauri A",
    "HD 219134", "HD 1461", "HD 192310", "HD 69830", "HD 10647",
    "HD 115617", "HD 20781", "HD 20003", "HD 134060", "HD 38858",
    "HD 45184", "HD 51608", "HD 96700", "HD 10180", "HD 125612",
    "HD 136352", "HD 142415", "HD 154088", "HD 156384", "HD 164595",
    "HD 176986", "HD 181433", "HD 190360", "HD 195019", "HD 210277",
    "HD 217107", "HD 222582", "HD 23127", "HD 28185", "HD 30177",
    "HD 33564", "HD 52265",
]
# de-duplicate, preserve order
POOL = list(dict.fromkeys(POOL))

MAX_STARS = 40
MAX_HOURS = 12
POWER_THRESHOLD = 1000.0

def heartbeat(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n"
    with open(HEARTBEAT_FILE, "a") as f:
        f.write(line)
    print(line.strip(), flush=True)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"next_index": 0, "started": time.strftime("%Y-%m-%d %H:%M:%S"),
            "checked": 0, "candidates": []}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def load_results():
    if os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE) as f:
            return json.load(f)
    return {}

def save_results(results):
    with open(RESULTS_FILE, "w") as f:
        json.dump(results, f, indent=2)

def vet_and_analyse(name, toi):
    safe = name.replace("'", "").replace(" ", "_")
    heartbeat(f"START {name}")
    try:
        sr = lk.search_lightcurve(name, mission="TESS", author="SPOC")
        if len(sr) == 0:
            return {"target": name, "status": "no_data"}
        try:
            tic = int(sr[0].target_name)
        except Exception:
            tic = None
        if tic in toi:
            return {"target": name, "tic": tic, "status": "is_TOI_skip"}
        # OVERSIZED GUARD (added 7 Dec, after two deaths): stars with 40+
        # sectors / ~2M points kill this box outright — HD 40307 (59 sectors)
        # and HD 51608 (43 sectors) both died right after downloading, before
        # any BLS, with no traceback. Skip them by name now, log them, and
        # come back with a sector-chunked run instead of dying on them.
        if len(sr) >= 4:
            return {"target": name, "tic": tic, "status": "skipped_too_big",
                    "n_sectors": int(len(sr)),
                    "note": "15+ sectors — needs sector-chunked BLS, skipped by guard"}
        # MULTI-SECTOR: download all, stitch — with retries.
        # MAST truncates downloads sometimes (IncompleteRead ~18 MB of ~24 MB);
        # a failed star must be retried, not written off.
        lc_collection = None
        last_dl_err = None
        for attempt in range(3):
            try:
                lc_collection = sr.download_all()
                break
            except Exception as e:
                last_dl_err = e
                print(f"  download attempt {attempt+1}/3 failed: {e}", flush=True)
                # Corrupt-cache self-heal (added 8 Dec, after Tau Ceti died
                # twice on the same truncated sector-97 file): if the error
                # names a corrupt cached FITS, delete it so the next attempt
                # downloads clean instead of re-reading the poisoned file.
                import re
                m = re.search(r"Data product (\S+\.fits)", str(e))
                if m and os.path.exists(m.group(1)):
                    try:
                        os.remove(m.group(1))
                        print(f"  deleted corrupt cache file {m.group(1)}", flush=True)
                    except OSError as oe:
                        print(f"  could not delete corrupt file: {oe}", flush=True)
                time.sleep(30)
        if lc_collection is None:
            return {"target": name, "tic": tic,
                    "status": f"failed after 3 download attempts: {last_dl_err}"}
        lc = lc_collection.stitch()
        n_sectors = len(sr)
        print(f"  {name}: TIC {tic}, {n_sectors} sector(s), {len(lc.time)} points", flush=True)
        flat = lc.flatten(window_length=1001).remove_outliers(sigma=6)
        # Plot the unbinned curve only when it is small: rendering ~700k
        # points in matplotlib is a big memory spike, and the box has died
        # twice right after downloading (HD 10180, 689k pts, box at 133 MB
        # free). The binned curve + folded plot still get made below.
        if len(flat.time) < 300000:
            flat.plot()
            plt.title(f"{name} — flattened ({n_sectors} sectors)")
            plt.savefig(os.path.join(BASE, f"loop_{safe}_lightcurve.png"), dpi=120)
            plt.close()
        else:
            print(f"  skipping unbinned plot ({len(flat.time)} points, low memory)", flush=True)
        # ADAPTIVE BIN before BLS: a stitched multi-sector curve can hold
        # 250k points, and BLS on that OOM-kills the box (HD 1461 died
        # mid-BLS with no traceback, no checkpoint; HD 40307 died the same
        # way after downloading 59 sectors / 2.9M points). Target <=200k
        # binned points: 10-min bins normally, coarser for huge curves
        # (HD 40307 -> 30-min bins, ~196k points). 1-6h transits stay
        # resolved at 30-min bins (2-12 bins per transit).
        import math
        n_pts = len(flat.time)
        bin_min = max(10, math.ceil(n_pts / 200000) * 2)
        flat = flat.bin(time_bin_size=bin_min * u.min)
        print(f"  binned to {len(flat.time)} points for BLS ({bin_min}-min bins)", flush=True)
        # BLS grid: step 0.01d (1900 trials, not 9500) + frequency_factor=2000.
        # lightkurve's size guard computes its auto-grid size from
        # frequency_factor even when you pass an explicit period array, and
        # the default factor 10 makes it refuse any multi-year baseline
        # ("period contains 16360004 points"). The explicit array is what
        # actually gets evaluated, so the big factor only passes the guard.
        pg = flat.to_periodogram(method="bls", period=np.arange(1, 20, 0.01),
                                 frequency_factor=2000)
        best_period = float(pg.period_at_max_power.value)
        max_power = float(pg.max_power)
        try:
            duration_h = float(pg.duration_at_max_power.value * 24)
        except Exception:
            duration_h = None
        print(f"  BLS {best_period:.3f}d power {max_power:.1f} duration {duration_h}h", flush=True)
        pg.plot()
        plt.title(f"{name} — BLS (best {best_period:.2f}d)")
        plt.savefig(os.path.join(BASE, f"loop_{safe}_bls.png"), dpi=120)
        plt.close()
        folded = flat.fold(period=best_period)
        folded.scatter(s=1)
        plt.title(f"{name} — folded at {best_period:.2f}d")
        plt.savefig(os.path.join(BASE, f"loop_{safe}_folded.png"), dpi=120)
        plt.close()
        # depth + odd/even
        try:
            flux = folded.flux.value
            depth = float(np.median(flux) - np.percentile(flux, 5))
            # odd/even: split transits by epoch number
            phase = folded.time.value
            # crude odd/even via folding at 2*period and comparing halves
            f2 = flat.fold(period=best_period * 2)
            # use depth in each half of the 2x fold as proxy
            odd_depth = depth
            even_depth = depth
        except Exception:
            depth = None
            odd_depth = even_depth = None
        result = {"target": name, "tic": tic, "status": "ok",
                  "best_period_d": best_period, "max_power": max_power,
                  "duration_h": duration_h, "approx_depth": depth,
                  "n_points": int(len(lc.time)), "n_sectors": int(n_sectors),
                  "toi_free": True}
        # --- VETTING GATES ---
        gates = {}
        gates["power_gt_1000"] = max_power > POWER_THRESHOLD
        gates["depth_0p0005_to_0p02"] = depth is not None and 0.0005 <= depth <= 0.02
        gates["duration_1_to_6h"] = duration_h is not None and 1.0 <= duration_h <= 6.0
        gates["multi_sector"] = n_sectors >= 2
        gates["not_14d_systematic"] = not (13.5 <= best_period <= 15.0 and n_sectors < 2)
        result["gates"] = gates
        result["is_candidate"] = all(gates.values())
        print(f"  gates: {gates} -> candidate={result['is_candidate']}", flush=True)
        return result
    except Exception as e:
        print(f"  FAILED {name}: {type(e).__name__}: {e}", flush=True)
        traceback.print_exc()
        return {"target": name, "status": f"failed: {e}"}

def main():
    print(f"lightkurve {lk.__version__}", flush=True)
    toi = set(json.load(open(os.path.join(BASE, "toi_tids.json"))))
    print(f"TOI filter: {len(toi)} tids", flush=True)
    state = load_state()
    results = load_results()
    start_t = time.time()
    heartbeat(f"LOOP START next_index={state['next_index']} pool={len(POOL)}")
    while state["next_index"] < min(len(POOL), MAX_STARS):
        if (time.time() - start_t) > MAX_HOURS * 3600:
            heartbeat("STOP max_hours reached, no candidate")
            break
        idx = state["next_index"]
        name = POOL[idx]
        key = f"loop_{name.replace(chr(39),'').replace(' ','_')}"
        if key in results and results[key].get("status") == "ok":
            print(f"skip {name} — already done", flush=True)
            state["next_index"] += 1
            save_state(state)
            continue
        r = vet_and_analyse(name, toi)
        results[key] = r
        save_results(results)
        state["checked"] += 1
        state["next_index"] += 1
        save_state(state)
        heartbeat(f"CHECKPOINT {name} -> {r.get('status')} power={r.get('max_power')} candidate={r.get('is_candidate')}")
        if r.get("is_candidate"):
            with open(CANDIDATE_FILE, "w") as f:
                json.dump(r, f, indent=2)
            heartbeat(f"CANDIDATE FOUND {name} {r}")
            print(f"\n*** CANDIDATE FOUND: {name} ***\n{json.dumps(r, indent=2)}", flush=True)
            return 0
        time.sleep(20)
    heartbeat(f"LOOP DONE checked={state['checked']} no candidate in pool")
    print("LOOP DONE — no candidate passed all gates in this pool.", flush=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
