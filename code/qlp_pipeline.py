"""QLP faint M-dwarf TLS hunt. Built 22 Dec 2026 per QLP_TRANSITION_PLAN.md.
Differences vs tls_pipeline.py (SPOC known-host hunt):
- author="QLP", NO exptime filter. Cadence by sector era: 1800s S1-26,
  600s S27-55, 200s S56+. Prefer sectors >=27 (<=10-min cadence); fall back
  to all sectors only if none >=27. Bin to 10 min when native cadence
  <=10 min, else 30 min; widen bin if needed to keep <=80k binned points.
- Targets from <prefix>_pool.csv (ranked at build time), NOT toi_hosts.csv.
  Prefixes without their own pool file (e.g. qlp1retry) fall back to
  qlp1_pool.csv / qlp1_known_toi.csv.
- Known-planet masking is OPTIONAL: driven by <prefix>_known_toi.csv TOI
  cross-match; most pool stars have no TOI row and get no masking.
- QLP flux is KSPSAP (already detrended); wotan biweight 1d still applied
  for residual trends, upper-only outlier clip, quality==0 required.
- Stellar R/M from pool CSV (TIC rad/mass), catalog_info only as fallback.
Usage: qlp_pipeline.py <prefix> [validate|retry]
  validate: targets from qlp1_recovery.csv, unmasked, check known period.
  retry:    targets filtered to <prefix>_failed.json (fresh prefix).
State/results: <prefix>_state.json / <prefix>_results.json / <prefix>_heartbeat.log
Candidate (SDE>=9, SNR>=7.1, cuts pass, not known period relation): writes
CANDIDATE_TLS.json and stops for human vetting.
"""
import json, os, sys, time, traceback, math
import numpy as np
import pandas as pd
import lightkurve as lk
from astropy.stats import mad_std
from wotan import flatten as wotan_flatten
from transitleastsquares import transitleastsquares, catalog_info

BASE = os.path.dirname(os.path.abspath(__file__))
PREFIX = sys.argv[1] if len(sys.argv) > 1 else "qlp1"
VALIDATE = len(sys.argv) > 2 and sys.argv[2] == "validate"
STATE = os.path.join(BASE, f"{PREFIX}_state.json")
RESULTS = os.path.join(BASE, f"{PREFIX}_results.json")
HEART = os.path.join(BASE, f"{PREFIX}_heartbeat.log")
CAND = os.path.join(BASE, "CANDIDATE_TLS.json")

def heart(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}\n"
    with open(HEART, "a") as f: f.write(line)
    print(line.strip(), flush=True)

def load_json(p, default):
    try:
        with open(p) as f: return json.load(f)
    except Exception: return default

def save_json(p, obj):
    tmp = p + ".tmp"
    with open(tmp, "w") as f: json.dump(obj, f, indent=2, default=str)
    os.replace(tmp, p)

POOL = None
def target_list():
    global POOL
    pool_path = os.path.join(BASE, f"{PREFIX}_pool.csv")
    if not os.path.exists(pool_path):  # e.g. qlp1retry -> qlp1 pool
        pool_path = os.path.join(BASE, "qlp1_pool.csv")
    POOL = pd.read_csv(pool_path) if os.path.exists(pool_path) else pd.DataFrame(columns=["tid","rad","mass"])
    known_path = os.path.join(BASE, f"{PREFIX}_known_toi.csv")
    if not os.path.exists(known_path):
        known_path = os.path.join(BASE, "qlp1_known_toi.csv")
    toi = pd.read_csv(known_path) if os.path.exists(known_path) else pd.DataFrame(
        columns=["tid","toi","pl_orbper","pl_orbpererr1","pl_tranmid",
                 "pl_tranmiderr1","pl_trandurh"])
    return toi, [int(t) for t in POOL.tid]

def known_planets(toi, tid):
    if toi is None or len(toi) == 0 or tid not in set(toi.tid):
        return []  # masking optional: no TOI row -> no masking
    rows = toi[toi.tid == tid]
    out = []
    for _, r in rows.iterrows():
        out.append(dict(toi=str(r.toi), P=float(r.pl_orbper),
                        t0=float(r.pl_tranmid) - 2457000.0,
                        dur=float(r.pl_trandurh) / 24.0 if pd.notna(r.pl_trandurh) else 0.1,
                        sigP=abs(float(r.pl_orbpererr1)) if pd.notna(r.pl_orbpererr1) else 0.0,
                        sigT0=abs(float(r.pl_tranmiderr1)) if pd.notna(r.pl_tranmiderr1) else 0.0))
    return out

