# Deeper candidate analysis on Kaggle - Jayant Dubey planet hunt, 27 Dec 2026
# Candidates are UNCONFIRMED/UNVALIDATED. Nothing here claims a planet.
# Self-contained: downloads TESS data in-kernel, checkpoints results.json after each test.
import os, json, time, warnings, traceback
warnings.filterwarnings("ignore")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

START = time.time()
BUDGET_S = 9.5 * 3600
RES = {"meta": {"started_unix": START, "note": "unconfirmed candidates, not planets",
                "raw_fpp_disclosure": {"TIC177254988": "FPP 9.39% NFPP 4.768%",
                                       "TIC340144218": "FPP 22.54% NFPP 20.13%",
                                       "TIC339958142": "no FPP before this run"}}}

def save():
    RES["meta"]["elapsed_s"] = time.time() - START
    with open("results.json", "w") as fh:
        json.dump(RES, fh, indent=1, default=str)

def log(*a):
    print("[%6.0fs]" % (time.time() - START), *a, flush=True)

def guard(name):
    if time.time() - START > BUDGET_S:
        RES.setdefault("skipped_time_budget", []).append(name); save()
        log("SKIP time budget", name); return False
    return True

import lightkurve as lk
from astropy.stats import mad_std
from wotan import flatten as wotan_flatten
from transitleastsquares import transitleastsquares
log("lightkurve", lk.__version__)

CANDS = {
 "TIC177254988": dict(tic=177254988, author="SPOC", P=3.600819, T0=2038.7758, dur=1.73/24,
   R=0.687, M=0.68, known=[(5.9214231, 2039.641828, 2.2680522/24),
                            (1.0929203, 2036.823688, 1.5258481/24)]),
 "TIC340144218": dict(tic=340144218, author="SPOC", P=20.1416, T0=2974.6013, dur=0.23148937982401419,
   R=0.30, M=0.30, known=[(10.3629429, 2969.534332, 0.17121625833333332)]),
 "TIC339958142": dict(tic=339958142, author="QLP", P=6.726435279266056, T0=2037.5917316223583,
   dur=0.0467783232671457, R=0.238744, M=0.20878,
   known=[(15.120419898701334, 2044.4070848926021, 0.1051605716858314),
          (24.806504656068267, 2044.1923398104948, 0.1172856331791704)],
   sectors_keep=[27,33,34,36,37,62,63,69,87,89,90,97]),
}

def phase(t, P, T0):
    return ((t - T0 + P/2) % P) - P/2

def download(tic, author):
    last = None
    for attempt in range(6):
        try:
            sr = lk.search_lightcurve("TIC %d" % tic, author=author)
            log("search", tic, author, len(sr), "attempt", attempt)
            if len(sr) == 0:
                raise RuntimeError("empty search result")
            lcs = sr.download_all()
            return list(lcs)
        except Exception as ex:
            last = ex
            log("download retry", tic, author, attempt, repr(ex)[:160])
            time.sleep(30*(attempt+1))
    raise last

def lc_arrays(lc, author):
    # corrected flux: SPOC default PDCSAP; QLP default is raw SAP -> switch to KSPSAP/DET
    cols = [c.lower() for c in lc.columns]
    if author == "QLP":
        for want in ("kspsap_flux", "det_flux"):
            if want in cols:
                lc.flux_column = want; print("QLP flux column", want, flush=True); break
    t = np.asarray(lc.time.value, float)
    f = np.asarray(lc.flux.value, float)
    try:
        e = np.asarray(lc.flux_err.value, float)
    except Exception:
        e = np.full(len(t), np.nan)
    sec = lc.meta.get("SECTOR", None)
    if sec is None:
        try: sec = int(str(lc.meta.get("MISSION", "")).split()[-1])
        except Exception: sec = -1
    return t, f, e, int(sec)

def load_flat(cand, window=1.0, mask_known=True, mask_cand=False, cand_pad=0.08):
    """Per-sector normalise, mask known (+candidate) transits, wotan biweight, upper clip.
    Returns t, f, e, sector arrays concatenated."""
    T, F, E, S = [], [], [], []
    for lc in download(cand["tic"], cand["author"]):
        try:
            t, f, e, sec = lc_arrays(lc, cand["author"])
        except Exception as ex:
            log("lc parse fail", repr(ex)[:150]); continue
        if cand.get("sectors_keep") and sec not in cand["sectors_keep"]:
            continue
        ok = np.isfinite(t) & np.isfinite(f) & (f > 0)
        t, f, e = t[ok], f[ok], e[ok]
        if len(t) < 200: continue
        med = np.median(f); f, e = f/med, e/med
        keep = np.ones(len(t), bool)
        if mask_known:
            for (P, t0, dur) in cand["known"]:
                keep &= np.abs(phase(t, P, t0)) > 0.75*dur
        if mask_cand:
            keep &= np.abs(phase(t, cand["P"], cand["T0"])) > cand_pad
        t, f, e = t[keep], f[keep], e[keep]
        if window and window > 0:
            ff, _ = wotan_flatten(t, f, method="biweight", window_length=window,
                                  break_tolerance=0.5, edge_cutoff=0.0, return_trend=True)
        else:
            ff = f.copy()
        ok = np.isfinite(ff); t, ff, e = t[ok], ff[ok], e[ok]
        if not np.all(np.isfinite(e)) or np.nanmedian(e) <= 0:
            e = np.full(len(t), mad_std(ff))
        keep = ff < 1 + 4*mad_std(ff)
        T.append(t[keep]); F.append(ff[keep]); E.append(e[keep])
        S.append(np.full(keep.sum(), sec, int))
    t = np.concatenate(T); f = np.concatenate(F); e = np.concatenate(E); s = np.concatenate(S)
    o = np.argsort(t)
    return t[o], f[o], e[o], s[o]

