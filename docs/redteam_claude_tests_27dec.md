# Claude + Gemini kill tests — 27 Dec 2026 (overnight, Jayant sleeping)

Standing order: prove they are NOT planets. Pre-registered kill criteria per test.
Nothing sent/posted.

## Plain verdict first

- **TIC 177254988 — NOT killed, mildly strengthened. Odds ~75–80%** (was ~75%;
  Gemini 50–65% too harsh). Gaia DR4 clean; Pinho Zenodo record exists and
  includes the 3.6008 d signal — **novelty/priority dead** (public before us,
  Eumemic table earlier still), planet case strengthened by concordance.
  Raw FPP 9.39% / NFPP 4.768% always disclose. Unconfirmed/unvalidated.
- **TIC 340144218 — NOT killed outright, wounded. Odds ~20–35%** (was 25–40%;
  Gemini 5–15% too harsh, direction right). Camera-gap wound largely evaporates
  under discovery pipeline; drop-top fragility criterion met. Raw FPP 22.54% /
  NFPP 20.13% always disclose. Unconfirmed/unvalidated.
- **TIC 339958142 — KILLED as a detection. Odds ~5% (3–10%)** (was 10–25%;
  Gemini 1–5% wins). Null test: 1/16 red-noise surrogates (6.3%) produced an
  equal/better passing signal, meeting the ≥5% pre-registered kill line;
  any-pass rate 3/16 (18.8%). Raw FPP 18.11% / NFPP 9.89%. Do not promote.

## 1. TIC 340144218 per-camera reanalysis + Gemini tests
Files: claude_340_camera.py/.json/.png
- One common pipeline (PDCSAP, known masked, wotan biweight, median fold depth).
  Primary 1.0 d window (= discovery): cam3 1667±294 vs cam4 1731±424 ppm,
  gap 0.12σ formal / 0.07σ epoch-bootstrap. Combined 1681±244 ppm.
  Overnight 1582 vs 3292 reproduced only at 2.0 d window, sector-wmean,
  formal errors (3.27σ; bootstrap 0.86σ). Driven by s87/s67 inflating under
  longer window. Depth instability real; camera effect not established.
- 1405 ppm mystery resolved: hardcoded quoted depth, not a combined fold.
  Overnight combined was 2120±194 ppm, between cameras as required.
- CROWDSAP: cam3 0.909 vs cam4 0.907 — explains nothing. Gemini hypothesis dead.
- TPF diff maps: candidate target amp cam3 33.9±9.8 vs cam4 116.3±12.6 ppm,
  control amps agree (147 vs 140). Driven by s94 (ratio 2.13 vs expected
  ~0.27); other cam4 sectors 0.30–0.37. Peak-pixel offsets also present in
  control — not a clean kill. Wound = s94/epoch-45 dominance.
- Epoch audit: 12/14 positive, 9/14 >1σ, 6/14 >2σ; epoch χ²=38.8/13.
  Top-3 epochs carry 62% of ΣSNR² (< Gemini 70% bar).
- Drop-top: drop 2 → TLS SNR 6.03; drop 3 → 4.87. **Criterion (c) SNR<7.1 MET**,
  caveat: dropping 2/14 from SNR 7.26 expected ~6.7 even if real; fall is
  larger than expected, consistent with anomalously deep top epochs.
- Density definitions resolved: 0.32 (batman aR ratio cubed, T14 0.277 d) vs
  0.031 (trapezoid T14 0.655 d, (1/3.2)³) — same definition, different width
  estimators; profile likelihood flat. At 1.0 d, EB ΔBIC flips to +4.5
  planet-preferred. Broad-wing shape persists; model winner not robust.
- Host audit: TIC R=0.964, M=0.96, ρ=1.071 ρ☉, plx 1.901 mas, RUWE 1.071.
  Density does not rescue circular duration (T14_max 0.210 d).
- Orbit crossing: Gemini arithmetic correct. e_cross>0.358. Batman width →
  e=0.344, no crossing (2% clearance); trapezoid width → e=0.82, deep
  crossing, absurd. Decisive only under trapezoid+eccentric interpretation;
  jitter/red noise also broaden folds. Wound, not kill.
Scorecard: (a) camera gap FAIL to kill, (b) no-dip camera FAIL to kill,
(c) drop-top MET. Odds 20–35%. Deciding: RV + speckle/AO.

