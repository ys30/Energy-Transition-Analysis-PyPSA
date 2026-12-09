"""Create clearly labeled Paper S v5 R2 pre-submission AUTHOR-REVIEW Word files.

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
 Path("docs/PAPER_S_R2_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V5_2026-12-09.md"),
 Path("docs/PAPER_S_SUPPLEMENTARY_INFORMATION_V5_R2_2026-12-09.md"),
 Path("docs/PAPER_S_ALL_74_BIBLIOGRAPHY_AUDIT_AND_CORRECTED_REGISTER_2026-12-09.md"),
]
OUTPUTS=[
 "Paper_S_v5_Main_PreSubmission_Author_Review.docx",
 "Paper_S_v5_Supplement_PreSubmission_Author_Review.docx",
 "Paper_S_v5_74_Reference_Audit_Register.docx",
]

def clean(s):
    # Human-review output; Markdown links are converted to explicit URL text.
    s=re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",r"\1 — \2",s)
    s=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",r"\1 (\2)",s)
    return s.replace("**","").replace("&#x20;"," ").replace("`","").strip()

def build_doc(source,output,kind,figures_dir=None):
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
    header.text="PAPER S  |  v5 R2 PRE-SUBMISSION AUTHOR REVIEW  |  NOT JOURNAL-RELEASED"
    header.style="Caption"
    footer=sec.footer.paragraphs[0]
    footer.text="Figures, publisher hourly energy integral and author/journal release fields remain open"
    footer.style="Caption";footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
    lines=md.splitlines()
    i=0;table_count=0;embedded_figures=[]
    source_figures={
      "**Figure 1 ":"Figure_1_Source_Version_And_Model_Scope_Schematic.png",
      "**Figure 2 ":"paper_s_96lp_weather_x_county_siting_main_figure.png",
      "**Figure 3 ":"Figure_3_CO_R2_WindShare_25_40_50_60_75.png",
      "**Figure 4 ":"Figure_D1_3x3_spatial_weight_effect_median.png",
    }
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
                if any(len(rr)!=columns for rr in rows):
                    raise ValueError(f"Markdown table inconsistent {source}")
                # Wide numerical grids and the 74-row bibliography are legible
                # only when reflowed as short label/value record tables.
                # Preserve EVERY source field; do not shrink to 5-point type.
                reflow=(columns>=7 or (kind=="refs" and len(rows)>25))
                if reflow:
                    for idx,record in enumerate(rows[1:],start=1):
                        doc.add_heading(f"Record {idx}: {record[0]}",level=3)
                        tb=doc.add_table(rows=0,cols=2)
                        tb.style="Light Shading Accent 1"
                        tb.autofit=False
                        tb.columns[0].width=Inches(2.0)
                        tb.columns[1].width=Inches(9.0 if kind!="main" else 4.6)
                        for name,value in zip(rows[0],record):
                            cells=tb.add_row().cells
                            cells[0].text=name
                            cells[1].text=value
                        table_count+=1
                else:
                    tb=doc.add_table(rows=1,cols=columns)
                    tb.style="Light Shading Accent 1"
                    for j,c in enumerate(rows[0]):tb.rows[0].cells[j].text=c
                    for rr in rows[1:]:
                        cells=tb.add_row().cells
                        for j,c in enumerate(rr):cells[j].text=c
                    table_count+=1
            continue
        elif line.startswith(("- ","* ")):
            doc.add_paragraph(clean(line[2:]),style="List Bullet")
        else:
            matching_figure=next((figure_name for prefix,figure_name in source_figures.items()
                                  if kind=="main" and figures_dir is not None
                                  and line.startswith(prefix)),None)
            if matching_figure:
                source_file=figures_dir/matching_figure
                if not source_file.is_file():
                    raise FileNotFoundError(f"Source-verified figure unavailable: {source_file}")
                doc.add_picture(str(source_file),width=Inches(6.35))
                # Figure and caption stay adjacent; avoid orphaned captions
                # on the previous page, while keeping text and pixels unchanged.
                doc.paragraphs[-1].paragraph_format.keep_with_next=True
                cap=doc.add_paragraph(clean(line))
                cap.paragraph_format.keep_together=True
                embedded_figures.append(matching_figure)
            else:
                doc.add_paragraph(clean(line))
        i+=1
    output.parent.mkdir(parents=True,exist_ok=True)
    doc.save(output)
    fresh=Document(output)
    joined="\n".join([x.text for x in fresh.paragraphs] +
                     [cell.text for table in fresh.tables for row in table.rows for cell in row.cells])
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
      "four_original_figures_source_checked":len(embedded_figures)==4,
      "embedded_source_illustrations":embedded_figures,
      "publisher_validated_integral":False,
      "visual_layout_approved":False,
      "journal_upload_authorized":False
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out-dir",type=Path,default=Path("outputs/paper_s_v5_presubmission"))
    p.add_argument("--figures-dir",type=Path,default=None)
    args=p.parse_args()
    items=[build_doc(s,args.out_dir/n,kind,args.figures_dir) for s,n,kind in zip(SOURCES,OUTPUTS,["main","si","refs"])]
    manifest={
      "status":"AUTHOR_REVIEW_WORD_PACKAGE_NOT_JOURNAL_UPLOAD",
      "checked_main_results":"Four states/15 source years/1080 model value cases",
      "checked_separate_sensitivity":"Idaho 2010-2012/120 permutation pairs and independently joined unshuffled controls",
      "r2_source_year_bootstrap_36_cells":True,
      "r2_separately_matched_wind_pv_energy_120_lp_existing":True,
      "r2_idaho_120_exact_year_no_shuffle_controls":True,
      "scoped_uncertainty":"Physical renewable point-to-hour energy still unverified",
      "source_reference_corrections":[4,41,48,49,66,74],
      "files":items,
      "journal_submission_ready":False,
      "illustrated_main_with_verified_subset":bool(items[0]["embedded_source_illustrations"])
    }
    (args.out_dir/"PRE_SUBMISSION_V5_MANIFEST.json").write_text(
        json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PAPER_S_V5_THREE_AUTHOR_REVIEW_WORD_FILES_PASS")
    print(json.dumps({"files":[x["file"] for x in items],"status":manifest["status"]}))
if __name__=="__main__":
    main()
