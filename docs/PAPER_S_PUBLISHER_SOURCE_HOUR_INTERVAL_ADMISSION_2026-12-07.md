# Paper S — Publisher timestamp-semantics admission, 2026-12-07

**Status: EXTERNAL SOURCE SEMANTICS VERIFIED; PHYSICAL HOURLY RENEWABLE ENERGY ADMISSION STILL BLOCKED.**

## Exact publisher version and source evidence

All records below are the **v1** files whose source MD5 digests are checked by this repository. The existence of later publisher versions does not silently alter the frozen input data.

| Component | Exact publisher v1 Zenodo record | Exact authenticated file | MD5 | Publisher's value interpretation |
|---|---|---|---|---|
| Land-based wind | https://zenodo.org/records/18422200 | `cf_wind-ons_reference_county.h5` | `0670813d0a18b688d698ca24cf67fb92` | Hourly-resolution **instantaneous capacity-factor samples on the hour** |
| Utility PV | https://zenodo.org/records/18407660 | `cf_upv_reference_county.h5` | `aba834ea4c592023bca47de2ba79e7ec` | Hourly-resolution **instantaneous capacity-factor samples on the hour**, expressed as AC grid generation divided by DC module nameplate |
| EFS reference demand | https://zenodo.org/records/18461543 | `demand_EFS_REFERENCE.h5` | `7b2055d43200744a16a8c4fed68b1a17` | **Hour-ending** gross end-use load in **MWh/h** |

All three use fixed Central Standard Time (UTC−06:00). Wind and utility PV original publisher descriptions directly state that their CFs are instantaneous values **on the hour**, while the 2022 EFS electricity-demand record directly states that demand is hour-ending MWh/h. In leap years, the final day December 31 is dropped to retain 8760 records. The demand record uses 2012 weather/calendar support for its projected model years.

Official v1 record text:
- Wind: https://zenodo.org/records/18422200 — `Temporal resolution`
- PV: https://zenodo.org/records/18407660 — `Technology assumptions`, `Temporal resolution`
- Demand: https://zenodo.org/records/18461543 — `Demand assumptions`, `Temporal resolution`

## Why the existing physical hour-energy gate is still blocked

Source timestamps refer to corresponding CST **instants**, but they do **not** certify a direct equality of data support: one wind/PV CF sample is a point in time; the corresponding EFS demand value is the average over an hour-ending interval. Summing `instantaneous_generation_MW × 1h` is a *zero-order-hold modeling approximation*, not necessarily the physical hourly generated MWh. Matching MD5, latitude, county weights and timestamps verifies *provenance*, not missing intra-hour energy integration.

The published point values alone cannot identify the true integral of continuously varying generation over the preceding one-hour interval. Numerous continuous generation curves pass through the same samples but have different interval integrals. Replacing point values with a trapezoid between successive points **does not resolve that non-identifiability** without an additional smoothness/interpolation assumption and independent interval-energy evidence. The 2011 month-stratified permutation deliberately rearranges 24-hour source blocks, so interpolation **across those artificial joins** is particularly unphysical. We therefore separate nonwrap within-block from cross-block sensitivity and exclude the first synthetic hour where no preceding source sample exists in the series.

## Independent assumption sensitivity — code and acceptance

- Program: `src/energy_transition/paper_s_source_instantaneous_integration_audit.py`.
- Tests: `tests/test_paper_s_source_instantaneous_integration_audit.py`.
- GitHub Actions: `.github/workflows/paper-s-source-hour-integration-sensitivity.yml`.
- Immutable previously successful replay artifact: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748/artifacts/16035822047.
- Two unique arm inputs, chosen as `2011/month_stratified_days/replicate0/4h`; 8h has identical renewable availability by construction and is **not** falsely added as an independent point-level observation.
- Compare (a) point value held over ending hour, `P(t)×1h`, and (b) **hypothetical piecewise linear** value `[P(t−1)+P(t)]/2×1h`, for t=1,...,8759. Neither is publisher-certified hour energy. Also report changes in positive residual load, first-hour omission, exact 24-hour permutation boundaries, and balance of sum-of-hour differences.
- Fail closed if source trace files are missing, hour sequence is nonunique, 8759 ending-hour comparisons are not present, or the output asserts independently verified physical integration.
- This is no LP solve; no 480 frozen LP input or result is overwritten. It is a sensitivity of *model input assumptions*, not an inferred causal electricity market mechanism.

## Manuscript-ready caveat

> The original ReEDS v1 capacity-factor data represent instantaneous values at hourly timestamps, whereas the EFS demand profiles are reported as hour-ending gross end-use load in MWh/h; all use fixed UTC−06:00 timestamps. Although input files were independently authenticated against publisher checksums and their labeled model hours were reconciled, the use of each source CF sample as the corresponding hour's renewable generation constitutes a zero-order-hold approximation. True within-hour generation energy is not identified by instantaneous samples alone. We therefore retain results from the frozen 480-LP model as conditional analyses of the assumed hourly input profiles rather than claiming source-certified physical hourly energy integration or observed grid dispatch. Sensitivity under a hypothetical linear interpolation of adjacent point samples is reported separately, with artificial permutation-block boundaries excluded from physical interpretation.

## Admission decision

**BLOCKED**: `publisher_approved_integration_method=False`; `independent_physical_energy_integral_verified=False`. To release an empirical hourly-physics claim, identify a matching publisher hour-integrated wind and PV production profile and verify its technology-specific units (PV DC/AC nameplate, losses, interval convention, time zone, leap handling), OR supply independently validated subhourly data with documented integration. Merely selecting a point interpolation rule is not sufficient.

**Keep Paper S Draft PR #2; preserve all 480 original LPs as immutable scenario results.**
