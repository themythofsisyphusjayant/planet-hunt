# Kaggle v47 vet-passers — deep vet (31 Dec 2026)

800 checked (791 unique): Kepler 400 (398 ok, 1 single-quarter skip, 1 failed), K2 400 (113 ok, 287 single-quarter skip); both queues finished, log DONE total 800 vetted candidates 14. 178 gate-passers, 14 in-kernel vet-passers (12 Kepler, 2 K2). results.json 309,972 B, log 207,050 B, in `kaggle-kepler-k2/outputs_v47/` (parses clean, Range-resume size-verified).

Deep vet ran in-kernel on Kaggle (`arshhdubeyy/planet-vet-graphs-v47` v1, kernelId 156484375); outputs downloaded to `kaggle-vet-graphs/v47_outputs/` (Range-resume, size-verified), graphs copied to `vet_*_deepvet_v47_kaggle.png` (clean titles, no provenance line), data `deepvet_v47_results.json`, builder `kaggle-vet-graphs/build_v47_kepler.py`. No KOI disposition for any of the 12 Kepler targets and no known K2 planet for either EPIC target in the exoplanetarchive tables (both queries returned header only). All 14 BLS durations pinned at grid max 6.048 h.

All 14 REJECTED sinusoidal/broad variables, do not promote, none confirmed/validated:

- KIC 6862840 P2.398: profile 3,043 ppm, FWHM 3.5 h vs ~2.4 h expected (1.4x), sine 833 ppm + harm2 767 ppm, secondary brightening -1,001 ppm, odd/even 1,851/2,787 ppm inconsistent, only 2 quarters — closest profile but variable/EB-alias pattern.
- KIC 4774326 P4.312: profile 999 ppm, FWHM 28.5 h vs ~3.0 h expected (9.6x), sine 997 ppm + harm2 41 ppm, secondary -778 ppm.
- KIC 11295970 P7.909: profile 2,060 ppm, FWHM 46.5 h vs ~3.6 h expected (12.9x), sine 1,147 ppm + harm2 694 ppm, secondary -118 ppm.
- KIC 8740530 P10.382: profile 4,301 ppm, FWHM 77.2 h vs ~4.0 h expected (19.5x), sine 2,927 ppm + harm2 1,293 ppm, secondary -700 ppm.
- KIC 8446133 P9.277: profile 2,669 ppm, FWHM 21.2 h vs ~3.8 h expected (5.5x), sine 1,358 ppm + harm2 1,233 ppm, secondary 920 ppm.
- KIC 7335593 P4.551: profile 1,543 ppm, FWHM 33.3 h vs ~3.0 h expected (11.1x), sine 987 ppm + harm2 261 ppm, secondary -589 ppm.
- KIC 10657505 P9.613: profile 4,934 ppm, FWHM 58.8 h vs ~3.9 h expected (15.2x), sine 3,724 ppm + harm2 1,027 ppm, secondary -1,794 ppm.
- KIC 4742888 P11.943: profile 1,457 ppm, FWHM 73.1 h vs ~4.2 h expected (17.6x), sine 1,220 ppm + harm2 183 ppm, secondary -681 ppm.
- KIC 5202404 P4.941: profile 5,090 ppm, FWHM 35.0 h vs ~3.1 h expected (11.3x), sine 4,514 ppm + harm2 135 ppm, secondary -4,264 ppm.
- KIC 11139370 P11.971: profile 3,753 ppm, FWHM 70.4 h vs ~4.2 h expected (16.9x), sine 2,060 ppm + harm2 1,746 ppm, secondary 129 ppm.
- KIC 4547219 P8.014: profile 799 ppm, FWHM 30.8 h vs ~3.6 h expected (8.5x), sine 583 ppm + harm2 361 ppm, secondary -164 ppm.
- KIC 5124280 P5.379: profile 1,687 ppm, FWHM 42.0 h vs ~3.2 h expected (13.2x), sine 1,771 ppm + harm2 34 ppm, secondary -1,699 ppm.
- EPIC 211610192 P9.616: profile 989 ppm, FWHM 11.5 h vs ~3.9 h expected (3.0x), sine 362 ppm + harm2 109 ppm, secondary -129 ppm.
- EPIC 212744280 P12.067: profile 8,313 ppm, FWHM 66.6 h vs ~4.2 h expected (16.0x), sine 5,458 ppm + harm2 2,162 ppm, secondary -848 ppm.

No survivor. V48 to be pushed 31 Dec 2026: seeds Kepler 135 / K2 136, exclusions checked_k 16,512 / checked_e 11,308 (v47 checked added, cands=[] via json.loads).
