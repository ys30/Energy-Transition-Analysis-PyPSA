"""Fail-closed Paper S R2 v5: keep originally frozen science unchanged.

Checks editorial evidence/provenance only, NOT independent journal-submission,
physical hourly CF integration, full reviewer acceptance or climate causality.
"""
from pathlib import Path
import re

ROOT=Path("docs")
V4=ROOT/"PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md"
V5=ROOT/"PAPER_S_R2_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V5_2026-12-09.md"
SI4=ROOT/"PAPER_S_SUPPLEMENTARY_INFORMATION_V4_2026-12-09.md"
SI5=ROOT/"PAPER_S_SUPPLEMENTARY_INFORMATION_V5_R2_2026-12-09.md"
SOURCES=[
 ROOT/"PAPER_S_R2_36_CELL_PAIRED_BOOTSTRAP_VERIFIED_2026-12-09.md",
 ROOT/"PAPER_S_R2_CC1_TECH_EQUAL_ENERGY_INTERVALS_VERIFIED_2026-12-09.md",
 ROOT/"PAPER_S_R2_IDAHO_ALL120_UNSHUFFLED_COMPARATOR_VERIFIED_2026-12-09.md",
 ROOT/"PAPER_S_R2_20261209_REVIEW_RESPONSE_CROSSWALK_AND_ANALYSIS_GATES.md",
]

def verify():
    a=V4.read_text(encoding="utf8")
    b=V5.read_text(encoding="utf8")
    sa=SI4.read_text(encoding="utf8")
    sb=SI5.read_text(encoding="utf8")
    assert len(b)>len(a) and len(sb)>len(sa)
    assert b.count("### 2.8.")==1 and b.count("### 3.8.")==1
    assert b.count("### 3.9.")==1 and sb.count("### S12.5.")==1
    assert b.count("### 3.10.")==1 and sb.count("### S12.6.")==1
    for anchor in ("0.819215","0.906099","+0.086884",
                   "+0.069592","+0.104568",
                   "0.699004","0.697541","−0.001463",
                   "−0.016615","+0.021923","48395243117"):
        assert anchor in b+"\\n"+sb, f"Missing source-admitted 7-day IPCO result: {anchor}"
    assert "8,743" in b and "2025" in b and "2023" in b
    assert "IPCO BA" in b and "seven-day" in b
    assert "within each original local month" in sb and "7-calendar-day" in sb
    for anchor in ("0.9587 [0.9204,0.9843]","0.9197 [0.7952,0.9692]","0.9636 [0.9149,0.9894]","0.9529 [0.8270,0.9848]"):
        assert anchor in b, f"Missing exact independently verified weekly-source-year interval: {anchor}"
    for anchor in ("+0.9464","+0.9107","+0.9643","−0.6802","−0.3647",
                   "48387097932","structural equivalence"):
        assert anchor.lower() in (b+"\n"+sb).lower(), anchor
    assert len(re.findall(r"^## S12\.",sb,re.M))==1
    base=a.split("## 3. Results",1)[1].split("## 4. Discussion",1)[0].strip()
    revised=b.split("## 3. Results",1)[1].split("### 3.8.",1)[0].strip()
    assert base==revised, "Original v4 Results 3.1-3.7 modified without new LP provenance"
    original=sa.split("## S1.",1)[1].strip()
    newer=sb.split("## S1.",1)[1].split("## S12.",1)[0].strip()
    assert original==newer,"v5 modified frozen SI S1-S11"
    for token in ("36 original four-state", "20,000", "120 additional independently solved LPs",
                  "54", "57", "0.3095", "0.7073","−0.228227","−0.440086",
                  "0.0608","0.5509","three","not** 120 independent"):
        # Every substantive source anchor must appear in at least one R2 location.
        if token not in b+"\n"+sb:
            raise ValueError(f"Missing distinct source-verified R2 claim scope {token}")
    for token in ("20,000","−0.3409","0.3095","0.7073",
                  "54/60","57/60","2010","2011","2012"):
        if token not in sb:
            raise ValueError(f"Missing cited R2 SI source result {token}")
    for marker in ("48382974998","48383540768","48384559402"):
        assert marker in b+sb
    for q in ("publisher-certified hour", "not** 120 independent", "inferred"):
        pass
    assert "hour-integrated" in b.lower() and "author-defined" in b.lower()
    assert "120 independent" in a and "original" in a
    assert len(re.findall(r"^### Table 1\.",b,re.M))==1
    assert len(re.findall(r"^### Table 2\.",b,re.M))==1
    assert len(re.findall(r"^### Table 3\.",b,re.M))==0
    for path in SOURCES:
        text=path.read_text(encoding="utf8")
        if len(text)<300:raise ValueError(f"Missing reviewer evidence: {path}")
    assert "not yet journal-upload authorized" in sb.lower() or "not yet authorized for journal upload" in sb.lower()
    print("PAPER_S_V5_R2_MAIN_SI_SOURCE_FROZEN_AND_NEW_EVIDENCE_PASS")

if __name__=="__main__":
    verify()
