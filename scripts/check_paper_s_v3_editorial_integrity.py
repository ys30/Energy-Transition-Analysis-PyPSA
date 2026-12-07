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
        parsed.append([re.sub(r"^\\*\\*(.*?)\\*\\*$",r"\\1",part) for part in parts])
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
    print("PAPER_S_V3_MAIN_SI_EDITORIAL_QA_PASS")
    print(f"Six strata: {len(table)}; flips: {flips}; positive: {original_pos}->{alternative_pos}")
    print("Scope: main four-state population separate; Idaho 120-pair model-only audit")


if __name__=="__main__":
    check(
      "docs/PAPER_S_INTEGRATED_ENGLISH_MANUSCRIPT_V3_2026-12-07.md",
      "docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V3_2026-12-07.md",
    )
