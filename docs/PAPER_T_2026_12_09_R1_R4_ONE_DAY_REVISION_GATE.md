# Paper T — constrained revision gate (2026-12-09)

**Target**: *Annual Agreement, Hourly Disagreement* (Environmental Data Science Methods Paper simulated major-revision review, dated 2026-12-08). This is **Paper T**, not Paper S; the complete manuscript is private, and this public repository does not contain that full text. This note records planned evidence and code, not completed journal revision.

## Reviewer priorities

| ID | Required acceptance | Current state |
|---|---|---|
| T1 | Independent observed BA hourly source, injected nonzero known lag and two-lag mixture, seed/noise/false positive, empirical recovery table | IMPLEMENTED script and deterministic tests in this PR; SOURCE-BACKED RUN PENDING |
| T2 | Idaho weights: day/week block bootstrap CIs for two-lag mixture plus four-lag simplex; compare p14 only as external proxy | BLOCKED until exact 2030/2040/2050 hourly archives are mounted; **do not** invent intervals |
| T3 | State-year rounding residual goodness-of-fit with tail mass >0.5 MW, competing mechanisms and multiple-test reporting | BLOCKED until source-paired hourly residuals available |
| T4 | Monthly 25-lag common-support scans, check DST-style phase transitions | BLOCKED until source-paired hourly archives available |
| T5 | Explain MAE lag estimator is not new: compare cross-correlation, DTW and version diffs; protocol contribution is evidence-limited abstention | TEXT-READY; private manuscript insertion pending |
| T6 | More than one BA/site for downstream proxy; no empirical grid claim | DEFER if data not available; clearly call a limitation |
| T7/T8 | Shorten Idaho main-text; move sector/subsector detail and mismatched current-code hypotheses to SI | PRIVATE MANUSCRIPT EDIT PENDING |
| T9 | JSON schema and separate READY_FOR_INDEPENDENT_SOURCE_REVIEW worked example; self-attested true never grants physical join | PENDING |
| T10 | Check archive rights and fully pinned environment | OWNER/PUBLISHER PERMISSION PENDING; no inferred license |
| T11/T12 | Standardize source ordinal / time label, clarify k sign, simplify abstract, table and split figure | PRIVATE MANUSCRIPT EDIT PENDING |

## T1 constrained run

```bash
python -m energy_transition.paper_t_t1_injection_validation --outdir artifacts/paper_t_t1
python -m pytest -q tests/test_paper_t_t1_injection_validation.py
```

Three reference BAs: IPCO, AZPS, BPAT. Authenticated independent Ruggles EIA-930 cleaned 2019/2020 release pair, with source manifest, real input checksum and first contiguous 8,760 hour values per BA. Artificially injected known lag target: 0, -3, -2, +2, +3 hours; noise 0, 0.25%, 1% of BA mean. Fixed common nonwrapping interior of 8,736 hourly observations for all candidate lags. Plus three *prespecified* lag (2,3) 65%/35% mixtures per BA. Total 18 experiments/BA = **54** for all three. The mixture *does not* demonstrate unsupervised discovery of an unknown pair.

Outputs: `injected_lag_validation.csv` and `injection_manifest.json`. Report recoveries *only* from executed source-backed CSV; tests based on artificial sinusoidal examples are software checks and not observational results. Matched-support lag estimator is not claimed novel and injected source clock does not certify EFS2020 physical UTC chronology.

## Reference and revision positioning

- Jones et al. 2026, Scientific Data, DOI 10.1038/s41597-026-08915-4, is relevant explicit EST time-clock provenance, but **Sup3rLoad is not independently proved an identical ReEDS 2022 scenario**. Do not download ~18GB for this constrained revision, and do not treat cross-product differences as version revisions.
- Alfalah 2026 arXiv:2610.25389 remains a non-peer-reviewed preprint on point-in-time leakage; Coombes et al. 2026 ESSD discussion preprint concerns timezone handling in demand records; distinguish publication status.
- Proposed novelty: multi-evidence release consistency assessment plus conservative BLOCK under missing clock provenance, **not** claiming first invention of time lag MAE, DTW or timestamps.
- Document + scripts cannot themselves authenticate publisher clocks, geographic mechanisms or permissions.

## Release rule

Do not present current PR as final manuscript nor claim T1–T3 complete until (a) real-source artifact exists and its results were inspected, (b) block bootstrap and distribution checks reproduced or limitations transparently declared, (c) full private manuscript edited, (d) CI passed and (e) declarations/licenses checked. A simulated major-revision assessment is not a real journal resubmission or acceptance.
