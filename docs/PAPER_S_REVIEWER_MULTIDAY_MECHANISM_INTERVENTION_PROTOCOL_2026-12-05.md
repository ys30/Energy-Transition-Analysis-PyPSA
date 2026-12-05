# Paper S — prespecified intervention: multi-day chronology versus annual energy

**Status: research design only, NOT computational results.** This document freezes a proposed next-stage experiment responding to the simulation reviewer request for a day-order/phase-randomized test. No positive or negative result may be cited until source-controlled LP reruns and output gates succeed.

## Scientific motivation

- The validated initial 360-LP [equal-hybrid-annual-availability comparison](PAPER_S_REVIEWER_CC1_EQUAL_ENERGY_360LP_VERIFIED_2026-12-04.md) already shows that the Idaho +2.338 and Wyoming +2.637 median original EIA-2025-fleet-minus-potential 4→8h value contrasts attenuate to -0.214 and +0.021 model USD/(additional battery kWh-year) along a common hybrid energy scaling path.
- A source-authenticated [follow-up independent wind and PV annual-availability matching](PAPER_S_CC1_SEPARATE_WIND_PV_ENERGY_CONTROL_2026-12-05.md) is queued. Its results will be assessed before choosing detailed timing-intervention controls.
- A time-shift perturbation of wind and solar CF together relative to demand (Idaho 420 LP) found the original unequal-energy sign unchanged across ±3 hours, but cannot by itself identify a multi-day mechanism or a physical clock correction.

## Frozen intervention to discriminate temporal-channel mechanisms

Use *year/state matched* EIA-fleet and potential wind and PV series, for the same original 15 weather-year pairs and the frozen 2030 demand/4h–8h battery LP. Report the four original states or designate an Idaho pilot transparently in the Methods before any substantive inference.

For the publisher-aligned 8760-hour source series, define 365 consecutive **24-hour model blocks anchored at the first source hour**, leaving the internal 24-hour order unchanged. The native aligned clock may start at a non-midnight hour, so these are **not necessarily midnight-to-midnight civil-calendar days**. Partition days into 52 contiguous 7-day blocks (364 days) plus the residual final day. Apply a **common seeded permutation** of the 52 weekly blocks simultaneously to wind and PV in a given state-year-scheme, keeping the single residual day at its original final position. This ensures:

1. Exact preservation, separately for wind and PV, of **all hourly CF values and annual available energy**; no curtailment-based inference about delivered energy.
2. Exact preservation of each seven-day block's internal order, including 24-hour diurnal and within-block multi-day structure.
3. Perturbation of the relative calendar positions of weather patterns and frozen demand, and cross-week persistence; no adjustment represented as a physical correction.
4. No circular roll and no silent leap-day substitution; keep original aligned 8760-source support and explicitly record source native calendar mapping.

**Important identification limitation:** weekly block permutation also changes seasonal weather–load alignment and cross-week transitions. By itself it is *not* a pure intervention on multi-day persistence. Include complementary whole-day permutations **within month strata defined by the **first source-clock timestamp of each anchored 24-hour model block**** (12 independently seeded source-model-block month-stratum shuffles preserving block-internal 24-hour shape and each designated stratum's energy (not necessarily each exact civil month's energy)), which reduce annual-season confounding while destroying contiguous multi-day ordering. These two interventions test distinct aspects of timing, not identical causal estimands.

## Baseline/control construction

- First compare **annual-energy matched potential and fleet arms** (the future technology-specific comparison), so a permuted siting contrast does not merely reflect different annual output.
- Require original *unpermuted* controls in the same hours, same load, same renewable capacity normalization and same technology energy mix.
- For each repeat, apply the **same day-permutation index to both siting weight schemes and both technologies** within the matched state-year. Do not independently randomize wind and PV, as that would create artificial wind–solar anticorrelation changes.
- Run independent optimized 4h and 8h LP solutions with unchanged 90% RTE, 25% peak battery power, fixed R=1.5 reference and 5/90 model variable-cost assumptions. Any per-tech effective capacity adjustment must be identical to the technology-specific equal-energy arm before permutation.
- Freeze RNG family, master seed, per state-year index construction, number of randomizations, workload and stopping criteria **prior** to numerical outcome inspection. E.g., a small fixed 2-replicate pilot may verify infrastructure but cannot support an inferential claim. A reviewer-facing final experiment should justify number of randomization replicates and compute budget.

## Primary analysis / falsification

At fixed weather year and state, compute the actual 4→8h LP duration marginal value under (a) unpermuted normalized chronology, (b) week-block permutation and (c) within-month day shuffle. Report value differences in **paired model USD/(additional storage kWh-year)** and annual energy/CF equality gates. Report each state-year paired contrast rather than only ratio of separate medians, and summarize with interannual distribution, positive count and source-year resampling interval where appropriate.

The proposed mechanism's prediction must be written **before** results. Do not assume that erasing multiday alignment must always increase or decrease storage value: the 4→8h marginal changes nonlinearly under curtailment, storage power cap and demand shape. If timing-randomization effects are weak or mixed, characterize the weekly transport diagnostic as associative rather than proof of a causal multiday pathway.

## Validation / stopping gates

- Reject source-year/state/generator-weight clock mismatch; reject nonfinite CF, any negative values, or CF > 1 before permitted normalization.
- Verify with numerically exact sums that potential and fleet's separately technology-matched total available wind and PV are preserved **within each arm before and after each permutation**.
- Record the SHA256 hash of each generated permutation, the source year, scheme and randomization seed, in the output manifest.
- Confirm all source LP statuses optimal and primal residuals <=1e-5 MWh; verify 8h optimum cannot worsen 4h objective under fixed assumptions, and 4h/8h storage energy capacity delta is positive.
- Only report numerical statements for completed, source-audited full plan; preserve checkpoints for job-timeout recovery and avoid claiming 100% success from partial partitions.

## Manuscript positioning

This is a mechanistic **model intervention conditional on model structure**, not randomized evidence about observed grid operators, future physical placement, or the unique cause of the EIA-2025 versus ReEDS-2012 difference. Even a clear timing response does not undo the verified finding that mean annual renewable CF differences materially influence the original unnormalized siting effect.

## Source-clock gate correction (2026-12-05)

The initial Idaho pilot [#47554983187](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47554983187) failed **before LP solving** because the pilot erroneously assumed that 24-hour model blocks share one civil date. This assumption is not supported by the authenticated native clock. The updated pilot segments the existing verified 8760-hour series into consecutive 24-hour **source-anchored model blocks**, verifies exact consecutive hourly timestamps, and labels each block's month using its first actual source timestamp. This retains all original source values, but a block may cross a midnight or month boundary. Do not describe the resulting monthly strata as strict civil-month energy preservation or as a physiological/physical clock correction. This is an implementation correction to the original intervention design, not an analyzed result.
