# TIC 160519455 — deep vet (27 Dec 2026)

**Verdict: wounded, not promoted. Odds judgment ~10–15% (not a formal probability). NOT confirmed/validated.**
P=15.7794 d, T0=2402.0206 BTJD, claimed depth 5019 ppm (TLS SDE 11.94, SNR 7.66, raw-flux pipeline), corrected KSPSAP fold 4619±690 ppm, dur 2.88 h, Rp~2.0 R⊕ if on target, R★=0.274 R☉, Tmag 13.88, 12 QLP sectors (60 no in-transit points), 14 epochs with data. Iter1 15.4586 d and iter2 24.0468 d failed gates.

## What wounds it
- **Corrected-flux TLS never recovers 15.78 d.** KSPSAP+wotan TLS (10–25 d): all-data top 24.21 d (SDE 7.69); drop S49+74 top 16.71 d (7.45); drop top-3 epochs top 24.09 d (6.93); sectors ≥73 top 14.22 d (7.56); early t<3000 top 14.07 d (6.26). The SDE 11.94 detection lives in raw flux; corrected BLS top is 38.53 d, power at P (0.00116) ≈ median shuffled top power (0.00112).
- **Duration/density:** TLS dur 2.88 h = 1.36× central-transit max (2.12 h at pool mass). Trapezoid fit T14=3.40 h, T23=2.61 h, depth 3943 ppm; batman a/R★=36.9 vs 60.6 expected → implied density ratio ~0.23. V-shape marginally preferred over flat (ΔBIC −1.6).
- **Shallow core / double-dip:** core |ph|<0.5 h depth 1742 ppm vs 4628 ppm full-window; centre−wing median +3725±1353 ppm (bootstrap, ~2.8σ) — centre is shallower than wings, not a clean flat bottom.
- **Era growth:** early t<2600 depth 2137±1565 ppm (52 in-transit pts) vs late ≥3200 5275±950 ppm; sectors <73: 3320±968 vs ≥73: 5275±950 ppm.
- **Deep-epoch dependence:** epoch 16 (S49) 11,061 ppm, epoch 58 (S74) 9527 ppm; drop top-3 epochs depth falls to 2699±782 ppm, drop top-5 to 1968±844 ppm. Epoch 16 SAP depth 18,878 vs KSPSAP 11,061 ppm — correction-unstable. Per-sector range 902 (S40) to 11,139 ppm (S49), though all 11 sectors with data positive and epoch χ²=20.2/13 dof is not formally damning given huge errors (MAD 12,676 ppm).

## What survives
- Frozen-ephemeris corrected depth 4619±690 ppm (92% of claimed); flux variants raw SAP 4711, KSPSAP no-wotan 4161, wotan3d 4154, wotan0.5d 3548 ppm — no fold collapse.
- No sine/harmonic family (amps ≤67 ppm), secondary −710 ppm (none), halves 4740/4284, odd/even 3956/5417 ppm.
- Phase shuffle 0/500 (initial vet); block-shuffle (0.5 d blocks within sectors, frozen depth) 0/200, median −69, max 1734 ppm.
- Drop S49+74 still 3322±737 ppm.

## Blocked/inconclusive
- **TRICERATOPS raw+constrained: NOT obtained** — MAST TessCut downloads failed (IncompleteRead) for sectors 73/74 and timed out at 600 s on 27 Dec night. Raw FPP/NFPP unknown; do not quote any FPP until rerun when MAST recovers.
- **PRF/pixel:** TESScut sector 74 cutout failed (IncompleteRead), rest timed out. No localization.
- **Gaia neighbour audit:** TAP SSL failure (WRONG_VERSION_NUMBER). Neighbours unknown.
- **Prior check:** known=[] in pipeline, not in local known-TOI list; web search found no TOI/CTOI/prior candidate for TIC 160519455 (absence in search ≠ proof of novelty; candidate tables not directly queryable here).

## Bottom line
A real-looking frozen-ephemeris dip that corrected-flux period searches do not independently find, with too-long duration, a shallow/double-dipped core, era growth and deep-epoch dependence on a very noisy star. Keep as wounded candidate only, below 364588832 priority; deciding tests: TRICERATOPS + Gaia neighbours + multi-sector TESScut PRF when MAST recovers, and any new sector at frozen ephemeris.

Files: deep_160519455.py/.log, deep_160519455_tri.py/.log, deep_160519455_gaia.py/.log, deep_160519455_tpf.py/.log, deep_160519455_profile_epochs.png, deep_160519455_extra.log, vet_160519455.log/.png.
