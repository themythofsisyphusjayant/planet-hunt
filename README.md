# Planet Hunt

**Author:** Jayant Dubey
**Snapshot:** 27 December 2026 — search ongoing

A systematic search for transiting exoplanet candidates in public **TESS, Kepler and K2** photometry, with full vetting records: surviving candidates, rejected impostors, pipelines, pool data and figures.

No candidate in this repository is confirmed or validated. False-positive rates are reported raw, without multiplicity boosts, alongside every candidate.

## Candidates

Odds are judgment estimates after vetting, not formal probabilities. FPP/NFPP are raw TRICERATOPS values.

| Candidate | Period | Status | Raw FPP / NFPP | Estimated probability |
|---|---|---|---|---|
| TIC 177254988 (TOI-4405) | 3.600819 d | Unconfirmed, unvalidated | 9.39% / 4.768% | ~75–80% |
| TIC 340144218 | 20.1416 d | Unconfirmed, unvalidated | 22.54% / 20.13% | ~20–35% |
| TIC 339958142 | 6.7264 d | Rejected as a detection | 18.11% / 9.89% | ~5% |

### TIC 177254988

A 3.600819-day, ~300 ppm transit-like signal in TOI-4405, a system with two known planets. The signal is present across 31 SPOC sectors, passes phase-shuffle tests (0/107), injection–recovery (24/24), and depth-consistency checks across independent pipelines (SPOC, QLP, TGLC, TESScut). PRF localization is on-target and Gaia DR4 shows no non-single-star solution. The principal remaining false-positive scenario is an unresolved bound companion; deep speckle/AO imaging (Δ ≥ 6–7 mag), space-based transit photometry, or radial velocities are required to settle it.

**Priority note:** this signal was first reported by Ricardo Pinho (Zenodo [10.5281/zenodo.23895440](https://doi.org/10.5281/zenodo.23895440)), with an earlier entry in the Eumemic table. It was recovered independently by the pipeline in this repository; concordant parameters strengthen the signal, but discovery priority belongs to the earlier reports and no discovery claim is made here.

### TIC 340144218

A 20.1416-day, ~1,900 ppm signal (~3.9 R⊕ if planetary). PRF localization is on-target and phase shuffles are clean (0/100). Against it: per-sector depth inconsistency, a duration long for the host-star density, and a profile leaning toward a grazing eclipsing binary. Radial velocities and speckle/AO imaging are the deciding tests.

### TIC 339958142

Retained as a negative result. A red-noise null test reproduced signals of equal or greater strength in 1 of 16 surrogates (6.3%), exceeding the pre-registered 5% kill criterion. The signal is therefore rejected as a detection.

## Search routes

1. **TOI-host residuals (TESS).** Known transits are masked and Transit Least Squares (TLS) is run on the residuals of known planet hosts, searching for additional planets. Four pools totalling 6,358 hosts (4,840 + 1,299 + 201 + 18) have been searched, plus retry passes for download failures. TIC 177254988 and TIC 340144218 originate from this route.
2. **QLP faint M dwarfs (TESS).** Ranked 250-star pools of faint, many-sector M dwarfs, where small planets produce deeper transits. QLP1 and QLP2 are complete; QLP3 is in progress (83/250 checked at snapshot). Download-failed stars are queued for retry and are never counted as searched. Note: the default QLP flux column is raw SAP flux; gate-passing signals can be systematics that corrected flux removes.
3. **Kepler + K2 (Kaggle).** The same search design applied to Kepler and K2 targets in successive kernel versions (v38 running at snapshot). Checked stars are excluded from subsequent versions, so coverage accumulates monotonically.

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
- QLP route: two 250-star pools complete, third in progress.
- Kepler/K2: 38 Kaggle kernel versions, hundreds of targets per version.
- Gate-passing signals rejected as variable stars, eclipsing binaries, systematics or noise number in the hundreds across all routes; rejection records are in [`data/rejected/`](data/rejected/).
- Two apparent candidates were rediscoveries of known planets (TOI-4556.02, TOI-237 c) and were removed without claim.

## Repository contents

- [`docs/`](docs/) — deep-analysis summaries for the three candidates, red-team/falsification reports, and the literature review underlying the vetting standards. Documents are dated; where estimates changed, the table above is current.
- [`code/`](code/) — search pipelines (`tls_pipeline.py`, `qlp_pipeline.py`), pool builders, and Kaggle kernel builders.
- [`data/`](data/) — pool star lists, per-pool results, candidate queue, retry lists, rejected-candidate records.
- [`figures/`](figures/) — folded light curves, shuffle tests, per-sector depths, PRF localization, injection–recovery.
- [`results/`](results/) — per-version Kaggle vetting summaries.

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

## Data sources

TESS, Kepler and K2 data are public archival data obtained via MAST. Candidate parameters for TIC 177254988 are concordant with the prior report by Ricardo Pinho cited above.
