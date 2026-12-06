# Paper S — verified 480-LP dispatch accounting audit and mechanism boundary

Status: VERIFIED POSTPROCESSING; **NOT INDEPENDENT MECHANISM IDENTIFICATION**.
Run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47604122583
Artifact: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47604122583/artifacts/15967993585
CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47604122435
Source 480 LPs: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093

## Confirmed observations

Data are 120 paired geography contrasts across weather years 2010–2012, two chronology permutation modes, 20 seeds each. Each geographic contrast compares the 4→8h extension at fixed storage power. The postprocessor checks 480 LP outcomes, source balance and objective reproduction; it solves no new LP.

| Weather source year | Reorder | Mean Fleet − Potential value (USD/kWh-year) | Mean additional firm-generation change Fleet − Potential (MWh) | Mean additional curtailment change (MWh) | Mean additional charging change (MWh) | Mean additional discharging change (MWh) |
|---|---|---:|---:|---:|---:|---:|
| 2010 | month_stratified_days | 0.288117 | -17,755.599681 | -19,728.444090 | +19,728.444090 | +17,755.599681 |
| 2010 | week_blocks | 0.165074 | -10,172.898033 | -11,303.220037 | +11,303.220037 | +10,172.898033 |
| 2011 | month_stratified_days | 0.660778 | -40,721.342111 | -45,245.935679 | +45,245.935679 | +40,721.342111 |
| 2011 | week_blocks | 0.137514 | -8,474.478923 | -9,416.087693 | +9,416.087693 | +8,474.478923 |
| 2012 | month_stratified_days | 0.189382 | -11,670.887707 | -12,967.653007 | +12,967.653007 | +11,670.887707 |
| 2012 | week_blocks | -0.008678 | +534.799453 | +594.221615 | -594.221615 | -534.799453 |

## Why correlations of +/-1 are NOT independent mechanism evidence

The LP has a fixed 2030 load and per-hour generation accounting:

- Renewable availability: `r + charge + unused = available`.
- Demand balance: `r + discharge + firm = demand`.
- Charge/discharge are coupled by fixed round-trip efficiency; 4h and 8h solutions use the same technology and demand.
- Operating objective: `C = 5 * (r + charge) + 90 * firm` (USD when hourly energy in MWh).

For a 4→8h change within an arm with *unchanged renewable availability*, `Δ(r + charge) = -Δunused`. Hence `ΔC = -5 Δunused + 90 Δfirm`. For the Fleet−Potential **difference of duration changes**, `δC = -5 δunused + 90 δfirm`. Load balance additionally implies `δr + δdischarge + δfirm = 0`, and renewable balance `δr + δcharge + δunused = 0`.

With fixed round-trip efficiency and zero beginning/ending SOC, **annual** `δdischarge = RTE * δcharge` follows from SOC balance. The two annual conservation identities imply `δfirm = (1 - RTE) * δcharge + δunused` and `δrenewable_direct = -δcharge - δunused`. They **do not, by themselves, force** `δunused = -δcharge` or `δfirm = -RTE * δcharge` in every LP. Those further equalities are approximately observed in this artifact (the displayed six group means indicate nearly unchanged renewable-direct utilization in the *difference of duration changes*), and must be checked numerically across all 120 individual pairs before being asserted as exact. Consequently perfect correlations reflect the model's objective/accounting structure **and the specific observed dispatch pattern**; they are not independent evidence of a causal chronology mechanism. **DO NOT** count four accounting-coupled dispatch variables as independent replications.

Numerically, the 2011 within-month permutation mean adds about 45,246 MWh more charging and 40,721 MWh more discharging in the Fleet arm relative to Potential for the storage extension. They are approximately related by 0.90 RTE. The 2012 week-block contrast reverses sign. These figures are *valid accounting descriptions*, not sufficient to identify why the external chronology matters.

## Next independent mechanism test (must come from inputs, not dispatch identities)

Before solving further LPs, calculate on **the exact load and permuted source-available-power arrays** for every weather year × mode × seed × geography arm:

1. Pearson correlation of renewable available MW with load, plus lagged +/-24h cross-correlation (define overlapping support; never wrap a year cyclically for this statistic).
2. Net load `demand − available` distribution, its positive-deficit duration, P95/P99 of hourly upward net-load ramps and 24h differences.
3. Longest consecutive runs of `available < 0.2 * demand` and `available < 0.5 * demand`; pre-register the thresholds and calculate run lengths on the original unpermuted chronology as controls.
4. Cross-year distinction: three weather years are independent weather source profiles; seeds are intervention replicates conditional on each year, not independent meteorological years.
5. Replay the exact frozen permutation hashes, seed formula, source hashes and wind/PV per-technology annual available-energy matching. Do not join artifacts purely by row order.
6. Compare these *upstream* diagnostics to the operating value within each stratum, with scatterplots and paired seed summaries; avoid p-values treating 120 permuted runs as independent climatic samples.

Only after the input diagnostics are source-authenticated and reviewed should the manuscript claim anything beyond a chronology-conditioned operating-value sensitivity. Source instantaneous CF vs hour-integrated physical energy and 2025 geography vs 2030 demand remain unresolved scientific admission gates.

## Manuscript recommendation

The verified postprocessing can support the sentence: "The geography-conditioned differences in the incremental storage operating-value ceiling were reflected in dispatch-accounting changes, with the 2011 within-month intervention exhibiting an additional 40.7 GWh reduction in modeled firm supply and a corresponding 45.2 GWh increase in storage charging in the Fleet minus Potential duration-extension contrast. Because annual available-energy and dispatch balances algebraically couple the resulting terms to the cost objective, these figures provide consistency checks rather than independent evidence identifying the chronological mechanism."

Retain Draft PR #2. Do not merge on this accounting check alone.