def fold_depth(t, f, e, P, T0, dur):
    ph = phase(t, P, T0)
    inn = np.abs(ph) < dur/2
    out = (np.abs(ph) > dur) & (np.abs(ph) < 0.5)
    wi, wo = 1/e[inn]**2, 1/e[out]**2
    mi = np.sum(f[inn]*wi)/np.sum(wi); mo = np.sum(f[out]*wo)/np.sum(wo)
    depth = (mo-mi)*1e6
    err = np.sqrt(1/np.sum(wi) + 1/np.sum(wo))*1e6
    core = np.abs(ph) < min(dur/4, 0.5/24)
    core_d = float((np.median(f[out]) - np.median(f[core]))*1e6) if core.sum() > 5 else None
    return dict(depth_ppm=float(depth), err_ppm=float(err), snr=float(depth/err),
                core_median_ppm=core_d, n_in=int(inn.sum()), n_out=int(out.sum()))

def bin_lc(t, f, e, dt_min=30):
    dt = dt_min/1440
    idx = np.floor((t - t[0])/dt).astype(int)
    u, inv, cnt = np.unique(idx, return_inverse=True, return_counts=True)
    tb = np.bincount(inv, t)/cnt
    fb = np.bincount(inv, f)/cnt
    eb = np.sqrt(np.bincount(inv, e**2))/cnt
    return tb, fb, eb, inv, cnt

def tls_run(tb, fb, eb, R, M, pmin, pmax, oversampling=2, u=(0.35, 0.20)):
    m = transitleastsquares(tb, fb, eb)
    return m.power(u=list(u), R_star=R, R_star_min=0.8*R, R_star_max=1.2*R,
                   M_star=M, M_star_min=0.8*M, M_star_max=1.2*M,
                   period_min=pmin, period_max=pmax, n_transits_min=3,
                   oversampling_factor=oversampling, duration_grid_step=1.1,
                   show_progress_bar=False)

def sde_at(r, period):
    per = np.asarray(r.periods, float); sr = np.asarray(r.power, float)
    sde = (sr - sr.mean())/sr.std()
    m = np.abs(per/period - 1) < 0.005
    return float(sde[m].max()) if m.any() else None

DATA = {}

# ---------- 1. Common corrected-flux fold anchor, all 3 ----------
for name, cand in CANDS.items():
    if not guard(name + "_fold"): continue
    try:
        win = 2.0 if name == "TIC340144218" else 1.0
        t, f, e, s = load_flat(cand, window=win, mask_known=True, mask_cand=False)
        DATA[name] = (t, f, e, s)
        fd = fold_depth(t, f, e, cand["P"], cand["T0"], cand["dur"])
        RES[name] = {"sectors": sorted(set(s.tolist())), "n_points": int(len(t)),
                     "fold_corrected": fd}
        log(name, "sectors", len(set(s.tolist())), "fold", fd)
        # fold profile figure
        ph_h = phase(t, cand["P"], cand["T0"])*24
        half = cand["dur"]*12
        edges = np.linspace(-max(4*half, 6), max(4*half, 6), 41)
        cen = 0.5*(edges[:-1]+edges[1:])
        prof = [np.median(f[(ph_h >= edges[i]) & (ph_h < edges[i+1])])*1e6-1e6
                if np.sum((ph_h >= edges[i]) & (ph_h < edges[i+1])) > 5 else np.nan
                for i in range(len(edges)-1)]
        plt.figure(figsize=(7, 4)); plt.plot(cen, prof, "o-")
        plt.axvline(-half, ls="--", c="grey"); plt.axvline(half, ls="--", c="grey")
        plt.xlabel("hours from T0"); plt.ylabel("ppm")
        plt.title(name + " corrected fold (unconfirmed candidate)")
        plt.tight_layout(); plt.savefig("fold_" + name + ".png", dpi=120); plt.close()
    except Exception:
        RES[name] = {"error": traceback.format_exc()[-800:]}
        log(name, "FAILED", RES[name]["error"][-300:])
    save()

# ---------- 2. TIC 177254988 multiplicity boost (labelled estimate) ----------
try:
    fpp = 0.0939
    table = {}
    for boost in (5, 10, 25, 50):
        table[str(boost)] = float(fpp/(boost*(1-fpp) + fpp))
    RES["TIC177254988"]["multiplicity_boost_estimate"] = dict(
        label="ESTIMATE ONLY, literature multi-planet boost range, not formal validation",
        raw_fpp=fpp, fpp_after_boost=table)
    log("multiplicity estimate", table)
except Exception:
    log("multiplicity fail", traceback.format_exc()[-200:])
save()

# ---------- 3. TIC 339958142 TRICERATOPS + Gaia neighbours ----------
if guard("339_triceratops"):
    try:
        from triceratops import triceratops as tri
        t, f, e, s = DATA["TIC339958142"]
        cand = CANDS["TIC339958142"]; P, T0 = cand["P"], cand["T0"]
        dt = phase(t, P, T0); sel = np.abs(dt) < 0.4
        ph, ff = dt[sel], f[sel]
        binw = 10/1440; idx = np.floor((ph+0.4)/binw).astype(int)
        u, inv, cnt = np.unique(idx, return_inverse=True, return_counts=True)
        pb = np.bincount(inv, ph)/cnt; fb = np.bincount(inv, ff)/cnt
        eb = np.sqrt(np.bincount(inv, (ff-fb[inv])**2)/np.maximum(cnt-1, 1))/np.sqrt(cnt)
        out = {}
        for mode in ("raw", "constrained"):
            target = tri.target(ID=339958142, sectors=np.array([62, 87, 89]))
            if mode == "raw":
                stars = target.stars.sort_values("sep (arcsec)").head(15)
                RES["TIC339958142"]["gaia_neighbours_top15"] = stars.to_dict("records")
            if mode == "constrained":
                target.stars = target.stars[target.stars["sep (arcsec)"] <= 30].reset_index(drop=True)
            target.calc_depths(tdepth=0.001185, dilution_corrected=True)
            if mode == "constrained":
                target.stars = target.stars[target.stars["sep (arcsec)"] <= 30].reset_index(drop=True)
            target.calc_probs(time=pb, flux_0=fb, flux_err_0=float(np.median(eb)),
                              P_orb=P, N=50000, dilution_corrected=True)
            out[mode] = dict(FPP=float(target.FPP), NFPP=float(target.NFPP),
                             n_stars=int(len(target.stars)))
            log("339 triceratops", mode, out[mode])
            RES["TIC339958142"]["triceratops"] = out; save()
    except Exception:
        RES["TIC339958142"]["triceratops_error"] = traceback.format_exc()[-800:]
        log("339 triceratops FAILED", RES["TIC339958142"]["triceratops_error"][-300:])
    save()

