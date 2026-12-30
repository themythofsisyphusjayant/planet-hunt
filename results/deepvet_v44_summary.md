# Kaggle v44 vet-passers — deep vet (30 Dec 2026)

686 checked (671 unique): Kepler 400 (396 ok, 3 single-quarter skip, 1 failed), K2 286 (72 ok, 214 single-quarter skip); the 11 h budget was reached during the K2 queue, log DONE total 686 vetted candidates 12. 138 gate-passers, 12 in-kernel vet-passers. results.json 273,441 B, log 175,781 B, in `kaggle-kepler-k2/outputs_v44/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v44` v1, kernelId 156164002); outputs downloaded to `kaggle-vet-graphs/v44_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v44_kaggle.png` (clean titles, no provenance line), data `deepvet_v44_results.json`, builder `kaggle-vet-graphs/build_v44_kepler.py`. No KOI disposition for any of the 11 Kepler targets in the exoplanetarchive cumulative table and no K2 planet for EPIC 211549914 in k2pandc (both queries returned header only). All 12 BLS durations pinned at grid max 6.048 h.

All 12 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 9725092 P8.501: profile 1,181 ppm, FWHM 60.2 h vs ~3.7 h expected (16.2x), sine 1,196 ppm + harm2 219 ppm, secondary -1,028 ppm.
- KIC 9430755 P11.049: profile 3,900 ppm, FWHM 63.6 h vs ~4.0 h expected (15.7x), sine 3,670 ppm + harm2 639 ppm, secondary -2,620 ppm.
- KIC 10272501 P15.640: profile 1,211 ppm, FWHM 69.4 h vs ~4.5 h expected (15.3x), sine 533 ppm + harm2 487 ppm, secondary -68 ppm.
- KIC 9419711 P12.213: profile 6,005 ppm, FWHM 71.8 h vs ~4.2 h expected (17.2x), sine 3,944 ppm + harm2 2,584 ppm, secondary -76 ppm.
- KIC 10133176 P11.115: profile 8,605 ppm, FWHM 60.0 h vs ~4.1 h expected (14.8x), sine 5,310 ppm + harm2 1,668 ppm, secondary -3,668 ppm.
- KIC 7378049 P9.748: profile 2,198 ppm, FWHM 37.4 h vs ~3.9 h expected (9.6x), sine 2,417 ppm + harm2 216 ppm, secondary -1,110 ppm.
- KIC 8636058 P3.034: profile 976 ppm, FWHM 18.9 h vs ~2.6 h expected (7.2x), sine 814 ppm + harm2 5 ppm, secondary -714 ppm.
- KIC 8772648 P9.149: profile 2,730 ppm, FWHM 53.8 h vs ~3.8 h expected (14.2x), sine 1,993 ppm + harm2 360 ppm, secondary -1,390 ppm.
- KIC 3426503 P7.328: profile 3,798 ppm, FWHM 48.4 h vs ~3.5 h expected (13.7x), sine 3,131 ppm + harm2 569 ppm, secondary -1,594 ppm.
- KIC 9604664 P9.956: profile 824 ppm, FWHM 43.0 h vs ~3.9 h expected (11.0x), sine 523 ppm + harm2 193 ppm, secondary -211 ppm.
- KIC 11349298 P6.753: profile 7,252 ppm, FWHM 44.6 h vs ~3.4 h expected (13.0x), sine 4,793 ppm + harm2 1,059 ppm, secondary -2,244 ppm.
- EPIC 211549914 P30.066: profile 616 ppm, FWHM 36.1 h vs ~5.6 h expected (6.4x), sine 19 ppm + harm2 74 ppm, secondary -147 ppm.

No survivor. V45 pushed 30 Dec 2026: version 45, kernelId 150849566, seeds Kepler 128 / K2 129, exclusions checked_k 15,348 / checked_e 10,482 (v44 checked added, cands=[] via json.loads), verified RUNNING.
