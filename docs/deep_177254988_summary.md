# TIC 177254988 (TOI-4405) deeper analysis — 26/27 Dec 2026 night

**Verdict first: candidate survives every kill attempt we can run on current data, but remains UNCONFIRMED/UNVALIDATED. Raw TRICERATOPS FPP 9.39% / NFPP 4.768% always disclose (constrained ≤30″: 5.04% / 0.00126%). Biggest remaining risk: an unresolved bound companion (Δ≈5–8 mag, inside SOAR speckle limit) hosting the signal — only deep speckle/AO Δ≥6–7 or space photometry/RV kills it.**

Candidate: P=3.600819±0.000033 d, T0=2038.7758 BTJD, duration 1.73 h, folded depth ~282–354 ppm depending on method, 31 SPOC sectors. Scripts: `deep_177254988_inject.py`, `deep_177254988_tess_spoc.py`, `deep_177254988_neighbour.py`, Kaggle self-contained `deep_177254988_kaggle.py` (same seed/plan/recipes, downloads in-kernel, no local paths). JSON: `deep_177254988_inject.json`, `deep_177254988_tess_spoc.json`, `deep_177254988_neighbour.json`. Plot: `deep_177254988_inject.png`.

## 1. Matched-SNR injection (the named missing test) — DONE, 24 injections

Into real 31-sector SPOC residual (b + .02 + candidate masked, wotan biweight 1.0 d, 30-min bins, 414,203 unbinned / 28,638 binned, baseline 2010 d). Trapezoid duration 1.73 h, periods 2.8–4.6 d avoiding rational multiples of known/candidate/3.1315 d residual, seed 20261226. TLS narrow grid 2.0–6.0 d, same recipe (R=0.687, M=0.68, ±20%, u=[0.35,0.20], oversampling 2). Candidate measured on identical grid for apples-to-apples SDE. Full-grid anchor: control only (665 s/run; candidate full-grid SDE 19.61 already known from discovery).

Exact reference numbers (Kaggle compare 1:1):
- Control (no injection): narrow top P=4.922920 d, SDE=7.9836, SNR=5.3214; full grid top same period, SDE=8.1793, SNR=5.3532.
- Candidate itself: narrow top P=3.600817 d, **SDE=18.8814, SNR=7.2930**, folded depth 353.8 ppm, folded SNR 8.15, n_in=8685.
- 282 ppm injections (n=12): **recovered as top peak 12/12**; SDE median 13.26, range 7.88–15.15; **0/12 reach candidate SDE 18.88**; SNR median 6.27; folded depth median 270.3 ppm; folded SNR median 6.35.
- 366 ppm injections (n=12): **recovered top 12/12**; SDE median 18.41, range 9.59–24.93; 5/12 (41.7%) ≥ candidate SDE; SNR median 7.32; folded depth median 344.9 ppm; folded SNR median 7.73.

Reading: pipeline sensitivity at candidate SNR is real (24/24 top-peak recovery, control top SDE only 7.98). Candidate SDE 18.88 sits **above the entire 282 ppm injection distribution** and near the median of 366 ppm injections — consistent with true depth closer to joint-fit 366 ppm than folded 282 ppm, or a somewhat lucky noise draw. It does **not** look like a marginal threshold fluke: a 282 ppm signal typically gives SDE ~13, candidate is stronger. Caveat: injections not present during detrending (recovery slightly optimistic); narrow-grid SDE ≠ full-grid 19.61, but control shows scales are close (7.98 vs 8.18).

## 2. Multiplicity boost — estimate only, NOT validation

Already audited in `multiplicity_literature_audit.md` (23 Dec); not redone. Guerrero et al. 2021 B≈20 (B≈54 for Rp<6 R⊕), Lissauer et al. 2012 Kepler ~25× (2 candidates) / ~50–100× (≥3). **Selection mismatch is decisive:** candidate found by targeted residual search of TOI hosts, multiplicity was a search condition, so no calibrated factor transfers. Illustrative odds-consistent values only: raw FPP/NFPP 9.39%/4.768% → B=10: 1.03%/0.521%; B=20: 0.52%/0.262%; B=54: 0.19%/0.097% (fails NFPP<0.1% again with 3-run means). Constrained variant + boost stacks two unproven assumptions — do not headline. TRICERATOPS/VESPA have no built-in multiplicity handling that fixes this; boost is external prior arithmetic. Direction helps, number does not validate.

## 3. Neighbour (12.51″, Gaia 5261102081654051328, G=19.80) light curve

