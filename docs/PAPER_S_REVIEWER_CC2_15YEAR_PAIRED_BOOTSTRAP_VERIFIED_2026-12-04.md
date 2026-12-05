# Paper S — Reviewer Cc.2 paired 15-year uncertainty (verified 2026-12-04)

## Frozen source and execution authority

Successful GitHub Actions [47180105934](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47180105934), official artifact **15786331831**, named `paper-s-Cc2-15year-paired-bootstrap-intervals`. Sourced from verified fixed 2030-demand 15-year ReEDS experiment run **43651682920** and its original `paper_s_all15_120_siting_comparisons.csv`. The script [paper_s_reviewer_c2_uncertainty.py](../src/energy_transition/paper_s_reviewer_c2_uncertainty.py) exactly filters baseline trapezoid-only data into four state×15 weather-year paired cohorts; 10,000 paired source-weather-year percentile bootstrap replications per state, random seed **20261203**.

All values are illustrative model USD/(additional battery storage kWh-year), except percentage columns. State-year bootstrap resamples both county-weighting outcomes **together**, not independently.

| State | Paired effect median | Descriptive percentile 95% interval | Positive source years /15 | Scheme-median ratio change (%) | Descriptive 95% interval (%) |
|---|---:|---|---:|---:|---|
| AZ | -0.340861 | [-0.595612, +0.169151] | 6 | +2.805812 | [-4.956570, +3.377536] |
| CO | +0.410384 | [-0.168801, +0.640985] | 11 | +5.783459 | [-3.795315, +11.922026] |
| ID | +2.337690 | [+1.806916, +2.660434] | 15 | +66.986667 | [+40.026644, +86.370488] |
| WY | +2.636534 | [+2.403476, +2.870342] | 15 | +76.463790 | [+68.605130, +110.850585] |

**Crucial definitions:** The paired median `median_y(V_EIA,y-V_Potential,y)` is not in general equal to `median_y(V_EIA,y)-median_y(V_Potential,y)`. Percentages are based on the latter ratio (a different descriptive estimand) and are recomputed within each paired bootstrap sample.

**Interpretation limit:** These are **descriptive between-source-year resampling intervals**. The 15 selected historical resource years are serially/weather-regime dependent and are not a probability sample of future 2030 climates. These intervals cannot establish independent climate or field-deployment causal uncertainty. The original two siting schemes differ in **annual mean CF and year energy** as well as chronology; the pending Cc.1 equal-energy LP comparison is required before claiming that the model value differences arise predominantly from temporal alignment.

## Proposed English Results insertion (draft)

> Repeating the fixed-demand, 50%-wind, R=1.5 paired comparison with 10,000 paired weather-year bootstrap draws gave a median operating-fleet-minus-potential siting effect of 2.338 (descriptive 95% percentile interval 1.807–2.660) model USD per additional battery kWh-year in Idaho, and 2.637 (2.403–2.870) in Wyoming. The corresponding intervals included zero in Arizona, -0.341 (-0.596 to 0.169), and Colorado, 0.410 (-0.169 to 0.641). These intervals describe variation under resampling the 15 selected resource years and should not be read as uncertainty bands for independent future climate realizations or measured storage revenues.

## Caution for reviewer reply

This resolves the *paired-median interval* component of Cc.2 but **does not** yet resolve the n=15 Pearson 0.92–0.96 correlation intervals, autocorrelation-sensitive IPCO weekly-block CI, 2023-vintage EIA weights or second balancing authority. Do not close reviewer T11/T10 wholly or claim p-values solely from intervals crossing zero.

## Reproducibility

Official run artifact contains:
- `paper_s_Cc2_4states_paired_uncertainty.csv`;
- `paper_s_Cc2_40000_boot_draws.csv.gz`;
- `paper_s_Cc2_manifest.json`.

All reported rows above were read from successful source job log, including its explicit validation gates `PAPER_S_Cc2_SOURCE_PAIRED_BOOTSTRAP_PASS` and `PAPER_S_Cc2_BOOTSTRAP_4STATE_15YEAR_PASS`.
