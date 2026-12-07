> **SUPERSEDED 2026-12-07:** Final 120-pair cross-shard reconciliation has now passed. For accepted results and manuscript prose see [PAPER_S_PHASE_XI_FULL_120_INTERVAL_SENSITIVITY_VERIFIED_2026-12-07.md](PAPER_S_PHASE_XI_FULL_120_INTERVAL_SENSITIVITY_VERIFIED_2026-12-07.md), run [47904861122](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122), and artifact [16097561897](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897). The provisional account below records the historical before-recovery state only.

# Paper S Phase XI — six independently successful LP shards, provisional cross-shard synthesis

Date: 2026-12-07. **STATUS: ALL SIX SHARDS SUCCESS; 120-PAIR FINAL AGGREGATION NOT YET GREEN.** This report cites directly the separate shard job logs and artifacts; do not label the all-pairs consolidation verified until its own job passes.

## Verified computations

Original 480 Idaho LP baseline (immutable): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093.
Authenticated 240-arm replay: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891692714 — **success**.
Six independently solved shards of 80 conditional assumed-interval LPs each: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963349 — **all six success**, with six archived per-case CSV, 20-pair CSV, and fail-closed manifest artifacts.
Full CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963342 — **success**.
The same workflow's final combine job failed **before analysis** because a redundant historical frozen-artifact ZIP download returned HTTP 503 ("Egress is over the account limit"). The six shard results remain complete and successful, but **the recovered independent all-120 source-pair comparison has not yet succeeded**. Recovered combine code independently reconstructs original 120 contrasts from the 480 frozen-case summaries already embedded within the successful shard artifacts, avoiding the historical download.

## Results from six independently successful 20-pair manifest logs

All values are illustrative **model USD/kWh-year**, Fleet-minus-Potential 4h-to-8h incremental storage value. Each row includes 20 deterministic chronology-shuffle seeds applied to a *single fixed source-weather year*, not 20 independent climates.

| Source weather year | Mode | Baseline mean | Conditional interpolation mean | Shift | Sign retained | Sign flipped | Baseline positive | Alternative positive |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2010 | month_stratified_days | +0.2881171696 | +0.2977301236 | +0.0096129540 | 20/20 | 0 | 20 | 20 |
| 2010 | week_blocks | +0.1650739283 | +0.1927177908 | +0.0276438626 | 19/20 | 1 | 17 | 18 |
| 2011 | month_stratified_days | +0.6607784611 | +0.6511567262 | −0.0096217349 | 20/20 | 0 | 20 | 20 |
| 2011 | week_blocks | +0.1375139632 | +0.1559677046 | +0.0184537414 | 19/20 | 1 | 15 | 16 |
| 2012 | month_stratified_days | +0.1893815581 | +0.2203264086 | +0.0309448505 | 20/20 | 0 | 18 | 18 |
| 2012 | week_blocks | −0.0086781020 | +0.0307520565 | +0.0394301585 | 16/20 | 4 | 7 | 11 |

Descriptive sums of the **six verified stratum manifest counts**: 114/120 (95%) sign retained, 6/120 (5%) sign flipped; original Fleet advantage positive in 97/120, alternative positive in 103/120. Overall unweighted-20-seed stratum mean goes from approximately +0.238698 to +0.258108 model USD/kWh-year. This total is a simple aggregation of six successfully printed stratum values, **not** an independently accepted completed final manifest.

**Crucial heterogeneity:** the 2012 week-block stratum's *mean* reverses sign from −0.008678 to +0.030752 model USD/kWh-year; four of its twenty individual seeds flip sign. This is compatible with the 2012 week-block replicate-0 observation retaining positive sign in Phase X. A 6/6 fixed-replicate-0 sign retention does not guarantee 120/120 sensitivity invariance.

## Inference and admission

Both alternatives are conditional model source integrations: original publisher wind/PV CFs are instantaneous on the hour, while EFS demand is hour-ending MWh/h. No source-certified physical interval integration is available. The within-block linear approximation changes resource timing/quantity and preserves synthetic 24-hour permutation joins, but is **not a validated measurement of physical interval energy**.

No causal weather-change attribution or observed electricity-market effect. There are only 3 actual source weather years, and 120 shuffled fixed-model repetitions must not be treated as independent years or used to manufacture climate-confidence intervals. Paper S PR #2 stays Draft.

## Manuscript-safe preliminary text

> Across 120 previously frozen matched chronology-shuffle realizations spanning six source-year by permutation-mode strata, six independent LP sensitivity workloads each completed 80 alternative source-integration LPs. The archived per-stratum job manifests show unchanged Fleet-minus-Potential marginal storage-value sign for 114 of 120 paired realizations, with six sign changes; four of the six sign changes occurred in the 2012 weekly-block stratum, whose mean contrast shifted from −0.0087 to +0.0308 illustrative USD/kWh-year. The result shows that local sign persistence at one fixed seed cannot establish unconditional model sensitivity across all chronological permutations. The final all-120 summary reconciliation remained blocked by a historical-artifact download-limit error at the time these per-shard results were recorded. In addition, the alternative input is a hypothetical within-block interpolation of instantaneous capacity-factor samples rather than an independently verified hour-energy measurement.

**Completion gate:** all six successful shard artifacts must be re-read and all 480 original-case baseline objectives independently recombined into 120 exact original-pair contrasts and matched with the alternative pair rows to <=1e-8, yielding an accepted summary CSV and manifest. Until then this is a *verified-shard, preliminary-synthesis* report.
