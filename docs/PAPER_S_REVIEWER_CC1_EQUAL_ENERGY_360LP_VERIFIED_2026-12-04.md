# Paper S — Cc.1 annual renewable energy versus temporal shape: 360-LP source-verified result

**Status: VERIFIED and materially changes the mechanism interpretation.** This supersedes all previous statements that assign Idaho/Wyoming's +67%/+77% original siting difference predominantly to the multiday timing mechanism.

**Execution:** [GitHub Actions #47463942745](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463942745), completed **success**; all 3 × 120-LP source partitions and final 360-LP validator passed. Final job **145516865408**, aggregate artifact **15911164555** named `paper-s-reviewer-Cc1-equal-energy-360LP-validated-aggregate`; workflow source commit `814fb874839ae7564f7af91232c3daee4c5996cc`. An independent identical workstream [#47463916813](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463916813) also passed.

## Experimental design

For each of AZ, CO, ID, WY, 15 original publisher weather years 2007–2013 and 2016–2023, fixed 2030 reference demand, R=1.5, wind AC share=0.5, solve 4h and 8h as independently optimized energy-only HiGHS LPs under:

1. `potential`: county potential-weighted original wind/PV CF with R=1.5;
2. `fleet`: EIA-860 2025 operating-fleet county-weighted original CF with R=1.5;
3. `fleet_equal_energy`: fleet's **same hourly hybrid CF shape**, effective renewable capacity ratio `R*sum(CF_potential)/sum(CF_fleet)`. This reproduces the potential annual renewable **availability energy** while retaining the fleet profile's normalized chronology. Effective installed renewable power differs, so this does **not** hold nameplate capacity fixed in the third arm.

In each year/state compute `V` = (optimized variable cost at 4h − optimized variable cost at 8h)/(new storage energy capacity in kWh), then exact path-specific accounting:
- `Total = V_fleet − V_potential`.
- `Equal-energy shape = V_fleet_equal_energy − V_potential`.
- `Energy-level residual = V_fleet − V_fleet_equal_energy`.
- `Total = Equal-energy shape + Energy-level residual` per individual year/state to numerical precision.

**These terms reflect one intervention and decomposition path, not unique physical/causal main effects.** The effects are nonlinear through dispatch and can interact. Neither the 15-year **medians** nor percentage changes are additively decomposable.

## Official verified 15-year medians (model USD per added battery kWh-year)

Source: completed final aggregation job stdout (not synthetic).

| State | Original paired total median | Equal-energy shape median | Energy-level residual median | Original positive years | Equal-energy shape positive years | Sign reversals vs original total |
|---|---:|---:|---:|---:|---:|---:|
| AZ | -0.340861 | -1.861460 | +1.471866 | 6/15 | 0/15 | 6/15 |
| CO | +0.410384 | -1.676684 | +1.925340 | 11/15 | 0/15 | 11/15 |
| ID | +2.337690 | -0.214235 | +2.530824 | 15/15 | 5/15 | 10/15 |
| WY | +2.636534 | +0.020826 | +2.650553 | 15/15 | 9/15 | 6/15 |

Critical implication: **Idaho +2.338 and Wyoming +2.637 original positive paired effects do not survive in comparable magnitude when equal annual renewable availability is imposed.** Idaho's shape-only median reverses sign; Wyoming's shape-only median approaches zero. The study's original claim that wind/PV geographic reweighting mainly acts through multiday time alignment is **not supported by this counterfactual**, although the multi-day storage transfer metric and associated correlations may remain accurate as descriptive observations of the original heterogeneous-energy inputs.

The pending *year-paired bootstrap confidence intervals of the two counterfactual components*, and official mean CF table, are now the highest priority for reviewer Cc.1 and Cc.2. Do not infer the new component intervals from the original total-effect CIs.

## Required rewrite in Applied Energy manuscript (after reviewer agreement)

- **Title:** use `Renewable siting weights change the modeled value of longer battery storage: a 15-weather-year analysis of four Western U.S. states`, not `... raise ...`.
- **Abstract:** replace `indicating a multi-day mechanism` with qualified language: input-only dispatch-free transfer diagnostics correlate with dispatch sensitivity; an energy-equalized counterfactual shows that annual mean supply differences explain much of the originally estimated Idaho/Wyoming value gap. Keep the distinction between descriptive shape correlations and controlled counterfactual effects.
- **§2 methods:** add exact equal-energy definition, new 360-LP scope, unchanged vs changed quantities, note that the third arm varies effective renewable power, plus the within-year accounting identity. Add 120 annual wind/PV/hybrid mean CF rows or an appropriately aggregated table, all source-derived.
- **§3.2 and §3.3:** add official table above (but express years and medians precisely), relocate any suggestion that daily 18%/weekly 86% alone proves a causal timing channel.
- **§4 discussion:** instead of framing higher 4→8h value as chiefly reduced geographical smoothing, make the new central finding: county weights jointly change *annual energy and temporal shape*, with the annual availability difference quantitatively dominant along the selected equal-energy path for ID/WY.
- **Conclusions:** retain the legitimate input-representation sensitivity finding; remove `siting acts through multiday time alignment` as a demonstrated causal mechanism.
- **External validation:** 2025 fleet county shares vs 2023 IPCO observed solar is a separate, imperfect external diagnostic, not validation of energy-vs-shape attribution; a time-aligned roster and weekly-block CI are still needed.
- **Zenodo:** update any draft manuscript/metadata/release candidate before publishing; do not cite a nonexistent DOI.

## Verified source artifacts

- 360-LP archive: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463942745/artifacts/15911164555
- Files: `paper_s_360_equal_energy_lp.csv`, `paper_s_180_duration_values.csv`, `paper_s_60_counterfactual_pairs.csv`, `paper_s_120_mean_annual_CF.csv`, `paper_s_4state_15year_counterfactual_summary.csv`, `paper_s_Cc1_manifest.json`.
- Idaho time offset **separate** test: [verified 420-LP report](PAPER_S_IDAHO_420LP_SEVEN_SHIFT_VERIFIED_RESULTS_2026-12-04.md). Its positive 105/105 temporal-offset contrasts do not resolve Cc.1, because both geographic schemes have different annual energy.
- Existing paired original total uncertainty: [Cc.2 report](PAPER_S_REVIEWER_CC2_15YEAR_PAIRED_BOOTSTRAP_VERIFIED_2026-12-04.md).

**Current publication gate:** Do not submit the older mechanism-centric working draft as-is; new formal main text and supplementary analysis required.
