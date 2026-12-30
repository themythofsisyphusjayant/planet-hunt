# Kaggle v45 vet-passers — deep vet (30 Dec 2026)

426 checked (411 unique): Kepler 400 (395 ok, 4 single-quarter skip, 1 failed), K2 26 (8 ok, 18 single-quarter skip); the 11 h budget was reached during the K2 queue, log DONE total 426 vetted candidates 8. 119 gate-passers, 8 in-kernel vet-passer entries (7 unique; KIC 8444782 duplicated). results.json 217,764 B, log 117,559 B, in `kaggle-kepler-k2/outputs_v45/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v45` v1, kernelId 156302150); outputs downloaded to `kaggle-vet-graphs/v45_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v45_kaggle.png` (clean titles, no provenance line), data `deepvet_v45_results.json`, builder `kaggle-vet-graphs/build_v45_kepler.py`. No KOI disposition for any of the 7 Kepler targets in the exoplanetarchive cumulative table (query returned header only). All 7 BLS durations pinned at grid max 6.048 h.

All 7 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 8517490 P17.357: profile 1,136 ppm, FWHM 60.4 h vs ~4.7 h expected (12.8x), sine 1,047 ppm + harm2 810 ppm, secondary -410 ppm.
- KIC 5639794 P7.152: profile 1,002 ppm, FWHM 49.8 h vs ~3.5 h expected (14.2x), sine 863 ppm + harm2 86 ppm, secondary -596 ppm.
- KIC 4663267 P9.152: profile 8,262 ppm, FWHM 74.7 h vs ~3.8 h expected (19.7x), sine 8,586 ppm + harm2 189 ppm, secondary -5,719 ppm.
- KIC 8444782 P7.005: profile 3,162 ppm, FWHM 52.1 h vs ~3.5 h expected (15.0x), sine 3,360 ppm + harm2 96 ppm, secondary -3,001 ppm.
- KIC 7206829 P17.601: profile 1,920 ppm, FWHM 80.3 h vs ~4.7 h expected (17.0x), sine 1,012 ppm + harm2 1,222 ppm, secondary 323 ppm.
- KIC 11309346 P13.269: profile 3,490 ppm, FWHM 89.2 h vs ~4.3 h expected (20.7x), sine 2,138 ppm + harm2 751 ppm, secondary -595 ppm.
- KIC 1163579 P5.319: profile 2,773 ppm, FWHM 37.0 h vs ~3.2 h expected (11.7x), sine 2,946 ppm + harm2 624 ppm, secondary -1,570 ppm.

No survivor. V46 pushed 30 Dec 2026: version 46, kernelId 150849566, seeds Kepler 130 / K2 131, exclusions checked_k 15,733 / checked_e 10,508 (v45 checked added, cands=[] via json.loads), verified RUNNING.
