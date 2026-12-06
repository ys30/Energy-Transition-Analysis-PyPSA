# Paper S: Idaho 120-pair input chronology diagnostics — source-verified results

Date: 2026-12-05 (Mountain Time)
Status: **VERIFIED input-only diagnostic; observational/mechanistic claim not established.**

- CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47607135998 (SUCCESS)
- Source replay / independent input diagnostics: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47607136122 (SUCCESS)
- Archived 240 arm-features / 120 paired features / six summaries: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47607136122/artifacts/15971101567
- Frozen optimization source: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093 (480 successful LPs)
- Diagnostic run head commit: `dbbd37baa6a1eaa2885269f79064fd6ec31e1e79`

## Scope and validation

Authentic publisher ReEDS2022 wind/PV county-class available-resource shapes for source years 2010, 2011, and 2012, EIA-860 2025 observed county siting weights, and fixed hypothetical EFS 2030 Idaho load. Input-source authentication and fixed demand/resource clock checks passed. Exactly 120 permutation hashes were reconstructed and matched against the frozen 480-LP run; no new LP was solved. For each of the six weather-year × permutation strata, 20 deterministic seeds were paired with potential/fleet weight arms, giving 240 input arm rows and 120 geography contrasts.

**Interpretation caution:** the history-year weather shapes, 2025 observed geographic shares and 2030 projected demand come from different vintages; publisher instantaneous CF still lacks independent hourly integral physical validation. This is not an empirical 2010–2012 load-weather model.

## Verified group means

Difference is Fleet − Potential; positive operational value means the Fleet weight variant has greater modeled marginal operating value for a 4→8 h storage extension. All structural values below are differences of input diagnostics averaged over the 20 matched seeds. Source logs report further metrics for each group; raw arm and pair CSVs provide the unrounded data.

| Weather source year | Permutation mode | Mean operating-value contrast (USD/kWh-year) | Load/available correlation difference | P95 hourly upward net-load ramp difference (MW) | P99 hourly upward net-load ramp difference (MW) | P95 24h upward net-load change difference (MW) | Longest low-availability run at 50% demand difference (hours) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2010 | month_stratified_days | +0.288117 | -0.014497 | +58.761227 | +44.795824 | +128.324277 | -18.70 |
| 2010 | week_blocks | +0.165074 | -0.010904 | +63.964376 | +54.557270 | +224.227464 | -19.30 |
| 2011 | month_stratified_days | +0.660778 | -0.006764 | +55.047087 | +66.057636 | +141.232179 | -4.75 |
| 2011 | week_blocks | +0.137514 | -0.009395 | +51.634001 | +73.249218 | +168.730699 | -16.25 |
| 2012 | month_stratified_days | +0.189382 | -0.015717 | +32.189628 | +94.837660 | +144.344731 | -23.85 |
| 2012 | week_blocks | -0.008678 | -0.016063 | +28.758515 | +82.972575 | +146.266595 | -30.00 |

The paired difference in mean net load is effectively 0 for all six groups, as expected with annual available energy matched to fixed load; this is a design consequence, not independent evidence.

## Main findings / disconfirming contrasts

1. **Simple upward net-load ramp magnitude is insufficient as a universal explanation.** Every stratum has higher Fleet P95 upward hourly ramp, but the 2012 week-block Fleet − Potential value is slightly negative. Larger ramps do not mechanically translate into higher incremental 4→8 h storage operating value.
2. **All six average 50%-threshold longest resource-deficit runs are shorter in Fleet than Potential.** This cross-stratum directional consistency is interesting, but is not a causal demonstration of why storage value changes; the 2012 week-block case again has value near zero.
3. **Mean load–available correlation is lower for Fleet than Potential in all six strata.** But these differences are small and their within-stratum seed–value correlations are mixed in sign: e.g. 2010 month -0.610793, 2010 week +0.373876, 2011 month -0.122697, 2011 week -0.055287, 2012 month +0.098989, 2012 week -0.427985. Consequently do not assert a universally monotonic relation.
4. **2011 within-month vs week-block exhibits markedly different value means (+0.660778 vs +0.137514) despite comparable P95 hourly upward ramp differences (+55.05 vs +51.63 MW).** This is an important discriminating comparison against a one-statistic ramp explanation; it does not control every other altered characteristic.
5. Twenty seeds within one weather year are **not twenty independent weather years**. Correlations among those seeds quantify conditional sensitivity to permutations and should not be treated as climate-population significance tests.

## Next falsification priority

The remaining mechanism question is not merely whether time structure correlates with value, but whether an independently specified statistic predicts **paired duration-extension value** across controlled interventions. Priority:

- Verify the high- and low-demand time alignment independently of seasonal shuffling: e.g., cross-correlation at multiple **non-wrapping** lags and demand-weighted renewable deficits.
- Add pre-registered **2–8 h and 8–48 h consecutive positive net-load shortage episodes**; contrast these with resource-only deficit run lengths. State explicitly whether the threshold uses available/demand or signed net load and avoid changing the definition post hoc.
- Compare within each weather year and intervention; avoid pooling 120 seed permutations into a supposedly independent sample for inference.
- Recheck whether any reported count/run statistic is a deterministic consequence of annual energy balancing (none should be proposed as independent evidence without this check).
- If feasible, run a limited **controlled chronology experiment** preserving month/day-hour structure to isolate resource/demand alignment rather than interpreting two different permutation schemes as a pure frequency decomposition.

## Manuscript-safe text

> We conducted an independently source-replayed upstream chronology audit of 120 frozen Idaho value contrasts. The analysis verified 120 permutation SHA-256 identities, retained separately matched wind and solar annual available energy, and reconstructed input-only statistics for 240 model arms. Fleet reweighting increased the mean P95 upward hourly net-load ramp relative to the potential-weight control in all six weather-year × permutation strata (+28.8 to +64.0 MW), but the storage operating-value contrast was not uniformly positive; in the 2012 week-block stratum it averaged -0.009 USD per additional kWh-year. Fleet reweighting also shortened the longest low-resource episodes at the predeclared 50%-of-load threshold across all six strata. Thus neither a single ramp statistic nor the longest low-resource episode alone establishes the chronology-conditioned mechanism. The evidence is appropriately interpreted as a source-authenticated sensitivity analysis rather than independent causal identification of resource siting or grid behavior.

Keep PR #2 Draft. Do not merge this input diagnostic into a claim of physically validated hourly generation or installed 2030 fleet.
