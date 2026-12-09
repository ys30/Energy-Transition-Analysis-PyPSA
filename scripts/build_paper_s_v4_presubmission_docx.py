"""Create clearly labeled Paper S v4 pre-submission AUTHOR-REVIEW Word files.

Only a faithful text/tables rendering. Figures are caption/placeholders linked
to verified source runs but NOT embedded publication-ready figure artwork.
Visual print-layout QA is NOT certified by this script.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
from docx import Document
from docx.shared import Inches,Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

SOURCES=[
 Path("docs/PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md"),
 Path("docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V4_2026-12-09.md"),
 Path("docs/PAPER_S_ALL_74_BIBLIOGRAPHY_AUDIT_AND_CORRECTED_REGISTER_2026-12-09.md"),
]
OUTPUTS=[
 "Paper_S_v4_Main_PreSubmission_Author_Review.docx",
 "Paper_S_v4_Supplement_PreSubmission_Author_Review.docx",
 "Paper_S_v4_74_Reference_Audit_Register.docx",
]

def clean(s):
    # Human-review output; Markdown links are converted to explicit URL text.
    s=re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",r"\1 — \2",s)
    s=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",r"\1 (\2)",s)
    return s.replace("**","").replace("&#x20;"," ").replace("`","").strip()

def build_doc(source,output,kind):
    md=source.read_text(encoding="utf8")
    doc=Document()
    sec=doc.sections[0]
    sec.top_margin=Inches(.84);sec.bottom_margin=Inches(.77)
    sec.left_margin=Inches(.95);sec.right_margin=Inches(.86)
    # Supplemental tables can have 10 numeric columns; the reference register
    # contains long four-column citation rows. Use landscape legal for review.
    if kind in ("si","refs"):
        sec.page_width=Inches(14)
        sec.page_height=Inches(8.5)
        sec.left_margin=Inches(.65);sec.right_margin=Inches(.65)
    style=doc.styles["Normal"]
    style.font.name="Aptos";style.font.size=Pt(9.5)
    style.paragraph_format.space_after=Pt(5)
    for name,size in (("Title",17),("Heading 1",13),("Heading 2",11)):
        doc.styles[name].font.name="Aptos"
        doc.styles[name].font.size=Pt(size)
    header=sec.header.paragraphs[0]
    header.text="PAPER S  |  v4 PRE-SUBMISSION AUTHOR REVIEW  |  NOT JOURNAL-RELEASED"
    header.style="Caption"
    footer=sec.footer.paragraphs[0]
    footer.text="Figures, publisher hourly energy integral and author/journal release fields remain open"
    footer.style="Caption";footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
    lines=md.splitlines()
    i=0;table_count=0
    while i<len(lines):
        line=lines[i].strip()
        if not line or line=="---":
            i+=1;continue
        if line.startswith("# "):
            doc.add_heading(clean(line[2:]),0)
        elif line.startswith("## "):
            doc.add_heading(clean(line[3:]),1)
        elif line.startswith("### "):
            doc.add_heading(clean(line[4:]),2)
        elif line.startswith("|"):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                raw=lines[i].strip().strip("|").split("|")
                cells=[clean(v).replace("\\|","|") for v in raw]
                if not all(re.fullmatch(r":?-{3,}:?",c) for c in cells):
                    rows.append(cells)
                i+=1
            if rows:
                columns=len(rows[0])
                tb=doc.add_table(rows=1,cols=columns)
                tb.style="Light Shading Accent 1"
                for row in tb.rows:
                    for cell in row.cells:
                        for para in cell.paragraphs:
                            for run in para.runs:run.font.size=Pt(8)
                for j,c in enumerate(rows[0]):tb.rows[0].cells[j].text=c
                for rr in rows[1:]:
                    if len(rr)!=columns:
                        raise ValueError(f"Markdown table inconsistent {source}: {rr}")
                    cells=tb.add_row().cells
                    for j,c in enumerate(rr):cells[j].text=c
                table_count+=1
            continue
        elif line.startswith(("- ","* ")):
            doc.add_paragraph(clean(line[2:]),style="List Bullet")
        else:
            doc.add_paragraph(clean(line))
        i+=1
    output.parent.mkdir(parents=True,exist_ok=True)
    doc.save(output)
    fresh=Document(output)
    joined="\n".join([x.text for x in fresh.paragraphs] +\n                     [cell.text for table in fresh.tables for row in table.rows for cell in row.cells])
    assert len(joined)>7000
    assert "PRE-SUBMISSION" in fresh.sections[0].header.paragraphs[0].text
    if kind=="main":
        assert "Abstract" in joined and "Conclusions" in joined
        assert "114/120" in joined and "213/1,080" in joined
        assert "Figure 4" in joined
    if kind=="si":
        assert "S10." in joined and "114" in joined
        assert table_count>=2
    if kind=="refs":
        assert table_count>=2
        assert "10.2172/1563140" in joined or "10.2172/1563140" in md
    return {
      "source":str(source),"file":str(output),"bytes":output.stat().st_size,
      "sha256":hashlib.sha256(output.read_bytes()).hexdigest(),
      "tables":table_count,"paragraphs":len(fresh.paragraphs),
      "embedded_publication_figures":False,
      "publisher_validated_integral":False,
      "visual_layout_approved":False,
      "journal_upload_authorized":False
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out-dir",type=Path,default=Path("outputs/paper_s_v4_presubmission"))
    args=p.parse_args()
    items=[build_doc(s,args.out_dir/n,kind) for s,n,kind in zip(SOURCES,OUTPUTS,["main","si","refs"])]
    manifest={
      "status":"AUTHOR_REVIEW_WORD_PACKAGE_NOT_JOURNAL_UPLOAD",
      "checked_main_results":"Four states/15 source years/1080 model value cases",
      "checked_separate_sensitivity":"Idaho 2010-2012/120 permutation pairs",
      "scoped_uncertainty":"Physical renewable point-to-hour energy still unverified",
      "source_reference_corrections":[4,41,48,49,66,74],
      "files":items,
      "journal_submission_ready":False
    }
    (args.out_dir/"PRE_SUBMISSION_V4_MANIFEST.json").write_text(
        json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PAPER_S_V4_THREE_AUTHOR_REVIEW_WORD_FILES_PASS")
    print(json.dumps({"files":[x["file"] for x in items],"status":manifest["status"]}))
if __name__=="__main__":
    main()
