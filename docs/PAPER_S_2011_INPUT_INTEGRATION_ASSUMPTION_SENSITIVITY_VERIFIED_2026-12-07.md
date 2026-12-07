# Paper S — verified point-versus-hour integration *assumption* sensitivity (2011 Idaho)

Date 2026-12-07. Status: **PASS ASSUMPTION-ONLY SENSITIVITY; PHYSICAL INTERVAL ENERGY NOT CERTIFIED.**

## Original publisher contracts, frozen sources
Wind v1 https://zenodo.org/records/18422200: `cf_wind-ons_reference_county.h5`, MD5 `0670813d0a18b688d698ca24cf67fb92`, capacity factor **instantaneous at the hour**, fixed UTC−06:00.
Utility PV v1 https://zenodo.org/records/18407660: `cf_upv_reference_county.h5`, MD5 `aba834ea4c592023bca47de2ba79e7ec`, capacity factor **instantaneous at the hour**, fixed UTC−06:00, DC capacity denominator before AC-normalization.
Demand v1 https://zenodo.org/records/18461543: `demand_EFS_REFERENCE.h5`, MD5 `7b2055d43200744a16a8c4fed68b1a17`, projected 2030 gross end-use load in **hour-ending MWh/h**, fixed UTC−06:00.

Detailed publisher admission: [PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md](PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md).

## Verified run and actual archived output
- Independent no-LP workflow: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47773999562 — SUCCESS.
- CSV and manifest: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47773999562/artifacts/16038563569.
- Reuse 2011 month-stratified replicate 0 (seed 20261316) original-source reconstructed LP hourly input traces authenticated in https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748 .
- One input profile per geography; do not count the identical 4h versus 8h input twice.
- Compare 8759 hour-ending labels t=1,...,8759, excluding the first hour (its prior point is not in the source-supported selected series). Model source 24-hour blocks were permuted; 364 synthetic block boundaries are separately summarized, not physically interpolated.

## Predeclared model-only sensitivity results

| Measure | Potential | Fleet equal-annual-tech energy |
|---|---:|---:|
| Point-held approximate 8759-hour renewable energy MWh | about 17,056,950 | about 17,056,460 |
| Hypothetical linear minus point-held total MWh | +370.091615 | +557.222849 |
| Relative difference against point-held total | +0.0022% | +0.0033% |
| Within-block hypothetical linear-minus-point MWh | −5,605.626149 | −5,809.042350 |
| Across synthetic block boundaries hypothetical linear-minus-point MWh | +5,975.717764 | +6,366.265199 |
| Sum of **absolute hourly** integration-hypothesis differences, modeled MWh | about 1,184,528 | about 1,273,783 |
| Hours where positive residual-load/deficit sign changes | 274 | 261 |

The annual near-cancellation masks substantial **hour-to-hour redistribution** between hypothetical integration schemes. Differences at permuted boundaries are not physically meaningful interpolations. Even the within-block linear estimates are an unvalidated modeling assumption because the publisher supplies hourly instantaneous samples, not continuous curves or independently measured hour integrals.

Neither annual sign cancellation nor tens/hundreds of hours changing deficit sign establishes a corrected 480-case battery value or a physical dispatch impact. All calculations are **postprocessed source-input sensitivity only**; the original source year, 2025 siting weights, future 2030 load, source-weather randomization and 480 frozen LP outputs are unchanged.

## Manuscript wording

> Original ReEDS v1 wind and utility-PV capacity factors were documented by the publisher as instantaneous values at hourly timestamps, while the EFS reference demand was supplied in hour-ending MWh/h. Therefore matching timestamp labels did not certify the direct use of point-sampled renewable CFs as hour-integrated energy. To characterize the sensitivity of the frozen model input assumption, we compared a right-endpoint hold and a hypothetical linear interpolation between successive samples for a preselected 2011 monthly-block-permutation realization in Idaho. Although integrated annual proxy differences were only +370 and +557 MWh across the two geography-weight arms (approximately +0.0022% and +0.0033%), the sums of absolute hour-level proxy differences exceeded 1.18 and 1.27 million MWh, and the sign of residual net load changed in 274 and 261 hours. The artificial 24-hour permutation boundaries contributed additional interpolation artifacts, which were separately quantified. These comparisons are sensitivity diagnostics, not independently measured renewable hourly energy or evidence that the interpolation model is physically correct.

## Admission and priorities
**Source-verified timestamps: YES. Independently verified wind/PV 1-hour energy integrals: NO. Time-interpolated source-energy join for empirical hourly physical claims: BLOCKED.** Avoid treating matching annual CF sums as validation.

To make an empirical claim: acquire independently verified interval-averaged wind/PV profiles with the matching year/timezone and capacity denominator, or integrate independently authenticated high-frequency modeled power with documented temporal weighting. Repeat baseline modeling with admitted interval-energy series only after that. Keep Paper S Draft PR #2; do not merge.
