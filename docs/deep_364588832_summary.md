# TIC 364588832 — deep vet (27 Dec 2026)

**Verdict: wounded, not promoted. Odds judgment ~10–15% (not a formal probability). NOT confirmed/validated.**
P=12.4927 d, T0=2045.5882 BTJD, claimed depth 2049 ppm, corrected fold 1220 ppm, dur 2.03 h (ratio 1.07 vs central max), Rp~1.24 R⊕ if on target, R★=0.268 R☉, Tmag 13.09, 12 QLP sectors (69/95 no in-transit points). Iter1 signal; iter0 17.68 d and iter2 22.32 d failed.

## What kills/wounds it
- **Sector 27 drives the detection.** Its two epochs are deep flat-bottomed dips: epoch 0 = 7,977 ppm, epoch 1 = 21,072 ppm (KSPSAP+wotan), sector depth 9,865 ppm vs 1220 ppm overall. SAP vs KSPSAP depths swap wildly (epoch0: SAP 15,426 vs KSPSAP 7,579 ppm; epoch1: SAP 4,505 vs KSPSAP 21,850 ppm) — correction/systematics-unstable, not a clean planet depth.
- **TLS does not recover it without sector 27:** drop-S27 top period 16.33 d (SDE 7.79), drop-top-3-epochs top 8.99 d (SDE 7.16), sectors ≥61 only top 8.99 d (SDE 6.37). Full-data TLS (8–20 d, 20-min bins): P=12.4933 d, SDE 8.22.
- **Sector 64 null:** −4 ppm (74 in-transit points) vs 1220 ppm claimed. Per-sector: 27:9865, 30:1736, 32:902, 35:1312, 38:923, 61:1260, 64:−4, 66:585, 90:1189, 98:524 ppm (formal median errors ~850–1350 ppm each, so scatter is not formally inconsistent, but S27 is an extreme outlier).
- **Profile shifted/asymmetric:** deepest bins at +0.0..+1.0 h (−1892/−1826 ppm), pre-ingress bins only −432/−481 ppm; T0-shift depth peaks at +1.0 h (1352 ppm) not 0. Trapezoid tc=+0.52 h, batman tc=+0.36 h.
- **BLS top elsewhere:** 34.44 d; power at P well below 2P/3P harmonics. Secondary 245 ppm (~20% of primary).

## What survives
- Frozen-ephemeris depth without S27: 959 ppm; drop top-5 epochs: 859 ppm; halves 1263/1108 ppm; odd/even 1074/1365 ppm.
- Phase shuffle 0/500 (initial vet); block-shuffle (0.5 d blocks within sectors, frozen depth) 0/200, median 96 ppm, max 1067 ppm.
- Shape: trapezoid depth 1738 ppm, T14=1.91 h, T23=1.78 h (flat-bottomed); V-shape not preferred (ΔBIC ~0.25). Batman depth 1781 ppm, a/R★=59.2, b=0.34.
- Flux variants consistent: raw SAP 1578, KSPSAP no-wotan 1337, wotan3d 1250, wotan0.5d 1129 ppm. No sine/harmonic signal (amps ≤31 ppm).

## Blocked/inconclusive
- **TRICERATOPS raw+constrained: NOT obtained** — MAST proxy failures/hangs on both attempts (27 Dec afternoon). Raw FPP/NFPP therefore unknown; do not quote any FPP until rerun when MAST recovers. Neighbour audit likewise blocked (Gaia TAP SSL/proxy failure; TRICERATOPS star table never returned).
- **PRF/pixel:** only sector-61 TESScut cutout obtained (others timed out). Difference image systematics-dominated: free-fit amp 16 ppm, σ blows up to 117″, offset 15.6″ meaningless; random-phase target amps up to 1561 ppm. Inconclusive, no localization.
- **Prior check:** not in local TOI/CTOI/known-TOI lists; web search found no TOI/prior candidate for TIC 364588832 (absence in search ≠ proof of novelty; Pinho/Eumemic-style tables not directly queryable here).

## Bottom line
Residual ~950 ppm signal without S27 keeps it above the killed pile, but the detection as claimed is S27-driven, TLS-blind without it, sector-64-null and profile-shifted. Keep as wounded candidate only; deciding tests: TRICERATOPS + Gaia neighbours when MAST recovers, multi-sector TESScut PRF excluding S27, and any new sector at frozen ephemeris.

Files: deep_364588832.py/.log, deep_364588832_tri.py, deep_364588832_profile_epochs.png, deep_364588832_prf_s61.png, vet_364588832.log/.png.
