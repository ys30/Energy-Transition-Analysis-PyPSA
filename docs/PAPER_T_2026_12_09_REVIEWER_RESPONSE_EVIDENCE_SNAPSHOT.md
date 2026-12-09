# Paper T — reviewer response evidence snapshot (2026-12-09)

**Study**: *Annual Agreement, Hourly Disagreement*. This document is an **evidence-level reply draft** against the December 8 simulated four-reviewer major-revision assessment; it is neither a verified final manuscript revision nor an actual editor response.

## R1 / T1 — nonzero-lag detection and conditional mixed-lag control
The new pinned-reference T1 CI [run 48361179681](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48361179681) **completed SUCCESS**. Script `src/energy_transition/paper_t_t1_injection_validation.py` downloads the pre-existing authenticated Ruggles/EIA-930 released BA demand pair for **IPCO, AZPS, BPAT**; for each BA it takes 8,760 consecutive genuine observed-demand values from the 2019 release, and applies **synthetic, known-truth** transformations to create the comparison target.

- Nonwrapping candidate scan: integer -12 to +12 hours, evaluated on a **fixed common 8,736-source-hour interior** for all lags.
- Single-lag injected cases: 0, ±2, ±3 h × three additive noise levels (0, 0.25%, 1% of BA mean), **45/45 recovered**; 0-h control **0/9 false-positive**.
- Two-lag *conditioned* mixture: pre-specified +2/+3-hour pair, true first-component weight **0.65**, estimated with constrained least squares, tolerance ±0.05. **9/9 weight recoveries** across three BAs and three noise levels.
- Exact-noise-free controls: **18/18** recovered. Two published release filenames / SHA256 records per BA are captured in the run artifact `paper-t-review-t1-real-ba-injection` (artifact 16312476483).
- **Scope:** These are **constructed perturbations on real independent demand curves**. They do not establish that the BA release pair naturally contains a real offset, nor blind joint recovery of two unknown component lags. The 54 cases are **not 54 independent datasets** or independently timed replications. The EFS 2020 physical clock remains unresolved. This fixes the specific absence of a positive nonzero injection experiment, not every transfer-generalization limitation.

Suggested Results sentence: “On three external hourly demand reference series, a controlled 54-case perturbation benchmark recovered all 45 injected single offsets and nine pre-specified two-offset mixing weights within the fixed tolerance; none of nine zero-offset controls produced a false shifted-lag classification. These positive controls assess detection under known perturbations, not naturally occurring market timestamp errors.”

## R2 / T4 — monthly lag stability
Original-source run [48361737420](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48361737420) executed the T3/T4 data analysis and printed its manifest before its **separate downstream T2 test failed**. T4 generated **360/360 monthly best-lag agreements** with the ten non-Idaho state's assumed -2/-3 global source-index alignment across all 30 state-year cases. Uses the *same 8,736 interior source ordinals* across all candidate lags, stratified by the month labels **of the publisher's fixed 2012 ReEDS source calendar**, not a reconstructed physical time zone or actual planning-year civil-month calendar. The workflow's final result is currently FAIL, so treat this as **source-backed intermediate output pending a clean rerun and exact CSV review**. Neither monthly agreement nor the source label certifies source-to-UTC physical correspondence.

## R2 / T3 — rounding support violations
The same logged output reports **30/30 non-Idaho state-year cases with at least one residual |error| >0.5 MW** on the common-support global lag. Therefore the *strict* null that all errors are solely independent nearest-integer rounding of a common, exactly aligned pre-rounded source cannot hold on its stated support. The conditional core-only KS statistic (computed after dropping |error|>0.5 MW) is descriptive only; no unqualified claim of iid uniformity or proof of solely-rounding differences. Distinguish “typical error near ~0.25 MW” from “all differences due only to rounding”; check original source version, two-stage rounding, floating point changes, or independent corrections without claiming any particular mechanism identified.

Suggested Discussion sentence: “The low non-Idaho residual scale is *consistent with* a large rounding-related component, but every state–year also has at least one residual outside the single-rounding ±0.5 MW support; this falsifies an exact rounding-only identity and leaves additional processing or revision effects unresolved.”

