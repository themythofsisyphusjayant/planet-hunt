# Deeper + reverse (red-team) analysis — TIC 340144218 (26 Dec 2026 night)

## Verdict: KEEP as second candidate, WEAKER, not killed, NOT confirmed/validated
Raw TRICERATOPS **FPP 22.54% / NFPP 20.13% — always disclose**; constrained (≤30″) FPP 0.87%, NFPP 0.150%.
P=20.141563 d, T0=2974.601349 BTJD, dur=0.23149 d, TLS depth 1616 ppm (fold depths method-dependent ~1400–2400),
SDE 15.3808, SNR 7.265, 14 transits, 10 sectors (61,62,63,67,87,88,89,90,94,97), Rp~3.9 R⊕.
Known TOI-2893.01 P=10.3629429 d, ratio 1.9436.
Honest odds (judgment, not for paper/external): ~35–45% planet. Biggest risks: unresolved companion EB,
grazing/low-mass EB, red-noise fluke — driven by epoch/sector depth inconsistency + V/broad shape.
Deciding tests: speckle/AO Δmag≳5–6 at 0.1–1″; precision RV at 20.14 d; independent off-TESS transit / future sector.

## 1. Shuffles to 100 — PASS (after catching an invalid run)
Invalid first extension: toi_hosts.csv overwritten 22 Dec → known planet unmasked (binned 11898 vs 11603),
1/100 ≥ real was an artefact; archived as shuffle100_340144218_INVALID_unmasked_26dec.jsonl.
Valid masked rerun (sigP=6.74e-05, sigT0=0.003959 recovered; binned exactly 11603; real SDE recomputed 15.3808 exact):
**0/100 ≥ real, max 14.736 (i98), median 8.81, p95 11.31, FAP (k+1)/(n+1)=0.0099, 95% upper <2.95%.**
Files: deep_340144218_shuffle_fix.py/.jsonl/_real.json, deep_340144218_shuffle_summary.json, deep_340144218_shuffle.png.

## 2. PRF localization — ON-TARGET, systematics-limited
Full-footprint diff imaging, no positive clipping, known-planet control σ_PRF=13.2″ amp 142±7 ppm offset 7.5″.
Candidate at target amp **64.8±7.8 ppm** (formal 8.4σ), free-pos offset 6.0″, r68 8.9″ (r95 non-compact, don't quote),
target ranked 1st/60 stars, **0/1000 random positions and 0/1000 random phases** reach target amp/χ² (z=8.7 vs phase shuffles).
Only competitive neighbour 10.7″ G20.89 (Δχ²+1.5) needs ~94% eclipse at 1405 ppm — impossible. Bright neighbours
35.9″/43.9″/54.5″ strongly disfavoured (Δχ² +10.3/+9.9/+11.7). Caveats: red-χ² 5.8 candidate / 9.7 control;
per-sector PRF amps −13 (s90) to +234±21 (s94) — s94+s61 dominate; bright G11.93 star 115.8″ east wings cross stamps;
cannot exclude companion inside ~9″. Wider ±1.0 d out-window systematics-dominated, same qualitative answer.
Files: deep_340144218_prf.py/.json/.png/.log.

## 3. Per-sector inconsistency — REAL, unexplained
w2 mean 2086±239 ppm, χ²=48.6/9 (p=2e-7). Drivers s87 20.7 (43%, 6644±1001), s62 9.6, s89 5.8, s63 4.3, s67 3.1 (89%).
LOO mean 1811–2349; χ² still 26.6/8 dropping s87; need drop 3 sectors for p=0.074. Intrinsic τ≈1610 ppm.
Not red noise (β 0.90–1.13; fake-phase χ² max 32.7, 0/21 ≥48.6); known control χ²=12.4/9 same pipeline.
All variants inconsistent (w1 21.8, SAP 53.4, trapezoid 47.5); edge annulus depth 756 ppm — dip broader than duration.
Epoch χ²=75.7/13. No correlation with CROWDSAP/FLFRCSAP/background/MAD/camera (camera split confounded).
LOSO fold 1895–2415 ppm, restricted TLS period always ~20.1416 d, SDE 8.84–13.69 — not single-sector.
Files: deep_340144218_persector_alias.py/.json, deep_340144218_persector.png.

## 4. 2:1 leakage — NO
Known phase at candidate epochs cycles (drift −0.0564 cyc/epoch); only 3.9% in-transit cadences overlap known.
Pad 0–3×dur fold depth 2086–2253 ppm stable; subtract-known depth 2016–2027 ppm; harmonics 294±259 / 74±163 ppm;
odd/even 2136±323 vs 2196±363. Known-only sims: no-noise leakage exactly 0 ppm; white-noise 161±221 (max451);
block-bootstrap −179±297 (max274), TLS SDE 4.8–5.7 never candidate; real 2173 ppm SDE_restricted 13.28.
Injection known+1700 ppm recovers SDE 12.84/13.42 at 20.1416 d. Caveat: epochs <1 d from known transit deeper
(3446±641, n=3) — small proximity boost not excluded, far epochs alone retain signal.
File: deep_340144218_alias.png (+ persector_alias json).

## 5. Red-team falsification — NOT KILLED, badly wounded
| Hypothesis | Verdict | Key result |
|---|---|---|
| Background EB resolved | KILLED | PRF on-target; ≤30″ neighbours need 28–94% eclipse |
| Bound/unresolved companion EB <9″ | SURVIVES/UNTESTABLE | RUWE 1.071; PRF can't separate; needs speckle/AO |
| Grazing EB on target | SURVIVES | flat-fraction 0.10, T14 0.655 d (3.2× max), triangle beats trapezoid ΔBIC −9; secondary 191±181 ppm kills equal-temp only; needs RV |
| Rotation/spots | KILLED | GLS at P amp 195 ppm power 0.0026; coherent 51 cycles |
| Pulsation | KILLED | top GLS power 0.0020 FAP 0.83 |
| Systematics alias | KILLED (contamination survives) | P/13.7=1.47; 5 cam/CCD; SAP+PDCSAP; s94 centroid/PRF anomaly |
| 2:1 leakage | KILLED | §4 above |
| Neighbour variable ≤60″ | KILLED | flux-possible bright neighbours PRF-disfavoured |
| Detrending artifact | KILLED | raw local-linear fold 1748–2241 ppm, 6.8–10.2σ formal |
| Statistical fluke | white-noise KILLED; red-noise SURVIVES | shuffle 0/100 FAP 0.0099; but χ²/red-χ² prove red noise |
| Duration–density | SURVIVES red flag | quoted dur 1.12× b=0 max (0.207 d); fitted T14 3.2×; jitter/eccentricity can broaden |
Odd/even raw 3.9σ scare defused: selection-biased epoch coverage; detrended odd 2281 vs even 2282 ppm.
Files: deep_340144218_redteam.py/.json/.png.

## Kaggle reproduction
Self-contained notebook (downloads SPOC LC+TPF in-kernel via lightkurve, sectors pinned to the 10,
Gaia neighbours embedded, no local paths, known ephemeris+sigmas hardcoded):
kaggle-340144218/tic340144218-deeper-analysis.ipynb, builder kaggle-340144218/build_notebook.py.
Reference numbers for 1:1 comparison are in §§1–5 above and in the notebook's reference cell.
