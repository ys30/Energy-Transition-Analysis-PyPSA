# Paper S R2 — verified native county spatial smoothing pilot (2026-12-10)

**Evidence status: PASSED FOR DESCRIPTIVE SOURCE-NATIVE PILOT ONLY.** This document admits the 2012/2023 native publisher instantaneous-CF diagnostics, not source-certified hourly MWh, geographic causality, or an all-15-weather-year result.

## Exact source and execution
- Workflow [run 48393865087](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48393865087): **success**, job 148624776474.
- [Original CSV/manifest artifact 16332346152](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48393865087/artifacts/16332346152), uploaded 2026-12-09 20:28 UTC; ZIP SHA-256 `af8fb732dd3f306f34d09aff7bee9deb774b7c907ab2ce077d8304e69017ca3e`.
- Wind HDF5 MD5 `0670813d0a18b688d698ca24cf67fb92`; PV HDF5 `aba834ea4c592023bca47de2ba79e7ec`; native wind SC `49ab4e41dc386453b5fd32e5810774d4`; PV SC `e10b1a64f3a67d163e739b735938eb78`. All verified by workflow.
- Four synthetic numerical tests passed; 32/32 original state×tech×year×scheme rows and 16/16 exact state×tech×year scheme-paired comparisons passed source manifest SHA tests and fail-closed structural QA.

## Results, Fleet(2025 OP county weight) − Potential(ReEDS native county weight)

| Metric across exact 16 paired contrasts | Range | Sign |
|---|---:|---|
| Annual mean instantaneous CF | +0.000517 to +0.084177 | 16 positive |
| Direct spatial variance damping `S` | −0.240453 to −0.015579 | 16 negative |
| Effective county number `N_eff` | −28.985 to −5.021 | 16 negative |
| Absolute 72–168h band variance | about −0.00001584 to +0.005225 | 15 positive, 1 negative |
| 72–168h variance *fraction* | −0.041178 to +0.003411 | 9 positive, 7 negative |

Descriptive median `S` by technology/scheme across **four states × two original years**:

| Technology | ReEDS potential | Fleet OP weights |
|---|---:|---:|
| Wind | 0.460768 | 0.277588 |
| PV | 0.072492 | 0.041339 |

These are *medians of 8 observations per technology/scheme*, not matched-pair median differences, and neither statistical inference on independent climates nor generalizable future-weather intervals. Medians are not additive.

## Scientific interpretation / reviewer T7
(1) A real source-native conditional county-aggregation effect is demonstrated for the 2012/2023 pilot; `S` systematically decreases when substituting the 2025 operating fleet county distribution. (2) The same replacement increases **mean source CF** in all 16 paired records. As county-weight `N_eff` also drops in all 16 records, spatial smoothing change is not separable from county concentration or resource quality. (3) Absolute 3–7-day band variance is generally greater, but its variance fraction changes sign, so no invariant specific 3–7-day explanation for model storage values is identified. (4) Wind and PV source capacity factors have different AC/DC denominators, so cross-technology or market-MW aggregation is not allowed.

**Not admissible:** writing that less spatial smoothing *caused* higher 8h storage value, that the paired values are 15 independent weather years, that instantaneously sampled CF is source-certified integrated hourly generation, or that the EIA 2025 footprint is contemporaneous with 2012/2023 sources. The workflow does not join its 16 contrasts to independently verified matched LP effects; neither correlation nor mediation between smoothing and battery outcomes has been tested.

## Controlled manuscript/SI insertion (candidate text)
> Direct, source-native county aggregation diagnostics for 2012 and 2023 indicated that replacing potential-resource county weights with 2025 operating-fleet county weights reduced the variance-damping fraction in all 16 matched state–technology–year comparisons. The operating-fleet weights also increased mean instantaneous CF in all 16 comparisons and lowered the effective number of weighted counties. Absolute 72–168 h spectral variance increased in 15 of 16 comparisons, whereas the fraction of total variance in that band increased in only 9 of 16. These observations demonstrate simultaneous changes in resource quality, geographic concentration, and temporal variability under the specified weighting intervention; they do not isolate a causal multiday-storage mechanism or certify physical hourly renewable MWh.

## Next acceptance gates
1. Explicitly join same-year state/technology pilot metrics to independent source-verified battery value contrasts, without treating wind/PV separately normalized instantaneous CF as physical MWh; test whether `S`, `N_eff`, mean CF, and band variance jointly predict the model contrast. Keep exploratory n=2 years per state/tech.
2. Extend the source-original workflow beyond two pilot years to all 15 available original source years if reproducible and resource limits allow; preregister descriptive estimands, avoid treating years as future climate IID.
3. Preserve BA validation 2023-vintage and second-BA as separate external validity gates; preserve publisher physical hour integration as a separate release gate.
4. Main text/SI references must retain exact workflow, artifact checksum and distinction between proposed mechanism and demonstrated descriptive associations.

**Reviewer status update:** T7 SOURCE-NATIVE PILOT VERIFIED / ASSOCIATION WITH LP AND FULL 15-YEAR GENERALIZATION OPEN. PR remains Draft; journal submission not authorized.