## R2 / T2 — Idaho conditional weight uncertainty
The initial six-stratum original-source block bootstrap workflow **failed at its synthetic oracle** from an ill-scaled four-lag SLSQP problem; the solver code has been modified to normalize the small quadratic and use feasible multistart [commit 4e46686a](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/commit/4e46686a4d91353eb1111e6cf3210a861552d080). A clean run for 2030/2040/2050 × day/week 200 resamples is **pending**. **Do not claim numerical 95% CIs before passing source-backed artifact.** The planned coefficients are fit weights, not observed sub-state shares, and the three planning scenarios share model lineage.

## R3/R4 language & structure insertions still required in PRIVATE manuscript
1. Compress Idaho mechanism to a single illustrative exception paragraph in the main text; keep sector-subsector reconstruction and unverified source-code speculations in SI, explicitly flagged hypotheses.
2. Replace source-forensic jargon with “hourly release provenance audit,” define `source ordinal`, and show sign convention: `k=-2` in the original EFS-versus-ReEDS objective corresponds to `EFS[h]` compared with `ReEDS[h+2]`; reverse-oriented inverse fit is a separate equation.
3. Compare MAE scan with cross-correlation, dynamic time warping and release diff tools without claiming to invent these estimators. Present novelty as **multi-evidence / fail-closed source admission**, conditional on external documentation.
4. Explain the passport's `READY_FOR_INDEPENDENT_SOURCE_REVIEW` is **not authorization** of physical-hour joins. Include JSON Schema and two contrasting examples.
5. Keep new Jones et al. (2026, *Scientific Data*, DOI 10.1038/s41597-026-08915-4) citation bounded to public EST/8,784 time-axis disclosure. Sup3rLoad is **not** a proven same-scenario release of EFS2020 or ReEDS2022; downloading its ~18GB resource not required for this constrained response.
6. Publisher license identity, exact environment lock, DOI/archive availability, and coauthor declarations remain separate release gates. No private full manuscript has been edited through this public repository.

## Current admission
- **T1 actual source-backed known-perturbation exercise:** PASS (but must be presented as limited perturbation control).
- **T3/T4 output:** computed; full workflow pending clean pass; interpretations narrowly stated.
- **T2 intervals:** BLOCK pending clean run.
- **Full revised manuscript:** not in public repository; no submission claim.

## R3 / T9 — executable passport schema and non-authorizing READY control

Schema: [`schemas/paper_t_temporal_passport.schema.json`](../schemas/paper_t_temporal_passport.schema.json). It describes the **exact six keys** accepted by `src/energy_transition/temporal_join_admission_policy.py`; each gate requires a boolean `passed` and a nonempty narrative `basis`. This is **shape validation, not independent verification** of any publisher claim.

Illustrative positive control: [`examples/paper_t_ready_demo.json`](../examples/paper_t_ready_demo.json) is explicitly a **fictional synthetic pair**, not an actual EIA-930/NASA physical-clock join. `assess()` returns `READY_FOR_INDEPENDENT_SOURCE_REVIEW`, `physical_hour_join_admitted: false`, and `independent_evidence_verification_performed: false` even when all six user-declared booleans are true. The actual EFS2020/ReEDS2022 `DEFAULT_PASSPORT` retains `BLOCK_PHYSICAL_JOIN`. Unit test [`tests/test_paper_t_review_t9_schema.py`](../tests/test_paper_t_review_t9_schema.py) checks both paths.

**Reviewer-response wording:** “We now release a machine-readable schema and two deliberately contrasting screening examples. The positive example illustrates the interface's all-gates-complete branch only. Because gate evidence is self-declared, a READY decision explicitly does not authorize an hourly physical join. Authenticating publisher source documents remains an external review step.”

**Remaining caveat:** This synthetic READY test does **not** satisfy a request for an independently documented real EIA-930/NASA joined case; it is an honest interface smoke test. Do not assert that the external positive physical-join demonstration exists.
