# Paper S — publisher temporal semantics and v1/v3 compatibility gate (2026-12-10)

**ANALYSIS / SOURCE-PROVENANCE LEDGER — NOT MANUSCRIPT.** No LP solve, no replacement source download, no alteration to v1 source-authenticated 15-year results.

## Publisher primary-source facts
1. [ReEDS wind county v1, Zenodo 18422200](https://zenodo.org/records/18422200): 15 weather years (2007–2013, 2016–2023), UTC−06:00 Central Standard Time (no DST), **hourly on-the-hour instantaneous** native capacity factor. Original locked `cf_wind-ons_reference_county.h5` MD5 `0670813d0a18b688d698ca24cf67fb92`.
2. [ReEDS utility-scale PV county v1, Zenodo 18407660](https://zenodo.org/records/18407660): the same time semantics; v1 native `cf_upv_reference_county.h5` MD5 `aba834ea4c592023bca47de2ba79e7ec`. Publisher explicitly states PV `MW_AC,grid/MW_DC,array` and conversion by ILR=1.34 to `MW_AC,grid/MW_AC,nameplate`. Retain technology-specific denominators in source spectral diagnostics; do not silently assume v1 CF is AC-nameplate.
3. [ReEDS EFS 2022 demand v1, Zenodo 18461543](https://zenodo.org/records/18461543): *hour-ending* demand `MWh/h`, same CST UTC−06:00; 2012 reference weather calendar; December 31 of leap 2012 dropped for 8760 points. Common timestamp is insufficient to establish equivalent measurement support.
4. [ReEDS PV v3, Zenodo 18826700](https://zenodo.org/records/18826700): **UTC on-hour instantaneous**, site ID columns with scale 0.0001, resource-site `cf_upv_reference.h5` (not v1 county-class `cf_upv_reference_county.h5`). This requires geographic aggregation, site-to-county mapping and v3 metadata handling to make comparisons with v1. It is NOT a drop-in replacement of publisher-MD5-pinned county v1.
5. [ReEDS wind v3, Zenodo 18827074](https://zenodo.org/records/18827074): updated resource version with UTC on-hour instantaneous semantics and changed spatial file interfaces. Verify full archive schema/metadata before any numeric cross-version use; do not infer a v3 correction to v1 or assume physically integrated hourly energy.
6. Main publisher sources remain point samples for v1 and v3; neither release wording certifies `integral_{h-1}^h CF(t) dt` as provided physical hourly production.

## Mandatory gates for any independent version-comparison experiment
- Lock original publisher source record *and file MD5*, as well as newer version and file MD5. Record differences at file/key/schema level. Do not merge v1 county columns with v3 site IDs.
- Convert timezone representations by verifying *actual original timestamp arrays* and avoid treating UTC labels as original CST timestamps. UTC−06:00 conversion alone does not address within-hour instantaneous vs hour-ending energy.
- Preserve 8760 original year semantics including source leap-day handling and each weather-year cohort. Verify exact year keys and no silent overlap/shift.
- Preserve PV technology units: DC-array denominator versus AC-nameplate ratio; ILR applied only where source and LP conversion demand it, not indiscriminately to spectral comparisons.
- Require an independently validated integration convention or subhourly production timeseries before labeling source-point LP results `physically hourly MWh certified`.
- A synthetic mathematical proof of nonidentifiability (GitHub Actions [48679561500](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48679561500)) establishes only what point samples *cannot identify*. Historical point-hold vs trapezoid LP sensitivity [47904861122](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122) tests conditional alternative assumptions, not the correct physical integral.

## Decision
**V1 full 15-year LP study is retained, with conditional hourly-input approximation explicitly disclosed. Publisher hour-integrated generation: UNRESOLVED. V3 cross-version substitution: NOT ADMITTED.** The verified 15-year county smoothing / exact LP join remains valid for its clearly defined source-native instantaneous-CF model, but no independently verified market-MWh/reliability interpretation is promoted by this ledger.

The main manuscript, SI, tables, figures, response letters and submission packages belong **only to local author-review artifacts**; do not put new paper prose in GitHub.
