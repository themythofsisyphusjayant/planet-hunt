# Kaggle v51 vet-passers — deep vet (1 Jan 2027)

800 checked (786 unique): Kepler 400 (399 ok, 1 single-quarter skip), K2 400 (94 ok, 306 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 6. 180 gate-passers, 6 in-kernel vet-passer entries = 6 unique targets, all Kepler. results.json 303,877 B, log 198,408 B, in `kaggle-kepler-k2/outputs_v51/` (parses clean, size-verified on download).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v51` v1, kernelId 156818709); outputs downloaded to `kaggle-vet-graphs/v51_outputs/` (size-verified), graphs copied to `vet_*_deepvet_v51_kaggle.png` (clean titles, no provenance line), data `deepvet_v51_results.json`, builder `kaggle-vet-graphs/build_v51_kepler.py`. No KOI disposition for any of the 6 Kepler targets in the exoplanetarchive cumulative table (query returned header only). All 6 BLS durations pinned at grid max 6.048 h.

All 6 REJECTED, do not promote, none confirmed/validated:

- KIC 9408373 P4.985: profile 5,467 ppm, FWHM 33.5 h vs ~3.1 h expected (10.8x), sine 3,823 ppm + harm2 1,068 ppm, secondary brightening -2,577 ppm — broad sinusoidal variable.
- KIC 3954130 P112.399: profile 3,748 ppm, FWHM 94.4 h vs ~8.8 h expected (10.8x), sine 189 ppm + harm2 461 ppm, secondary -1,030 ppm, odd/even 5,079/3,295 ppm — broad variable.
- KIC 2717854 P3.662: profile 1,185 ppm, FWHM 25.9 h vs ~2.8 h expected (9.3x), sine 1,013 ppm comparable to the dip, secondary -670 ppm — broad sinusoidal variable.
- KIC 6853613 P108.912: profile 4,551 ppm, FWHM 52.3 h vs ~8.7 h expected (6.0x), sine 151 ppm + harm2 157 ppm, odd/even 5,415/2,692 ppm — broad variable.
- KIC 10337441 P9.779: profile 5,229 ppm, FWHM 69.2 h vs ~3.9 h expected (17.8x), sine 5,284 ppm, secondary brightening -3,969 ppm — broad sinusoidal variable.
- KIC 10354593 P18.731: profile 3,596 ppm, FWHM 83.2 h vs ~4.8 h expected (17.2x), sine 1,915 ppm + harm2 1,351 ppm, secondary 110 ppm — broad sinusoidal variable.

No survivor. V52 pushed 1 Jan 2027: seeds Kepler 147 / K2 148, exclusions checked_k 18,047 / checked_e 12,907 (v51 checked added, cands=[] via json.loads).
