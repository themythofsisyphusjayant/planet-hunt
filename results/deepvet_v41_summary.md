# Kaggle v41 vet-passers — deep vet (28 Dec 2026)

302 checked (296 unique), all Kepler — 11 h budget hit before K2 queue started: 299 ok, 1 failed, 1 no_data, 1 single-quarter skip; K2 0 checked. 83 gate-passers, 5 in-kernel vet-passers, log DONE total 302 vetted candidates 5. results.json 158,874 B, parses clean; log 84,027 B, in `kaggle-kepler-k2/outputs_v41/`.

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v41` v1, kernelId 155807965); outputs Range-resume downloaded size-verified to `kaggle-vet-graphs/v41_outputs/`, graphs copied to `vet_KIC*_deepvet_v41_kaggle.png` (clean titles, no provenance line), data `deepvet_v41_results.json`, builder `kaggle-vet-graphs/build_v41_kepler.py`. No KOI disposition for any of the 5 in exoplanetarchive cumulative table (query returned header only). All 5 BLS durations pinned at grid max 6.048 h.

All 5 REJECTED, do not promote, none confirmed/validated:

- KIC 10206340 P4.564 eclipsing binary: profile depth 105,566 ppm (~10.6% eclipse), FWHM 1.64 h vs ~3.0 h expected, secondary 11,627 ppm, sine amp 4,945 ppm + harm2 4,971 ppm, odd/even 68,509/70,017 ppm. Graph visually inspected: deep narrow eclipse with secondary.
- KIC 5300910 P7.285 sinusoidal/broad variable: profile 1,960 ppm, FWHM 62.1 h vs ~3.5 h expected (17.6x), sine 1,700 ppm, secondary -1,568 ppm (brightening).
- KIC 9326711 P4.647 sinusoidal/broad variable: profile 1,433 ppm, FWHM 23.4 h vs ~3.0 h (7.7x), sine 816 ppm + harm2 328 ppm.
- KIC 9222547 P19.478 sinusoidal/broad variable: profile 2,338 ppm, FWHM 100.5 h vs ~4.9 h (20.6x), sine 1,219 ppm + harm2 1,159 ppm.
- KIC 7748551 P10.312 sinusoidal/broad variable: profile 3,076 ppm, FWHM 74.2 h vs ~4.0 h (18.8x), sine 3,146 ppm, secondary -3,571 ppm (brightening).

No survivor. V42 pushed 28 Dec 2026: version 42, kernelId 150849566, seeds Kepler 122 / K2 123, exclusions checked_k 14,287 / checked_e 9,797 (v41 checked added, cands=[] via json.loads), verified RUNNING.
