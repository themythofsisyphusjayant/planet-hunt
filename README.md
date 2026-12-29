# Planet Hunt

**Author:** Jayant Dubey
**Snapshot:** 29 December 2026 — search ongoing

A systematic search for transiting exoplanet candidates in public **TESS, Kepler and K2** photometry, with full vetting records: surviving candidates, rejected impostors, pipelines, pool data and figures.

No candidate in this repository is confirmed or validated. False-positive rates are reported raw, without multiplicity boosts, alongside every candidate.

## Candidates

Odds are judgment estimates after vetting, not formal probabilities. FPP/NFPP are raw TRICERATOPS values.

| Candidate | Period | Status | Raw FPP / NFPP | Estimated probability |
|---|---|---|---|---|
| TIC 177254988 (TOI-4405) | 3.600819 d | Unconfirmed, unvalidated | 9.39% / 4.768% | ~75–80% |
| TIC 340144218 | 20.1416 d | Unconfirmed, unvalidated | 22.54% / 20.13% | ~20–35% |
| TIC 339958142 | 6.7264 d | Rejected as a detection | 18.11% / 9.89% | ~5% |
| TIC 364588832 | 12.4927 d | Wounded, not promoted | not obtained | ~10–15% |
| TIC 160519455 | 15.7794 d | Wounded, not promoted | not obtained | ~10–15% |
| TIC 229707739 | 9.8402 d | Wounded, not promoted | not obtained | ~10% |
| TIC 48415824 | 10.4686 d | Wounded, not promoted | not obtained | ~10–15% |

### TIC 177254988

A 3.600819-day, ~300 ppm transit-like signal in TOI-4405, a system with two known planets. The signal is present across 31 SPOC sectors, passes phase-shuffle tests (0/107), injection–recovery (24/24), and depth-consistency checks across independent pipelines (SPOC, QLP, TGLC, TESScut). PRF localization is on-target and Gaia DR4 shows no non-single-star solution. The principal remaining false-positive scenario is an unresolved bound companion; deep speckle/AO imaging (Δ ≥ 6–7 mag), space-based transit photometry, or radial velocities are required to settle it.