- TGLC/QLP neighbour-specific LC: **blocked tonight** — lightkurve MAST search hung >4 min and 240 s timeout with no output (proxy/MAST), astroquery region query timed out 240 s. Neighbour is G=19.8, likely below TGLC source list anyway; not proven.
- Local SPOC TPF extraction instead (31 sectors, 1 corrupt S69 TPF skipped): neighbour-centred 3×3 aperture median flux = 0.993× SPOC aperture (sub-pixel separation, essentially same pixels). Folded candidate depth: target aperture **309.4±39.2 ppm**, neighbour 3×3 **304.3±42.8 ppm**, neighbour single pixel **345.2±85.4 ppm**. No enhancement toward neighbour, but apertures overlap almost completely — this bounds, does not separate. Consistent with PRF (target 45.7 ppm, 3.96σ, cannot separate 12.5″ neighbour). If on neighbour, eclipse would be ~13% deep on a G=19.8 star; nothing in pixel data supports that, nothing excludes it cleanly either.

## 4. TESS-SPOC HLSP — available, consistent

33 rows in MAST, 32 sectors with LCs (1,3–11,13,27–31,33–39,61–69; none ≥87 yet). Downloaded via astroquery dataURL (lightkurve search hangs, direct MAST works). Same detrend/fold recipe:
- All 32 sectors, 133,178 pts: b 993.7±64.7, .02 365.8±32.2, **candidate 346.8±56.1 ppm (SNR 6.18)**.
- Early 11 sectors (not in SPOC-31 main, 30-min FFI): candidate **312.1±83.9 ppm (3.72σ)** — independent early data, consistent.
- Overlap 21 sectors: candidate 349.4±63.0 ppm.
Consistency across another pipeline + early sectors, not validation (same photons in overlap).

## 5. Falsification / red-team — try to prove it is NOT a planet

Pre-registered kill criteria stated before verdicts. New quick checks tonight on detrended cache (505,905 pts): primary 318.5±48.3 ppm; secondary (phase 0.5) 100.0±47.1 ppm (2.1σ — flagged, see EB rows); quadratures 40.7±47.2 / 107.4±48.4 ppm; odd 346.1±69.9 vs even 297.8±66.7 ppm; sine amps P 2.9, P/2 8.2, P/3 4.7, 2P 6.9, 3P 7.4 ppm (all ≪ depth).