# ---------- 4. Difference-imaging PRF: 339 (TESScut) and 340 (SPOC TPF) ----------
def prf_fit(x, y, d, sig):
    from scipy.optimize import least_squares
    good = np.isfinite(d) & np.isfinite(sig) & (sig > 0)
    x, y, d, sig = x[good], y[good], d[good], sig[good]
    def fit(free):
        def resid(p):
            if free: amp, x0, y0, bg, sgm = p
            else: amp, bg, sgm = p; x0, y0 = 0.0, 0.0
            m = amp*np.exp(-((x-x0)**2 + (y-y0)**2)/(2*sgm**2)) + bg
            return (d-m)/sig
        if free:
            r = least_squares(resid, [1000, 0, 0, 0, 18],
                              bounds=([-1e6, -60, -60, -1e5, 8], [1e6, 60, 60, 1e5, 30]))
        else:
            r = least_squares(resid, [1000, 0, 18],
                              bounds=([-1e6, -1e5, 8], [1e6, 1e5, 30]))
        return r.x, float(np.sum(r.fun**2))
    pf, cf = fit(True); pt, ct = fit(False)
    return dict(free_amp_ppm=float(pf[0]), free_x_arcsec=float(pf[1]), free_y_arcsec=float(pf[2]),
                free_offset_arcsec=float(np.hypot(pf[1], pf[2])), free_sigma_arcsec=float(pf[4]),
                free_chi2=cf, target_amp_ppm=float(pt[0]), target_sigma_arcsec=float(pt[2]),
                target_chi2=ct, n_pixels=int(len(d)))

def diff_image_rows(tpfs, coord_ra, coord_dec, P, T0, dur, mask_known=()):
    rows = []
    for tpf in tpfs:
        try:
            t = np.asarray(tpf.time.value, float)
            flux = np.asarray(tpf.flux.value, float)
            q = np.asarray(tpf.quality)
            ok = np.isfinite(t) & (q == 0)
            yy, xx = np.mgrid[0:flux.shape[1], 0:flux.shape[2]]
            sky = tpf.wcs.pixel_to_world(xx, yy)
            dra = ((sky.ra.deg - coord_ra + 180) % 360 - 180)*np.cos(np.radians(coord_dec))*3600
            ddec = (sky.dec.deg - coord_dec)*3600
            med = np.nanmedian(np.where(ok[:, None, None], flux, np.nan), axis=0)
            total = np.nansum(np.clip(med, 0, None))
            ph = phase(t, P, T0)
            inn = ok & (np.abs(ph) < dur/2)
            out = ok & (np.abs(ph) > dur) & (np.abs(ph) < 0.5)
            for (Pk, t0k, durk) in mask_known:
                out &= np.abs(phase(t, Pk, t0k)) > durk
                inn &= np.abs(phase(t, Pk, t0k)) > durk
            if inn.sum() < 30 or out.sum() < 100: continue
            diff = (np.nanmean(flux[out], axis=0) - np.nanmean(flux[inn], axis=0))/total*1e6
            sig = np.sqrt(np.nanvar(flux[out], axis=0)/out.sum() +
                          np.nanvar(flux[inn], axis=0)/inn.sum())/total*1e6
            rows.append((dra.ravel(), ddec.ravel(), diff.ravel(), sig.ravel()))
        except Exception as ex:
            log("tpf row fail", repr(ex)[:150])
    return rows

if guard("339_prf"):
    try:
        from astropy.coordinates import SkyCoord
        import astropy.units as u
        ra, dec = 112.427049050586, -57.3168675238035
        coord = SkyCoord(ra*u.deg, dec*u.deg)
        cand = CANDS["TIC339958142"]
        rows = []
        for sec in [62, 63, 69, 87, 89, 90, 97]:
            try:
                cut = lk.search_tesscut(coord, sector=sec)
                if len(cut) == 0: continue
                tpf = cut.download(cutout_size=(11, 11))
                rows += diff_image_rows([tpf], ra, dec, cand["P"], cand["T0"], cand["dur"],
                                        mask_known=cand["known"])
                log("339 prf sector", sec, "rows", len(rows))
            except Exception as ex:
                log("339 prf sector fail", sec, repr(ex)[:150])
        if rows:
            x = np.concatenate([r[0] for r in rows]); y = np.concatenate([r[1] for r in rows])
            d = np.concatenate([r[2] for r in rows]); sig = np.concatenate([r[3] for r in rows])
            RES["TIC339958142"]["prf"] = prf_fit(x, y, d, sig)
            log("339 PRF", RES["TIC339958142"]["prf"])
        else:
            RES["TIC339958142"]["prf"] = "no TESScut rows obtained"
    except Exception:
        RES["TIC339958142"]["prf_error"] = traceback.format_exc()[-800:]
        log("339 PRF FAILED", RES["TIC339958142"]["prf_error"][-300:])
    save()

