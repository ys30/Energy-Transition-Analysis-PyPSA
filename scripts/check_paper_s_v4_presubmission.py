"""Paper S v4 pre-submission candidate: falsification-oriented release gating.

An automated 'PASS' is editorial/numerical coherence only. It does not clear
physical renewable hour-integration, figure visual QA, author declarations,
license scope, deposited DOI, or journal submission.
"""
from pathlib import Path
import importlib.util
import re

MAIN=Path("docs/PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md")
SI=Path("docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V4_2026-12-09.md")
REG=Path("docs/PAPER_S_ALL_74_BIBLIOGRAPHY_AUDIT_AND_CORRECTED_REGISTER_2026-12-09.md")

def check():
    main=MAIN.read_text(encoding="utf-8")
    si=SI.read_text(encoding="utf-8")
    refs=REG.read_text(encoding="utf-8")
    assert "PRE-SUBMISSION CANDIDATE / AUTHOR REVIEW" in main
    assert "NOT RELEASED FOR JOURNAL UPLOAD" in main
    assert "not an accepted journal supplement" in si.lower()
    assert "## Candidate figures, tables and evidence-bound captions" in main
    assert all(k in main for k in ("**Figure 1", "**Figure 2", "**Figure 3", "**Figure 4",
                                    "**Table 1", "**Table 2", "**Supplementary model-controls table",
                                    "Supplementary Table S10"))
    # Results already typeset Tables 1/2; caption ledger must not create
    # a second incompatible Table 1/2/3 declaration.
    assert len(re.findall(r"^### Table 1\.",main,re.M))==1
    assert len(re.findall(r"^### Table 2\.",main,re.M))==1
    assert len(re.findall(r"^### Table 3\.",main,re.M))==0
    assert "Table 1 (already typeset in Results §3.3" in main
    assert "Table 2 (already typeset in Results §3.4" in main
    assert "no Table 3 is claimed to exist in the main text" in main
    assert "Figure 1 schematic and Figure 3 Colorado wind-share contrast" in main
    assert "source-audited plot run 48376355761" in main
    assert "source plotting and image structure verified" in main
    assert "four years, not the full 15-year" in main
    assert "journal-scale visual approval pending" in main.lower()
    assert "not a target-journal-compliant final bibliography" in main.lower()
    assert "hour-ending" in main and "instantaneous" in main
    assert "1,080" in main and "114/120" in main and "6/120" in main
    assert "not 120 independent" in main or "not** be treated as 120 independent" in main
    assert "2030" in main and "EIA 2025" in main
    assert "2030" in si and "120" in si
    bibliog=refs.split("## All 74 entries, corrected source strings and check evidence",1)[1]
    assert len(re.findall(r"^\| \[\d+\] \|",bibliog,re.M))==74
    for old,new in (
        ("[4]","10.1038/s41467-019-11161-5"),
        ("[41]","10.1016/j.isci.2023.107074"),
        ("[48]","10.2172/1563140"),
        ("[49]","10.2172/1788425"),
        ("[66]","Schlecht"),
        ("[74]","distinct generator-inventory survey"),
    ):
        assert old in refs and new in refs, (old,new)
    src=Path("scripts/check_paper_s_v3_editorial_integrity.py")
    spec=importlib.util.spec_from_file_location("paper_s_v3_check",src)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.check(str(MAIN),str(SI))
    # All previously source-audited numerical Results 3.1–3.7 are frozen.
    # Version 4 is an editorial release candidate, not an unsanctioned rerun.
    prev=Path("docs/PAPER_S_INTEGRATED_ENGLISH_MANUSCRIPT_V3_2026-12-07.md").read_text(encoding="utf-8")
    prev_results=prev.split("## 3. Results",1)[1].split("## 4. Discussion",1)[0]
    new_results=main.split("## 3. Results",1)[1].split("## 4. Discussion",1)[0]
    if prev_results!=new_results:
        raise ValueError("V4 modified originally audited main Results 3.1–3.7")
    old_si=Path("docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V3_2026-12-07.md").read_text(encoding="utf-8")
    old_main_si=old_si.split("## S1.",1)[1]
    new_main_si=si.split("## S1.",1)[1].split("## S11.",1)[0]
    if old_main_si.rstrip()!=new_main_si.rstrip():
        raise ValueError("V4 modified source-audited original SI S1–S10")
    print("PAPER_S_V4_PRESUBMISSION_EDITORIAL_GATE_PASS")
    print("Automated pass only; source-hour physical, figures and author releases BLOCKED")

if __name__=="__main__":
    check()
