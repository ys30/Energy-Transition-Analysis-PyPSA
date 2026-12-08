# Paper S v3 — 74-reference bibliography triage and targeted verified corrections

Date: 2026-12-07. This document does **not** certify 74 source identities. It distinguishes machine-readable numbering and DOI syntax from selectively independently verified publisher bibliographic details.

## Machine structural audit

Historical frozen extraction: [74 entries source text](PAPER_S_74_BIBLIOGRAPHY_SOURCE_EXTRACT_2026-11-23.md). Entries are numbered contiguously **1–74**, with no duplicated or missing numbers (direct content examination). Seven entry IDs lack `doi.org` links: **17, 41, 48, 49, 59, 70, 74**. Five are institutional datasets/reports/sites and can reasonably lack a journal DOI; this is **not** itself an error. No claim of systematic full-text or independent source verification follows from a DOI's syntactic presence.

Reproducible script: `scripts/check_paper_s_74_bibliography_structure.py`. It checks count, numbering, URL-like DOI tokens, duplicate tokens and malformed whitespace, and produces JSON; it sets `publisher_metadata_validated_by_this_script=false`.

## Specific corrections independently verified today

| Legacy ID | Problem in source extraction | Publisher-supported correction | Decision |
|---|---|---|---|
| **[4]** | Original Nature Communications DOI URL reads `https://doi.org/10.1038/s41467- 019-11161-5`, **embedded space** breaks link | Canonical DOI **https://doi.org/10.1038/s41467-019-11161-5**, supported by [PubMed](https://pubmed.ncbi.nlm.nih.gov/31363084/) and [University of Michigan](https://css.umich.edu/publications/research-publications/role-energy-storage-deep-decarbonization-electricity-production). Note an [author correction](https://www.nature.com/articles/s41467-019-11778-6) also exists; do not silently conflate paper with correction. | Fix canonical URL in **new curated submission list**; keep original extraction as historical provenance |
| **[41]** | Original citation of Roth & Schill 2023 *iScience* 26(7) gives only arXiv preprint; no published article DOI | Published title *Geographical balancing of wind power decreases storage needs in a 100% renewable European power sector*, **iScience 26, 107074 (2023)**, DOI **https://doi.org/10.1016/j.isci.2023.107074**; confirm with [publisher](https://www.sciencedirect.com/science/article/pii/S2589004223011513) and [institutional index](https://www.diw.de/de/diw_01.c.875520.de/publikationen/externe_referierte_aufsaetze/2023_0007/geographical_balancing_of_wind_power_decreases_storage_needs_in_a_100__renewable_european_power_sector.html). Keep preprint arXiv 2211.16419 as optional secondary link. | Use **published version** in curated bibliography |
| **[60]** | Sampling-rate paper should be linked to source-hour caveats, not cited as proof that an unobserved ReEDS hourly integral exists | Mikofski et al. (2023), *Effects of Solar Resource Sampling Rate and Averaging Interval on Hourly Modeling Errors*, **IEEE J. Photovoltaics 13(2), 202–207**, DOI **https://doi.org/10.1109/JPHOTOV.2023.3238512**, metadata confirmed by [University of Arizona](https://experts.arizona.edu/en/publications/effects-of-solar-resource-sampling-rate-and-averaging-interval-on/). | Legitimate general motivation for interval/averaging sensitivity; **not** independent ReEDS v1 physical-generation validation |
| **[24]** | Model-resolution article relevant to representative-hour and chronology limitations; DOI present | *Impact of model resolution on scenario outcomes for electricity sector system expansion*, *Energy* 163, 1231–1244 (2018), DOI **https://doi.org/10.1016/j.energy.2018.08.015**; metadata supported by [original publisher](https://www.sciencedirect.com/science/article/pii/S0360544218315238). | Can support literature framing; does not identify this study's optimizer parameters |
| **[30]** | Confirm ERL authors, title and DOI before using as source-year variability citation | Kumler et al. (2019), *Inter-annual variability of wind and solar electricity generation and capacity values in Texas*, *Environmental Research Letters* 14, 044032, DOI **https://doi.org/10.1088/1748-9326/aaf935**; [publisher](https://doi.org/10.1088/1748-9326/aaf935). | Supports relevance of interannual resource variability; not independent proof of 15 authentic ReEDS v1 source years |

## Bounded literature-to-claim placement

