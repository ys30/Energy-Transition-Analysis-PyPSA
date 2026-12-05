# Paper S — Idaho source-native chronology intervention pilot (24 LPs)

**Scientific result: source-verified PILOT, not an inferential multiday mechanism test.**

The **successful** [GitHub Actions run #47557257433](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47557257433) (source commit `3a5a8d43f09ea2d8a4a2278a1c424f15c688deae`) completed 24 independent optimal 4h/8h LP solutions, all auditable energy conservation and final manifest gates, and uploaded artifact **15949188957** ([download archive](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47557257433/artifacts/15949188957)). The follow-up run [#47557272440](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47557272440) failed in a **synthetic error-message matching assertion** (12 passed, one failed), *before* loading sources or solving any LP. The implementation rejects faulty clocks as intended; the regression test had inadvertently made the clock nonmonotonic while expecting the stricter hourly-cadence error. The test is corrected in commit `62e28bb18cec25af59875cd8ef09202c721f876a`; this correction does not change the 24-LP solver, input source, or published pilot values.

## Actual observed pilot outputs

Three authentic ReEDS publisher source weather years (2010–2012), Idaho only, one seeded permutation per year and per intervention. Input base: fixed authentic 2030 load, 50:50 wind/PV, R=1.5, 25% load peak battery power, 90% RTE and same stylized 5/90 LP objective; separately match wind and PV annual available energy between potential-weight and operating-fleet-weight arms **before applying the same synchronized permutation to both schemes and both technologies**. Units model USD per additional storage kWh-year.

| Weather source year | Month-stratified, source-anchored 24-hour block order permutation | 7-block (=168h) permutation |
|---:|---:|---:|
| 2010 | +0.216170 | -0.228829 |
| 2011 | +0.789003 | +0.314822 |
| 2012 | +0.298914 | +0.078740 |

Values are the *perturbed* per-year `V_fleet,both-technologies-individually-equal-energy − V_potential` 4→8h marginal value contrasts.

## Critical design limits

1. **Do not claim a causal attenuation or amplification from this table**: the run does *not* itself contain the unpermuted 2010/2011/2012 paired source-year comparator table in a same-run manifest. It is improper to use the four-state 15-year median +0.309 as the baseline for any given perturbed year. Follow-up must join exactly the three year-specific unpermuted Idaho values from the verified 120-LP aggregate [#47494974271](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271), artifact **15924645070**.
2. Only **one randomized permutation per year×mode** was analyzed, i.e. three weather years and six paired randomized effects. These are an infrastructure pilot, not sufficient for percentile uncertainty, persistence-channel attribution, or extrapolation.
3. `month_stratified_days` operates on **source-anchored 24h blocks classified by their starting model timestamp month**; the actual source clock is not guaranteed midnight-anchored. This intervention preserves the energy of each *block-month stratum*, not literal midnight-to-midnight civil-month energy.
4. `week_blocks` permutes 52 consecutive source-anchored seven-block sets and fixes the 365th block. This preserves internal seven-block chronology but disrupts larger-scale weather–demand alignment and between-week transitions.
5. Neither intervention is a physical time-zone or UTC correction. Both alter the demand–renewable alignment as well as aspects of temporal persistence. A nonzero effect, even with more replicates, is not necessarily evidence for a unique multiday causal mechanism.
6. Independent wind/PV equalization changes effective installed renewable power; it does not hold nameplate capacities fixed while preserving the two annual technology energy levels.

## Next numerical gate

Before enlarging this test, join source-year exact **unpermuted** baseline values and report difference-in-differences `(fleet−potential)_permuted − (fleet−potential)_unpermuted` for each year/mode. Add an identity (unpermuted/no shuffle) permutation within the same CI as a strict pilot baseline control, then test reproducibility of seeded permutation hashes. Only after these gates pass consider additional years, repetitions and uncertainty.

**This report is an audited source record, not a rewritten final journal abstract or manuscript.**
