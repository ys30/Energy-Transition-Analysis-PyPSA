# Paper S Phase XI — VERIFIED full-120-pair interval-assumption sensitivity

Date: 2026-12-07. **Status: FINAL CROSS-SHARD VERIFIED (conditional model sensitivity, NOT physical hourly renewable-energy admission).**

## Verified computation and evidence chain

- Original immutable **480 source-authenticated Idaho LPs**, 120 original matched Fleet-minus-Potential marginal 4-to-8h battery storage contrasts: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Source reauthentication, original source MD5 and permutation SHA256, all 240 arm-wise 8760-hour source-profile records: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891692714 (**SUCCESS**).
- Six completed and individually successful 20-pair/80-alternative-LP stratum shards (total **480 new conditional LPs**): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963349 . The old within-run final combine failed only on a historical ZIP download HTTP 503 egress quota; the individual shard scientific computations were successful and separately archived.
- **Recovery final independently reconciled summary**: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122 (**SUCCESS**).
- **Official recovered 120 matched-pair CSV, six-stratum summary CSV and final fail-closed manifest artifact:** https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897
- Complete repository CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861046 (**SUCCESS**).
- Prespecified test design: [PAPER_S_PHASE_XI_FULL_120_PAIR_INTERVAL_SENSITIVITY_PROTOCOL_2026-12-07.md](PAPER_S_PHASE_XI_FULL_120_PAIR_INTERVAL_SENSITIVITY_PROTOCOL_2026-12-07.md).

**Final acceptance**: the recovery reconstructed all 120 original paired contrasts **independently** from the original-cost objectives and storage capacities attached to the six successful 80-case frozen-source shards, and separately recomputed all 120 alternative contrasts from the matched alternative LP case objectives. All pair keys, alternative-minus-original changes and positive/sign-preservation flags agreed; the maximum absolute original-baseline comparison error was **9.71445146547012e-17** modeled USD/kWh-year. The original 480-case LP artifact was *read-only*, and the original frozen 120-pair CSV was not re-downloaded in the recovery (to avoid the historical egress error).

## Findings: full 120 matched chronological-shuffle realizations

Each row contains 20 fixed-model chronology-shuffle seeds of a *single* source-weather year; 3 years × 2 permutation schemes × 20 seeds = 120 model pairs. Values are the illustrative **Fleet-minus-Potential** marginal 4h-to-8h battery value, modeled **USD per added kWh-year**.

| Source year | Chronology scheme | Original mean | Assumed within-block linear mean | Original median | Assumed median | Original positive seeds | Assumed positive seeds | Sign flips | Max absolute seed contrast shift |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | month_stratified_days | +0.288117 | +0.297730 | +0.283942 | +0.282862 | 20/20 | 20/20 | 0/20 | 0.088954 |
| 2010 | week_blocks | +0.165074 | +0.192718 | +0.180973 | +0.215230 | 17/20 | 18/20 | 1/20 | 0.090240 |
| 2011 | month_stratified_days | +0.660778 | +0.651157 | +0.656369 | +0.659901 | 20/20 | 20/20 | 0/20 | 0.102650 |
| 2011 | week_blocks | +0.137514 | +0.155968 | +0.162444 | +0.163332 | 15/20 | 16/20 | 1/20 | 0.090770 |
| 2012 | month_stratified_days | +0.189382 | +0.220326 | +0.222544 | +0.243618 | 18/20 | 18/20 | 0/20 | 0.077628 |
| 2012 | week_blocks | **−0.008678** | **+0.030752** | **−0.019878** | **+0.028146** | 7/20 | 11/20 | **4/20** | 0.084126 |

### Verified ensemble descriptive summary