| Hypothesis | Decisive test | Kill criterion (candidate dies if…) | Result | Verdict |
|---|---|---|---|---|
| Background EB diluted (far neighbours 37–71″) | PRF localisation + neighbour-pixel folds | Dip amplitude peaks on a neighbour / far pixels show dip | PRF target 45.7 ppm 3.96σ, 0/1000 random positions/phases reach it, far neighbours ≈0; neighbour-pixel top-5 NFPP drivers −0.03…+0.06 | **Hypothesis KILLED** for resolved far neighbours (NFPP drivers retired on evidence, raw NFPP still disclosed) |
| Background EB on 12.5″ neighbour (G19.8) | Neighbour aperture/pixel fold; PRF separation | Depth strongly enhanced toward neighbour | 304±43 (3×3) / 345±85 (pixel) vs 309±39 target; no enhancement, but sub-pixel, apertures 99.3% same flux | **SURVIVES** (untestable separation with TESS pixels; ~13% eclipse needed) |
| Bound unresolved companion EB/planet (Δ5–8, <0.3″) | SOAR speckle contrast; Gaia RUWE | Companion detected, or contrast deep enough to exclude | SOAR Δ≈3.8–3.95 mag only, no companion seen; RUWE 0.95 clean; Δ5–8 companion still allowed | **SURVIVES — biggest remaining risk.** Kill with deep speckle/AO Δ≥6–7 |
| Grazing EB on target itself | Secondary eclipse, odd/even, V-shape/b, ellipsoidal | Secondary ≳100 ppm at >3σ, odd/even mismatch, b→1 V-shape | Secondary 100±47 ppm (2.1σ, below kill bar, but nonzero — watch); odd/even consistent; fit b=0.65±0.12, Rp=1.38±0.09 R⊕, not grazing-V; sine P/2 amp 8.2 ppm | **KILLED** as grazing EB (secondary 2.1σ is the one loose thread; planet occultation should be ≪10 ppm, so if secondary firms up >3σ with more data, reopen) |
| Rotation/spots harmonic | Sine amps at P, P/2, P/3; GLS; sector/era coherence | Sinusoid amp comparable to depth, phase/amplitude drift | Sine amps ≤8.2 ppm vs ~320 ppm depth; GLS no detection at P; 27/31 sectors positive, halves/eras recover same P | **KILLED** |
| Pulsation | GLS periodogram, sine fit | Coherent pulsation mode at/near P | GLS power ~4.9e-5, FAP≈1 at candidate; sine amp 2.9 ppm | **KILLED** |
| TESS systematics alias (13.7 d orbit, momentum dumps, sector length) | Period ratios; per-sector/camera coherence; pipeline independence | P at rational multiple of 13.7/27.4 d, or signal in one sector/camera only | P/13.7=0.263, 13.7/P=3.805 (not rational); 27/31 sectors, multiple cameras/eras; seen in SPOC/QLP/TGLC/TESScut/TESS-SPOC/TARS | **KILLED** |
| Known-planet leakage/alias (b 5.9214 d, .02 1.0929 d) | Rational-multiple check; mask-and-search; residual GLS | P = m/n × known P within ~0.5%, or vanishes when knowns modelled jointly | Ratios 1.644 (b/P) and 3.295 (P/.02); nearest rational 3/5×b is 1.35% away; joint fit keeps candidate 366 ppm; masking all 3 leaves nothing at 3.60 d in GLS | **KILLED** |
| Neighbour variable in aperture (non-EB) | Sine/phase-curve, neighbour pixel | Variable-star signature localised off-target | No sinusoid; neighbour pixel not enhanced (see above) | **KILLED** for resolved neighbours; 12.5″ neighbour same caveat as EB row |
| Detrending artifact | Raw vs detrended, window variation, pipeline independence, injection through recipe | Signal only after one detrend choice | Robust across SAP/detrend windows/halves (15 Dec); TESS-SPOC/QLP/TGLC independent detrends agree 312–374 ppm; injections recovered 24/24 | **KILLED** |
| Statistical fluke / look-elsewhere | Block shuffles, control TLS, matched injections | Shuffles/control reach candidate SDE | Shuffle 0/107 reach 19.61 (max 13.96); control residual top SDE 7.98; candidate SDE above all 12× 282 ppm injections | **KILLED** as pure noise fluke at stated depth (look-elsewhere across 4,840 hosts is in FPP/odds, not zero) |

**Alive after red-team:** (1) unresolved bound companion hosting EB/planet signal; (2) 12.5″ neighbour EB (~13% eclipse) — same family, localisation-limited; (3) secondary-eclipse 2.1σ thread to watch. Everything else killed. Observations that kill the survivors: deep speckle/AO Δ≥6–7 mag (bound companion), high-resolution imaging/photometric centroiding at <12″ or RV/space transit photometry (neighbour + on-target proof), more sectors to firm/refute secondary.

## 6. Honest odds

Previously quoted ~70–75% planet (judgment). Tonight's work nudges **up slightly, not decisively**: matched injections show SDE stronger than 282 ppm signals typically produce; TESS-SPOC early-sector consistency adds independent-data support; red-team kills 8/11 hypotheses cleanly. Against: raw FPP 9.39%/NFPP 4.768% unchanged, bound-companion scenario untouched, secondary 2.1σ. **Updated honest odds: ~75% planet, ~25% false positive (mostly bound-companion/neighbour blend).** Raise to >90% only with deep speckle Δ≥6–7 + TRICERATOPS rerun, or space photometry/RV. Lower sharply if secondary exceeds 3σ, imaging finds Δ5–8 companion, or RV shows stellar-mass motion. Single biggest remaining risk: unresolved bound companion.

## Kaggle reproducibility

`deep_177254988_kaggle.py` is self-contained: astroquery downloads (SPOC LC, TESS-SPOC LC, SPOC TP), same seed 20261226 injection plan, same recipes, prints exact numbers, writes `deep_177254988_kaggle_results.json`. Deps to pip-install in kernel: transitleastsquares, wotan, astroquery. Expected 1:1 anchors: control SDE 7.9836, candidate SDE 18.8814 / SNR 7.2930, injection recovery 12/12 + 12/12, TESS-SPOC candidate 346.8±56.1 ppm, neighbour depths 309.4/304.3/345.2 ppm. Small deviations possible if MAST serves reprocessed files or sector set differs (local SPOC cache = 31 sectors; Kaggle SPOC query may return extra sectors — check n_unbinned=414,203 / binned=28,638 anchor).
