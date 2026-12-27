# TIC 339958142 deeper analysis — local reference (26–27 Dec 2026)

**Verdict: KEEP as possible third candidate but DOWNGRADED — unconfirmed/unvalidated, not a planet claim.**
New tests did not kill it, but did not strengthen it: PRF localization inconclusive,
corrected-flux TLS top peak is not the candidate, TRICERATOPS raw FPP 18.11% / NFPP 9.89%.
Biggest risk: statistical/systematics fluke selected at third iteration (look-elsewhere),
plus neighbour/bound-companion blend that PRF cannot exclude.
Deciding test: Kaggle rerun (shuffle/injection at scale) + high-resolution imaging / RV;
photometry alone at 1,185 ppm will not settle it.

## Known (26 Dec vet)
P=6.726435 d, T0=2037.591732, dur 1.12 h (0.78x central max 1.44 h), SDE 12.3 raw-SAP pipeline,
SNR 8.0, claimed 2,171 ppm, corrected fold 1,185 ppm (core 1,230, SAP 1,260), 39 transits,
12 sectors, R*=0.238744, M*=0.20878, Rp~0.9-1.14 Rearth, fold shuffle 0/500 (max 944 ppm),
odd/even 1,196/1,182 ppm, halves 903/1,313, era 905/1,092/1,275, 10/12 sectors positive,
secondary -67 ppm, sine amps 11-21 ppm. Cautions: asymmetric profile, T0 +0.25 h deeper (1,545 ppm),
iter0 15.1204 d / iter1 24.8065 d stronger but failed fold cuts, BLS power at P 6.13 < shuffle top max ~8.9.

