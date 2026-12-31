# Kaggle v49 vet-passers — deep vet (1 Jan 2027)

800 checked (784 unique): Kepler 400 (398 ok, 1 single-quarter skip, 1 failed), K2 400 (99 ok, 301 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 10. 148 gate-passers, 10 in-kernel vet-passer entries = 10 unique targets. results.json 298,315 B, log 196,406 B, in `kaggle-kepler-k2/outputs_v49/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v49` v1, kernelId 156682954); outputs downloaded to `kaggle-vet-graphs/v49_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v49_kaggle.png` (clean titles, no provenance line), data `deepvet_v49_results.json`, builder `kaggle-vet-graphs/build_v49_kepler.py`. No KOI disposition for any of the 7 Kepler targets and no known K2 planet for any of the 3 EPIC targets in the exoplanetarchive tables (both queries returned header only). All 10 BLS durations pinned at grid max 6.048 h.

All 10 REJECTED, do not promote, none confirmed/validated:

- KIC 5562735 P11.838: profile 1,297 ppm, FWHM 85.2 h vs ~4.1 h expected (20.6x), sine 1,458 ppm, secondary brightening -1,293 ppm — broad sinusoidal variable.
- KIC 12008788 P21.062: profile 1,376 ppm, FWHM 68.2 h vs ~5.0 h expected (13.6x), sine 616 ppm + harm2 865 ppm, secondary 555 ppm — broad variable.
- KIC 7953377 P11.249: profile 1,137 ppm, FWHM 75.6 h vs ~4.1 h expected (18.6x), sine 1,117 ppm, secondary -804 ppm — broad sinusoidal variable.
- KIC 7760730 P9.787: profile 1,435 ppm, FWHM 65.8 h vs ~3.9 h expected (16.9x), sine 1,522 ppm, secondary -1,365 ppm — broad sinusoidal variable.
- KIC 4848902 P12.024: profile 8,784 ppm, FWHM 82.2 h vs ~4.2 h expected (19.8x), sine 4,900 ppm + harm2 2,139 ppm, secondary -1,935 ppm — broad sinusoidal variable.
- KIC 10802368 P11.721: profile 3,068 ppm, FWHM 80.2 h vs ~4.1 h expected (19.4x), sine 3,244 ppm, secondary -1,114 ppm — broad sinusoidal variable.
- KIC 4750239 P19.424: profile 555 ppm, FWHM 53.6 h vs ~4.9 h expected (11.0x), sine 109 ppm + harm2 315 ppm, secondary 136 ppm — broad variable.
- EPIC 211393879 P3.637: profile 3,160 ppm but FWHM only 0.4 h vs ~2.8 h expected (0.16x) — a single narrow spike bin on a broad sinusoidal wave (sine 2,309 ppm, secondary brightening -3,218 ppm, odd/even window depths 918/1,402 ppm, far below profile depth). Variable, not a transit.
- EPIC 211998346 P5.394: profile 4,508 ppm, FWHM 35.6 h vs ~3.2 h expected (11.2x), sine 3,078 ppm, secondary -1,719 ppm — broad sinusoidal variable.
- EPIC 223023882 P3.647: profile 1,999 ppm, FWHM 18.4 h vs ~2.8 h expected (6.6x), sine 979 ppm + harm2 549 ppm, secondary -119 ppm — broad variable.

No survivor. V50 to be pushed 1 Jan 2027: seeds Kepler 141 / K2 142, exclusions checked_k 17,278 / checked_e 12,108 (v49 checked added, cands=[] via json.loads).