- Main Introduction: published storage valuation and temporal aggregation sources ([1], [19], [21], [24], [41]); avoid generic citation padding.
- Main Methods source-hour limitations / separate Idaho falsification: [60] as a *methodological analogy* only. ReEDS original publisher Zenodo products, not Mikofski et al., govern exact native source clock.
- Main Methods weather-year scope: [30] supports why multiple years matter; our publisher HDF5 and SHA audits govern **which** exact years are used.
- Main manuscript currently has six selective externally checked references; **do not** drop the remaining historical 74 list into v3 as a supposedly peer-checked bibliography without substantive review.
- Other entries remain unverified unless separately documented, even if their DOI URL is well-formed.

## Submission blockers still open

Full references need reconciliation of all in-text mentions against verified journal metadata and source version/DOI. Dataset authors and version identities must be checked on exact original Zenodo landing pages. The figure licensing, independently certified renewable hour-integration, source-vintage caveats, target-journal formatting, author statements and archival DOI remain unresolved. No frozen LP outputs are modified by this bibliography audit.


## Additional four original bibliography entries checked on 2026-12-08 (published metadata, bounded relevance)

The following **four additional legacy entries** were checked against publisher or institutional records, beyond the ten previously cited core references (14 source-level reviewed scholarly/software references total). Note that verifying original metadata and relevance does not certify the manuscript's own model or establish an hour-integrated physical input.

| Legacy ID | Confirmed publication | Evidence URL | Appropriate use |
|---|---|---|---|
| [3] | Schill, W.-P., & Zerrahn, A. (2018). *Long-run power storage requirements for high shares of renewables: Results and sensitivities*. *Renewable and Sustainable Energy Reviews* **83**, 156–171. DOI [10.1016/j.rser.2017.05.205](https://doi.org/10.1016/j.rser.2017.05.205) | [Original publisher](https://www.sciencedirect.com/science/article/pii/S1364032117308419); [DIW Berlin](https://www.diw.de/de/diw_01.c.563064.de/publikationen/externe_referierte_aufsaetze/2018_0000/long-run_power_storage_requirements_for_high_shares_of_renewables__results_and_sensitivities.html) | Storage-duration results' sensitivity to system input assumptions; *not* an independent prediction of this paper's fleet siting |
| [7] | Bistline, J., Cole, W., Damato, G., DeCarolis, J., Frazier, W., Linga, V., et al. (2020). *Energy storage in long-term system models: A review of considerations, best practices, and research needs*. *Progress in Energy* **2**(3), 032001. DOI [10.1088/2516-1083/ab9894](https://doi.org/10.1088/2516-1083/ab9894) | [IOP publisher](https://doi.org/10.1088/2516-1083/ab9894); [research institution catalog](https://research-hub.nlr.gov/en/publications/energy-storage-in-long-term-system-models-a-review-of-considerati/) | Methodological context on representation of storage in long-term models; not proof of battery project's net economic returns |
| [18] | Poncelet, K., Delarue, E., Six, D., Duerinck, J., & D'haeseleer, W. (2016). *Impact of the level of temporal and operational detail in energy-system planning models*. *Applied Energy* **162**, 631–643. DOI [10.1016/j.apenergy.2015.10.100](https://doi.org/10.1016/j.apenergy.2015.10.100) | [Publisher](https://www.sciencedirect.com/science/article/pii/S0306261915013276); [KU Leuven list](https://www.mech.kuleuven.be/en/tme/research/energy_environment/PublicationsEnergyandenvironment/Journalpapers.html) | Differences in optimization results caused by model time slices, representative periods and operational detail; source-point physical integration not established |
| [22] | Hoffmann, M., Kotzur, L., Stolten, D., & Robinius, M. (2020). *A Review on Time Series Aggregation Methods for Energy System Models*. *Energies* **13**(3), 641. DOI [10.3390/en13030641](https://doi.org/10.3390/en13030641) | [Publisher](https://www.mdpi.com/1996-1073/13/3/641); [RWTH index](https://publications.rwth-aachen.de/record/787919) | Temporal aggregation risks for SOC and chronology, including continuity/extreme-period constraints; does not validate physical ReEDS energy semantics |

**Updated accounting:** Four added checked articles expand the selectively reviewed manuscript subset from 10 to **14** bibliographic entries. This is **not** verification of all 74, no DOI minted, no new numerical LP evidence.