- Sign preserved in **114/120** (95.0%) pairs and changed in **6/120** (5.0%).
- Positive Fleet-minus-Potential model contrast: **97/120** under original point-held input, **103/120** under the within-block linear assumption. No claim that all 120 favor Fleet.
- Overall equally weighted across the six equal-size strata: original mean **+0.23869782973595174**, alternative mean **+0.25810846840892493** modeled USD/kWh-year; model difference **+0.01941063867297319**, approximately **+8.13%** of the original mean.
- Median individual-pair effect *shift* (alternative minus original): **+0.0215879650363821** modeled USD/kWh-year; this is **not** the median Fleet-minus-Potential contrast itself.
- The 2012 **week_blocks** mean changes sign from **−0.008678** to **+0.030752**, with **4/20** individual paired signs flipping. Direction retention among Phase X's six fixed seed-zero examples was 6/6, and was insufficient to identify this ensemble sensitivity.

## Source physics, interpretation, and limitations

The original publisher ReEDS v1 wind and PV source data comprise **hourly on-the-hour instantaneous** capacity-factor samples (fixed CST), while EFS load values refer to **hour-ending** MWh/h. The alternative applies the hypothetical average of adjacent renewable sample points **within each permuted 24h input block**, preserving its first source point and **never interpolating across artificial block boundaries**. Neither rule supplies an independently validated time integral of physical renewable production. The simulated values and costs are model-conditional and must **not** be interpreted as observed Idaho costs, electricity tariffs, market prices, causal climate-change impacts or independently admitted physical hourly energy.

A count of 120 seed permutations represents 120 deterministic random re-orderings of inputs from only **three actual source-weather years**. Such repeated pseudo-years do not justify a confidence interval about independent future climate variation. Heterogeneity between source years and chronology schemes is a primary result rather than nuisance variation. The original 480-LP experiment remains frozen and is not supplemented by 480 *new empirical* observations; the new 480 LPs are **sensitivity-only numerical scenarios**.

## Manuscript-ready Results paragraph

> We next evaluated the modeled siting-weight contrast across all 120 frozen chronology-shuffle realizations under two alternative interpretations of the original on-the-hour instantaneous wind and photovoltaic capacity-factor samples. After independently authenticating the source profiles and matching the frozen 480 original 4-h/8-h LP case summaries, we solved 480 additional LPs using a hypothetical within-block linear interpolation that did not cross artificially permuted 24-h block boundaries. An independent postprocessing audit reconstructed both original and alternative value contrasts from the case-wise LP objectives and storage capacities for every pair (maximum baseline reconciliation discrepancy, 9.7×10^−17 modeled USD per kWh-year). The Fleet-minus-Potential marginal 4-to-8-h storage-value contrast retained its sign in 114 of 120 matched realizations (95%), but six realizations changed sign. The mean contrast increased from 0.239 to 0.258 illustrative USD per kWh-year across the equally sized strata, with heterogeneity: the 2012 weekly-block stratum changed from −0.0087 to +0.0308, and four of its 20 paired seeds changed sign. Thus, high conditional sign retention coexisted with meaningful source-year and permutation-mode sensitivity. The interpolation test is a model-input sensitivity analysis, not evidence of independently measured or publisher-certified hour-integrated renewable generation.

## Manuscript-ready Discussion qualification

> The apparent stability of ensemble-averaged storage value should not be conflated with physical validation of hour-resolved inputs. Renewable resource profiles were originally documented as instantaneous capacity-factor samples rather than independently integrated MWh over the ending hour. Both the original endpoint approximation and the within-block interpolated alternative are conditional assumptions about the unknown underlying subhourly production path. The observed sign changes among six selected chronology permutations and the 2012 weekly-block mean crossing zero underscore the need to report heterogeneous model response rather than claim a universal Fleet advantage. In addition, random day/week reordering of three source-weather years, mixed-vintage demand and geographic weighting, simplified illustrative costs, and source-time uncertainty limit generalization to operating systems or actual markets.

## Release decision

**Phase XI algorithmic/model sensitivity verification complete; no physical-source-energy admission**. Keep Paper S **Draft PR #2** until independently verified interval-integrated renewable production (or high-frequency authenticated integration) and remaining source-clock/physical-relevance evidence are available.
