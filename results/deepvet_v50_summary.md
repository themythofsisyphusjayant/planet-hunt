# Kaggle v50 vet-passers — deep vet (1 Jan 2027)

800 checked (782 unique): Kepler 400 (367 ok, 1 single-quarter skip, 32 failed), K2 400 (88 ok, 312 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 5. 144 gate-passers, 5 in-kernel vet-passer entries = 5 unique targets. results.json 285,116 B, log 191,490 B, in `kaggle-kepler-k2/outputs_v50/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v50` v1, kernelId 156753184); outputs downloaded to `kaggle-vet-graphs/v50_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v50_kaggle.png` (clean titles, no provenance line), data `deepvet_v50_results.json`, builder `kaggle-vet-graphs/build_v50_kepler.py`. No KOI disposition for any of the 4 Kepler targets and no known K2 planet for the EPIC target in the exoplanetarchive tables (both queries returned header only). All 5 BLS durations pinned at grid max 6.048 h.

All 5 REJECTED, do not promote, none confirmed/validated:

- KIC 12024612 P6.549: profile 959 ppm, FWHM 25.9 h vs ~3.4 h expected (7.6x), sine 500 ppm + harm2 318 ppm, secondary brightening -174 ppm — broad variable.
- KIC 10813313 P12.659: profile 1,227 ppm, FWHM 88.1 h vs ~4.2 h expected (20.8x), sine 779 ppm, secondary -337 ppm — broad sinusoidal variable.
- KIC 11412853 P1.430: profile 424 ppm but FWHM only 0.34 h vs ~2.0 h expected (0.17x) — a narrow spike, not a transit profile; only 2 quarters / 2,093 points, sine 139 ppm + harm2 176 ppm comparable to the dip, odd/even window depths 359/267 ppm. Rejected.
- KIC 5396800 P11.462: profile 11,064 ppm, FWHM 74.3 h vs ~4.1 h expected (18.1x), sine 7,311 ppm + harm2 1,417 ppm, secondary -6,164 ppm — broad sinusoidal variable.
- EPIC 204107770 P2.884: profile 7,690 ppm, FWHM 17.0 h vs ~2.6 h expected (6.6x), sine 3,895 ppm + harm2 1,815 ppm, secondary -622 ppm — broad sinusoidal variable.

No survivor. V51 pushed 1 Jan 2027: seeds Kepler 144 / K2 145, exclusions checked_k 17,661 / checked_e 12,507 (v50 checked added, cands=[] via json.loads).