if guard("340_prf"):
    try:
        cand = CANDS["TIC340144218"]
        ra, dec = 113.57775906113608, -56.58179151565846
        sr = None
        for attempt in range(6):
            try:
                sr = lk.search_targetpixelfile("TIC 340144218", author="SPOC")
                if len(sr): break
            except Exception as ex:
                log("340 tpf search retry", attempt, repr(ex)[:140]); time.sleep(30)
        log("340 tpf search", len(sr) if sr is not None else 0)
        tpfs = []
        for i in range(len(sr)):
            for attempt in range(3):
                try:
                    tpfs.append(sr[i].download()); break
                except Exception as ex:
                    log("340 tpf dl retry", i, attempt, repr(ex)[:120]); time.sleep(20)
        log("340 tpfs downloaded", len(tpfs))
        rows = diff_image_rows(tpfs, ra, dec, cand["P"], cand["T0"], cand["dur"],
                               mask_known=cand["known"])
        if rows:
            x = np.concatenate([r[0] for r in rows]); y = np.concatenate([r[1] for r in rows])
            d = np.concatenate([r[2] for r in rows]); sig = np.concatenate([r[3] for r in rows])
            RES["TIC340144218"]["prf"] = prf_fit(x, y, d, sig)
            log("340 PRF candidate", RES["TIC340144218"]["prf"])
        # control: known planet
        Pk, t0k, durk = cand["known"][0]
        rows_c = diff_image_rows(tpfs, ra, dec, Pk, t0k, durk,
                                 mask_known=[(cand["P"], cand["T0"], cand["dur"])])
        if rows_c:
            x = np.concatenate([r[0] for r in rows_c]); y = np.concatenate([r[1] for r in rows_c])
            d = np.concatenate([r[2] for r in rows_c]); sig = np.concatenate([r[3] for r in rows_c])
            RES["TIC340144218"]["prf_control_known"] = prf_fit(x, y, d, sig)
            log("340 PRF control", RES["TIC340144218"]["prf_control_known"])
    except Exception:
        RES["TIC340144218"]["prf_error"] = traceback.format_exc()[-800:]
        log("340 PRF FAILED", RES["TIC340144218"]["prf_error"][-300:])
    save()

# ---------- 5. TIC 340144218 per-sector + LOSO + shuffles ----------
if False and guard("340_persector_shuffle") and "TIC340144218" in DATA:
    try:
        cand = CANDS["TIC340144218"]
        t, f, e, s = DATA["TIC340144218"]
        per = []
        for sec in sorted(set(s.tolist())):
            m = s == sec
            fd = fold_depth(t[m], f[m], e[m], cand["P"], cand["T0"], cand["dur"])
            fd["sector"] = int(sec); per.append(fd)
        depths = np.array([p["depth_ppm"] for p in per])
        errs = np.array([p["err_ppm"] for p in per])
        w = 1/errs**2; mean = np.sum(depths*w)/np.sum(w)
        chi2 = float(np.sum(((depths-mean)/errs)**2))
        loso = []
        for sec in sorted(set(s.tolist())):
            m = s != sec
            fd = fold_depth(t[m], f[m], e[m], cand["P"], cand["T0"], cand["dur"])
            loso.append(dict(drop_sector=int(sec), depth_ppm=fd["depth_ppm"], snr=fd["snr"]))
        RES["TIC340144218"]["per_sector"] = per
        RES["TIC340144218"]["per_sector_chi2"] = dict(weighted_mean_ppm=float(mean),
            chi2=chi2, dof=int(len(per)-1))
        RES["TIC340144218"]["leave_one_sector_out"] = loso
        log("340 per-sector chi2", chi2, "dof", len(per)-1, "mean", mean)
        save()
        # shuffles: permute flux within sector, TLS restricted 18-22.5d, 20-min bins
        tb, fb, eb, inv, cnt = bin_lc(t, f, e, dt_min=20)
        sb = np.zeros(len(tb), int); sb[inv] = s
        r_real = tls_run(tb, fb, eb, cand["R"], cand["M"], 18, 22.5, oversampling=2)
        RES["TIC340144218"]["tls_restricted_real"] = dict(
            period=float(r_real.period), SDE=float(r_real.SDE), snr=float(r_real.snr),
            note="restricted-grid SDE; discovery SDE 15.38 was full-grid, not directly comparable")
        log("340 TLS restricted real", RES["TIC340144218"]["tls_restricted_real"]); save()
        rng = np.random.default_rng(20261227)
        shuf = []
        for i in range(100):
            if not guard("340_shuffle_%d" % i): break
            fs = fb.copy()
            for sec in np.unique(sb):
                m = sb == sec; fs[m] = rng.permutation(fs[m])
            try:
                rr = tls_run(tb, fs, eb, cand["R"], cand["M"], 18, 22.5, oversampling=2)
                rec = dict(i=i, period=float(rr.period), SDE=float(rr.SDE))
            except Exception as ex:
                rec = dict(i=i, error=repr(ex)[:150])
            shuf.append(rec)
            RES["TIC340144218"]["shuffles"] = shuf
            if i % 10 == 0: save(); log("340 shuffle", i, rec)
        sdes = [x["SDE"] for x in shuf if "SDE" in x]
        RES["TIC340144218"]["shuffle_summary"] = dict(
            n=len(sdes), max_sde=float(np.max(sdes)) if sdes else None,
            median_sde=float(np.median(sdes)) if sdes else None,
            n_ge_real_restricted=int(np.sum(np.array(sdes) >= r_real.SDE)) if sdes else None,
            real_restricted_sde=float(r_real.SDE))
        plt.figure(figsize=(7, 4)); plt.hist(sdes, bins=20)
        plt.axvline(r_real.SDE, c="r", label="real restricted")
        plt.xlabel("shuffle TLS SDE (18-22.5d)"); plt.legend()
        plt.title("TIC 340144218 shuffles"); plt.tight_layout()
        plt.savefig("shuffle_TIC340144218.png", dpi=120); plt.close()
        log("340 shuffle summary", RES["TIC340144218"]["shuffle_summary"])
    except Exception:
        RES["TIC340144218"]["persector_shuffle_error"] = traceback.format_exc()[-800:]
        log("340 persector/shuffle FAILED", RES["TIC340144218"]["persector_shuffle_error"][-300:])
    save()

