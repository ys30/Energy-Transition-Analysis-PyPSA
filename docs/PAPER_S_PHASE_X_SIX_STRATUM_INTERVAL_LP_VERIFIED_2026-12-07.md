# Paper S Phase X — verified six-stratum replicate-zero interval-assumption LP sensitivity

Date: 2026-12-07. Status: **VERIFIED**, six prespecified fixed-seed year/mode strata, **24 frozen-case LP reproductions + 24 new hypothetical LP solves**. **Not** a source-verified physical hourly-energy correction.

## Complete provenance and CI gates

1. Immutable 480 source-LP results: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
2. Original ReEDS county wind/PV, 2030 EFS load, EIA county spatial weights, and 120 original permutation SHA256 pairs reauthenticated; 12 selected 8760-hour rep0 arm input vectors archived by https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47871027437 — **success**.
3. Phase X six stratum × Potential/Fleet × 4h/8h source LP reproduction **and** matched hypothetical interval sensitivity: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47877983952 — **success**.
4. Exact six-paired CSV, 24-case LP CSV, explicit non-admission manifest: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47877983952/artifacts/16086809837
5. Complete repository CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47877984012 — **success**.
6. Prespecified design and limited inference: [PAPER_S_PHASE_X_SIX_STRATUM_REPLICATE_ZERO_INTERVAL_PREANALYSIS_2026-12-07.md](PAPER_S_PHASE_X_SIX_STRATUM_REPLICATE_ZERO_INTERVAL_PREANALYSIS_2026-12-07.md).

**Every original case** was re-solved with original cost coefficients, 4h/8h storage, original source load/renewable profiles and compared against its uniquely matched 480-case row for annual storage charge, discharge, firm generation and terminal SOC (all within 1e-5 MWh), illustrative variable-cost objective (within 0.1 USD) and capacity (within 1e-7 MWh). Any discrepancy would have failed the entire sensitivity job. This does not create 24 independent new weather years; only three source years (2010–2012) are observed.

## Source-time hypothesis

Original input assumes hourly instantaneous renewable generation sample can be used for a 1-h model energy interval. The alternative takes a **hypothetical linear average between two consecutive instantaneous values ONLY within each source-anchored, permutation-reordered 24h block**, preserving each block's first source sample so as not to interpolate across artificial joins. This alternative changes renewable annual mass and intraday timing. It **does not** provide an independently validated physical integral of real within-hour wind/PV production.

Publisher exact v1 temporal contracts and MD5 provenance are documented at [PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md](PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md). Both original and candidate interpretations remain *model assumptions*, not a truth/measurement contrast.

## Results — six paired Fleet−Potential marginal storage value effects

USD per added kWh-year (illustrative fixed operating-cost model); each source year × permutation mode uses **replicate=0 only**, with the original frozen `seed_for`.

| Weather year | Chronology mode | Frozen-reproduced point-held value | Within-block linear-assumption value | Alternative − baseline | Direction retained |
|---|---|---:|---:|---:|---|
| 2010 | month_stratified_days | +0.216170 | +0.258554 | +0.042384 | Yes, positive |
| 2010 | week_blocks | **−0.228829** | **−0.156502** | +0.072327 | Yes, negative |
| 2011 | month_stratified_days | +0.789003 | +0.769361 | −0.019642 | Yes, positive |
| 2011 | week_blocks | +0.314822 | +0.353006 | +0.038185 | Yes, positive |
| 2012 | month_stratified_days | +0.298914 | +0.263711 | −0.035202 | Yes, positive |
| 2012 | week_blocks | +0.078740 | +0.104603 | +0.025863 | Yes, positive |

Six of six paired comparisons preserve sign; five are positive under each assumption and **one (2010 week_blocks replicate 0) is negative under both**. Thus **6/6 sign retention is NOT 6/6 Fleet dominance**. The within-case contrast shift ranges from approximately −0.0352 to +0.0723 USD/kWh-year and is nonmonotone. The frozen original 2010 week_blocks **stratum mean** over 20 seeds was previously positive (~+0.1651); that is not contradicted by one negative replicate 0. Do not conflate fixed-seed and stratum-average effects.

Baseline source LPs are 24 already existing cases (reproduced); the additional 24 interpolation LP solutions are new **conditional analyses** and are not part of the frozen 480-case summary. No inferential p-values or climate confidence intervals are estimated for six deterministic seeds.

## Interpretation for Results and Discussion

1. **Preselected limited sign robustness:** The source-point-to-hour integration modeling hypothesis altered marginal storage-value magnitudes, but no sign reversal occurred across the six selected year/mode/replicate-0 paired comparisons.
2. **Effect heterogeneity remains:** The negative 2010 week-block replicate makes a blanket 'Fleet always benefits more' claim false even for original frozen model runs.
3. **Zero physical admission:** ReEDS wind/PV CFs are publisher-defined instantaneous hourly-point samples while EFS demands are hour-ending MWh/h; original point-hold and hypothetical blockwise linear interpolation are both unvalidated interval-energy approximations, especially after artificial chronology shuffles.
4. **Noncausal, cross-vintage scenario assumptions:** Historical weather (2010–2012) × fixed future 2030 demand × 2025 fleet-weight geography and common randomization do not establish observed Idaho grid operation, market pricing, or a climate-change causal mechanism.
5. **Next sensitivity:** Evaluate matched all-20-seed data within each of six strata, or a more careful, independent, physically validated interval-integrated wind/PV source before generalized physical interpretation; register tests of sign stability, case-wise conditional sensitivity and heterogeneity before scaling.

## Manuscript-ready Results paragraph

> To assess whether the modeled siting-weight contrast was sensitive to temporal interpretation of the original wind and solar capacity-factor samples, we applied a hypothetical within-block linear point-to-interval approximation to one prespecified frozen randomization seed in each of six source-weather-year × chronology-mode strata. We first reproduced all 24 original 4-h/8-h storage LP solutions with source-year and permutation identities independently verified against the frozen archive; only then did we solve 24 corresponding alternative-profile LP cases. The Fleet-minus-Potential marginal 4-to-8-h storage-value contrast retained its original sign in all six paired settings. Five cases remained positive under both assumptions, whereas the 2010 week-block realization was negative under both (−0.229 versus −0.157 illustrative USD/kWh-year). The alternative-minus-original contrast shift ranged from −0.035 to +0.072 USD/kWh-year. These findings indicate bounded sign stability for six fixed randomization realizations, not a universal Fleet advantage or ensemble-level robustness. The interpolated source profiles are hypothetical models of hour-ending energy, not independently verified physical interval-generation measurements.

## Release decision

**Paper S remains Draft PR #2.** The full 120 seed-paired ensemble has not been reoptimized under the alternative interval assumption, and a publisher-admitted true hourly integral of wind/PV power has not been obtained. Do not promote these conditional modeling conclusions to observed operation or independently corrected physically integrated generation.
