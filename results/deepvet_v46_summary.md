# Kaggle v46 vet-passers — deep vet (31 Dec 2026)

800 checked (788 unique): Kepler 400 (396 ok, 2 single-quarter skip, 1 failed, 1 no_data), K2 400 (122 ok, 278 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 11. 162 gate-passers, 11 in-kernel vet-passers (8 Kepler, 3 K2). results.json 308,797 B, log 205,300 B, in `kaggle-kepler-k2/outputs_v46/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v46` v1, kernelId 156403938); outputs downloaded to `kaggle-vet-graphs/v46_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v46_kaggle.png` (clean titles, no provenance line), data `deepvet_v46_results.json`, builder `kaggle-vet-graphs/build_v46_kepler.py`. No KOI disposition for any of the 8 Kepler targets and no known K2 planet for any of the 3 EPIC targets in the exoplanetarchive tables (both queries returned header only). All 11 BLS durations pinned at grid max 6.048 h.

All 11 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 10199661 P18.288: profile 2,016 ppm, FWHM 52.7 h vs ~4.8 h expected (11.0x), sine 797 ppm + harm2 508 ppm, secondary -159 ppm.
- KIC 6370188 P21.659: profile 4,711 ppm, FWHM 106.6 h vs ~5.1 h expected (21.1x), sine 1,410 ppm + harm2 1,981 ppm, secondary 479 ppm.
- KIC 4141480 P10.092: profile 1,217 ppm, FWHM 40.0 h vs ~3.9 h expected (10.2x), sine 678 ppm + harm2 405 ppm, secondary -169 ppm.
- KIC 7838402 P9.277: profile 2,275 ppm, FWHM 54.6 h vs ~3.8 h expected (14.3x), sine 1,333 ppm + harm2 838 ppm, secondary -11 ppm.
- KIC 5181547 P8.178: profile 2,704 ppm, FWHM 39.3 h vs ~3.7 h expected (10.7x), sine 1,612 ppm + harm2 503 ppm, secondary -489 ppm.
- KIC 9473570 P9.326: profile 3,002 ppm, FWHM 60.4 h vs ~3.8 h expected (15.8x), sine 2,279 ppm + harm2 159 ppm, secondary -1,915 ppm.
- KIC 7018144 P9.460: profile 2,738 ppm, FWHM 13.6 h vs ~3.8 h expected (3.5x), sine 831 ppm + harm2 181 ppm, secondary -275 ppm, odd/even 3,032/1,588 ppm inconsistent.
- KIC 11662497 P12.992: profile 3,376 ppm, FWHM 70.2 h vs ~4.3 h expected (16.4x), sine 3,033 ppm + harm2 680 ppm, secondary -1,955 ppm.
- EPIC 211355462 P4.906: profile 1,360 ppm, FWHM 4.1 h vs ~3.1 h expected (1.3x) but folded profile is a broad sinusoidal trough with sloped shoulders across the full phase, sine 611 ppm, secondary -298 ppm — variable, not a box transit.
- EPIC 212477641 P4.147: profile 2,953 ppm, FWHM 13.4 h vs ~2.9 h expected (4.6x), sine 1,551 ppm + harm2 980 ppm, secondary -174 ppm.
- EPIC 211938860 P7.765: profile 5,105 ppm, FWHM 46.6 h vs ~3.6 h expected (13.0x), sine 3,855 ppm + harm2 610 ppm, secondary -2,173 ppm.

No survivor. V47 pushed 31 Dec 2026: seeds Kepler 132 / K2 133, exclusions checked_k 16,121 / checked_e 10,908 (v46 checked added, cands=[] via json.loads).