# ---------- 6. TIC 339958142 TLS shuffle >=50 + injections >=10 ----------
if guard("339_tls_shuffle_inj") and "TIC339958142" in DATA:
    try:
        cand = CANDS["TIC339958142"]
        t, f, e, s = DATA["TIC339958142"]
        tb, fb, eb, inv, cnt = bin_lc(t, f, e, dt_min=30)
        sb = np.zeros(len(tb), int); sb[inv] = s
        def keep_mask(sigs, pad=1.5):
            keep = np.ones(len(tb), bool)
            for (P, t0, dur) in sigs:
                keep &= np.abs(phase(tb, P, t0)) > pad*dur/2
            return keep
        km = keep_mask(cand["known"])
        r_real = tls_run(tb[km], fb[km], eb[km], cand["R"], cand["M"], 0.5, 10,
                         oversampling=1, u=(0.3, 0.1))
        RES["TIC339958142"]["tls_real_masked_iter01"] = dict(
            period=float(r_real.period), SDE=float(r_real.SDE), snr=float(r_real.snr),
            depth_ppm=float((1-r_real.depth)*1e6), discovery_sde=12.3)
        log("339 TLS real", RES["TIC339958142"]["tls_real_masked_iter01"]); save()
        rng = np.random.default_rng(20261226)
        shuf = []
        for i in range(50):
            if not guard("339_shuffle_%d" % i): break
            fs = fb.copy()
            for sec in np.unique(sb):
                m = sb == sec; fs[m] = rng.permutation(fs[m])
            try:
                rr = tls_run(tb[km], fs[km], eb[km], cand["R"], cand["M"], 0.5, 10,
                             oversampling=1, u=(0.3, 0.1))
                rec = dict(i=i, period=float(rr.period), SDE=float(rr.SDE))
            except Exception as ex:
                rec = dict(i=i, error=repr(ex)[:150])
            shuf.append(rec); RES["TIC339958142"]["tls_shuffles"] = shuf
            if i % 10 == 0: save(); log("339 shuffle", i, rec)
        sdes = [x["SDE"] for x in shuf if "SDE" in x]
        RES["TIC339958142"]["tls_shuffle_summary"] = dict(
            n=len(sdes), max_sde=float(np.max(sdes)) if sdes else None,
            median_sde=float(np.median(sdes)) if sdes else None,
            n_ge_real=int(np.sum(np.array(sdes) >= r_real.SDE)) if sdes else None,
            real_sde=float(r_real.SDE))
        plt.figure(figsize=(7, 4)); plt.hist(sdes, bins=20)
        plt.axvline(r_real.SDE, c="r", label="real")
        plt.xlabel("shuffle TLS SDE"); plt.legend(); plt.title("TIC 339958142 shuffles")
        plt.tight_layout(); plt.savefig("shuffle_TIC339958142.png", dpi=120); plt.close()
        save()
        # injections into candidate-masked residual, 1185 ppm, dur 1.12h
        kmc = keep_mask(cand["known"] + [(cand["P"], cand["T0"], cand["dur"])])
        inj = []
        for i in range(10):
            if not guard("339_inj_%d" % i): break
            Pi = float(rng.uniform(4, 10)); T0i = float(tb.min() + rng.uniform(0, Pi))
            fi = fb.copy()
            fi[np.abs(phase(tb, Pi, T0i)) < cand["dur"]/2] -= 0.001185
            try:
                rr = tls_run(tb[kmc], fi[kmc], eb[kmc], cand["R"], cand["M"], 0.5, 10,
                             oversampling=1, u=(0.3, 0.1))
                rec = dict(i=i, P_inj=Pi, period=float(rr.period), SDE=float(rr.SDE),
                           recovered_top=bool(abs(rr.period/Pi - 1) < 0.01))
            except Exception as ex:
                rec = dict(i=i, P_inj=Pi, error=repr(ex)[:150])
            inj.append(rec); RES["TIC339958142"]["injections"] = inj; save()
            log("339 inj", rec)
    except Exception:
        RES["TIC339958142"]["tls_shuffle_inj_error"] = traceback.format_exc()[-800:]
        log("339 TLS shuffle/inj FAILED", RES["TIC339958142"]["tls_shuffle_inj_error"][-300:])
    save()

