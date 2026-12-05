# Paper S — Idaho relative wind/PV CF timing stress: verified 420 LPs

**Verified GitHub Actions run:** [47435823698](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47435823698), successful final aggregation job **145461293123**, source-authenticated aggregate artifact **15904638951** (`paper-s-idaho-15weather-7shift-420LP-validated-aggregate`), workflow commit `8bee1d16a50705fe3d56321fb66d660a44b70272`. Independently recovered archive also passed run [47435824306](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47435824306), artifact **15901883599**.

## Preregistered comparison and exact meaning

Idaho, 15 publisher ReEDS source weather years 2007–2013 and 2016–2023, original fixed 2030 reference demand, R=1.5 renewable-to-peak, wind AC share=0.5, two geographic aggregation schemes (2012 technical potential and EIA 2025 operating-fleet county weights), 4h vs 8h storage, 90% RTE, common HiGHS LP.

For each hypothetical offset k, use the same source hour-ending 8754 load sample positions 3 to 8756 inclusive, and simultaneously shift the wind and solar capacity factors relative to load by k hours, sampling source positions 3+k through 8756+k. **No wrap-around**; **not a physical timezone correction**. This excludes six hours from every source year, including k=0. The zero-offset value should not be mislabeled a full-8760-hour replication.

**Results read directly from the passing final CI job stdout (model USD/(additional storage kWh-year)):**

| CF relative shift (hours) | Median of 15 annual paired EIA-minus-potential values | Mean paired effect | Positive EIA-over-potential weather years | Individual-year paired rank reversals compared with k=0 | Potential scheme median | EIA scheme median |
|---:|---:|---:|---:|---:|---:|---:|
| -3 | +2.188836 | +2.145895 | 15/15 | 0 | 3.338950 | 5.308978 |
| -2 | +2.230375 | +2.177816 | 15/15 | 0 | 3.352072 | 5.343506 |
| -1 | +2.281343 | +2.239272 | 15/15 | 0 | 3.377151 | 5.515665 |
| 0 | +2.337690 | +2.305628 | 15/15 | 0 | 3.467274 | 5.789886 |
| +1 | +2.407563 | +2.376101 | 15/15 | 0 | 3.628133 | 6.059029 |
| +2 | +2.480159 | +2.418286 | 15/15 | 0 | 4.051778 | 6.561958 |
| +3 | +2.373199 | +2.423649 | 15/15 | 0 | 4.838993 | 7.406106 |

All 420 source LPs were reported optimal with primal balance below 1e-5 MWh. Each relative shift includes 15 unique weather years, 30 scheme-specific 4→8h values, 15 year-paired siting contrasts; across all seven, 105/105 positive and zero individual-year sign reversals compared with zero-offset. Individual scheme median values do **not** subtract to the paired median, by definition.

## What this establishes — and what remains unresolved

This is direct within-model numerical evidence that **the sign of the Idaho geographic-weight contrast survives ±3h hypothetical CF relative to load perturbations**. It is stronger than the previous unsupported timing-robustness assertion. It cannot identify the actual physically correct Idaho source/load clock, validate external EIA-930 representation, or resolve Paper T cross-release timing semantics.

Crucially, this is NOT a fixed-annual-renewable-energy intervention. All shifts in this stress test preserve the same **within-scheme** CF values on their respective 8754 sampled source hours, but the two source geographic schemes still have different annual means and corresponding different renewable energy levels. Reviewer Cc.1 remains outstanding until separately successful 360-LP equal-energy runs are inspected.

## Suggested manuscript insertion (conditional on author approval)

> In an Idaho-only, source-year-paired perturbation experiment, we shifted wind and PV capacity-factor sequences together by −3 to +3 h relative to fixed demand, with no circular wrapping and a common 8,754-hour overlap. Across 15 source weather years, the median operating-fleet-minus-potential marginal 4→8 h value remained positive at each shift (2.189–2.480 model USD per additional storage kWh-year). The contrast was positive in all 15 years at every offset, with no within-year reversal of the two county-weight rankings. This indicates that the model-internal sign of Idaho's siting effect is insensitive to the tested relative shifts; these perturbations do not identify a physically correct timezone alignment or isolate annual-energy differences.

## Reproducibility and stage gates

- GitHub Actions: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47435823698
- Final validated archive: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47435823698/artifacts/15904638951
- Evidence in archive: `idaho_420_optimal_lp.csv`, `idaho_210_duration_values.csv`, `idaho_15year_105_shift_paired_effects.csv`, `idaho_7offset_15year_summary.csv`, `idaho_stress_manifest.json`
- Cc.2 weather-year bootstrap evidence: [verified report](PAPER_S_REVIEWER_CC2_15YEAR_PAIRED_BOOTSTRAP_VERIFIED_2026-12-04.md)
- As of this report the Cc.1 equal-annual-energy intervention is **not yet verified**. Do not change causal timing mechanism assertions before its verified result.