## 2. TIC 177254988 Gaia DR4 + Zenodo + Gemini tests
Files: claude_177_gaia_zenodo.py/.json, claude_177_gemini_tests.py/.json/.png
- DR4 verified real/queryable (released 2 Dec 2026, TAP live, 120 tables).
  Prior RUWE 0.95 confirmed DR3. Target DR4 RUWE 0.993, excess noise 0,
  no NSS solutions, RV 52.32±0.69 km/s no variability, EB classifier
  prob ~2e-5. Neighbour DR4 RUWE 1.082, NON_VARIABLE, no EB row.
  New 26.6″ G=21.03 source, negligible formal NFPP driver.
  Bound companion Δ5–8 still not excluded; speckle/AO Δ≥6–7 deciding.
  Epoch time series not retrieved (no TAP table / 503s) — no-evidence, not nulls.
- Zenodo 10.5281/zenodo.23895440: direct Zenodo fetch 403, not retried;
  exact title/date/file list unverified from Zenodo itself. Existence/content
  verified via author's public repo + search: Ricardo Pinho combined
  candidate note, includes TOI-4405 3.6008 d "STRONG CANDIDATE"
  P=3.600797±0.000018 d, depth 326±37 ppm, hold-out 357±75 ppm,
  FPP 0.0138/NFPP 0 with imaging+neighbours cleared, secondary phase-0.5
  19±37 ppm. Their gate: CREDIT-NEEDED, Eumemic table earlier (SNR 9.51).
  **Any novelty/priority claim by us is dead.** Same photons, independent
  pipeline — concordance strengthens planet, not independent confirmation.
- Gemini T1 centroid projection: INCONCLUSIVE. Stacked projection toward
  neighbour +11.28±4.97″ formal (2.27σ), but known planet b shows same
  +9.38±3.22″ offset; candidate−b 0.3σ; random-phase null std 11.5″,
  18% ≥ observed. Estimator has ~10″ northward systematic floor; neither
  wounds at calibrated >2σ nor exonerates. Pinho PSF-scene localisation
  (3.8±3.1″, neighbour Δχ²=44.5) is better and favours on-target.
  Flag: proper scene-model rerun needed before any external claim.
- Gemini T2 depth vs neighbour flux fraction: PASS (weak power).
  r=−0.13, p=0.49; CROWDSAP r=+0.009. Expected modulation below power.
- Gemini T3 eccentric secondary scan: PASS vs criterion. Max 99±41 ppm
  phase 0.32, trials-corrected p=0.26. Phase 0.5: 94±41 ppm formal 2.27σ,
  calibrated ~1.6σ; Pinho 19±37 ppm. Loose thread remains.
Odds ~75–80%. Gemini 50–65% too harsh; centroid concern real but estimator-limited.

## 3. TIC 339958142 exact-chain null + Gemini tests
Files: claude_339_null.py/.jsonl/.json/.png, claude_339_gemini_tests.py/.json/.png
- Exact chain infeasible (~7.6 h/20 surrogates); ran 30-min bin +
  oversampling 1, everything else identical, deviation disclosed.
  Calibration: reduced chain on real data recovers iter0/iter1 failing as
  in queue, but candidate vanishes at iter2 (top 23.71 d) — real reduced
  chain produces no passing signal. Pipeline actually KSPSAP, not raw SAP.
- IAAFT surrogates preserve PSD/red noise (RMS/MAD/autocorr matched);
  conservative null (signal power stays in PSD).
- 16/20 surrogates (checkpointed, resumable): equal/better pass+SDE≥12.278
  **1/16 = 6.3%** (95% CI 0.7–25.7%) — **kill criterion ≥5% MET**.
  Any-pass 3/16 = 18.8%. Surrogate max SDE median ~12.8 > candidate 12.28.
- Gemini split-half frozen: half1 852±602 (1.42σ), half2 1287±335 (3.85σ),
  consistent (0.63σ diff). Criterion triggered (half1<2σ) but expected
  ~1.9σ even if real (cadence era). Weak-positive alone.
- Gemini exterior pixels: inconclusive/wound. No significant exterior dip
  (controls frac 0.245); aperture ladder rises 862→1934→575 ppm, large errors.
Odds ~5% (3–10%). Gemini wins. Deciding: more sectors same ephemeris only.

## Revised odds (judgment, not for paper/external)
177 ~75–80% · 340 ~20–35% · 339 ~5% (3–10%, killed as detection).
Ranking unchanged. Success criterion was killing with evidence:
one kill (339), one wound (340), one strengthened survivor with novelty dead (177).
