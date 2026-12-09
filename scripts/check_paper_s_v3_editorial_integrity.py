"""Fail-closed editorial integrity checks for Paper S manuscript/SI v3.

This checks *internal coherence and documented provenance*, NOT external
source-hour physical validity, bibliographic authenticity or journal layout.
"""
from pathlib import Path
import re


def check(manuscript: str, supplement: str) -> None:
    main=Path(manuscript).read_text(encoding="utf-8")
    si=Path(supplement).read_text(encoding="utf-8")
    required_main=[
        "### 2.7. Separately scoped Idaho",
        "### 3.7. Idaho chronology-shuffle",
        "1,080", "114/120", "6/120", "2,489–2,933",
        "PAPER_S_PHASE_XI_FULL_120_INTERVAL_SENSITIVITY_VERIFIED_2026-12-07.md",
        "PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md",
        "publisher-certified", "three source-weather years",
        "### 3.1.", "## 4. Discussion",
    ]
    required_si=[
        "## S10. Separate Idaho",
        "## S9. Audit references",
        "480 *original* LP cases",
        "480 additional LP solutions",
        "114 retain", "6 reverse", "97/120", "103/120",
        "2012 | week blocks | −0.008678 | +0.030752",
        "16097561897",
        "publisher-authorized",
    ]
    for label,body,checks in (("manuscript",main,required_main),
                              ("supplement",si,required_si)):
        for text in checks:
            if text not in body:
                raise ValueError(f"{label} lacks expected evidence text: {text!r}")
    if len(re.findall(r"^### 3\.7\.",main,re.MULTILINE))!=1:
        raise ValueError("Manuscript subsection 3.7 is missing or duplicated")
    if len(re.findall(r"^## S10\.",si,re.MULTILINE))!=1:
        raise ValueError("Supplementary S10 is missing or duplicated")
    table=[line for line in si.splitlines()
           if re.match(r"^\| 201[012] \|",line)]
    if len(table)!=6:
        raise ValueError("Six-stratum table must contain exactly six rows")
    parsed=[]
    for row in table:
        parts=[p.strip() for p in row.strip("|").split("|")]
        if len(parts)!=10:
            raise ValueError("Six-stratum table column count differs")
        parsed.append([part.strip("*") for part in parts])
    flips=sum(int(p[8]) for p in parsed)
    original_pos=sum(int(p[6]) for p in parsed)
    alternative_pos=sum(int(p[7]) for p in parsed)
    if (flips,original_pos,alternative_pos)!=(6,97,103):
        raise ValueError("120-pair sign-count table inconsistent with verified manifest")
    if not any("2012"==p[0] and p[1]=="week blocks" and p[8]=="4"
               for p in parsed):
        raise ValueError("2012 week-block four-flip stratum missing")
    if "not 120 independent" not in main.lower() and (
        "not** be treated as 120 independent" not in main.lower()):
        raise ValueError("Missing scope warning about chronology shuffles")
    if "not independently" not in main.lower():
        raise ValueError("Missing source-energy admission disclaimer")
    # Curated references are a reviewed subset, not the original 74-entry list.
    # Require one-to-one DOI coverage and in-text attribution for each of 38
    # author-year citations, with no duplicate DOI that could mask an error.
    core={
        "Zerrahn et al., 2018":"10.1016/j.euroecorev.2018.07.004",
        "Sepulveda et al., 2018":"10.1016/j.joule.2018.08.006",
        "Merrick, 2016":"10.1016/j.eneco.2016.08.001",
        "Kotzur et al., 2018":"10.1016/j.renene.2017.10.017",
        "Virtanen et al., 2020":"10.1038/s41592-019-0686-2",
        "Brown et al., 2018":"10.5334/jors.188",
        "Mallapragada et al., 2018":"10.1016/j.energy.2018.08.015",
        "Kumler et al., 2019":"10.1088/1748-9326/aaf935",
        "Roth & Schill, 2023":"10.1016/j.isci.2023.107074",
        "Mikofski et al., 2023":"10.1109/JPHOTOV.2023.3238512",
        "Schill & Zerrahn, 2018":"10.1016/j.rser.2017.05.205",
        "Bistline et al., 2020":"10.1088/2516-1083/ab9894",
        "Poncelet et al., 2016":"10.1016/j.apenergy.2015.10.100",
        "Hoffmann et al., 2020":"10.3390/en13030641",
        "Jafari et al., 2022":"10.1016/j.rser.2022.112077",
        "Dowling et al., 2020":"10.1016/j.joule.2020.07.007",
        "Sepulveda et al., 2021":"10.1038/s41560-021-00796-8",
        "Denholm & Mai, 2019":"10.1016/j.renene.2018.06.079",
        "Maclaurin et al., 2021":"10.2172/1563140",
        "Frysztacki et al., 2021":"10.1016/j.apenergy.2021.116726",
        "Bistline, 2021":"10.1088/1748-9326/ac10df",
        "Pfenninger, 2017":"10.1016/j.apenergy.2017.03.051",
        "Staffell & Pfenninger, 2018":"10.1016/j.energy.2017.12.051",
        "Zeyringer et al., 2018":"10.1038/s41560-018-0128-x",
        "Hörsch & Brown, 2017":"10.1109/EEM.2017.7982024",
        "Krishnan & Cole, 2016":"10.1109/PESGM.2016.7741996",
        "Bloomfield et al., 2016":"10.1088/1748-9326/11/12/124025",
        "Shaner et al., 2018":"10.1039/C7EE03029K",
        "Tong et al., 2021":"10.1038/s41467-021-26355-z",
        "Ruhnau & Qvist, 2022":"10.1088/1748-9326/ac4dc8",
        "Hilbers et al., 2019":"10.1016/j.apenergy.2019.04.110",
        "Craig et al., 2022":"10.1016/j.joule.2022.05.010",
        "Draxl et al., 2015":"10.1016/j.apenergy.2015.03.121",
        "Sengupta et al., 2018":"10.1016/j.rser.2018.03.003",
        "Pfenninger & Staffell, 2016":"10.1016/j.energy.2016.08.060",
        "Staffell & Pfenninger, 2016":"10.1016/j.energy.2016.08.068",
        "Lopez et al., 2021":"10.1016/j.energy.2021.120044",
        "Mai et al., 2021":"10.1016/j.energy.2021.119998",
    }
    if len(core)!=38 or len(set(core.values()))!=38:
        raise ValueError("Curated citation register not 38 unique sources")
    refsec=main.split("## Selected externally checked scholarly and software references (partial; not a final bibliography)",1)
    if len(refsec)!=2:
        raise ValueError("Curated bibliography section missing")
    references=refsec[1].split("## Author and editorial release fields",1)[0]
    body=refsec[0]
    for name,doi in core.items():
        if name not in body:
            raise ValueError(f"Selected verified source never cited in prose: {name}")
        if references.count("https://doi.org/"+doi)!=1:
            raise ValueError(f"Selected bibliography DOI missing or duplicated: {doi}")
    if "38 selected scholarly" not in references:
        raise ValueError("Current curated subset count outdated")
    # Four original v1 publisher datasets must be exactly cited in Methods
    # and in the separate publisher-source bibliography, never silently v2.
    publisher={
        "Mowers et al., 2026":"10.5281/zenodo.18422200",
        "Sergi et al., 2026":"10.5281/zenodo.18407660",
        "Murphy et al., 2026":"10.5281/zenodo.18461543",
        "Obika & Cole, 2026":"10.5281/zenodo.18462671",
    }
    pubsec=main.split("## Original publisher dataset citations (exact pinned v1 records)",1)
    if len(pubsec)!=2:
        raise ValueError("Original v1 publisher dataset bibliography missing")
    pubrefs=pubsec[1].split("## Author and editorial release fields",1)[0]
    for name,doi in publisher.items():
        if name not in body:
            raise ValueError(f"Publisher dataset not cited in Methods: {name}")
        if pubrefs.count("https://doi.org/"+doi)!=1:
            raise ValueError(f"Original source DOI duplicated/missing: {doi}")
    for required in ("CC BY 4.0","instantaneous on-the-hour","hour-ending MWh/h"):
        if required not in main:
            raise ValueError(f"Publisher-record source gate omitted: {required}")
    # EIA 2025 and the exact revised 2025 ATB v2 workbook are distinct
    # institution/publisher citations, not part of the 20-paper subset.
    official=main.split("## Official EIA and ATB data-source citations (scoped to source identity)",1)
    if len(official)!=2:
        raise ValueError("Official EIA/ATB bibliography missing")
    official_refs=official[1].split("## Original publisher dataset citations",1)[0]
    for token in ("https://www.eia.gov/electricity/data/eia860/",
                  "https://data.openei.org/submissions/8759",
                  "2025_v2_Workbook_11-11-2026.xlsx"):
        if token not in official_refs:
            raise ValueError(f"Missing exact public primary data source: {token}")
    if "Operable worksheet includes operating, standby and out-of-service" not in main:
        raise ValueError("EIA-860 Operable is incorrectly conflated with currently operating")
    print("PAPER_S_V3_MAIN_SI_EDITORIAL_QA_PASS")
    print(f"Six strata: {len(table)}; flips: {flips}; positive: {original_pos}->{alternative_pos}")
    print("Scope: main four-state population separate; Idaho 120-pair model-only audit")


if __name__=="__main__":
    check(
      "docs/PAPER_S_INTEGRATED_ENGLISH_MANUSCRIPT_V3_2026-12-07.md",
      "docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V3_2026-12-07.md",
    )
