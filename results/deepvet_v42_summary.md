# Kaggle v42 vet-passers — deep vet (29 Dec 2026)

291 checked (282 unique), all Kepler — 11 h budget hit before K2 queue started: 279 ok, 11 failed, 1 single-quarter skip; K2 0 checked. 94 gate-passers, 10 in-kernel vet-passers (9 unique; KIC 6034565 twice), log DONE total 291 vetted candidates 10. results.json 153,736 B (Range-resume after truncation at 83,095 B, size-verified, parses clean); log 87,222 B, in `kaggle-kepler-k2/outputs_v42/`.

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v42` v1, kernelId 155928637); outputs Range-resume downloaded size-verified to `kaggle-vet-graphs/v42_outputs/`, graphs copied to `vet_KIC*_deepvet_v42_kaggle.png` (clean titles, no provenance line), data `deepvet_v42_results.json`, builder `kaggle-vet-graphs/build_v42_kepler.py`. No KOI disposition for any of the 9 in exoplanetarchive cumulative table (query returned header only). All 9 BLS durations pinned at grid max 6.048 h.

All 9 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 11758949 P3.852: profile 771 ppm, FWHM 26.3 h vs ~2.8 h expected (9.3x), sine 687 ppm, secondary -611 ppm (brightening).
- KIC 6034565 P7.612: profile 6,388 ppm, FWHM 61.2 h vs ~3.6 h (17.1x), sine 6,216 ppm, secondary -4,055 ppm (brightening). Graph visually inspected: broad sinusoidal trough.
- KIC 6347470 P4.706: profile 1,439 ppm, FWHM 15.8 h vs ~3.0 h (5.2x), sine 2,521 ppm + harm2 1,239 ppm, secondary -2,618 ppm (brightening).
- KIC 6853936 P7.233: profile 7,334 ppm, FWHM 48.6 h vs ~3.5 h (13.8x), sine 4,622 ppm + harm2 1,239 ppm, secondary -2,611 ppm (brightening).
- KIC 2447723 P11.660: profile 1,273 ppm, FWHM 61.6 h vs ~4.1 h (15.0x), sine 732 ppm + harm2 340 ppm.
- KIC 3329238 P17.246: profile 5,403 ppm, FWHM 82.8 h vs ~4.7 h (17.6x), sine 2,389 ppm + harm2 2,338 ppm.
- KIC 7427513 P3.343: profile 2,100 ppm, FWHM 23.7 h vs ~2.7 h (8.7x), sine 1,669 ppm, secondary -1,265 ppm (brightening).
- KIC 8225819 P113.074: profile 10,366 ppm, FWHM 95.0 h vs ~8.8 h (10.8x), sine 458 ppm + harm2 1,234 ppm, secondary -4,141 ppm (brightening).
- KIC 6020848 P8.033: profile 2,520 ppm, FWHM 52.1 h vs ~3.6 h (14.3x), sine 3,302 ppm + harm2 1,682 ppm, secondary -1,523 ppm (brightening).

No survivor. V43 pushed 29 Dec 2026: version 43, kernelId 150849566, seeds Kepler 124 / K2 125, exclusions checked_k 14,569 / checked_e 9,797 (v42 checked added, cands=[] via json.loads), verified RUNNING.