def keep_mask(t, known, pad=1.5):
    keep = np.ones(len(t), bool)
    for p in known:
        n = np.round((t - p["t0"]) / p["P"])
        sig = np.hypot(p["sigT0"], np.abs(n) * p["sigP"])
        half = 0.5 * pad * p["dur"] + 2 * sig
        if np.median(half) > 0.25 * p["P"]:
            return None  # stale ephemeris
        keep &= np.abs(t - (p["t0"] + n * p["P"])) > half
    return keep

def load_flat(tid, known, mask_known=True):
    sr = lk.search_lightcurve(f"TIC {tid}", mission="TESS", author="QLP")
    if len(sr) == 0:
        return None
    tab = sr.table
    sectors_all = [int(x) for x in tab["sequence_number"]]
    exptimes = [float(x) for x in tab["exptime"]]
    # Prefer >=27 (600s/200s cadence); 1800s primary-mission only as fallback
    keep_idx = [i for i, sec in enumerate(sectors_all) if sec >= 27]
    if not keep_idx:
        keep_idx = list(range(len(sectors_all)))
    if len(keep_idx) > 12:  # cap TLS cost (CVZ median 23 sectors; 24-sector
        # TOI-700 validate iter0 exceeded 12 min), spread across eras
        pick = np.linspace(0, len(keep_idx) - 1, 12).round().astype(int)
        keep_idx = [keep_idx[i] for i in sorted(set(pick))]
    sr = sr[keep_idx]
    used_sectors = [sectors_all[i] for i in keep_idx]
    used_exptime = [exptimes[i] for i in keep_idx]
    lcs = sr.download_all()
    if lcs is None or len(lcs) == 0:
        return None
    sectors = set()
    T, F, E = [], [], []
    for l in lcs:
        try: sectors.add(l.meta.get("SECTOR"))
        except Exception: pass
        l = l.remove_nans().normalize()
        t, f, e = l.time.value, l.flux.value, l.flux_err.value
        ok = np.isfinite(t) & np.isfinite(f) & np.isfinite(e) & (e > 0)
        if "quality" in l.colnames:
            ok &= np.asarray(l.quality.value) == 0
        t, f, e = t[ok], f[ok], e[ok]
        if mask_known and known:
            km = keep_mask(t, known)
            if km is None: return {"stale": True}
            t, f, e = t[km], f[km], e[km]
        if len(t) < 200: continue
        ff, _ = wotan_flatten(t, f, method="biweight", window_length=1.0,
                              break_tolerance=0.5, edge_cutoff=0.0, return_trend=True)
        ok = np.isfinite(ff)
        t, ff, e = t[ok], ff[ok], e[ok]
        keep = ff < 1 + 4 * mad_std(ff)
        T.append(t[keep]); F.append(ff[keep]); E.append(e[keep])
    if not T: return None
    t = np.concatenate(T); f = np.concatenate(F); e = np.concatenate(E)
    order = np.argsort(t)
    return dict(t=t[order], f=f[order], e=e[order],
                n_sectors=len([s for s in sectors if s]),
                sectors=sorted(int(s) for s in sectors if s),
                max_exptime_s=max(used_exptime) if used_exptime else None)

def bin_lc(t, f, e, dt=10/1440):
    idx = np.floor((t - t[0]) / dt).astype(int)
    u, inv, cnt = np.unique(idx, return_inverse=True, return_counts=True)
    tb = np.bincount(inv, t) / cnt
    fb = np.bincount(inv, f) / cnt
    eb = np.sqrt(np.bincount(inv, e**2)) / cnt
    return tb, fb, eb

def tls_search(tb, fb, eb, tid):
    ab, M, R = [0.3, 0.1], None, None
    if POOL is not None:
        row = POOL[POOL.tid == tid]
        if len(row):
            if pd.notna(row.iloc[0].get("rad")): R = float(row.iloc[0]["rad"])
            if pd.notna(row.iloc[0].get("mass")): M = float(row.iloc[0]["mass"])
    if R is None or M is None:
        try:
            ab, M2, _, _, R2, _, _ = catalog_info(TIC_ID=int(tid))
            M = M if M is not None else M2
            R = R if R is not None else R2
        except Exception:
            M = M or 0.5; R = R or 0.5
    base = tb.max() - tb.min()
    if not (R>0 and M>0) or R!=R or M!=M: R,M=1.0,1.0
    R=min(max(R,0.1),10.0); M=min(max(M,0.1),10.0)
    model = transitleastsquares(tb, fb, eb)
    r = model.power(u=ab, R_star=R, R_star_min=0.8*R, R_star_max=1.2*R,
                    M_star=M, M_star_min=0.8*M, M_star_max=1.2*M,
                    period_min=0.5, period_max=min(base/3, 25),
                    n_transits_min=3, oversampling_factor=2,
                    duration_grid_step=1.1, show_progress_bar=False)
    return r, R, M

