# Kaggle v40 vet-passers — deep vet (28 Dec 2026)

800 checked (792 unique): Kepler 400 (388 ok, 12 failed), K2 400 (102 ok, 11 failed, 287 single-quarter skip) — both queues completed within budget this version. 138 gate-passers (109 Kepler, 29 K2), 7 in-kernel vet-passers, log DONE total 800 vetted candidates 7. results.json 294,877 B, parses clean, no truncation; log 197,779 B, in `kaggle-kepler-k2/outputs_v40/`.

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v40` v1, kernelId 155665880) so graphs are Kaggle-generated; outputs Range-resume downloaded size-verified to `kaggle-vet-graphs/v40_outputs/`, graphs copied to `vet_KIC*_deepvet_v40_kaggle.png`, data `deepvet_v40_results.json`, builder `kaggle-vet-graphs/build_v40_kepler.py`. No KOI disposition for any of the 7 in exoplanetarchive cumulative table. All 7 BLS durations pinned at grid max 6.048 h.

All 7 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 11769972 P8.669 profile 4,485 ppm, FWHM 64.5 h vs ~3.7 h expected (17.3x), sine amp 3,329 ppm + harm2 632 ppm, secondary -1,354 ppm (brightening).
- KIC 8500575 P13.227 profile 3,033 ppm, FWHM 71.4 h vs ~4.3 h (16.6x), sine 2,891 ppm + harm2 363 ppm, secondary -1,882 ppm.
- KIC 7668880 P8.004 profile 5,431 ppm, FWHM 51.9 h vs ~3.6 h (14.3x), sine 3,323 ppm + harm2 1,034 ppm, secondary -2,160 ppm.
- KIC 2158336 P4.923 profile 4,232 ppm, FWHM 30.1 h vs ~3.1 h (9.8x), sine 3,085 ppm + harm2 243 ppm, secondary -3,508 ppm; only 2 quarters.
- KIC 4939903 P10.844 profile 2,450 ppm, FWHM 39.0 h vs ~4.0 h (9.7x), sine 1,101 ppm + harm2 1,458 ppm, secondary 442 ppm.
- KIC 7302009 P118.904 profile 449 ppm, FWHM 85.6 h vs ~8.9 h (9.6x), sine 32 ppm, odd/even 631/145 ppm inconsistent.
- KIC 5513612 P105.280 profile 644 ppm, FWHM 50.5 h vs ~8.6 h (5.9x), sine 27 ppm, odd/even 290/1,044 ppm inconsistent.

No survivor. V41 pushed 28 Dec 2026: version 41, kernelId 150849566, seeds Kepler 120 / K2 121, exclusions checked_k 13,991 / checked_e 9,797 (v40 checked added, cands=[] via json.loads), verified RUNNING twice.
