# Paper S Phase IX — four-case frozen-source LP interval-assumption sensitivity: verified

Date: 2026-12-07. **VERIFIED model sensitivity only; physical hour-integrated renewable generation remains unverified.**

## Verified and unmodified evidence
- Frozen 480 source-authenticated LP scenarios: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Four 8760-hour original-source LP reconstructions and frozen annual admission: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748
- Prospective protocol: [PAPER_S_FOUR_CASE_LP_INTERVAL_ASSUMPTION_PREANALYSIS_2026-12-07.md](PAPER_S_FOUR_CASE_LP_INTERVAL_ASSUMPTION_PREANALYSIS_2026-12-07.md)
- **Completed four-case sensitivity (success):** https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47857489067
- **Saved manifest and four-row results:** https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47857489067/artifacts/16076557106
- **Full repository CI (success):** https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47857488390

The program first independently re-solved each of the four original Idaho LP scenarios, **refusing to proceed** unless annual charging, discharging, firm generation, terminal SOC and objective matched the uniquely keyed immutable frozen record. It then reoptimized four hypothetical point-to-interval variants using the same battery MW, duration, round-trip efficiency, projected 2030 demand and original illustrative cost coefficients. No original 480 LP records were changed.

## Exact study design

Publisher source weather year **2011**, **month_stratified_days** permutation, replicate **0**, seed **20261316**, Idaho state, Potential and Fleet (separately wind/PV annual-energy matched) weights, 4h and 8h storage. The original capacity-factor input treats hourly instantaneous generation values as the corresponding modeled hour's MWh (the *point-held* proxy). The alternative averages adjacent point values **within each original source-anchored 24-hour block only**, leaving the first point of each synthetic block unchanged; **synthetic permutation block boundaries are never interpolated**. This is explicitly not a source-validated physical hourly integral.

## Verified optimized storage-value results

All reported marginal values are illustrative USD per added kWh-year from the modeled 4h→8h objective reduction.

| Arm or contrast | Frozen-reproduced original point-held | Hypothetical within-block interpolation | Absolute change | Relative change |
|---|---:|---:|---:|---:|
| Potential | 3.2647624255 | 3.0717623700 | −0.1930000556 | −5.91% |
| Fleet | 4.0537654994 | 3.8411234340 | −0.2126420654 | −5.25% |
| Fleet − Potential | **+0.7890030739** | **+0.7693610640** | **−0.0196420099** | **−2.49%** |

**Sign retained**: Fleet remains higher than Potential by +0.769361 illustrative USD/kWh-year under this single synthetic interpolation rule, for this preselected 2011 weather year/permutation seed. Neither the magnitude nor the sign is yet established to persist for all 120 paired seeds and six strata.

### Four independently reoptimized LP cases

| Geography | Storage | Original annual discharge MWh | Alternative annual discharge MWh | Alternative minus original MWh | Alternative minus original variable objective, USD | Alternative minus original available energy MWh |
|---|---|---:|---:|---:|---:|---:|
| Potential | 4h | 666271.745870 | 630632.769401 | −35638.976470 | about −1,684,044 | −5605.626149 |
| Potential | 8h | 867467.026084 | 819934.167242 | −47532.858842 | about −679,672 | −5605.626149 |
| Fleet | 4h | 651699.330344 | 620640.230158 | −31059.100186 | about −2,219,440 | −5809.042350 |
| Fleet | 8h | 901517.963147 | 857354.515886 | −44163.447261 | about −1,112,851 | −5809.042350 |

These are model-relative annual totals under two different profiles. The alternative's smaller annual available renewable total and simultaneous cost decrease can coexist because *the temporal alignment of renewable generation and load changed*; a decline in annual renewable total does not by itself determine optimized firm-dispatch expense. The four input variations must not be labeled as new meteorological replications.

## Interpretation and scientific boundaries

1. **Local sign robustness, not population robustness:** This single selected 2011 stratum seed retains a positive Fleet−Potential 4h→8h value contrast under within-block interpolation. Relative effect decreased by 2.49%; absolute modeled marginal value fell by 5–6% for the two arms.
2. **No physical admission:** Original ReEDS v1 wind/PV CF samples are publisher-described as instantaneous on the hour, whereas EFS load is hour-ending MWh/h. Matching timestamps does not authenticate energy integrals. Both point-held and trapezoidal interpretations are **model assumptions**. Interpolating a randomized 24-hour join is specially unsupported and was deliberately excluded here.
3. **No broader causal inference:** Fixed 2011 weather, projected EFS 2030 load and 2025 fleet-weight geography remain cross-vintage hypothetical Idaho inputs, not synchronized real grid operations. This experiment neither validates 2010–2012 climates as independent 20-seed meteorology nor estimates external electricity-market prices.
4. **No substitution into frozen baseline:** The four new optimization results form a separate sensitivity branch. Original 480 optimization outputs and the previously verified 120 contrasts stay immutable.
5. **Next falsification:** Extend to a prespecified balanced selection over the six source-year × chronology-mode strata, pairing exactly the same fixed seeds and arms. Track sign retention, within-stratum heterogeneity and source boundary artifacts. A result from a single fixed seed cannot by itself support a claims-wide robustness statement.

## Manuscript-ready English text

> We evaluated the sensitivity of an individual source-verified Idaho simulation to the temporal interpretation of hourly wind and photovoltaic capacity-factor samples. For a preselected 2011 weather-year realization under within-month day permutations, we first reproduced the four original cost-optimal 4-h and 8-h storage solutions for two matched geography-weight arms and verified the reproduced annual energy and cost against the immutable 480-case archive. We then replaced the original instantaneous-point-as-hourly-energy approximation with a hypothetical linear interpolation restricted to within each permuted 24-hour block, and reoptimized the four cases. The modeled marginal storage value declined from 3.265 to 3.072 USD per additional kWh-year under Potential geography and from 4.054 to 3.841 under Fleet geography, whereas the Fleet−Potential contrast remained positive (0.789 versus 0.769 USD per additional kWh-year). Thus, the sign was stable for this selected model realization, despite approximately 5–6% shifts in absolute value. These results characterize sensitivity to a nonvalidated source integration assumption; they neither certify true renewable hour-energy integrals nor establish sensitivity bounds over the complete 120-pair ensemble.

**Release decision: maintain Paper S Draft PR #2. Publisher-approved hour-integrated wind/PV production remains unavailable in the admitted evidence chain.**