def analyse(tid, toi):
    known = known_planets(toi, tid)
    data = load_flat(tid, known, mask_known=not VALIDATE)
    if data is None:
        return {"tid": tid, "status": "no_data", "known": known}
    if data.get("stale"):
        return {"tid": tid, "status": "stale_ephemeris_skip", "known": known}
    # Cadence-aware binning: 10 min if native <=10 min, else 30 min;
    # widen only to keep binned points <=50k (CVZ many-sector stars).
    dt_min = 10 if (data.get("max_exptime_s") or 600) <= 600 else 30
    while len(data["t"]) / max(dt_min / 10, 1) > 50000 and dt_min < 30:
        dt_min += 10
    tb, fb, eb = bin_lc(data["t"], data["f"], data["e"], dt=dt_min/1440)
    signals = []
    t_cur, f_cur, e_cur = tb, fb, eb
    for it in range(3):
        r, R, M = tls_search(t_cur, f_cur, e_cur, tid)
        sig = dict(period=float(r.period), T0=float(r.T0), duration_d=float(r.duration),
                   depth=float(1 - r.depth), sde=float(r.SDE), snr=float(r.snr),
                   odd_even_mismatch=float(r.odd_even_mismatch),
                   distinct_transits=int(r.distinct_transit_count),
                   rp_rs=float(r.rp_rs), R_star=float(R))
        # relation to known planets
        rel = None
        for p in known:
            ratio = sig["period"] / p["P"]
            for name, target in [("1:1",1),("2:1",2),("1:2",0.5)]:
                if abs(ratio/target - 1) < 0.005: rel = f"{name} of TOI {p['toi']}"
        sig["known_relation"] = rel
        # vetting cuts
        cuts = dict(sde_ge_9=sig["sde"] >= 9, snr_ge_71=sig["snr"] >= 7.1,
                    transits_ge_3=sig["distinct_transits"] >= 3,
                    odd_even_lt_3=sig["odd_even_mismatch"] < 3,
                    depth_ge_300ppm=sig["depth"] >= 0.0003,
                    rp_lt_15re=(sig["rp_rs"] * R * 109.2) < 15,
                    not_known_relation=rel is None)
        # secondary eclipse + halves consistency (kills sinusoids/EBs)
        ph = ((tb - sig["T0"]) / sig["period"]) % 1.0
        ph = np.where(ph > 0.5, ph - 1, ph)
        hw = max(sig["duration_d"] / sig["period"] / 2, 0.005)
        inm = np.abs(ph) < hw; sec = np.abs(np.abs(ph) - 0.5) < hw
        out = (np.abs(ph) > 3*hw) & (np.abs(ph) < 0.35)
        prim = np.median(fb[out]) - np.median(fb[inm]) if inm.sum()>10 else 0
        secd = np.median(fb[out]) - np.median(fb[sec]) if sec.sum()>10 else 0
        mid = (tb.min()+tb.max())/2
        d1 = np.median(fb[out & (tb<mid)]) - np.median(fb[inm & (tb<mid)]) if (inm & (tb<mid)).sum()>10 else 0
        d2 = np.median(fb[out & (tb>=mid)]) - np.median(fb[inm & (tb>=mid)]) if (inm & (tb>=mid)).sum()>10 else 0
        sig["secondary_depth"] = float(secd); sig["half_depths"] = [float(d1), float(d2)]
        # significance-based (Claude review 13 Dec): ratio cuts alone kill real planets
        def derr(m_in, m_out):
            if m_in.sum() < 10 or m_out.sum() < 10: return 1e9
            return float(np.sqrt(np.var(fb[m_in])/m_in.sum() + np.var(fb[m_out])/m_out.sum()))
        sec_err = derr(sec, out)
        e1 = derr(inm & (tb<mid), out & (tb<mid)); e2 = derr(inm & (tb>=mid), out & (tb>=mid))
        sig["secondary_sigma"] = float(secd/sec_err) if sec_err else 0
        sig["halves_sigma"] = float(abs(d1-d2)/np.hypot(e1,e2)) if np.hypot(e1,e2) else 0
        cuts["secondary_ok"] = bool(not (secd > 3*sec_err and prim > 0 and secd > 0.3*prim))
        cuts["halves_consistent"] = bool(d1 > 0 and d2 > 0 and abs(d1-d2) < 3*np.hypot(e1,e2))
        cuts["fold_depth_consistent"] = bool(prim > 0 and 0.5 < prim/max(sig["depth"],1e-9) < 2.5)
        # shoulder/ringing test (Claude 13 Dec): positive flux just outside transit
        sh = (np.abs(ph) > 1.5*hw) & (np.abs(ph) < 3.5*hw)
        shoulder = np.median(fb[sh]) - np.median(fb[out]) if sh.sum()>10 else 0
        sig["shoulder_depth"] = float(shoulder)
        cuts["shoulder_ok"] = bool(not (prim > 0 and shoulder > 0.4*prim))
        # mask-adjacency: candidate epochs near known-planet transits = residual
        epochs = sig["T0"] + np.arange(-200, 200) * sig["period"]
        epochs = epochs[(epochs >= tb.min()) & (epochs <= tb.max())]
        near = 0
        for ep in epochs:
            for p in known:
                n = np.round((ep - p["t0"]) / p["P"])
                if abs(ep - (p["t0"] + n*p["P"])) < 1.5 * p["dur"]:
                    near += 1; break
        sig["mask_adjacent_frac"] = float(near/max(len(epochs),1))
        cuts["mask_adjacency_lt_30pct"] = bool(sig["mask_adjacent_frac"] < 0.3)
        sig["cuts"] = cuts
        sig["pass"] = all(cuts.values())
        signals.append(sig)
        heart(f"  TIC {tid} iter{it} P={sig['period']:.4f}d SDE={sig['sde']:.1f} "
              f"SNR={sig['snr']:.1f} depth={sig['depth']:.5f} pass={sig['pass']} rel={rel}")
        if sig["sde"] < 7:
            break
        # mask this signal, search again
        km = keep_mask(t_cur, [dict(P=sig["period"], t0=sig["T0"], dur=sig["duration_d"],
                                     sigP=0, sigT0=0)], pad=1.5)
        if km is None or km.sum() < 1000: break
        t_cur, f_cur, e_cur = t_cur[km], f_cur[km], e_cur[km]
    recovered = None
    if VALIDATE and signals:
        for p in known:
            if abs(signals[0]["period"]/p["P"] - 1) < 0.01:
                recovered = p["toi"]
    return {"tid": tid, "status": "ok", "n_sectors": data["n_sectors"],
            "sectors": data.get("sectors"), "bin_min": dt_min,
            "n_points_binned": int(len(tb)), "known": known,
            "signals": signals, "recovered_toi": recovered,
            "is_candidate": any(s["pass"] for s in signals) and not VALIDATE}

