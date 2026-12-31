# Kaggle v48 vet-passers — deep vet (31 Dec 2026)

800 checked (782 unique): Kepler 400 (399 ok, 1 single-quarter skip), K2 400 (99 ok, 301 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 6. 142 gate-passers, 6 in-kernel vet-passer entries = 5 unique targets (KIC 11243821 counted twice). results.json 297,358 B, log 193,288 B, in `kaggle-kepler-k2/outputs_v48/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v48` v1, kernelId 156567153); outputs downloaded to `kaggle-vet-graphs/v48_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v48_kaggle.png` (clean titles, no provenance line), data `deepvet_v48_results.json`, builder `kaggle-vet-graphs/build_v48_kepler.py`. No KOI disposition for any of the 4 Kepler targets and no known K2 planet for the EPIC target in the exoplanetarchive tables (both queries returned header only). All 4 Kepler BLS durations pinned at grid max 6.048 h; EPIC duration 3.648 h.

All 5 REJECTED, do not promote, none confirmed/validated:

- KIC 11243821 P9.438: profile 4,181 ppm, FWHM 57.8 h vs ~3.8 h expected (15.1x), sine 3,985 ppm + harm2 1,439 ppm, secondary brightening -1,846 ppm — broad sinusoidal variable.
- KIC 10351834 P1.780: profile 902 ppm, FWHM 9.0 h vs ~2.2 h expected (4.1x), sine 685 ppm + harm2 108 ppm, secondary -376 ppm — broad variable.
- KIC 5562842 P9.251: profile 640 ppm, FWHM 51.1 h vs ~3.8 h expected (13.4x), sine 398 ppm + harm2 147 ppm, secondary -85 ppm — broad variable.
- KIC 9703015 P98.572: profile 813 ppm, FWHM 59.1 h vs ~8.4 h expected (7.1x), sine 108 ppm + harm2 120 ppm, odd/even 862/507 ppm — broad/inconsistent, only ~15 epochs over 4 yr.
- EPIC 210687196 P47.269: profile 246 ppm, FWHM 5.7 h vs ~6.6 h expected (0.86x), sine 50 ppm — narrowest profile, but only 3 in-window epochs across K2 Campaigns 4+13 and the Campaign 13 epoch shows no dip (epoch depths ~993/776/-2 ppm in a 6.6 h window, per-campaign 779 vs 9 ppm; local epoch check on the same PDCSAP data). Inconsistent epoch kills it; do not promote.

No survivor. V49 to be pushed 31 Dec 2026: seeds Kepler 138 / K2 139, exclusions checked_k 16,894 / checked_e 11,708 (v48 checked added, cands=[] via json.loads).