# ---------- 7. TIC 177254988 matched-SNR injections >=20 ----------
if False and guard("177_injections"):
    try:
        cand = CANDS["TIC177254988"]
        t, f, e, s = load_flat(cand, window=1.0, mask_known=True, mask_cand=True)
        tb, fb0, eb, inv, cnt = bin_lc(t, f, e, dt_min=30)
        log("177 residual unbinned", len(t), "binned", len(tb))
        runs = {}
        r = tls_run(tb, fb0, eb, cand["R"], cand["M"], 2.0, 6.0, oversampling=2)
        runs["control_narrow"] = dict(top_period=float(r.period), top_sde=float(r.SDE),
                                      top_snr=float(r.snr))
        log("177 control", runs["control_narrow"])
        # candidate present, identical grid
        tc, fc, ec, sc = load_flat(cand, window=1.0, mask_known=True, mask_cand=False)
        tbc, fbc, ebc, _, _ = bin_lc(tc, fc, ec, dt_min=30)
        r = tls_run(tbc, fbc, ebc, cand["R"], cand["M"], 2.0, 6.0, oversampling=2)
        runs["candidate_narrow"] = dict(top_period=float(r.period), top_sde=float(r.SDE),
            top_snr=float(r.snr), sde_at_cand=sde_at(r, cand["P"]),
            folded=fold_depth(tc, fc, ec, cand["P"], cand["T0"], cand["dur"]),
            discovery_sde_fullgrid=19.61)
        log("177 candidate narrow", runs["candidate_narrow"])
        RES["TIC177254988"]["injection_runs"] = runs; save()
        # plan identical to local: rng 20261226, 12x282 + 12x366, P 2.8-4.6, forbidden ratios
        rng = np.random.default_rng(20261226)
        def forbidden(period):
            for base in [5.9214231, 1.0929203, cand["P"], 3.1315472770207777]:
                for m in range(1, 5):
                    for n in range(1, 5):
                        if abs(period/(base*m/n) - 1) < 0.015: return True
            return False
        plan = []
        for depth in (282.0, 366.0):
            made = 0
            while made < 12:
                p = float(rng.uniform(2.8, 4.6))
                if forbidden(p): continue
                plan.append((depth, p, float(rng.uniform(0, p)))); made += 1
        RES["TIC177254988"]["injection_plan"] = plan; save()
        def trap(tt, period, t0, dur=cand["dur"], tau=0.003):
            ph = phase(tt, period, t0)
            return np.clip((dur/2 - np.abs(ph))/tau, 0.0, 1.0)
        for i, (depth, p, ph0) in enumerate(plan):
            if not guard("177_inj_%d" % i): break
            t0inj = t.min() + ph0
            f_inj = f - depth*1e-6*trap(t, p, t0inj)
            fb = np.bincount(inv, f_inj)/cnt
            ts = time.time()
            r = tls_run(tb, fb, eb, cand["R"], cand["M"], 2.0, 6.0, oversampling=2)
            rec = dict(depth_ppm=depth, period=p, t0=float(t0inj),
                       top_period=float(r.period), top_sde=float(r.SDE),
                       top_snr=float(r.snr), sde_at_inj=sde_at(r, p),
                       recovered_top=bool(abs(r.period/p - 1) < 0.005),
                       folded=fold_depth(t, f_inj, e, p, t0inj, cand["dur"]),
                       secs=time.time()-ts)
            runs["inj%02d_d%d" % (i, int(depth))] = rec
            RES["TIC177254988"]["injection_runs"] = runs; save()
            log("177 inj", i, depth, round(p, 4), "top_sde", round(rec["top_sde"], 2),
                "recovered", rec["recovered_top"])
        inj = [v for k, v in runs.items() if k.startswith("inj")]
        for depth in (282.0, 366.0):
            sub = [v for v in inj if v["depth_ppm"] == depth]
            if sub:
                RES["TIC177254988"]["injection_summary_%d" % int(depth)] = dict(
                    n=len(sub), recovered_top=int(sum(v["recovered_top"] for v in sub)),
                    median_top_sde=float(np.median([v["top_sde"] for v in sub])),
                    max_top_sde=float(np.max([v["top_sde"] for v in sub])),
                    candidate_narrow_sde=runs["candidate_narrow"]["top_sde"])
        plt.figure(figsize=(7, 4))
        for depth in (282.0, 366.0):
            sub = [v["top_sde"] for v in inj if v["depth_ppm"] == depth]
            if sub: plt.hist(sub, bins=8, alpha=0.6, label="%d ppm" % depth)
        plt.axvline(runs["candidate_narrow"]["top_sde"], c="r", label="candidate narrow")
        plt.xlabel("injection top TLS SDE (2-6d)"); plt.legend()
        plt.title("TIC 177254988 matched-SNR injections")
        plt.tight_layout(); plt.savefig("injections_TIC177254988.png", dpi=120); plt.close()
    except Exception:
        RES["TIC177254988"]["injection_error"] = traceback.format_exc()[-800:]
        log("177 injections FAILED", RES["TIC177254988"]["injection_error"][-300:])
    save()