**Priority note:** this signal was first reported by Ricardo Pinho (Zenodo [10.5281/zenodo.23895440](https://doi.org/10.5281/zenodo.23895440)), with an earlier entry in the Eumemic table. It was recovered independently by the pipeline in this repository; concordant parameters strengthen the signal, but discovery priority belongs to the earlier reports and no discovery claim is made here.

### TIC 340144218

A 20.1416-day, ~1,900 ppm signal (~3.9 R⊕ if planetary). PRF localization is on-target and phase shuffles are clean (0/100). Against it: per-sector depth inconsistency, a duration long for the host-star density, and a profile leaning toward a grazing eclipsing binary. Radial velocities and speckle/AO imaging are the deciding tests.

### TIC 339958142

Retained as a negative result. A red-noise null test reproduced signals of equal or greater strength in 1 of 16 surrogates (6.3%), exceeding the pre-registered 5% kill criterion. The signal is therefore rejected as a detection.

### Wounded QLP3 signals (not promoted)

Four QLP3 gate-passers survived an initial corrected-flux fold but were wounded on deeper vetting — durations well above the physical maximum for the host star, corrected-flux period searches that do not independently recover the signal, and epoch/sector dependence. They are recorded for completeness and are **not promoted as candidates**: TIC 364588832, TIC 160519455, TIC 229707739 and TIC 48415824 (judgment odds ~10–15% each). No TRICERATOPS run exists for any of the four, so no FPP/NFPP is quoted for them. Deep summaries for the first two are in [`docs/`](docs/).

## Search routes

1. **TOI-host residuals (TESS).** Known transits are masked and Transit Least Squares (TLS) is run on the residuals of known planet hosts, searching for additional planets. Four pools totalling 6,358 hosts (4,840 + 1,299 + 201 + 18) have been searched, plus retry passes for download failures. TIC 177254988 and TIC 340144218 originate from this route.
2. **QLP faint M dwarfs (TESS).** Ranked 250-star pools of faint, many-sector M dwarfs, where small planets produce deeper transits. QLP1, QLP2 and QLP3 are complete. QLP3 finished at 250/250 checked: 149 searched successfully, 101 download failures owed retry and not counted as searched. Download-failed stars are queued for retry and are never counted as searched. Note: the default QLP flux column is raw SAP flux; gate-passing signals can be systematics that corrected flux removes. The most recent QLP3 gate-passers deep-vetted and rejected as activity/systematics/noise are TIC 232604058, TIC 307290964, TIC 407615898, TIC 348994378 and TIC 229975344 (all three of its signals rejected, corrected folds retaining only 5%, 36% and 15% of claimed depth; judgment odds ~5%, not promoted). A retry pass over the 101 QLP3 download failures is complete: 101/101 checked (78 searched successfully, 23 failed again and still owed retry); stars are not counted as searched until a retry succeeds. A second retry pass over those 23 stars is complete: 23/23 checked (22 searched successfully, 1 failed again — TIC 350095895, still not counted as searched). QLP4 has since launched: a 250-star pool of 249 new verified reservoir stars plus TIC 350095895 first, so the owed retry is carried into the new pool. That exhausts the verified reservoir; a QLP5 pool will require extending verification beyond the current ranked list. Twenty-five retry gate-passers have been deep-vetted and rejected as activity/systematics/noise (or activity/eclipsing-binary-like variability for the two very deep signals), none promoted, judgment odds ~5–10% each: TIC 366518456 (P = 13.4610 d, corrected fold 2,253 ppm, 40% of claimed depth retained, duration 1.47× the physical maximum, period near the 13.7 d TESS orbit) and TIC 231725401 (P = 13.3454 d, corrected fold 1,547 ppm, 22% retained, duration 1.91× the physical maximum, V-shaped profile); TIC 149105781 (P = 8.3164 d, corrected fold 1,373 ppm, 40% retained, duration 1.91× maximum, halves and odd/even inconsistent); TIC 55501114 (P = 22.6679 d, corrected fold 1,386 ppm, 26% retained, duration 1.88× maximum, signal carried by three epochs); TIC 392010659 (P = 14.3402 d, corrected fold 1,001 ppm, 35% retained, duration 1.55× maximum, late-era null); TIC 232634631 (P = 15.6503 d, claimed 40,953 ppm, corrected fold 8,304 ppm, 20% retained, duration 1.76× maximum, very variable host); TIC 272132017 (P = 13.1520 d, corrected fold 1,053 ppm, 24% retained, duration 1.94× maximum, period near the TESS orbit); TIC 311233998 (P = 15.1263 d, claimed 52,054 ppm, corrected fold 10,987 ppm, 21% retained, duration 1.68× maximum, very variable host); TIC 233501287 (P = 12.9251 d, corrected fold 824 ppm, 47% retained, duration 1.96× maximum, corrected-flux period search does not recover it); TIC 149972710 (P = 14.6988 d, corrected fold 3,446 ppm, 55% retained, duration 1.87× maximum, odd/even core inconsistent, very noisy host); TIC 237280456 (P = 18.9251 d, corrected fold 3,410 ppm, 43% retained, duration 1.96× maximum, odd/even and era inconsistent); TIC 349059031 (P = 17.6455 d, corrected fold 1,391 ppm, 23% retained, duration 1.93× maximum, V-shaped profile, signal carried by a few deep events); and TIC 231720751 (P = 13.9999 d, corrected fold 1,389 ppm, 18% retained, odd/even alternating with a 2P alias family, signal carried by a few epochs); TIC 41231040 (P = 20.9514 d, corrected fold 953 ppm, 35% retained, duration 2.01× maximum, halves and odd/even inconsistent, signal carried by a few epochs); and TIC 188665043 (P = 13.7901 d, corrected fold 1,317 ppm, 30% retained, duration 1.82× maximum, period on the TESS orbit, era declining); TIC 229398838 (P = 10.1783 d, corrected fold 2,178 ppm, 33% retained, duration 1.94× maximum, odd/even core inconsistent); and TIC 332475800 (P = 14.9531 d, claimed 12,933 ppm, corrected fold 4,575 ppm, 35% retained, duration 1.67× maximum, very variable host, signal carried by three epochs); TIC 219112871 (P = 22.2893 d, corrected fold 4,200 ppm, 69% retained, duration 1.86× maximum, odd/even core inconsistent, very variable host); TIC 402897917 (P = 1.0877 d, claimed 8,471 ppm, corrected fold 780 ppm, 9% retained, ellipsoidal/sinusoidal variable with the periodogram peak at exactly half the claimed period);  TIC 177309208 (P = 12.0922 d, corrected fold 2,284 ppm, 57% retained, duration 1.66× maximum, era declining, very variable host); TIC 383646342 (P = 11.8788 d, corrected fold 2,572 ppm, 50% retained, duration 1.97× maximum, era declining, very variable host); TIC 334832220 (P = 22.0638 d, corrected fold 3,358 ppm, 52% retained, duration 1.82× maximum, odd/even core inconsistent, very variable host); TIC 260637875 (P = 15.4363 d, corrected fold 2,141 ppm, 46% retained, duration 1.77× maximum, era declining, signal carried by a few epochs); TIC 353808664 (P = 12.9475 d, corrected fold 2,444 ppm, 58% retained, duration 1.44× maximum, era declining, per-sector incoherent); and TIC 261263273 (P = 0.5833 d, claimed 2,090 ppm, corrected fold 2,173 ppm, ellipsoidal/sinusoidal variable: sine amplitude 1,626 ppm at the claimed period, periodogram peak at exactly that period, duration 1.81× maximum, era declining). Six gate-passers from the second retry pass have also been deep-vetted and rejected, none promoted, judgment odds ~5–10% each: TIC 229446305 (P = 17.9696 d, corrected fold 914 ppm, 30% retained, all-29-sector fold 441 ppm, duration 1.98× maximum, halves and odd/even inconsistent, activity/systematics/noise); TIC 233519126 (P = 0.6225 d, claimed 2,770 ppm, corrected fold 2,877 ppm, sinusoidal variable: sine amplitude 1,960 ppm at the claimed period, periodogram peak at exactly that period, secondary brightening −1,551 ppm, duration 1.88× maximum); TIC 357045189 (P = 23.0600 d, claimed 7,917 ppm, corrected fold 1,480 ppm, 19% retained, all-40-sector fold −182 ppm, duration 1.85× maximum, activity/systematics/noise); TIC 179515092 (P = 14.4220 d, claimed 14,306 ppm, corrected fold 1,849 ppm, 13% retained, all-22-sector fold 1,095 ppm with a negative core, duration 1.78× maximum, era collapsing, activity/systematics/noise); TIC 233570240 (P = 4.2503 d, claimed 10,037 ppm, corrected fold 3,592 ppm, 36% retained, claimed period exactly 7× the dominant 0.60726 d variability period, duration 1.89× maximum, activity/sinusoidal variable); and TIC 260985100 (P = 10.4257 d, claimed 7,663 ppm, corrected fold 3,222 ppm, 42% retained, all-18-sector fold 2,287 ppm, duration 1.78× maximum, odd/even inconsistent, activity/systematics/noise). No TRICERATOPS run exists for any of the thirty-one, so no FPP/NFPP is quoted for them. QLP4 is in progress (37/250 checked at snapshot). Its first ten gate-passers have been deep-vetted and rejected, none promoted, judgment odds ~5–10% each: TIC 350095895 (the owed retry, first star of the pool; P = 1.4847 d claimed, corrected fold 6,564 ppm, 76% retained — a real signal but an eclipsing binary: true period 2.9694 d, secondary eclipse 5,814 ppm, 79% of the primary, V-shaped, duration 1.52× maximum); TIC 233048828 (P = 14.1358 d, corrected fold 2,582 ppm, 46% retained, all-21-sector fold 1,118 ppm, duration 1.83× maximum, period near the TESS orbit); TIC 260950734 (P = 14.0186 d, corrected fold 1,196 ppm, 28% retained, core −18 ppm, duration 1.82× maximum, era collapsing); TIC 374944622 (P = 13.1480 d, corrected fold 1,389 ppm, 42% retained, all-35-sector fold 650 ppm, duration 1.60× maximum, period near the TESS orbit); TIC 236877442 (P = 14.0557 d, corrected fold 3,598 ppm, 62% retained, all-15-sector fold 2,689 ppm, duration 1.51× maximum, per-sector incoherent); TIC 288603948 (both signals rejected: P = 2.1993 d is exactly 3× the 0.7331 d variability period, an ellipsoidal/sinusoidal alias; P = 20.7701 d corrected fold 1,898 ppm, 22% retained, duration 1.90× maximum); TIC 31870126 (both signals rejected: P = 24.7544 d corrected fold 246 ppm, 5% retained, all-22-sector fold negative; P = 11.3487 d corrected fold 856 ppm, 24% retained, era collapsing); TIC 165555215 (P = 6.9750 d, exactly 8× the dominant 0.87184 d variability period, corrected fold 3,073 ppm, 55% retained, secondary 52% of primary depth, duration 1.83× maximum); TIC 220434756 (P = 13.8145 d, corrected fold 1,380 ppm, 20% retained, all-18-sector fold 1,062 ppm, duration 1.63× maximum, period at the TESS orbit); and TIC 458461193 (both signals rejected: P = 14.4231 d corrected fold 4,007 ppm, 45% retained, halves inconsistent; P = 23.6339 d corrected fold 4,469 ppm, 51% retained, duration 1.74× maximum). No TRICERATOPS run exists for any of the ten, so no FPP/NFPP is quoted for them. A further QLP4 gate-passer, TIC 25081629 (P = 0.5450 d, claimed 2,864 ppm), has been deep-vetted and rejected as a sinusoidal variable, judgment odds ~5%, not promoted: sine amplitude 2,459 ppm at the claimed period, periodogram peak at exactly that period, secondary brightening −1,673 ppm in the 12-sector corrected fold (−1,806 ppm all-20-sector), duration 1.89× maximum, smooth wave across the full phase with no flat-bottomed transit. No TRICERATOPS run exists for it, so no FPP/NFPP is quoted. One further QLP4 gate-passer, TIC 32032816 (P = 8.1402 d, claimed depth 3,682 ppm, SDE 13.0, SNR 7.4, duration 1.24 h, 12 pipeline sectors), survives deep vetting as an unconfirmed, unvalidated candidate: corrected fold 2,886 ppm (78% retained), core 2,889 ppm, secondary 397 ppm, shoulder brightening -147 ppm, duration 0.72x the central-transit maximum, halves and odd/even core consistent, per-sector depths positive in 11/11 pipeline sectors with in-transit points, phase shuffle 0/500, roll shuffle 0/200, corrected-flux TLS at the same period (SDE 14.4, SNR 7.9, depth 3,041 ppm); the all-20-sector fold is 1,934 ppm (53% retained), core 1,993 ppm, secondary 415 ppm. No TRICERATOPS run exists for it, so no FPP/NFPP is quoted. Priority note: this signal was reported before this search, as candidate H-002 (P = 8.14030 d, depth 2,184 ppm) by the HERESY Field Run 01 record dated 23 October 2026 (https://www.heresylab.space/hunt), which also reports out-of-sample recovery in 2024-2025 sectors and pixel localisation within about 10-14 arcsec of the target; it is therefore an independent recovery, not a new discovery claim, and remains unconfirmed/unvalidated with an unresolved blend not excluded.
3. **Kepler + K2 (Kaggle).** The same search design applied to Kepler and K2 targets in successive kernel versions. Versions v38 and v39 completed with no survivor (292 and 296 Kepler targets checked respectively). Version v40 completed with both queues finished: 800 targets checked (792 unique; Kepler 400, K2 400), 138 gate-passers and 7 in-kernel vet-passers, all seven rejected as sinusoidal/broad variables (see [`results/deepvet_v40_summary.md`](results/deepvet_v40_summary.md)). Version v41 completed with no survivor: 302 targets checked (296 unique), all Kepler (299 ok, 1 failed, 1 no-data, 1 single-quarter skip; the 11 h budget was reached before the K2 queue started), 83 gate-passers and 5 in-kernel vet-passers, all five rejected — KIC 10206340 as an eclipsing binary (~10.6% eclipse with an 11,627 ppm secondary) and KIC 5300910, KIC 9326711, KIC 9222547 and KIC 7748551 as sinusoidal/broad variables (profile widths 7.7–20.6× expected); none of the five has a KOI disposition (see [`results/deepvet_v41_summary.md`](results/deepvet_v41_summary.md)). Version v42 completed with no survivor: 291 targets checked (282 unique), all Kepler (279 ok, 11 failed, 1 single-quarter skip; the 11 h budget was reached before the K2 queue started), 94 gate-passers and 9 unique in-kernel vet-passers, all nine rejected as sinusoidal/broad variables (profile widths 5.2–17.6× expected); none of the nine has a KOI disposition (see [`results/deepvet_v42_summary.md`](results/deepvet_v42_summary.md)). Version v43 is running at snapshot. Checked stars are excluded from subsequent versions, so coverage accumulates monotonically.

## Vetting

Signals passing the initial gates (SDE/SNR, depth, duration, odd/even, secondary, fold consistency) undergo deep vetting:

- corrected-flux phase fold
- transit duration against the physical maximum for the host star
- sine/harmonic content (variable stars, ellipsoidal binaries)
- secondary-eclipse and shoulder depth
- per-sector, per-half and odd/even depth consistency
- phase-shuffle false-alarm tests
- PRF / neighbour-pixel localization
- TRICERATOPS false-positive probability, raw values always disclosed

### Falsification protocol

Surviving candidates are subjected to explicit kill tests — red-noise surrogates, exact-chain nulls, per-camera splits, centroid projections, eccentric secondary scans — with kill criteria fixed before results are examined. TIC 339958142 was rejected under this protocol. Full reports are in [`docs/`](docs/).

## Scale

- TOI-host route: 6,358 hosts across four pools, plus retries.
- QLP route: three 250-star pools complete (QLP3: 149/250 searched; retry pass over the 101 download failures complete at 101/101 checked, 78 searched, 23 failed again; second retry pass over those 23 complete at 23/23 checked, 22 searched, 1 failed again). QLP4 (250 stars: 249 new plus the one still-owed retry first) is in progress, 34/250 checked at snapshot, its first ten gate-passers deep-vetted and rejected; the verified reservoir is then exhausted.
- Kepler/K2: 43 Kaggle kernel versions, hundreds of targets per version; v40 checked 800 targets, v41 checked 302 targets and v42 checked 291 targets, all with no survivor; v43 running.
- Gate-passing signals rejected as variable stars, eclipsing binaries, systematics or noise number in the hundreds across all routes; rejection records are in [`data/rejected/`](data/rejected/).
- Two apparent candidates were rediscoveries of known planets (TOI-4556.02, TOI-237 c) and were removed without claim.

## Repository contents

- [`docs/`](docs/) — deep-analysis summaries for the three candidates, red-team/falsification reports, and the literature review underlying the vetting standards. Documents are dated; where estimates changed, the table above is current.
- [`code/`](code/) — search pipelines (`tls_pipeline.py`, `qlp_pipeline.py`), pool builders, and Kaggle kernel builders.
- [`data/`](data/) — pool star lists, per-pool results, candidate queue, retry lists, rejected-candidate records.
- [`figures/`](figures/) — Kaggle-generated folded light curves, shuffle tests and injection–recovery. Provenance is listed under Figures below.
- [`results/`](results/) — per-version Kaggle vetting summaries.

## Figures

All figures in this repository are generated on Kaggle (candidate figures: kernel `deep-candidates-177-340-339`, v3; vetting figures: kernel `planet-vet-graphs`). Both candidates use SPOC photometry, whose default flux column is the corrected PDCSAP flux; the folded depths in the kernel output (TIC 177254988: 357.5 ± 42.5 ppm; TIC 340144218: 1,887 ± 227 ppm) match the corrected-flux values from the local analysis. A flux-column selection fault in that kernel affected only its QLP target, TIC 339958142; no figure or number from that target's kernel run is used here. Per-sector and PRF-localization graphs do not yet have Kaggle versions; that gap is noted here rather than filled with local plots, and Kaggle versions are to be added when generated.

| Figure | Provenance |
|---|---|
| `figures/kaggle_fold_TIC177254988.png` | Kaggle, `deep-candidates-177-340-339` v3, SPOC PDCSAP corrected flux |
| `figures/kaggle_injections_TIC177254988.png` | Kaggle, `deep-candidates-177-340-339` v3, SPOC PDCSAP corrected flux |
| `figures/kaggle_fold_TIC340144218.png` | Kaggle, `deep-candidates-177-340-339` v3, SPOC PDCSAP corrected flux |
| `figures/kaggle_shuffle_TIC340144218.png` | Kaggle, `deep-candidates-177-340-339` v3, SPOC PDCSAP corrected flux |
| `figures/kaggle_vet_TIC229975344.png` | Kaggle, `planet-vet-graphs` v7, QLP corrected flux; rejected gate-passer, all three signals |
| `figures/kaggle_vet_TIC366518456.png` | Kaggle, `planet-vet-graphs` v8, QLP corrected flux; rejected QLP3-retry gate-passer, 40% of claimed depth retained |
| `figures/kaggle_vet_TIC231725401.png` | Kaggle, `planet-vet-graphs` v9, QLP corrected flux; rejected QLP3-retry gate-passer, 22% of claimed depth retained |
| `figures/kaggle_vet_TIC149105781.png` | Kaggle, `planet-vet-graphs` v10, QLP corrected flux; rejected QLP3-retry gate-passer, 40% of claimed depth retained |
| `figures/kaggle_vet_TIC55501114.png` | Kaggle, `planet-vet-graphs` v11, QLP corrected flux; rejected QLP3-retry gate-passer, 26% of claimed depth retained |
| `figures/kaggle_vet_TIC392010659.png` | Kaggle, `planet-vet-graphs` v12, QLP corrected flux; rejected QLP3-retry gate-passer, 35% of claimed depth retained |
| `figures/kaggle_vet_TIC232634631.png` | Kaggle, `planet-vet-graphs` v13, QLP corrected flux; rejected QLP3-retry gate-passer, 20% of claimed depth retained |
| `figures/kaggle_vet_TIC272132017.png` | Kaggle, `planet-vet-graphs` v14, QLP corrected flux; rejected QLP3-retry gate-passer, 24% of claimed depth retained |
| `figures/kaggle_vet_TIC311233998.png` | Kaggle, `planet-vet-graphs` v15, QLP corrected flux; rejected QLP3-retry gate-passer, 21% of claimed depth retained |
| `figures/kaggle_vet_TIC233501287.png` | Kaggle, `planet-vet-graphs` v16, QLP corrected flux; rejected QLP3-retry gate-passer, 47% of claimed depth retained |
| `figures/kaggle_vet_TIC149972710.png` | Kaggle, `planet-vet-graphs` v17, QLP corrected flux; rejected QLP3-retry gate-passer, 55% of claimed depth retained |
| `figures/kaggle_vet_TIC237280456.png` | Kaggle, `planet-vet-graphs` v18, QLP corrected flux; rejected QLP3-retry gate-passer, 43% of claimed depth retained |
| `figures/kaggle_vet_TIC349059031.png` | Kaggle, `planet-vet-graphs` v19, QLP corrected flux; rejected QLP3-retry gate-passer, 23% of claimed depth retained |
| `figures/kaggle_vet_TIC231720751.png` | Kaggle, `planet-vet-graphs` v20, QLP corrected flux; rejected QLP3-retry gate-passer, 18% of claimed depth retained |
| `figures/kaggle_vet_TIC41231040.png` | Kaggle, `planet-vet-graphs` v21, QLP corrected flux; rejected QLP3-retry gate-passer, 35% of claimed depth retained |
| `figures/kaggle_vet_TIC188665043.png` | Kaggle, `planet-vet-graphs` v22, QLP corrected flux; rejected QLP3-retry gate-passer, 30% of claimed depth retained |
| `figures/kaggle_vet_TIC229398838.png` | Kaggle, `planet-vet-graphs` v23, QLP corrected flux; rejected QLP3-retry gate-passer, 33% of claimed depth retained |
| `figures/kaggle_vet_TIC332475800.png` | Kaggle, `planet-vet-graphs` v24, QLP corrected flux; rejected QLP3-retry gate-passer, 35% of claimed depth retained |
| `figures/kaggle_vet_TIC219112871.png` | Kaggle, `planet-vet-graphs` v25, QLP corrected flux; rejected QLP3-retry gate-passer, 69% of claimed depth retained |
| `figures/kaggle_vet_TIC402897917.png` | Kaggle, `planet-vet-graphs` v26, QLP corrected flux; rejected QLP3-retry gate-passer, 9% of claimed depth retained |
| `figures/kaggle_vet_TIC177309208.png` | Kaggle, `planet-vet-graphs` v27, QLP corrected flux; rejected QLP3-retry gate-passer, 57% of claimed depth retained |
| `figures/kaggle_vet_TIC383646342.png` | Kaggle, `planet-vet-graphs` v28, QLP corrected flux; rejected QLP3-retry gate-passer, 50% of claimed depth retained |
| `figures/kaggle_vet_TIC334832220.png` | Kaggle, `planet-vet-graphs` v29, QLP corrected flux; rejected QLP3-retry gate-passer, 52% of claimed depth retained |
| `figures/kaggle_vet_TIC260637875.png` | Kaggle, `planet-vet-graphs` v30, QLP corrected flux; rejected QLP3-retry gate-passer, 46% of claimed depth retained |
| `figures/kaggle_vet_TIC353808664.png` | Kaggle, `planet-vet-graphs` v32, QLP corrected flux; rejected QLP3-retry gate-passer, 58% of claimed depth retained |
| `figures/kaggle_vet_TIC229446305.png` | Kaggle, `planet-vet-graphs` v33, QLP corrected flux; rejected QLP3 second-retry gate-passer, 30% of claimed depth retained |
| `figures/kaggle_vet_TIC261263273.png` | Kaggle, `planet-vet-graphs` v34, QLP corrected flux; rejected QLP3-retry gate-passer, ellipsoidal/sinusoidal variable |
| `figures/kaggle_vet_TIC233519126.png` | Kaggle, `planet-vet-graphs` v35, QLP corrected flux; rejected QLP3 second-retry gate-passer, sinusoidal variable |
| `figures/kaggle_vet_TIC357045189.png` | Kaggle, `planet-vet-graphs` v36, QLP corrected flux; rejected QLP3 second-retry gate-passer, 19% of claimed depth retained |
| `figures/kaggle_vet_TIC179515092.png` | Kaggle, `planet-vet-graphs` v37, QLP corrected flux; rejected QLP3 second-retry gate-passer, 13% of claimed depth retained |
| `figures/kaggle_vet_TIC233570240.png` | Kaggle, `planet-vet-graphs` v38, QLP corrected flux; rejected QLP3 second-retry gate-passer, 36% of claimed depth retained |
| `figures/kaggle_vet_TIC260985100.png` | Kaggle, `planet-vet-graphs` v39, QLP corrected flux; rejected QLP3 second-retry gate-passer, 42% of claimed depth retained |
| `figures/kaggle_vet_TIC350095895.png` | Kaggle, `planet-vet-graphs` v40, QLP corrected flux; rejected QLP4 gate-passer, eclipsing binary |
| `figures/kaggle_vet_TIC233048828.png` | Kaggle, `planet-vet-graphs` v41, QLP corrected flux; rejected QLP4 gate-passer, 46% of claimed depth retained |
| `figures/kaggle_vet_TIC260950734.png` | Kaggle, `planet-vet-graphs` v42, QLP corrected flux; rejected QLP4 gate-passer, 28% of claimed depth retained |
| `figures/kaggle_vet_TIC374944622.png` | Kaggle, `planet-vet-graphs` v43, QLP corrected flux; rejected QLP4 gate-passer, 42% of claimed depth retained |
| `figures/kaggle_vet_TIC236877442.png` | Kaggle, `planet-vet-graphs` v44, QLP corrected flux; rejected QLP4 gate-passer, 62% of claimed depth retained |
| `figures/kaggle_vet_TIC288603948.png` | Kaggle, `planet-vet-graphs` v45, QLP corrected flux; rejected QLP4 gate-passer, both signals, 22% of claimed depth retained (20.77 d) |
| `figures/kaggle_vet_TIC31870126.png` | Kaggle, `planet-vet-graphs` v46, QLP corrected flux; rejected QLP4 gate-passer, both signals, 5% of claimed depth retained (24.75 d) |
| `figures/kaggle_vet_TIC165555215.png` | Kaggle, `planet-vet-graphs` v47, QLP corrected flux; rejected QLP4 gate-passer, 55% of claimed depth retained |
| `figures/kaggle_vet_TIC220434756.png` | Kaggle, `planet-vet-graphs` v48, QLP corrected flux; rejected QLP4 gate-passer, 20% of claimed depth retained |
| `figures/kaggle_vet_TIC458461193.png` | Kaggle, `planet-vet-graphs` v49, QLP corrected flux; rejected QLP4 gate-passer, both signals, 51% of claimed depth retained (23.63 d) |
| `figures/kaggle_vet_TIC32032816.png` | Kaggle, `planet-vet-graphs` v50, QLP corrected flux; QLP4 gate-passer surviving vet, unconfirmed/unvalidated, prior report exists, 53% of claimed depth retained (all-20-sector) |
| `figures/kaggle_vet_TIC25081629.png` | Kaggle, `planet-vet-graphs` v51, QLP corrected flux; rejected QLP4 gate-passer, sinusoidal variable, secondary brightening −1,806 ppm (all-20-sector) |

## Reproduction

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python code/qlp_pipeline.py qlp3   # M-dwarf pool search
python code/tls_pipeline.py        # TOI-host residual search
```

Photometry is obtained from MAST (TESS SPOC/QLP, Kepler, K2) via `lightkurve`; detrending uses `wotan` and the period search uses `transitleastsquares`. Pipelines checkpoint per star and resume after download failures, which are frequent.

## Status

The search runs continuously: completed pools are followed by retry passes and subsequent pools, and new gate-passing signals are vetted as they appear. The two standing candidates await follow-up observations (deep speckle/AO imaging, radial velocities) and remain labelled unconfirmed until then.

## Acknowledgements and expert guidance

Several researchers gave time and specific, testable advice on the candidates. Their suggestions, and the results of carrying them out, are recorded here. Guidance does not imply endorsement of any candidate; all candidates remain unconfirmed.

| Person | Guidance / tests suggested | Work carried out and result |
|---|---|---|
| **Dr. Karen Collins** (TESS Follow-up Observing Program) | A ~282 ppm transit is not detectable from the ground; confident confirmation requires high-significance space-based photometry, strong on-target localization, and precise radial velocities as the gold standard. A paper is possible, with acceptance up to the journal. | Ground-based confirmation of TIC 177254988 was ruled out as a route, and effort was redirected to localization (PRF/neighbour-pixel tests: on-target, far neighbours ≈ 0) and to preparing a manuscript and telescope-time proposal. The candidate remains unconfirmed pending space photometry, imaging, or RV. |
| **Professor Ravinder Kumar Banyal** | Round 1: check whether prior surveys (RAVEN/Lafarga et al.) already covered the star and why the signal was missed; test robustness across flux types, detrending windows and apertures; exclude stellar rotation at the candidate period; verify per-sector depth consistency. Round 2: strengthen blind masked detection statistics, shuffle false-alarm probability, injection–recovery, a single joint-fit depth, Gaia neighbours within ~1′ with centroid exclusions, and repeated TRICERATOPS runs against the FPP < 1.5% / NFPP < 0.1% validation bars. | All four round-1 checks passed: the star was in RAVEN but no 3.6008 d row appears (non-inclusion is not evidence against, given FFI depth limits); depth persists across SAP/PDCSAP, detrending windows and apertures; no rotation signal at 3.6008 d or harmonics; 27/31 sectors positive with depth consistent with constant (χ² = 34.6/30). Round-2 work fixed the resolved epoch (T0 = 2038.7758 BTJD), measured shuffle FAP (0/107 reach the observed SDE), and confirmed raw FPP 9.39% / NFPP 4.768% does not meet validation bars. |
| **Dr. Vineet Kumar Mannaday** | Transit-timing analysis: per-epoch timing, O–C diagram, TTV search and n-body stability; later, investigate the large median timing uncertainty and test different transit model fitting before drafting a manuscript. | TTV analysis is inconclusive by sensitivity, as expected even if the planet is real: predicted TTVs are 50–200× below TESS timing precision, and REBOUND integrations are stable in 11/11 variants over 200,000 candidate orbits. Model-fitting tests showed the ~13.1 min median timing uncertainty belonged to known planet TOI-4405 b, not the candidate (~40.9 min); no model legitimately reaches few-minute per-epoch timing, and stacked/global timing precision is ±2.4–3.3 min for the candidate. |
| **Priyash Mistry** | Withheld judgment pending data: requested all-sector folded curves for the known planets and candidate, GLS periodograms with false-alarm probabilities, and residual periodograms. Then suggested multiplicity-boost analysis, neighbour/blend checks (including TGLC), split-by-year consistency, hundreds of injection/shuffle trials, detection-efficiency tests, and testing the method on a confirmed multi-planet system. Most recently: data-first figures (sectors/pipelines used, raw vs detrended curves, unbinned folded models, O–C, field image with Gaia neighbours), noting a 13.7% neighbour eclipse cannot by itself rule out a blend. | Folded curves and periodograms were produced (GLS honestly does not independently detect the candidate). Multiplicity boost helps qualitatively but does not validate, and is not headlined. No comfortable resolved-neighbour blend was found; an unresolved companion remains possible. Split-by-year depths are consistent at the predicted phase. In 220 injection/shuffle trials, candidate-like injections were recovered top-1 in 57/70 (81.4%) and 0/220 shuffles reached the candidate SNR. Cross-pipeline depths (SPOC, QLP, TGLC, TESScut) agree within errors, and the confirmed-system test recovered the shallowest known planet of L 98-59 after masking, at much higher SNR than the candidate. |
| **Professor David Latham** | Clarified that his TESS follow-up groups cover spectroscopy only, with no photometry/imaging offer or referral. | Follow-up planning was adjusted accordingly; no spectroscopic confirmation route was pursued through that channel. |
| **Gemini Observatory (DDT review)** | The Director's Discretionary Time proposal for speckle imaging was declined (oversubscribed); a future proposal should include a PhD co-investigator in astronomy or a related field. | The imaging route remains open but requires a qualified co-investigator; no resubmission has been made. |

## Data sources

TESS, Kepler and K2 data are public archival data obtained via MAST. Candidate parameters for TIC 177254988 are concordant with the prior report by Ricardo Pinho cited above.
