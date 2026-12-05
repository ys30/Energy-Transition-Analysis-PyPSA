# Paper S — Idaho renewable CF relative-to-load time-shift sensitivity (2026-12-03)

## Status and run authority

The **actual source-authenticated** 420-LP experiment has been submitted to GitHub Actions. Current latest workflow: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47172767290 at commit `44e82be17b377c5249a326cd69eb76057b7efc05`. **This record does not claim numerical results or successful completion while Actions is queued.** The earlier run #47172702568 is superseded by the corrected test commit. To report findings, require final aggregate job success plus exact complete uploaded artifact; no threshold should be inferred from original 8760h medians.

## Falsification-oriented predeclared design

- Idaho only, state-level fixed demand from authenticated ReEDS 2022 2030 reference dataset; 15 actual original wind/PV source weather years (2007–2013, 2016–2023).
- Both independent county weighting models: original ReEDS 2012 technical resource-potential weights and 2025 EIA operating-generator county-share weights, resource-class mix within each county held fixed.
- R=1.5 renewable/peak, 50% AC wind share, battery power=25% peak demand, 90% round-trip storage efficiency; SciPy/HiGHS LP cost coefficients 5 renewable and 90 firm illustrative USD/MWh.
- Seven *hypothetical* wind+solar simultaneous **relative-to-load** sample offsets `k=-3,-2,-1,0,+1,+2,+3` (source CF at `t+k`, unshifted demand at `t`), not real timezone correction.
- **No cyclic wrap and no hour-end interpolation invented**: all seven cohorts use **the exact same 8754 unshifted demand hours**, source positions 3..8756 inclusive; shifted wind and PV sample exactly 8754 source positions. Six outer hours are omitted per year, so the zero-offset check is a newly solved truncated-horizon control and **cannot** be called the original full 8760-hour LP baseline or assumed identical to it.
- 15 weather years × 7 offsets × 2 geography schemes × 2 battery durations (4h, 8h) = **420 new independent LPs**; 210 incremental duration values, 105 paired year+offset EIA-minus-potential siting contrasts, seven 15-year summary cells.
- Three parallel five-year groups each solve 140 LP and upload source rows. A fourth aggregator requires all three, checks exactly 420 optimal LPs and 105 paired contrasts, 15 years per shift, exact identity keys and solver balance.

## Primary response variables

For each source year `y` and hypothetical shift `k`, solve 4h and 8h independently under *both* county weighting schemes. Divide optimal variable-cost difference `C_4-C_8` by the additional battery energy capacity in kWh to estimate the model marginal duration operating value `V`. Define `Delta[y,k]=V[EIA,y,k]-V[potential,y,k]`.

Report all 15 annual paired `Delta[y,k]` for each k, plus:

| Relative CF offset k | 15-year median paired siting effect | Positive weather years / 15 | Pairwise sign reversals vs matched-year k=0 | Median EIA value | Median potential value |
|---:|---:|---:|---:|---:|---:|
| -3 | **PENDING actual authenticated 420-LP aggregate** | — | — | — | — |
| -2 | PENDING | — | — | — | — |
| -1 | PENDING | — | — | — | — |
| 0 | PENDING | — | 0 by definition | — | — |
| +1 | PENDING | — | — | — | — |
| +2 | PENDING | — | — | — | — |
| +3 | PENDING | — | — | — | — |

Do not use a subtraction of independent scheme medians as the paired median; do not represent all 15 weather years as independent climate replicates. Distinguish scenario **median sign** reversals from matched individual-year pair reversals.

## Interpretation / publication gate

Paper T discovered an unresolved Idaho **cross-release EFS2020 vs ReEDS2022 demand ordinal shift anomaly**. Paper S uses a separate ReEDS2022 original source-series collection and time convention; the earlier anomaly neither invalidates this study by itself nor certifies the physical wind/PV alignment. Existing baseline Idaho positive effects over 15 years describe **model-internal** stability under the source convention. Only a completed nonwrapping stress test can show sensitivity to plausible unverified relative offsets; it cannot identify which offset is the true physical clock.

Official base manuscripts and LP research artifacts remain frozen, and branch PR #2 must not be merged or claims upgraded before CI success and artifact QA.
