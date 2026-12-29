# Kaggle v43 vet-passers — deep vet (29 Dec 2026)

800 checked (793 unique): Kepler 400 ok, K2 400 (87 ok, 313 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 4. 140 gate-passers, 4 in-kernel vet-passers. results.json 293,158 B, log 188,630 B, in `kaggle-kepler-k2/outputs_v43/` (parses clean).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v43` v1, kernelId 156028702); outputs downloaded to `kaggle-vet-graphs/v43_outputs/`, graphs copied to `vet_KIC*_deepvet_v43_kaggle.png` (clean titles, no provenance line), data `deepvet_v43_results.json`, builder `kaggle-vet-graphs/build_v43_kepler.py`. No KOI disposition for any of the 4 in exoplanetarchive cumulative table (query returned header only). All 4 BLS durations pinned at grid max 6.048 h.

All 4 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 8547342 P4.009: profile 1,145 ppm, FWHM 25.0 h vs ~2.9 h expected (8.7x), sine 1,020 ppm, secondary -846 ppm (brightening).
- KIC 12069178 P12.242: profile 2,253 ppm, FWHM 91.1 h vs ~4.2 h (21.8x), sine 1,559 ppm + harm2 1,194 ppm, secondary -1,229 ppm (brightening).
- KIC 6600158 P12.730: profile 566 ppm, FWHM 64.2 h vs ~4.2 h (15.1x), sine 445 ppm + harm2 190 ppm, secondary -54 ppm.
- KIC 7102087 P6.220: profile 2,546 ppm, FWHM 30.6 h vs ~3.3 h (9.2x), sine 1,853 ppm + harm2 1,403 ppm, secondary -165 ppm.

No survivor. V44 pushed 29 Dec 2026: version 44, kernelId 150849566, seeds Kepler 126 / K2 127, exclusions checked_k 14,962 / checked_e 10,197 (v43 checked added, cands=[] via json.loads), verified RUNNING.
