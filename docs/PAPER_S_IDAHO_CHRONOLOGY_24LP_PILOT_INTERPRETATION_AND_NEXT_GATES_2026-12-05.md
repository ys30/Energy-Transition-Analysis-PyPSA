# Paper S — Idaho chronology intervention: verified 24-LP pilot and next admission gates

Date: 2026-12-05
Status: **PILOT VERIFIED / MECHANISM NOT ESTABLISHED**
Branch: `paper-s-reeds2022-hourly-join-gates`
Workflow: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47571115886
Artifact: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47571115886/artifacts/15955595859
Head SHA (successful run): `62e28bb18cec25af59875cd8ef09202c721f876a`

## 1. What actually passed

- GitHub Actions job `idaho-three-year-pilot` concluded **success**.
- The job downloaded authenticated ReEDS wind/PV resource and demand data, used the validated EIA county-share input, and independently solved 24 source-backed LPs.
- The on-run assertions required `status == PAPER_S_IDAHO_CHRONOLOGY_PILOT_24_LP_PASS`, `LPs == 24`, six paired contrasts, six seed-audit records, weather years exactly `{2010, 2011, 2012}`, and interventions exactly `{week_blocks, month_stratified_days}`.
- An artifact named `paper-s-idaho-chronology-24LP-pilot-checkpoint` was uploaded (ID 15955595859).
- The prior run 47557272440 failed at a chronology-exception test contract (expected string `contiguous` versus actual `Invalid model-hour calendar chronology`), not because the LPs were infeasible. This run clears that engineering blocker.

## 2. Source-verified paired pilot contrasts

Treatment effect is *Fleet minus Potential*, after **separate annual energy matching for wind and PV**. Units: USD / (additional storage kWh · year). The outcomes are **modeled marginal operating-value ceilings**, not battery revenues, realized capacity values, capital economics or field-estimated causal effects.

| Weather source year | Intervention | Potential value | Fleet matched-energy value | Fleet − Potential |
|---|---|---:|---:|---:|
| 2010 | month_stratified_days | 3.338653 | 3.554823 | +0.216170 |
| 2010 | week_blocks | 5.062574 | 4.833744 | −0.228829 |
| 2011 | month_stratified_days | 3.264762 | 4.053765 | +0.789003 |
| 2011 | week_blocks | 4.391727 | 4.706549 | +0.314822 |
| 2012 | month_stratified_days | 4.061313 | 4.360226 | +0.298914 |
| 2012 | week_blocks | 5.317833 | 5.396574 | +0.078740 |

These six comparisons show that matched renewable annual *available* energy does not guarantee identical modeled storage operating value. Five effects are positive and one is negative; the sign is not invariant to the intervention. This pilot does not demonstrate a stable statewide causal effect of geography, does not identify which chronological features drive it, and does not supply an uncertainty interval.

## 3. Required next experiment (pre-registered before interpretation)

**Estimand**: paired Fleet − Potential change in the 4→8 h incremental operating-value ceiling, conditional on the same demand source, renewable AC nameplate, mix, storage power, RTE, firm marginal cost and weather year.

1. Freeze the source hashes, code SHA, treatment/benchmark mapping, leap-day/day-365 handling, source time convention and no-wrap rules in the manifest.
2. Repeat each weather-year × intervention stratum for **at least 20 fixed, enumerated random seeds**, with identical permutation seed in the Fleet/Potential pair. The planned first sweep covers 3 weather years × 2 interventions × 20 seeds; budget LP counts from the exact scenario code before dispatch, not from the six-contrast pilot alone.
3. For each pair record `weather_year, mode, seed, fleet_or_potential, renewable_annual_available_MWh_by_technology, objective, value_4h, value_8h, delta_value, hourly_energy_balance_max_abs, solver_status` and source hashes. Abort result admission if any source validation, annual-energy tolerance, chronology no-wrap, or LP conservation check fails.
4. Report stratum-level **paired mean, median, min/max, and seed percentile interval**; quantify the sensitivity to `week_blocks` versus `month_stratified_days`. A permutation seed is *not* an independent weather-year realization.
5. Calculate weather-year-level effects first, then present an across-year descriptive distribution. Three years cannot support strong climatological generalization; do **not** use the number of randomized permutations as the number of independent weather years in a confidence interval.
6. Use an additional **unpermuted chronology** anchor and, when feasible, an intervention which preserves observed month-total demand/wind/PV cross-correlation more closely. Keep an explicit cross-correlation / run-length diagnostic to distinguish chronological structure from changed alignment.
7. Check whether annual available-energy matching also changes renewable dispatch/curtailment. Do **not** equate matched *available* energy with matched *delivered* energy.
8. Keep original geography-only, separately matched wind/PV energy, and temporally permuted tests as distinct estimands. Do not pool them or mix their numerical thresholds.
9. Retain the source physical-hour limitations: publisher instantaneous CF versus hour-ending projected demand, interpolated leap-day hours and truncated December coverage. Permutation validity is not an independent physical-time validation.

## 4. Manuscript-ready cautious text

> In a source-authenticated three-weather-year Idaho pilot, we solved 24 LPs under two constrained chronology interventions after separately matching wind and photovoltaic annual available energy between county-resource-potential and observed-fleet-geography representations. Six paired marginal storage operating-value contrasts ranged from −0.229 to +0.789 USD per additional kWh-year; five were positive. The sign changed for the 2010 week-block intervention. The results establish a reproducible model sensitivity to resource spatiotemporal representation under these controls, but do not identify a robust causal mechanism or extrapolate to operational fleets. Seed-repeated paired uncertainty and wider source-year replication are required.

## 5. Reporting gates

- **Pass now**: authenticated inputs, code-executed 24-LP pilot, 6 paired contrasts, uploaded checkpoint.
- **Not passed**: repeated-seed paired uncertainty, robust chronology mechanism, additional weather-year replication, independent validation of instantaneous source-CF versus hour-integrated demand, calibrated installed 2030 fleet, transmission/network adequacy.
- **Publication posture**: Draft PR #2 stays Draft. Report the pilot as a *sensitivity/diagnostic*, not a decisive mechanism or causal estimate. Do not replace the earlier frozen Paper S analysis with this pilot without explicitly tracking the different estimands.
