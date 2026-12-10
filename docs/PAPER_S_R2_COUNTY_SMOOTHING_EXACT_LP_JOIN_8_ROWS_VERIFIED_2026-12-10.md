# Paper S R2 — exact 2012/2023 native-county diagnostics × independently optimized LP join (2026-12-10)

**Status: SOURCE-ARTIFACT-MATCHED EIGHT-ROW EXPLORATORY AUDIT; NO CAUSAL MECHANISM ADMITTED.**

## Source and reproducibility

All inputs were read from the three immutable successful GitHub Actions archived CSV packages, with no new optimization:
1. Original county smoothing [run 48393865087 / artifact 16332346152](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48393865087/artifacts/16332346152), 16 county-scheme differences and 32 source-native CF cells, publisher MD5 authenticated.
2. Main authentic independently optimized 3×3 LP design [run 44209543001 / artifact 14388326204](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001/artifacts/14388326204), file `paper_s_design_grid_540_paired_siting_effects.csv`, 540 actual state×year×R×wind share pairs.
3. Separate wind/PV annual-energy-matched optimization [run 47494974271 / artifact 15924645070](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271/artifacts/15924645070), file `cc1_60_individual_technology_equal_pairs.csv`, 60 original state×year pairs at **R=1.5, wind share AC=0.50**.

First match original 540 rows on exact state/weather year/R=1.5/wind share=0.50 against the 60 independently verified energy-matched original source-year records. **60/60 source records matched**, maximum `abs(main.siting_effect_eia_minus_potential − CC1.original_paired_total)` **1.56×10⁻⁹ model USD/(additional storage kWh-year)**. Restrict to original 2012/2023 years, four states, yielding **8/8 one-to-one LP rows**, then widen the 16 county metrics by wind/PV and exact state/source year; **8/8 joined with both technologies present**. This is an *eight-row* analysis, not 16 independent storage-outcome observations.

## Exact matched results

| State | Original weather year | Original Fleet−Potential 4→8 h value, model USD/(added kWh-year) | Both-technology energy-matched model-value contrast, same units | ΔS wind | Δmean CF wind | ΔS PV |
|---|---:|---:|---:|---:|---:|---:|
| AZ | 2012 | −1.087124 | −1.096247 | −0.223498 | +0.029695 | −0.017728 |
| AZ | 2023 | −0.352919 | −0.945204 | −0.240453 | +0.027338 | −0.015579 |
| CO | 2012 | −0.277404 | −0.857221 | −0.220225 | +0.051518 | −0.019291 |
| CO | 2023 | +0.670813 | −0.524095 | −0.238912 | +0.050917 | −0.019439 |
| ID | 2012 | +1.655040 | +0.283701 | −0.167047 | +0.047583 | −0.052336 |
| ID | 2023 | +1.631348 | +0.060808 | −0.201650 | +0.049039 | −0.045572 |
| WY | 2012 | +2.436991 | +0.851643 | −0.182601 | +0.069996 | −0.025442 |
| WY | 2023 | +3.345940 | +0.742273 | −0.199313 | +0.084177 | −0.024843 |

`ΔS` is the county instantaneous-CF spatial variance-damping fraction with Fleet2025 OP geography minus ReEDS potential geography. The 2025 county weights are fixed across original weather years, which makes within-state effective county number constant, not an independent time-variation experiment.

## Exploratory (unadjusted) associations — deliberately not inference

For **n=8** state–year outcome pairs under the single fixed R/share design:
- Wind ΔS versus original siting-value contrast: Pearson r **+0.676**, Spearman ρ **+0.786**.
- Wind ΔS versus separately wind/PV energy-matched value contrast: Pearson r **+0.792**, Spearman ρ **+0.810**.
- Wind Δmean CF versus original contrast: Pearson r **+0.880**; versus separately energy-matched contrast: **+0.837**.
- Wind Δabsolute 72–168 h CF spectral variance versus original contrast: Pearson r **+0.332**; versus energy-matched contrast **+0.365**.
- PV ΔS versus original contrast r **−0.463**; versus energy-matched contrast **−0.506**. Wind and PV denominators must not be summed.

Across the four within-state 2023−2012 differences (**n=4**, severely underpowered), wind ΔS versus original value Δ has Pearson r **+0.962** but Spearman ρ **+0.400**; versus energy-matched value Δ Pearson r **+0.624** but Spearman ρ **+0.200**. The strong Pearson / weak rank disagreement makes the within-state associations highly leverage-sensitive, not stable mechanistic confirmation. No inferential p-values or confidence intervals should be reported for these post hoc correlations.

Note also the **energy-matched LP counterfactual changes technology-level effective capacity** and is a path-specific residual, NOT shape exclusively under unchanged nameplate. Model USD is not verified harmonized with ATB 2023 USD. All original ReEDS CF are publisher instantaneous samples and are not physically certified interval renewable MWh. The 2025 EIA-860 OP fleet geography and 2012/2023 weather inputs are not temporally matched operating fleets.

## Decision on reviewer T7

**Direct original-source smoothing analysis: VERIFIED. Exact 8-row LP link: VERIFIED. County smoothing causally explains LP economic value: NOT IDENTIFIED.** In particular, all eight ΔS wind and ΔS PV values are negative, while original value contrasts mix negative/positive (5/8 positive) and energy-matched value contrasts split (4/8 positive), so **a sign-invariant 'less smoothing means higher 8h operating value' mechanism is false even in this small pilot**. The wind ΔS–value correlations may reflect between-state geography, simultaneous changes in resource mean, technology availability, and cross-state differences in battery/demand design. N_eff is constant within state across years, and n=4 cannot isolate it. Do not fit a multivariate mediation or causal regression to eight correlated cells.

Next: independent exact-hour source re-integration and contemporaneous BA-site capacity remain blocking; a full 15-original-year repetition would improve descriptive scope but still not identify a mechanism without explicit controlled intervention.

## Suggested main/SI wording

> In an exploratory exact-state-and-weather-year linkage of the original county-level diagnostic to independently optimized battery-value contrasts (four states, 2012 and 2023; n=8; R=1.5 and 50% AC wind), operating-fleet county weights reduced the source-native spatial variance-damping indicator in every pair, whereas model operating-value effects were of mixed sign. The observed correlations with the wind smoothing metric (r=0.676 original; r=0.792 after separate-technology energy matching) coexist with strong changes in annual mean resource CF and fixed across-year geographic concentration. These correlations are descriptive and do not identify smoothing as a causal source of 4→8 h battery operating value. A two-year pilot with n=8 cannot support a multivariable mediation claim.
