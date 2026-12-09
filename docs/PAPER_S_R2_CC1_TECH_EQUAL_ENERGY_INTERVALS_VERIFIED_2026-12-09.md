# Paper S second-round R2 — technology-wise equal-energy source-year intervals (VERIFIED)

**Source-verified evidence, not newly optimized LPs.** The original [four-state technology-by-technology energy-equalized source LP study](PAPER_S_CC1_SEPARATE_TECH_120LP_VERIFIED_2026-12-05.md) had **120 new optimal LPs** + previously verified 360-LP controls, [run 47494974271](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271), [artifact 15924645070](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271/artifacts/15924645070).

To address uploaded multi-reviewer Cc.1 and Cc.2, [this new CI #48383540768](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383540768) passed and archived [artifact 16324718871](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383540768/artifacts/16324718871): original 60 state–weather-year counterfactual paired rows, **20,000 percentile bootstrap resamples per state and effect**, fixed seed 20261209, 15 genuine publisher source-weather years per state; exact individual-year identity checked, 20 summary cells, SHA256 `4010b267babf0de372bed4614fe2757f6e64cec95a60037e19c79aae7ce838d2`.

| State | Original Fleet–Potential median | Individually wind/PV annual-energy-matched residual: median [95% descriptive interval] | Annual energy-level residual: median [95% descriptive interval] | Tech-equal positive years |
|---|---:|---:|---:|---:|
| AZ | −0.3409 | −0.5127 [−0.7392, −0.1758] | +0.3519 [+0.2048, +0.4261] | 1/15 |
| CO | +0.4104 | −0.5241 [−0.8573, −0.3986] | +0.8898 [+0.5627, +1.1949] | 0/15 |
| ID | +2.3377 | **+0.3095 [+0.0608, +0.5280]** | +2.0344 [+1.6385, +2.1329] | **14/15** |
| WY | +2.6365 | **+0.7073 [+0.5509, +0.7694]** | +2.0090 [+1.7179, +2.2523] | **15/15** |

**Method limitations and reviewer-response rules:**

1. The separately normalized Fleet wind and PV *annual availability* is matched to the Potential wind and PV annual availability on each real 15-year source-weather-year stratum. **Effective wind/PV capacity is changed**; the experiment does *not* jointly maintain fixed installed nameplate and equal available MWh. This does not uniquely identify actual siting causal mediation.
2. Within a particular source year, the original effect equals the separate-tech-equal residual plus the technology energy-level residual. **The cross-year medians of those components DO NOT algebraically add to the cross-year median total**. Do not create a false percentage “explained” by dividing medians.
3. The residual after per-technology energy matching captures a complex combination of hourly shape, source technical assumptions, and interactions with demand/storage. It is **not** direct identification of multi-day continuity, especially without the matched unshuffled Idaho intervention required by reviewer Cc.3.
4. Descriptive bootstrap intervals assume the 15 fixed historical source-year observations are exchangeable. They are **not** physical MWh input certification, exogenous climate/technology uncertainty confidence intervals, future grid forecast error or an author-agreed causal p-value.
5. The original frozen annual model assumed author-defined source instantaneous-to-hour intervals, same fixed EFS 2030 demand and single-node copperplate dispatch; no actual network, observed market revenues, or internally verified inflation-year currency basis.

## Suggested bounded manuscript paragraph (for a new R2 revised manuscript, **not** silently patched into frozen v4 §3)

> To separate changes in modeled annual resource availability from within-technology hourly profile differences, we reoptimized 120 additional cases across four states and 15 historical source-weather years after separately equating the annual available energy of Fleet-weighted wind and photovoltaic profiles to the Potential-weighted alternatives. At R=1.5 and 50% wind, the 15-year median Fleet-minus-Potential model value contrasts fell from +2.338 to +0.309 [descriptive source-year bootstrap interval +0.061 to +0.528] USD per added storage kWh-year in Idaho, and from +2.637 to +0.707 [+0.551 to +0.769] in Wyoming. The residual remained positive in 14 and 15 of the 15 original source years, respectively. This source-conditional rescaling changes effective renewable capacity, and the residual cannot be uniquely attributed to multi-day chronology; matched no-shuffle intervention and observations on comparable geography are needed for that inference.

Original source details: [code](../src/energy_transition/paper_s_cc1_individual_tech_energy_match_120lp.py), [new CI code](../scripts/paper_s_r2_cc1_separate_energy_bootstrap.py), [new workflow](../.github/workflows/paper-s-r2-cc1-tech-energy-bootstrap.yml). Audit applies only to frozen original real original source-weather-year 60 pairs; no 120 Idaho chronological permutations are treated as independent years.