## 1. PRF localization (direct TESScut, MAST search API still proxy-blocked)
Direct astrocut API (mast.stsci.edu/tesscut/api/v0.1/astrocut POST -> S3 zip) works;
lightkurve search_tesscut still ProxyError on mast.stsci.edu/api/v0/invoke.
Sectors 62,63,69,87,89,90,97, 11x11, bg-subtracted (border median), clipped mean,
amp in ppm of target 3x3 aperture flux:
- TARGET amp 23 ppm; FREE amp 98 ppm offset 17.7 arcsec (x +6.8, y +16.4); dchi2 0.9.
- Random-phase controls n=100: median 2, std 199, max 456 ppm; frac >= real 0.42.
- Radius wmean: 0-10" -345+-282, 10-21" -6+-152, 21-32" -3+-68, 32-50" -16+-33, 50-80" -41+-19 ppm.
- Best off-target (>=15") amp 175 ppm at (-30,-60).
- Expected peak amp if on target ~240 ppm (depth x PSF peak fraction) — within control noise.
**Reading: INCONCLUSIVE. No localization to target; also no neighbour localization. PRF cannot decide.**
Scripts: prf_339958142_direct.py, prf_339958142_robust.py, prf_339958142_bgsub.py;
plot prf_339958142_diff.png; json prf_339958142_bgsub.json.

## 2. TRICERATOPS + Gaia neighbours (direct cutouts, monkeypatched search_tesscut)
Sectors 62,87,89; depth 0.001185 dilution-corrected; N=100,000.
- **RAW (202 stars): FPP 18.11% / NFPP 9.89%.** Scenario probs: TP 0.715, PTP 0.103, STP 0.082.
- **CONSTRAINED sep<=30" (5 stars): FPP 11.94% / NFPP 1.90%.** Not validation (FPP >> 1% threshold).
- Neighbours: 13.99" Tmag 20.65 (flux ratio 0.0009, required eclipse 132% — impossible);
  16.96" Tmag 17.27 (ratio 0.020, required 5.9%); 20.67" Tmag 17.34 (ratio 0.019, required 6.3%);
  27.80" Tmag 19.71; 40.58" Tmag 16.43 (ratio 0.044, required 2.7%).
  Target Tmag 13.03, Gaia G 14.32, plx 26.46 mas (~37.8 pc).
- Caveat: constrained run note "No field-star population available; skipping DTP/DEB/BTP/BEB"
  appeared in log; raw run included background scenarios. Quote raw numbers externally.
Scripts: triceratops_339958142_direct.py; gaia_neighbours_339958142_raw.csv.

## 3. TLS corrected flux (30-min bin, oversampling 1, period 0.5-15 d real)
- Masked iter0/1: top P=14.5495 d, SDE 11.41, SNR 8.12, depth 1,915 ppm, dur 3.76 h — NOT candidate.
- Unmasked: top P=6.0668 d, SDE 11.79, SNR 8.32, depth 2,091 ppm, dur 1.29 h — NOT candidate (6.7264 d).
- Pipeline SDE 12.3 was raw SAP flux, third iteration. In corrected flux candidate is not top peak.
- Shuffle (within-sector permutation, masked iter0/1, period 0.5-10 d, n=3 local; Kaggle to scale):
  SDE 9.19 (P0.7021), 9.40 (P3.4643), 10.07 (P1.9836). Shuffle SDEs are high — SDE alone weak here.
- Injection into shuffled flux (1,185 ppm trapezoid, dur 1.12 h, P 4-9.5 d, n=6): **0/6 recovered top**;
  tops SDE 8.92-11.92 at wrong periods. A real 1,185 ppm signal is usually NOT the TLS top peak
  in this noise — candidate SDE 12.3 is within shuffle+injection top-SDE range. Damaging.
- Masking candidate (narrow or pad=4) left residual/mask-alias top at 6.7069 d SDE 11.67-12.07,
  depth ~1,495-1,564 ppm in injection runs — masking test invalid, hence shuffled-flux injection.

## 4. Alias / iterative-signal concern
Ratios: iter0/P=2.248, iter1/P=3.688, iter1/iter0=1.641 — no simple harmonic.
Fold depths unbinned: candidate 1,185 ppm; iter0 845 ppm; iter1 599 ppm (corrected).
Binned-30min folds: candidate masked iter0/1 878 ppm (n87) vs unmasked 866 ppm (n89) — masking
iter0/1 does not remove candidate; iter0 masked candidate 672 ppm, iter1 masked candidate 1,069 ppm.
Candidate epochs inside iter0 window 3/290 (expected 2.0), iter1 window 3/290 (expected 1.4) — no excess.
TLS masked candidate only: top P=6.0668 d SDE 13.2 depth 2,122 ppm — the 6.067 d signal is
independent of candidate and stronger in corrected flux. Best folds: P6.7264 1,413 ppm,
P6.7069 937 ppm, P6.0668 1,287 ppm (T0 scanned).
Iter0/1 durations 1.32x/1.24x central max, odd/even iter1 1,573 vs 90 ppm — iter0/1 look like
noise/systematics, not planets. Candidate could still be side-lobe/residual of masking them;
TLS masked-candidate-only and epoch-overlap numbers in deep_339958142_tls2.log.

## 5. Red-team falsification (prove NOT a planet)
| Hypothesis | Decisive test | Kill criterion | Result | Verdict |
|---|---|---|---|---|
| Background EB (field) | TRICERATOPS BEB/DEB + neighbours | FPP/NFPP high | Raw FPP 18.11% NFPP 9.89% | SURVIVES (not killed) |
| Neighbour EB/variable (17-21") | Required eclipse + PRF | Eclipse >100% or PRF off-target | Required only 5.9-6.3%; PRF inconclusive | SURVIVES |
| Bound companion EB (unresolved) | Imaging/RV | Companion detected | No data | UNTESTABLE |
| Grazing EB on target | Secondary, odd/even, V-shape, sine | Secondary/odd-even mismatch | Secondary -67 ppm, odd/even equal, core -1,423 vs wing -937 ppm (not strongly V), sine 11-21 ppm | KILLED (mostly) |
| Rotation/spots | Sine at P, GLS, era amplitude | Sine amp ~depth | Sine 11 ppm at P; GLS power@P 2e-6; era 905/1092/1275 stable-ish | KILLED |
| Pulsation | GLS top period/power | Coherent pulsation at P | GLS top 0.675 d power 0.00056, none at P | KILLED |
| Systematics alias (raw flux) | SAP vs corrected fold | Corrected collapse | SAP 1,260 vs corrected 1,185 ppm, no collapse | KILLED |
| Detrending artifact | Wotan window scan + none | Depth vanishes/changes | 1,169-1,203 ppm all windows incl. none (1,186) | KILLED |
| Iterative side-lobe (15.12/24.81) | Ratios, masking folds, TLS residual | Harmonic ratio / fold vanishes masked | Ratios non-harmonic; corrected TLS top != candidate either way | SURVIVES |
| Statistical fluke / look-elsewhere | TLS shuffle, BLS shuffle, trials | Shuffle SDE >= real | Fold shuffle 0/500, but BLS power 6.13 < shuffle max 8.9; TLS shuffle SDE ~9+; 3rd iteration after ~500 stars searched | SURVIVES — biggest risk |
| Neighbour variable (non-EB) | PRF + neighbour depths | Off-target diff signal | PRF controls frac>=real 0.42, no localization either way | SURVIVES/UNTESTABLE |

Alive hypotheses: statistical/systematics fluke (look-elsewhere), neighbour/bound-companion EB,
iterative side-lobe. Deciding observations: (1) Kaggle-scale TLS shuffle/injection + corrected-flux
iterative rerun; (2) speckle/AO imaging for companion <1"; (3) RV (Rp~1 Rearth, M*0.21, P6.73d =>
K ~1-2 m/s, hard); (4) independent pipeline (TGLC/SPOC if available) depth consistency.

## Odds reasoning (judgment, not for external quote)
Prior vet positives (physical duration, corrected fold holds, odd/even, no secondary/sine,
detrending-stable) keep it alive. Against: not TLS top in corrected flux, BLS below shuffle,
raw FPP 18%, PRF silent, third-iteration selection. Rough planet probability maybe 20-35% after shuffle/injection,
below TIC 177254988, comparable-or-below TIC 340144218. Keep, do not promote.

## Kaggle replication
deep_339958142_kaggle.py — self-contained, downloads in-kernel (QLP via lightkurve,
TESScut direct astrocut, TRICERATOPS monkeypatch), env N_SHUFFLE/N_INJECT/DO_PRF/DO_TRI/DO_TLS,
prints SUMMARY_JSON. Local reference numbers above for 1:1 comparison.
Local shuffle/injection used period_max=10 d (speed); Kaggle script period_max=15 d — disclose diff.
