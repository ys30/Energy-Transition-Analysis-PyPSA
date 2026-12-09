# Paper S R2 — 12 independently source-recomputed SOC-horizon correlation intervals

**Completed from authentic original yearwise source values; no new LP solves.** GitHub [source-CI #48387097932](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48387097932), [artifact 16326873275](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48387097932/artifacts/16326873275), original [common-R=1.5 four-state 180+540 source LP run 44919128370](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44919128370). Raw original 60 paired records are `Y2_common_R15_60_siting_effect_pairs.csv`, source summary `Y3_common_R15_four_state_summary.csv`. Script: [paired bootstrap](../scripts/paper_s_r2_soc_correlation_bootstrap.py).

15 original source-weather years per state; for each of the three daily/weekly/annual SOC reset horizons, the annual LP matched county siting effect and input-only physically constrained source-transport matched effect are compared **on identical source-weather years**. Exact original Pearson correlations were recomputed and source-matched against the separately published run summary (tolerance 2e-6). Compute original Spearman rank correlation and percentile 2.5/97.5 bounds of the original Pearson r from **20,000** fixed-seed paired-source-year bootstrap resamples (seed 20261209).

| State | SOC window | Pearson r | Historical source-year bootstrap 95% interval | Spearman rho |
|---|---|---:|---:|---:|
| AZ | 24h daily resets | +0.0194 | [−0.6802, +0.4697] | −0.1429 |
| AZ | 168h weekly resets | +0.9587 | [+0.9204, +0.9843] | +0.9464 |
| AZ | Full-year continuous | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| CO | 24h daily resets | +0.3687 | [−0.1971, +0.8357] | +0.3536 |
| CO | 168h weekly resets | +0.9197 | [+0.7952, +0.9692] | +0.9107 |
| CO | Full-year continuous | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| ID | 24h daily resets | +0.1439 | [−0.3647, +0.5992] | +0.1321 |
| ID | 168h weekly resets | +0.9636 | [+0.9149, +0.9894] | +0.9643 |
| ID | Full-year continuous | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| WY | 24h daily resets | +0.8265 | [+0.4664, +0.9505] | +0.6750 |
| WY | 168h weekly resets | +0.9529 | [+0.8270, +0.9848] | +0.9107 |
| WY | Full-year continuous | +1.0000 | [+1.0000, +1.0000] | +1.0000 |

**Release boundary:** The full-year continuous-horizon annual SOC source-transfer objective is an almost exact linear transformation of the original fixed-energy-price model's avoided-cost objective. This is a *mathematical optimization/accounting identity* and its r≈1 and extremely tight interval **do not independently validate the multi-day source mechanism** or real-world duration value. The weekly association is descriptive co-variation within shared model inputs and horizons. The daily weak association in AZ/CO/ID is relevant negative evidence against assuming that short-duration ramp metrics explain all duration values. The resulting intervals refer only to composition of **15 fixed historical resource years** and assume exchangeability; do not extrapolate to IID climate realizations, 2030 observations, physical source-hour integration accuracy or causal mechanism.

The common-R1.5 data here differ from the earlier four-state *state-specific* R design where Colorado was R=2.0; this report uses **R=1.5 for all four**, so the CO weekly Pearson is 0.9197 rather than the earlier R=2.0 value 0.9546. Do not mix correlation denominators across these two populations.

Numerical manifest includes raw CSV SHA-256, source run/artifact identity, 12 correlations, 60 paired source-year values, 20,000 paired resamples and explicit non-causality flags. This response addresses the **source-available correlation-interval subset** of simulated reviewer Cc.2; it does not produce independent external EIA-930 year-matched validation, nor county smoothing power spectra.
