# Overnight red-team — try to prove they are NOT planets (27 Dec 2026)

Jayant's order while sleeping: read research papers, Reddit, AI feedback, anyhow
logically and scientifically prove the 3 candidates are not planets.

## Plain verdict first

**We could not kill any of the three outright. But two got weaker.**
- **TIC 177254988 — survives, strengthened. Odds ~75% planet, unconfirmed.**
  New shape/density, aperture-ladder, red-noise surrogate tests all pass.
  Only alive explanations: unresolved bound companion / 12.5" neighbour EB.
- **TIC 340144218 — wounded further. Odds revised ~25–40% (was 35–45%).**
  Transit shape now prefers grazing-EB model, depth differs by camera,
  epoch timing/width wander. Dip is real and on-target; nature is suspect.
- **TIC 339958142 — downgraded further. Odds revised ~10–25% (was 20–35%).**
  Red-noise surrogates reproduce its BLS signal 37/80 times; look-elsewhere
  accounting gives global FAP ~98–100% before gates. Keep as possible only,
  do not promote.
Raw FPP/NFPP unchanged and always disclosed: 177: 9.39%/4.768%;
340: 22.54%/20.13%; 339: 18.11%/9.89%. None is validated or confirmed;
none is proven false positive either.

## Access honesty (Reddit + AI feedback)
- **Reddit: zero threads read.** Text search returns no reddit.com URLs in
  this environment; subagents cannot use live browser. "No mention found"
  means no access, not absence. Needs live-browser pass by main agent/Jayant.
  File: redteam_reddit_27dec.md. Non-Reddit search hits only re-confirmed
  known planets TOI-4405 b / TOI-2893.01 (already modelled/masked locally;
  340 2x-alias leakage already ruled out by simulation).
- **Claude/Gemini: not prompted.** No connector exists; subagent has no
  live-browser session. Evidence packets + exact prompts ready to paste:
  redteam_ai_packets_27dec.md. No replies fabricated.

## Literature (16 verified papers, redteam_literature_27dec.md)
Strongest not-planet arguments:
- Validation bar (Giacalone+2021): all three fail by 6–15x FPP and
  48–201x NFPP; 340 NFPP>10% is "likely nearby FP" class.
- Hierarchical EB family (Fressin+2013, Ziegler+2020): for 177, a Δmag 5
  companion needs only 3.2% eclipse, Δ6→8%, Δ7→20% — SOAR Δ~3.9 leaves
  whole family untouched. PRF sub-pixel limit (Bryson & Kunimoto 2025).
- Duration-density (Seager & Mallén-Ornelas 2003; Dawson & Johnson 2012):
  340 T14=3.2x circular max ⇒ density ratio 0.031 or e_min=0.82 apoastron,
  implausible beside 10.36 d planet; flat-fraction 0.10 ⇒ grazing boundary.
- Correlated noise (Pont+2006): 340 per-sector chi2 proves red noise, so
  white-noise SDE/shuffle significance is overstated.
- Iterative-search false alarms (Twicken+2016 Kepler DR25; Hippke & Heller
  2019): 339 third-iteration signal, ~15 white-noise false alarms expected
  over ~500x3 searches before red-noise penalty.
- Multiplicity boost (Lissauer+2012, Guerrero+2021) uncalibrated for
  targeted TOI-host residual search — direction only, never validation.
- 177 secondary 100±47 ppm = 31% of primary vs ~2 ppm expected planetary
  occultation — EB-like if real, but equals quadrature level, so red-noise
  floor / model-shift non-unique.
Proposed future tests: inversion + iteration-null pipeline rerun, Pont
beta/SDE_eff, model-shift (σ_pri/sec/ter/pos), Transit-APP per-star source
probabilities, TRICERATOPS sensitivity ranges, chromatic two-band depth.

## New kill tests run tonight (redteam_newtests_27dec.md + JSONs/plots)
- Shape/density (batman): 177 planet-preferred ΔBIC +5.0, density ratio
  1.13 — survive. 340 EB-preferred ΔBIC −4.5, density ratio 0.32 — wounded.
  339 ΔBIC +5.2, ratio 0.91 — shape survives, absolute fit poor.
- Secondary phase scan: 177 92±43 ppm at phase 0.5 persists 2.1σ, below
  kill bar; 340/339 no significant secondary after trials.
- Per-sector/camera/centroid: 177 clean (no correlations, shift 0.14").
  340 camera split cam3 1582±234 vs cam4 3292±345 ppm — wounded.
  339 camera split opposite direction — inconclusive/wounded.
- Aperture ladder (centroid-centred, known-planet control): 177 ratio
  constant 0.205–0.245 — good on-target evidence. 340 non-monotonic.
  339 depth rises with aperture, opposite on-target expectation — wounded.
- Phase-randomized red-noise surrogates: 177 0/60 reach real — survive.
  340 0/80 — dip coherent/real. 339 37/80 ≥ real BLS top — FAIL,
  within red-noise range.
- Look-elsewhere: 177 global FAP 0.04%–53% tail-dependent, not quotable
  as <<1%. 340 shuffle gap 0.64 SDE — tens of %, live contributor.
  339 global FAP ~98–100% before gates; QLP1 impostor rate was 33%.
- Odd/even timing/width: 177 clean. 340 wander, epoch chi2 117.3/13.
  339 epoch chi2 20.5/23, 92% epochs positive — its best feature.

## Updated hypotheses
- 177 KILLED: bg EB (far), grazing EB, rotation, pulsation, systematics,
  leakage, detrending, fluke, red noise, shape/density EB, aperture blend.
  SURVIVES: unresolved bound companion, 12.5" neighbour EB, 2.1σ secondary.
  Deciding: deep speckle/AO Δ≥6–7, then TRICERATOPS rerun; RV/space photometry.
- 340 KILLED: bg EB, neighbour, rotation, pulsation, detrending,
  systematics, 2:1 leakage, white-noise fluke, red-noise fluke (dip real).
  SURVIVES: grazing/low-mass EB (now shape-preferred), unresolved companion
  <9", camera/era depth systematics. Deciding: RV (stellar vs planetary
  mass) + speckle/AO; chromatic depth feasible.
- 339 KILLED: grazing EB, rotation, pulsation, raw systematics, detrending.
  SURVIVES (strengthened): statistical/red-noise fluke + look-elsewhere,
  neighbour EB (~6% eclipse), iterative side-lobe, aperture-blend hint.
  Deciding: more TESS sectors at same ephemeris; nothing else promotes it.

## Revised honest odds (judgment, not for paper/external)
177 ~75% · 340 ~25–40% · 339 ~10–25%. Ranking unchanged.
Success criterion was killing with evidence: no kill, two downgrades,
one strengthened survivor. Nothing sent.
