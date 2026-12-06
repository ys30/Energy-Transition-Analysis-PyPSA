# Paper S: Idaho chronology 480-LP paired seed replication — VERIFIED

Date (Mountain): 2026-12-05
Admission: **source-authenticated deterministic model sensitivity**, not physical/empirical causal identification.
Verified CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689069
Verified source LP run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
Artifact: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093/artifacts/15965392382
Run head commit: `39ae8274dad88c6fadec0d8265e876c3546f2041`
Source: original authenticated ReEDS2022 wind/PV county-class data, external EIA860 2025 fleet county shares, EFS2030 demand. Full data hashes are authenticated in the workflow; geography, climate year, and load year are intentionally cross-vintage.

## Design

- Idaho; 2010, 2011, 2012 source weather CF years, two chronology interventions (`month_stratified_days` and `week_blocks`), 20 fixed seeds per stratum, two geographic weights (potential and fleet), 4h and 8h batteries. **3 × 2 × 20 × 2 × 2 = 480 optimal source-backed LPs**, 120 paired geography contrasts.
- Within each replicate, identical permutation indices for potential/fleet and wind/PV. Annual available wind and PV are separately matched. LP inputs/solver, power, RTE, cost assumptions and demand are held constant between the paired geography weights.
- Estimand: Fleet minus Potential difference in the incremental 4h→8h avoided-variable-operating-cost ceiling, USD per additional installed kWh per year (illustrative operating-value denominator).
- Controls do **not** preserve hourly joint alignment with load when they permute resource hours. The two modes differ in more than one temporal statistic: `month_stratified_days` rearranges 24-hour model-day blocks within start-hour-labeled calendar-month strata; `week_blocks` rearranges contiguous 7-day blocks across the annual chronology, leaving the final model day in place. Neither is a randomized experiment on observed fleet placement.

## Verified stratum summary (taken directly from successful job log)

| Weather year | Intervention | n seeds | Mean | Median | Minimum | Maximum | Seed 2.5th percentile | Seed 97.5th percentile | Positive seeds |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | month_stratified_days | 20 | 0.288117 | 0.283942 | 0.079382 | 0.589643 | 0.103877 | 0.534329 | 20/20 |
| 2010 | week_blocks | 20 | 0.165074 | 0.180973 | -0.228829 | 0.450816 | -0.156093 | 0.447707 | 17/20 |
| 2011 | month_stratified_days | 20 | 0.660778 | 0.656369 | 0.424396 | 0.907437 | 0.442343 | 0.878014 | 20/20 |
| 2011 | week_blocks | 20 | 0.137514 | 0.162444 | -0.377942 | 0.473652 | -0.303789 | 0.439855 | 15/20 |
| 2012 | month_stratified_days | 20 | 0.189382 | 0.222544 | -0.086282 | 0.425974 | -0.066205 | 0.420650 | 18/20 |
| 2012 | week_blocks | 20 | -0.008678 | -0.019878 | -0.322255 | 0.337192 | -0.300459 | 0.315506 | 7/20 |

Units across all effect summary columns: USD/(additional storage kWh·year).

A seed percentile interval describes variation **among the 20 deterministic random chronology reorders of a fixed year**, not a 95% confidence interval for the weather-year population and not an uncertainty interval over climate realizations. No cross-year statistical significance is asserted.

## Defensible result

Effects are positive for all 20 seeds in the 2010 and 2011 within-month-day interventions, and for 18/20 in 2012. The 7-day-block intervention is less consistent (17/20, 15/20, 7/20); in 2012 its mean effect is effectively zero (-0.008678). The sign of the geography contrast is **not** globally invariant to the chronology intervention. Accordingly, renewable annual available-energy matching alone does not make the hourly modeled storage-value contrast invariant to resource chronology. These are sensitivity findings, not mechanisms established from physical observations.

## Review limitations and required next gates

1. The intervention definition simultaneously alters load–resource hour alignment and different season/month cross-block relationships. The differences between the two schemes **cannot be attributed solely to a single 'timescale' causal driver**. Measure contemporaneous and lagged correlation with demand, net-load ramps, low-renewable run lengths, and curtailment under each permutation.
2. The effective independent weather sample is three years. Twenty permutations per stratum are not 20 independent weather observations. Broader source years or genuinely matched historical weather–demand inputs are necessary for across-climate-year inference.
3. Matched annual **available** wind/PV energy is not necessarily matched dispatched energy. Audit curtailment and firm generation; retain energy-conservation checks.
4. ReEDS publisher source CF timestamps are point-reference profiles and are **not** independently authenticated as true hour-integrated generation aligned with EFS demand. The leap-day/clock conventions, one-state copperplate simplification, 2025 observed siting vs 2030 demand and 2010–2012 source weather vintages, and lack of 2030 installed fleet validation remain hard external-validity limits.
5. Value is avoided variable operating cost of an illustrative storage extension, not a project return, market price, capacity adequacy or transmission-aware grid result.
6. Retain the Draft PR and frozen Paper S core evidence. This replication does not justify merging or 'Ready for review' on its own.

## Manuscript-ready text

> To investigate whether geographically reweighted resource shapes influence the operating-value comparison beyond annual renewable resource availability, we repeated a constrained Idaho chronology sensitivity with authenticated 2010–2012 source-weather profiles and fixed 2030 demand. For each weather year and chronology intervention, 20 reproducible block permutations were applied identically to the resource-potential and 2025 observed-fleet county-share variants after separately matching wind and solar annual available energy. All 480 hourly LPs solved optimally. The modeled Fleet-minus-Potential 4-to-8-hour storage operating-value difference was positive in all 20 within-month-day permutations in 2010 and 2011 and 18 of 20 in 2012; corresponding positive fractions under week-block permutation were 17/20, 15/20, and 7/20. The 2012 week-block mean was -0.009 USD per additional kWh-year. Thus the contrast is sensitive to the precise chronology intervention even after annual technology-specific availability matching. These repetitions quantify sensitivity to randomized reorderings conditional on the three fixed weather profiles, not independent-year uncertainty or a causal geographical effect.
