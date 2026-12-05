# Paper S: Verified separate wind/PV annual-energy-matched effect intervals

**Status:** Source-authenticated GitHub CI **success** [#47549864689](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47549864689). Job 145766839016; official validated artifact **15945850629** [download](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47549864689/artifacts/15945850629), built solely from authentic 120-LP four-arm paired output [#47494974271](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271), artifact 15924645070. New simulation LP count=0, bootstrap seed=20261205, 10,000 paired source-year resamples per state.

## Verified source-weather-year paired medians [descriptive percentile 95% intervals]

All numbers below are illustrative model USD per added 4→8h battery kWh-year, not empirical revenues. The 15 ReEDS resource years are not independent future climate samples. Each row is a different median estimand: **do not add or subtract column medians to claim they yield the original total median**. The underlying individual state×year accounting identities are checked.

| State | Original fleet−potential | Fleet hybrid-total-energy equal shape | Fleet wind/PV-separately-energy equal shape | Technology-mix contrast (hybrid equal minus separately equal) | Original fleet minus separately equal |
|---|---|---|---|---|---|
| AZ | -0.340861 [-0.557994,+0.069617] | -1.861460 [-2.025552,-1.414408] | -0.512654 [-0.809843,-0.282320] | -1.312342 [-1.455848,-1.088221] | +0.351937 [+0.204776,+0.426112] |
| CO | +0.410384 [-0.168801,+0.520984] | -1.676684 [-2.103996,-1.501001] | -0.524095 [-0.857221,-0.398646] | -1.171560 [-1.246775,-0.998437] | +0.889764 [+0.562704,+1.166128] |
| ID | +2.337690 [+2.096872,+2.660434] | -0.214235 [-0.433952,+0.062763] | **+0.309487 [+0.155693,+0.519792]** | -0.536797 [-0.644373,-0.457030] | +2.034442 [+1.757123,+2.230485] |
| WY | +2.636534 [+2.436991,+2.870342] | +0.020826 [-0.110244,+0.219790] | **+0.707263 [+0.550937,+0.769368]** | -0.641507 [-0.764917,-0.550805] | +2.009045 [+1.717946,+2.252304] |

**Direction checks:** Independently energy-matched shape premium >0 in AZ 1/15 source years, CO 0/15, ID 14/15, WY 15/15. Original fleet minus separately energy-matched arm is positive in AZ 12/15, CO 15/15, ID 15/15, WY 15/15.

**Important scientific interpretation:** For Idaho and Wyoming, individually normalizing wind and PV annual *available energy* markedly attenuates but does not eliminate the original premium. On this capacity-changing counterfactual path, the remaining modeled difference is positive in most/all tested historical source years, with percentile bootstrap interval positive. The earlier hybrid-only matched-energy comparison (Idaho -0.214 and Wyoming +0.021) is also correct **for a different control**: matching total wind+PV availability without independently matching wind and PV's separate contributions. Do not suppress or privilege one control post hoc. This finding does **not prove** that the remaining 0.309/0.707 arises primarily from multi-day persistence; it may involve intraday shape, intertechnology covariance, chronological demand alignment or nonlinear dispatch interactions. Mechanism intervention is still required.

## Cc.1/Cc.2 editorial checklist

- **Cc.1:** Final major revision needs both the total-hybrid-energy and separate-technology-energy controls side by side, clear descriptions of effective wind/PV nameplate rescaling, full yearly CF statistics and confidence intervals.
- **Cc.2:** Two Cc.1 contrasts now have descriptive source-year paired intervals; no p-values are inferred from interval crossing zero. Source-year bootstrap cannot establish forecast-climate uncertainty or external validity.
- **Mechanism:** Do not call 24/168-hour transport correlations causal. Planned month-stratified daily permutation and seven-day-block permutation retain annual technology energy but change different time relationships.

## Suggested revised Results passage

> A second counterfactual matched the annual available energy of wind and photovoltaics **separately** while retaining each operating-fleet-weighted technology's hourly profile and reoptimizing 120 new 4h and 8h dispatch cases. The median fleet-minus-potential value contrast remained +0.309 model USD per added battery kWh-year in Idaho (descriptive 95% paired-weather-year percentile interval +0.156 to +0.520, positive in 14 of 15 source years) and +0.707 in Wyoming (+0.551 to +0.769, positive in 15 of 15 years). In the previously tested **hybrid-total** annual energy normalization, the corresponding medians were -0.214 and +0.021, with intervals crossing zero. These different interventions are not interchangeable: the first matches each technology's annual energy separately, whereas the second matches only the combined hybrid's annual energy and retains a different wind/PV energy mix. Together they indicate that county-weighted annual available energy is an important contributor to the original premium and that smaller, path-dependent differences in normalized chronology or technology mix remain. Neither comparison identifies multi-day variation as the unique causal pathway.

## Reproduce

- Script: `src/energy_transition/paper_s_cc1_separate_tech_postprocess.py`.
- Frozen 120-LP source archive: [#47494974271/artifacts/15924645070](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271/artifacts/15924645070).
- Source-year bootstrap archive [#47549864689/artifacts/15945850629](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47549864689/artifacts/15945850629): `cc1_individual_wind_pv_4state_paired_bootstrap.csv`, `cc1_individual_wind_pv_200000_bootstrap_medians.csv.gz`, `cc1_separate_tech_bootstrap_manifest.json`.