# ---------- 8. TIC 177254988 neighbour TPF aperture ----------
if False and guard("177_neighbour_tpf"):
    try:
        from astropy.wcs import WCS
        cand = CANDS["TIC177254988"]
        NB_RA, NB_DEC = 101.59799275136608, -75.44094942856373
        sr = None
        for attempt in range(5):
            try:
                sr = lk.search_targetpixelfile("TIC 177254988", author="SPOC")
                if len(sr): break
            except Exception as ex:
                log("177 tpf search retry", attempt, repr(ex)[:140]); time.sleep(30)
        log("177 tpf search", len(sr) if sr is not None else 0)
        series = {"target_ap": [], "neighbour_3x3": [], "neighbour_pixel": []}
        ratios = []
        tpfs177 = []
        for i in range(len(sr)):
            for attempt in range(3):
                try:
                    tpfs177.append(sr[i].download()); break
                except Exception as ex:
                    log("177 tpf dl retry", i, attempt, repr(ex)[:120]); time.sleep(20)
        log("177 tpfs downloaded", len(tpfs177))
        for tpf in tpfs177:
            try:
                t = np.asarray(tpf.time.value, float)
                cube = np.asarray(tpf.flux.value, float)
                q = np.asarray(tpf.quality)
                aper = np.asarray(tpf.pipeline_mask) if hasattr(tpf, "pipeline_mask") else None
                wcs = tpf.wcs
                x, y = wcs.world_to_pixel_values(NB_RA, NB_DEC)
                cx, cy = int(round(float(x))), int(round(float(y)))
                ny, nx = cube.shape[1], cube.shape[2]
                ok = np.isfinite(t) & (q == 0)
                masks = {}
                if aper is not None: masks["target_ap"] = aper.astype(bool)
                m = np.zeros((ny, nx), bool)
                m[max(0, cy-1):cy+2, max(0, cx-1):cx+2] = True
                masks["neighbour_3x3"] = m
                m1 = np.zeros((ny, nx), bool)
                if 0 <= cy < ny and 0 <= cx < nx: m1[cy, cx] = True
                masks["neighbour_pixel"] = m1
                med_flux = {}
                for name, mask in masks.items():
                    if mask.sum() == 0: continue
                    fl = np.nansum(cube[:, mask], axis=1)
                    good = ok & np.isfinite(fl) & (fl > 0)
                    tt, ff = t[good], fl[good]
                    med = np.median(ff); med_flux[name] = med; ff = ff/med
                    keepm = np.ones(len(tt), bool)
                    for (P, t0, dur) in cand["known"]:
                        keepm &= np.abs(phase(tt, P, t0)) > 0.75*dur
                    flat, _ = wotan_flatten(tt, ff, method="biweight", window_length=1.0,
                        break_tolerance=0.5, edge_cutoff=0.0, mask=~keepm, return_trend=True)
                    good2 = np.isfinite(flat); tt, flat = tt[good2], flat[good2]
                    clip = flat < 1 + 4*mad_std(flat)
                    tt, flat = tt[clip], flat[clip]
                    series[name].append((tt, flat, np.full(len(tt), mad_std(flat))))
                if "neighbour_3x3" in med_flux and "target_ap" in med_flux:
                    ratios.append(med_flux["neighbour_3x3"]/med_flux["target_ap"])
            except Exception as ex:
                log("177 tpf sector fail", repr(ex)[:150])
        out = {"caveat": "neighbour 12.5arcsec <1 TESS pixel; aperture dominated by target PSF wing, bounds not separates",
               "neighbour3x3_to_targetap_median_flux_ratio": float(np.median(ratios)) if ratios else None}
        for name, lst in series.items():
            if not lst: continue
            tt = np.concatenate([a[0] for a in lst]); ff = np.concatenate([a[1] for a in lst])
            ee = np.concatenate([a[2] for a in lst])
            out[name] = fold_depth(tt, ff, ee, cand["P"], cand["T0"], cand["dur"])
            out[name]["n_points"] = int(len(tt)); out[name]["n_sectors"] = len(lst)
        RES["TIC177254988"]["neighbour_tpf"] = out
        log("177 neighbour", out)
    except Exception:
        RES["TIC177254988"]["neighbour_error"] = traceback.format_exc()[-800:]
        log("177 neighbour FAILED", RES["TIC177254988"]["neighbour_error"][-300:])
    save()

# ---------- 9. FALSIFICATION battery: try to prove each candidate is NOT a planet ----------
# Per hypothesis: test, kill criterion, result, verdict KILLED (=hypothesis killed,
# candidate survives that attack) / SURVIVES (=falsification hypothesis survives,
# candidate damaged) / UNTESTABLE.
RES["falsification"] = {}
KNOWN_DEPTHS = {"TIC177254988": [900, 500], "TIC340144218": [6168],
                "TIC339958142": [3756, 5266]}  # approx ppm, for leakage simulation only
