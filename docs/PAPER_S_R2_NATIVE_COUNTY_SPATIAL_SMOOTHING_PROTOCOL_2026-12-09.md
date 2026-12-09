# Paper S R2 — native-county spatial smoothing and 3–7-day spectrum admission protocol (2026-12-09)

**Status: source-data computation launched; numeric outcomes NOT YET ADMITTED until original-MD5 workflow SUCCESS.** This addresses simulated R2 reviewer T7's direct county smoothing/72–168h power request, without implying observed generation, smoothing causes battery value, or physically certified hourly energy.

## Original data and exact statistical estimands

- ReEDS original 2022-v1 *instantaneous* native class/county wind/PV CF arrays: publisher Zenodo records 18422200 (wind) and 18407660 (PV), exact source-file MD5 in [source workflow](../.github/workflows/paper-s-r2-native-county-spatial-smoothing.yml).
- Native supply curves `sc_wind-ons_reference_county.csv` and `sc_upv_reference_county.csv`: exact class/county capacity weights; **wind potential MW AC, PV potential MW DC**. Each county's native resource-class CF is aggregated with *within-county* potential-MW weighting, preserving the publisher resource-class mixture conditional on county.
- EIA-860 **2025 OP-status only** wind/PV county installed generator nameplate AC shares. The source [county weight extractor](../src/energy_transition/eia860_2025_vs_reeds_spatial_weights.py) explicitly filters `Status == OP`; never equate the entire EIA `Operable` workbook with operating generators. Geographic weights are reallocated to counties but native ReEDS within-county technology resource-class distributions are not changed.
- Pilot years: **2012 and 2023** only. Four states × two technologies × two source years × two county-weight schemes = **32** source-native instantaneous CF diagnostic cells; **16** strict EIA-minus-potential matched contrasts. They are not 16 independent future weather samples and do not constitute the full 15-year historical ensemble.

For each state/technology/source-year/weight scheme define native county CF `C_i(t)` and positive county weight `w_i` with sum 1. Direct spatial variance-damping fraction is

`S = 1 − Var_t[Σ_i w_i C_i(t)] / Σ_i w_i Var_t[C_i(t)]`.

This is bounded between 0 and 1 for well-defined nonzero variance by weighted Jensen; it measures aggregation of county *instantaneous CF variability*, not renewable dispatch/physical power adequacy and not an independent generator-output validation. A higher `S` can reflect both geographic diversity and the weighting concentration effective county count `N_eff = 1/Σ_i w_i²`; therefore **report S and N_eff together**. Do not assume a larger S causes the modeled battery-value change.

For the state-aggregated instantaneous series `A(t)=Σ w_i C_i(t)`, subtract its mean, evaluate the complete one-sided Parseval-consistent real Fourier spectrum for 8,760 equispaced publisher-labelled samples, and select frequencies in the **inclusive 1/168 to 1/72 cycles/hour** band (nominal 3–7 days). Report both the **absolute variance contribution** `V_{72:168}` and its **share of all centered series variance** `V_{72:168}/Var(A)`. These are frequency-domain descriptors of exact source-sample chronology, not 3–7-day energy/MWh dispatch simulations.

All state-technology comparisons keep their source year fixed. PV remains original resource-DC CF for direct within-PV spatial/spectral comparisons: **no speculative ILR 1.34 reapplication**. Do not sum wind AC and PV DC or interpret band powers as comparable market MW without a separately admitted normalized AC model.

## Controls / fail-closed criteria

1. Reject a changed native source HDF5/supply-curve MD5, class/county key mismatch, unrecognized county FIPS, wrong year length/index, negative/nonfinite CF, negative/unnormalized EIA shares or incomplete 32-cell ×16-pair design.
2. Test Parseval spectral reconstruction on synthetic 120-hour plus 24-hour waves and test weighted-county Jensen variance reduction before original-data access.
3. Preserve **native original on-the-hour** source CF. No endpoint/trapezoidal integration or artificial hour-energy conversion is conducted in this input-only test.
4. Report the **2012/2023 pilot** as narrow descriptive evidence only. A successful workflow does **not** authorize claims about all 15 source-weather years or direct multiday storage causality.
5. Keep the EIA2025 county weights/2030 projected EFS demand/historic ReEDS CF vintages separate; the spatial pilot does not use 2030 EFS load and has no LP solves.
6. When results pass, join the 16 contrast rows to independently verified original-source LP effects **by exact source year/state/mix/technology definitions** if comparing economics, with explicit separation of wind/PV denominators. This is NOT automated in this initial pilot, so the study has not yet tested whether S explains the storage-value difference.

Code: [native county input-only diagnostics](../scripts/paper_s_r2_native_county_spatial_smoothing.py), [synthetic input tests](../tests/test_paper_s_r2_native_county_spatial_smoothing.py), [source-audited pilot workflow](../.github/workflows/paper-s-r2-native-county-spatial-smoothing.yml).

**Until CI prints `PAPER_S_R2_DIRECT_NATIVE_COUNTY_SPATIAL_SMOOTHING_2012_2023_QA_PASS` and uploads authentic 32/16 CSVs, reviewer T7 remains “analysis in progress”, NOT complete.**