def main():
    toi, targets = target_list()
    if len(sys.argv) > 2 and sys.argv[2] == "retry":
        # Retry list is per-prefix (<prefix>_failed.json); fall back to the
        # original tls1 list for the old tlsretry* runs. Use a FRESH prefix
        # for a retry (e.g. tls2retry) so its state starts at 0, not at the
        # finished pool's next_index.
        failed_path = os.path.join(BASE, f"{PREFIX}_failed.json")
        # Failed lists come in both forms: ints (tls1) and "TIC<id>" strings
        # (tls2). Normalise to ints or the filter silently matches nothing.
        only = {int(str(x).replace("TIC", ""))
                for x in json.load(open(failed_path))}
        targets = [t for t in targets if t in only]
    if VALIDATE:
        rec = pd.read_csv(os.path.join(BASE, "qlp1_recovery.csv"))
        toi = rec  # known periods for recovery check; search stays unmasked
        targets = [int(t) for t in rec.tid.drop_duplicates()]
    state = load_json(STATE, {"next_index": 0, "checked": 0, "candidates": [],
                               "started_epoch": time.time()})
    results = load_json(RESULTS, {})
    heart(f"QLP {'VALIDATE' if VALIDATE else 'HUNT'} START prefix={PREFIX} "
          f"next={state['next_index']}/{len(targets)}")
    while state["next_index"] < len(targets):
        tid = targets[state["next_index"]]
        key = f"TIC{tid}"
        if key in results and results[key].get("status") == "ok":
            state["next_index"] += 1; save_json(STATE, state); continue
        heart(f"START TIC {tid} ({state['next_index']+1}/{len(targets)})")
        try:
            r = analyse(tid, toi)
        except Exception as ex:
            traceback.print_exc()
            r = {"tid": tid, "status": f"failed: {type(ex).__name__}: {ex}"}
        results[key] = r
        save_json(RESULTS, results)
        state["checked"] += 1; state["next_index"] += 1
        save_json(STATE, state)
        heart(f"CHECKPOINT TIC {tid} -> {r.get('status')} "
              f"candidate={r.get('is_candidate')} recovered={r.get('recovered_toi')}")
        if r.get("is_candidate"):
            # Claude review: queue candidate, do NOT stop hunt
            q = load_json(os.path.join(BASE, "candidate_queue.json"), [])
            q.append(r); save_json(os.path.join(BASE, "candidate_queue.json"), q)
            save_json(CAND, r)
            heart(f"CANDIDATE QUEUED TIC {tid} queue_len={len(q)}")
        time.sleep(5)
    heart(f"QLP DONE checked={state['checked']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