for name, cand in CANDS.items():
    rows = []
    P, T0, dur = cand["P"], cand["T0"], cand["dur"]
    def add(hyp, test, kill, result, verdict):
        rows.append(dict(hypothesis=hyp, test=test, kill_criterion=kill,
                         result=result, verdict=verdict))
        log("FALSIFY", name, hyp, verdict, str(result)[:160])
    if name not in DATA:
        add("all", "data present", "n/a", "no data loaded", "UNTESTABLE")
        RES["falsification"][name] = rows; save(); continue
    t, f, e, s = DATA[name]
    base = fold_depth(t, f, e, P, T0, dur)
    # 9a systematics alias: TESS 13.7d orbit harmonics + momentum-dump cadences
    try:
        refs = {"13.7d orbit": 13.7, "13.7/2": 6.85, "13.7/3": 13.7/3, "13.7/4": 13.7/4,
                "2x13.7": 27.4, "momentum ~2.5d": 2.5, "momentum ~3.125d": 3.125,
                "1d alias": 1.0}
        ratios = {k: float(P/v) for k, v in refs.items()}
        closest = min(ratios.items(), key=lambda kv: abs(kv[1] - round(kv[1])))
        frac_off = abs(closest[1] - round(closest[1]))
        fold137 = fold_depth(t, f, e, 13.7, T0, dur)
        verdict = "SURVIVES" if frac_off < 0.01 else "KILLED"
        add("systematics-alias (TESS orbit/momentum)",
            "P vs 13.7d harmonics + momentum cadences; fold at 13.7d",
            "killed if P not within 1% of integer ratio to any systematics period",
            dict(ratios=ratios, closest=closest[0], frac_off_integer=float(frac_off),
                 fold_13p7_ppm=fold137["depth_ppm"], candidate_fold_ppm=base["depth_ppm"]),
            verdict)
    except Exception as ex:
        add("systematics-alias", "ratio check", "n/a", repr(ex)[:200], "UNTESTABLE")
    # 9b known-planet leakage: wider known masks + known-only synthetic fold at candidate
    try:
        wide = {}
        for pad in (1.0, 2.0, 3.0):
            keep = np.ones(len(t), bool)
            for (Pk, t0k, durk) in cand["known"]:
                keep &= np.abs(phase(t, Pk, t0k)) > pad*durk
            wide[str(pad)] = fold_depth(t[keep], f[keep], e[keep], P, T0, dur)["depth_ppm"]
        synth = np.ones(len(t))
        for (Pk, t0k, durk), dep in zip(cand["known"], KNOWN_DEPTHS[name]):
            synth[np.abs(phase(t, Pk, t0k)) < durk/2] -= dep*1e-6
        leak = fold_depth(t, synth, e, P, T0, dur)["depth_ppm"]
        stable = all(abs(v - base["depth_ppm"]) < 0.5*abs(base["depth_ppm"]) for v in wide.values())
        verdict = "KILLED" if (stable and abs(leak) < 0.25*abs(base["depth_ppm"])) else "SURVIVES"
        add("known-planet leakage/alias",
            "fold depth vs known-mask pad 1/2/3x dur; known-only synthetic folded at candidate",
            "killed if depth stable within 50% under wider masks AND synthetic leakage <25% of depth",
            dict(base_ppm=base["depth_ppm"], wide_mask_ppm=wide, synthetic_leak_ppm=float(leak)),
            verdict)
    except Exception as ex:
        add("known-planet leakage", "mask/synthetic", "n/a", repr(ex)[:200], "UNTESTABLE")
    # 9c detrending artifact: no detrend + window variants (reload, cache hits)
    try:
        variants = {}
        for win in (0, 0.5, 1.0, 2.0, 3.0):
            if not guard(name + "_falsify_win%s" % win): break
            tw, fw, ew, sw = load_flat(cand, window=win, mask_known=True, mask_cand=False)
            variants[str(win)] = fold_depth(tw, fw, ew, P, T0, dur)["depth_ppm"]
        vals = np.array(list(variants.values()), float)
        verdict = "KILLED" if (np.all(vals > 0) and vals.min() > 0.4*np.median(vals)) else "SURVIVES"
        add("detrending artifact",
            "fold depth: no detrend, wotan windows 0.5/1/2/3 d",
            "killed if depth positive at all windows incl. none and min >40% of median",
            dict(depth_by_window_ppm=variants), verdict)
    except Exception as ex:
        add("detrending artifact", "window variants", "n/a", repr(ex)[:200], "UNTESTABLE")
    # 9d rotation harmonics: sine amps excl. transit + GLS
    try:
        excl = np.abs(phase(t, P, T0)) > dur
        amps = {}
        for lab, PP in [("P", P), ("P/2", P/2), ("P/3", P/3), ("2P", 2*P), ("3P", 3*P)]:
            ph = 2*np.pi*(t[excl]-T0)/PP
            A = np.column_stack([np.ones(excl.sum()), np.sin(ph), np.cos(ph)])
            coef, *_ = np.linalg.lstsq(A, f[excl], rcond=None)
            amps[lab] = float(np.hypot(coef[1], coef[2])*1e6)
        from astropy.timeseries import LombScargle
        tb2, fb2, eb2, _, _ = bin_lc(t, f, e, dt_min=60)
        freq = np.linspace(1/60, 2.0, 20000)
        power = LombScargle(tb2, fb2, eb2).power(freq)
        top_p = float(1/freq[np.argmax(power)])
        verdict = "KILLED" if max(amps.values()) < 0.5*abs(base["depth_ppm"]) else "SURVIVES"
        add("rotation-harmonic variable",
            "sine amps at P,P/2,P/3,2P,3P excl transit; GLS top period (60-min bins)",
            "killed if all sine amps <50% of fold depth",
            dict(sine_amps_ppm=amps, fold_depth_ppm=base["depth_ppm"],
                 gls_top_period_d=top_p, gls_top_power=float(power.max())), verdict)
    except Exception as ex:
        add("rotation-harmonic variable", "sine/GLS", "n/a", repr(ex)[:200], "UNTESTABLE")
    # 9e statistical fluke: phase-shuffle fold depth (fast) + TLS shuffle summary if present
    try:
        rng = np.random.default_rng(20261227)
        shuf_d = []
        for i in range(500):
            fs = f.copy()
            for sec in np.unique(s):
                m = s == sec; fs[m] = rng.permutation(fs[m])
            shuf_d.append(fold_depth(t, fs, e, P, T0, dur)["depth_ppm"])
        shuf_d = np.array(shuf_d)
        n_ge = int(np.sum(shuf_d >= base["depth_ppm"]))
        tls_shuf = RES.get(name, {}).get("tls_shuffle_summary") or \
                   RES.get(name, {}).get("shuffle_summary")
        verdict = "KILLED" if n_ge == 0 else "SURVIVES"
        add("statistical fluke / look-elsewhere",
            "500 within-sector phase shuffles of fold depth; TLS shuffle summary from earlier sections",
            "killed if 0/500 shuffles reach real fold depth (look-elsewhere across searched stars NOT included)",
            dict(n_shuffle_ge_real=n_ge, shuffle_max_ppm=float(shuf_d.max()),
                 real_ppm=base["depth_ppm"], tls_shuffle_summary=tls_shuf), verdict)
    except Exception as ex:
        add("statistical fluke", "shuffle fold", "n/a", repr(ex)[:200], "UNTESTABLE")
    # 9f neighbour / blend
    try:
        if name == "TIC177254988" and "neighbour_tpf" in RES[name]:
            nb = RES[name]["neighbour_tpf"]
            verdict = "UNTESTABLE"
            add("neighbour blend (12.5 arcsec, sub-pixel)",
                "neighbour 3x3 aperture fold vs target aperture (section 8)",
                "cannot kill: sub-pixel separation, PSF-wing dominated; needs high-res imaging",
                nb, verdict)
        elif "prf" in RES.get(name, {}) and isinstance(RES[name]["prf"], dict):
            prf = RES[name]["prf"]
            verdict = "KILLED" if prf["free_offset_arcsec"] < 10.5 else "SURVIVES"
            add("neighbour blend / off-target source",
                "difference-image PRF free-centre offset",
                "killed if free centre within 0.5 TESS pixel (10.5 arcsec) of target",
                prf, verdict)
        else:
            add("neighbour blend", "PRF/neighbour fold", "n/a",
                "no PRF result obtained this run", "UNTESTABLE")
    except Exception as ex:
        add("neighbour blend", "prf", "n/a", repr(ex)[:200], "UNTESTABLE")
    RES["falsification"][name] = rows
    save()

RES["meta"]["done"] = True
save()
log("ALL DONE elapsed_h", (time.time()-START)/3600)
