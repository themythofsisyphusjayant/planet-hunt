# planet-hunt

Hi, I'm Jayant Dubey. Astronomy has been my childhood love, and in December 2026 I asked a simple question: the telescopes have already taken the data and it's sitting online for free — can I search it myself and find a planet? This repo is that search.

I built a pipeline over public **TESS, Kepler and K2** data and I run it continuously. I use AI tools to help me write code, run the search and vet candidates — but the decisions, the direction and the control are mine. Every candidate that survives gets interrogated before I believe anything, and most of them die. That is the honest shape of this project: hundreds of impostors rejected, two candidates still standing, **none confirmed yet**.

*Snapshot: 27 December 2026. The hunt is still running — QLP3 pool at 83/250 stars checked, Kaggle Kepler/K2 run at version 38.*

## The candidates

Odds below are my judgment after vetting, not formal probabilities. Raw false-positive rates (TRICERATOPS FPP/NFPP) are always shown — I don't hide them.

| Candidate | Period | Status | Raw FPP / NFPP | My judgment |
|---|---|---|---|---|
| TIC 177254988 (in TOI-4405) | 3.600819 d | Unconfirmed, unvalidated | 9.39% / 4.768% | ~75–80% planet |
| TIC 340144218 | 20.1416 d | Unconfirmed, unvalidated, wounded | 22.54% / 20.13% | ~20–35% planet |
| TIC 339958142 | 6.7264 d | Killed as a detection, kept as honest record | 18.11% / 9.89% | ~5% |

### TIC 177254988 — strong signal, but not my discovery to claim

A 3.600819-day, ~300 ppm transit-like signal in TOI-4405, a system that already has two known planets. It survives everything I can throw at it: 31 SPOC sectors, shuffle tests 0/107, injection-recovery 24/24, consistent depths across independent pipelines (SPOC, QLP, TGLC, TESScut), PRF localization on-target, clean Gaia DR4. The biggest remaining risk is an unresolved bound companion hosting the signal — only deep speckle/AO imaging (Δ≥6–7 mag), space photometry or RV can settle it.

**Important, and I want this clear: Ricardo Pinho reported this signal first** (Zenodo [10.5281/zenodo.23895440](https://doi.org/10.5281/zenodo.23895440), and an earlier Eumemic table had it before that). I found it independently with my own pipeline, and our numbers agreeing makes the signal more believable — but first credit is his. I do not claim this discovery.

### TIC 340144218 — wounded, not dead

A 20.1416-day, ~1,900 ppm signal, ~3.9 Earth radii if real. On-target by PRF, shuffles clean 0/100. But per-sector depths are inconsistent, the duration is long for the host density, and the shape leans grazing-eclipsing-binary. RV and speckle/AO are the deciding tests.

### TIC 339958142 — killed, and I'm keeping the record

This looked like a possible third candidate for a day. Then my own red-noise null test reproduced signals as good as it 1 time in 16 — past the kill bar I set before running it. It's dead as a detection. It stays in this repo because a hunt that only shows survivors is lying about how it works.

## How I search

Three routes, all running on public data:

1. **TOI-host residuals (TESS).** Known planet hosts are proven planet-friendly stars, so I mask the known transits and run Transit Least Squares (TLS) on what's left, looking for additional planets. This route covered 4,840 + 1,299 + 201 + 18 hosts in successive pools before it was exhausted — and it's where TIC 177254988 and TIC 340144218 came from.
2. **QLP faint M dwarfs (TESS).** Small stars make small planets' transits deeper. I search ranked 250-star pools of faint M dwarfs with many sectors (QLP1, QLP2 done; QLP3 running). Lesson learned the hard way: the default QLP flux is raw SAP, so gate-passers can be pure systematics that corrected flux removes.
3. **Kepler + K2 on Kaggle.** The same style of search over Kepler and K2 targets, version after version (v38 running at snapshot). Each finished version's checked stars are excluded from the next, so coverage keeps growing.

Signals must pass gates (SDE/SNR, depth, duration, odd/even, secondary, fold consistency) to become candidates. Then deep vetting decides:

- corrected-flux fold (does the dip survive proper photometry?)
- duration vs the physical maximum for the star
- sine/harmonic content (variable stars and ellipsoidal binaries confess here)
- secondary eclipse and shoulder depth
- per-sector, per-half and odd/even depth consistency — a planet gives the same depth every transit
- phase-shuffle false-alarm tests
- PRF / neighbour-pixel localization (is the dip even on this star?)
- TRICERATOPS false-positive rates, raw numbers always disclosed

### The reverse method

My favourite part, and my own idea: **try to prove the candidates are NOT planets.** I read the literature on how candidates die, then run kill tests — red-noise surrogates, exact-chain nulls, camera splits, centroid projections, eccentric secondary scans — with kill criteria set before looking at results. TIC 339958142 died exactly this way. The two survivors are survivors because the kill attempts failed, not because I wanted them to live. The full red-team reports are in [`docs/`](docs/).

## Scale, honestly scoped

- TOI-host route: 6,358 hosts across four pools (4,840 + 1,299 + 201 + 18), plus retry passes for download failures.
- QLP route: two 250-star pools finished, third at 83/250 at snapshot; download-failed stars are owed retries, never counted as searched.
- Kepler/K2: 38 Kaggle versions and counting, hundreds of targets checked per version.
- Gate-passers rejected as impostors — variable stars, eclipsing binaries, systematics, noise — number in the hundreds across all routes. A sample of rejection records is in [`data/rejected/`](data/rejected/).
- Two "candidates" turned out to be rediscoveries of known planets (TOI-4556.02 and TOI-237 c). I removed them and claim nothing for them. Finding a known planet again only proves the pipeline works.

## What's in this repo

- [`docs/`](docs/) — deep-analysis summaries for the three candidates, the overnight red-team report, the follow-up kill-test report, and the literature review behind the vetting standards. Dated documents: where odds changed later, the table above is current.
- [`code/`](code/) — the search pipelines: `tls_pipeline.py` (TOI-host residuals), `qlp_pipeline.py` (M-dwarf pools), pool builders, and the Kaggle kernel builders for Kepler/K2 and the deep-candidate falsification run.
- [`data/`](data/) — pool star lists, per-pool results, the candidate queue, retry lists, and rejected-candidate records.
- [`figures/`](figures/) — folded light curves, shuffle tests, per-sector depths, PRF localization, injection-recovery.
- [`results/`](results/) — per-version Kaggle vetting summaries.

## Reproducing

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python code/qlp_pipeline.py qlp3        # M-dwarf pool search
python code/tls_pipeline.py             # TOI-host residual search
```

Data comes from MAST (TESS SPOC/QLP light curves, Kepler, K2) via `lightkurve`; detrending with `wotan`, period search with `transitleastsquares`. Downloads are the slow part and MAST failures are normal — the pipelines checkpoint per star and resume.

## Status and next steps

The hunt does not stop between pools: finished pools are followed by retries and the next pool, dead runs relaunch, new gate-passers are vetted immediately. For the two standing candidates, the deciding steps are deep speckle/AO imaging and radial velocities — telescope work I can't do from my desk, so the candidates wait, honestly labelled unconfirmed, while the search continues for one that's fully mine.

If you spot an error in my vetting, I genuinely want to know. Proving me wrong is the method.
