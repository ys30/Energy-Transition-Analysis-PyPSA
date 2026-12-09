# Paper S R2 — SOURCE-VERIFIED numerical amendment 1: 36-cell paired source-year uncertainty

**Status:** supplemental analysis verified by [CI run 48382974998](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48382974998), archived [artifact 16324878177](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48382974998/artifacts/16324878177). Not a change to the frozen v4 Results section and not independent future-climate inference.

## Data identity / calculation

Original successful [15-year 2,880-LP run 44209543001](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001) provides **540** exact unique matched effect rows: 4 states × 15 historical weather years × 3 renewable nameplate R values × 3 wind shares, with effect defined as **EIA-2025 county operating weight minus original ReEDS potential county weight** at the *same* state/year/R/wind. The reanalysis uses **20,000** fixed-seed (`20261209`) nonparametric bootstrap draws of each stratum's 15 **paired year-level differences** and computes percentile 2.5/97.5 quantiles of the median. The original 540 LP effects were neither changed nor resimulated.

[Reproducible script](../scripts/paper_s_r2_paired_year_bootstrap.py), [triggering workflow](../.github/workflows/paper-s-r2-paired-bootstrap.yml); SHA256 of the 36-row CSV **`9b32a9e855c1b193c5f2e8564dab6bd5178e917b24e8407dcfe0af8b04d6de52`**.

### Four-state common-R=1.5, wind50 result

| State | Median matched geography effect (model USD / added kWh-year) | 95% percentile bootstrap interval (source-year-composition only) | Years with effect above zero |
|---|---:|---:|---:|
| AZ | −0.3409 | [−0.5570, +0.0696] | 6/15 |
| CO | +0.4104 | [−0.1688, +0.6410] | 11/15 |
| ID | +2.3377 | [+1.8069, +2.6604] | 15/15 |
| WY | +2.6365 | [+2.4035, +2.8703] | 15/15 |

**Specific decision:** AZ/CO intervals cross zero while ID/WY intervals do not under this *conditional descriptive* resampling scheme. This supports a *year-composition robustness distinction*, not causal geography effects, independence of weather, 2030 forecast distribution, or financial profitability.

### Colorado penetration R=2.0 continuity — original central design points

| Wind AC fraction | Median year-paired effect (model USD / added kWh-year) | 95% conditional percentile interval | Positive years |
|---|---:|---:|---:|
| 25% | −0.16355 | [−0.24986, +0.00151] | 5/15 |
| 50% | −2.17786 | [−2.65215, −1.68620] | 0/15 |
| 75% | +2.61535 | [+2.51824, +2.75579] | 15/15 |

**Important:** these three cells are drawn from original 25/50/75 3×3 factorial, not the independently solved 40/60% CO-only follow-up. The separate full five-share source-verified panel is [run 48376355761](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48376355761), and its **12/15** midpoint-local-valley result is unchanged. The table above does not supply interval estimates for the 40/60% cells.

## Manuscript-ready cautiously worded text (pending verification of target paper generation)

> We quantified the sensitivity of matched county-weight effects to historical source-year composition by computing 20,000 fixed-seed nonparametric percentile bootstrap resamples of the within-weather-year difference for each of 36 design cells. At R=1.5 and 50% wind, the 15-source-year medians (95% descriptive percentile intervals) in model USD per added storage kWh-year were −0.341 [−0.557, +0.070] in Arizona, +0.410 [−0.169, +0.641] in Colorado, +2.338 [+1.807, +2.660] in Idaho, and +2.637 [+2.404, +2.870] in Wyoming. These are conditional resampling summaries of a fixed set of historical resource years, not confidence intervals incorporating model-form, source-hour physical integration, spatial sampling, time dependence or future climate uncertainty. They therefore do not establish general statistical causation or year-independent performance.

**Limits still blocking the uploaded R2 Major Revision:** mean annual wind/PV CF and equal-energy rescale + matched LPs (Cc.1), properly matched unshuffled Idaho-shuffle baseline (Cc.3), independent external validation/vintage and correlations' uncertainty (remainder Cc.2). This supplemental descriptive interval addresses only the subset of R3's core effect uncertainty request supported by current authentic archived data.
