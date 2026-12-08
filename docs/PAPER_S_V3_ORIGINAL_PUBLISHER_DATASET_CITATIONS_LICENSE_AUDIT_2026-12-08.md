# Paper S v3 — original publisher data-record source citation and license admission (2026-12-08)

**Status: directly checked against exact original public publisher landing pages**, not inferred from newer Zenodo versions. This audits the **record landing-page declaration**, not redistribution rights of every derived combined dataset nor independent physical hourly-energy integration.

## Verified original version v1 records

| Legacy reference | Source creator(s) and title exactly corresponding to record | Published v1 DOI | Publisher clock / data support | Publisher license |
|---|---|---|---|---|
| [63] | Mowers, Matthew; Pinchuk, Pavlo; Igwe, Victor; Mai, Trieu (2026). *ReEDS: Land-based wind profiles*. Zenodo | https://doi.org/10.5281/zenodo.18422200 | Fixed CST UTC−06:00, instantaneous CF on the hour, 2007–2013 + 2016–2023; leap year drops Dec31 | CC BY 4.0, as displayed in record |
| [64] | Sergi, Brian; Cole, Wesley; Rivers, Marie; Mowers, Matthew (2026). *ReEDS: Utility-scale PV profiles*. Zenodo | https://doi.org/10.5281/zenodo.18407660 | Same fixed-CST **instantaneous CF**, 15 source weather years; PV source CF is MW_AC,grid/MW_DC,array and **ILR 1.34** multiplies to AC-nameplate basis | CC BY 4.0, as displayed in record |
| [68] | Murphy, Caitlin; Mai, Trieu; Jadun, Paige; Ho, Jonathan; McMillan, Colin; Mayernik, Jack (2026). *ReEDS: Electricity demand profiles 2022*. Zenodo | https://doi.org/10.5281/zenodo.18461543 | Hour-ending gross load [MWh/h], 41 model years 2010–2050; 2012 temperature/calendar shape and 8760 source hours, fixed CST | CC BY 4.0, as displayed in record |
| [69] | Obika, Kodi; Cole, Wesley (2026). *ReEDS: Historical electricity demand profiles*. Zenodo | https://doi.org/10.5281/zenodo.18462671 | Gross end-use hour-ending MWh/h, same 15 source weather years, fixed CST; leap Dec31 dropped | CC BY 4.0, as displayed in record |

Exact records:
- [Wind v1](https://zenodo.org/records/18422200) — `cf_wind-ons_reference_county.h5` source MD5 `0670813d0a18b688d698ca24cf67fb92`.
- [PV v1](https://zenodo.org/records/18407660) — `cf_upv_reference_county.h5` source MD5 `aba834ea4c592023bca47de2ba79e7ec` (previously pinned in original-source GitHub audits).
- [Demand 2022 v1](https://zenodo.org/records/18461543) — `demand_EFS_REFERENCE.h5` source MD5 `7b2055d43200744a16a8c4fed68b1a17`.
- [Historical demand v1](https://zenodo.org/records/18462671) — `demand_historic.h5` source MD5 `06ca6b65088a870afafc25191dcfd6f3`.

## Additional EIA scope source

[U.S. EIA annual generator detailed data, EIA-860](https://www.eia.gov/electricity/data/eia860/) currently lists the **2025 annual data**. This documents capacity, operating status and location of surveyed generating units and is distinct from actual hourly delivered output or forecast 2030 generator construction. [EIA official FAQ](https://www.eia.gov/tools/faqs/faq.php?id=767) separates EIA-860 unit characteristics from EIA-923 generation/fuel data. A generic EIA-860 source listing is not a license for treating 2025 operating county *nameplate* weights as measured 2012 source power.

## Data-physics and license gate

- Source publisher language is definitive: original wind/PV are **instantaneous on-the-hour samples**, original 2030 load is **hour-ending**. A point-held value or an author-defined point-to-point trapezoid is a sensitivity choice, **not the measured hour-integrated generation**. This remains an unresolved physical-admission issue, even though the 120-pair scenario sensitivity passed algorithmically.
- The four **exact original Zenodo landing pages display CC BY 4.0**. This corrects the historical audit's *landing-page license status unknown*; it is a limited verified record-level license assertion, **not an unqualified grant of rights for unrelated EIA/ATB files, derived mixes or author's future Zenodo package**. Preserve authors, record, version, DOI, modification and attribution.
- No v2 product is silently substituted for the pinned v1 source, even when Zenodo marks newer releases.

## Release implication

Four original data references [63], [64], [68], [69] are now **independently verified in publisher metadata**; together with the prior 18 selected scholarly/software items, the targeted checked set is **22 distinct historical entries out of 74**, not the whole bibliography. Dataset citations appear in the main v3 Methods and selected bibliography. The remaining **52** historical entries require individual check, including an EIA source [59] where landing-page product scope (not authorship as a journal article) has been confirmed separately.

**Source record validation DOES NOT turn the four-state or Idaho simulations into empirically validated hourly grid operation.**
