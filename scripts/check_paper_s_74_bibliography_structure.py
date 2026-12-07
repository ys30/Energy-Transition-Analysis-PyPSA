"""Audit the historical 74-entry bibliography without declaring it verified.

The historical extraction remains immutable. This performs only structure,
DOI-token syntax, repeated DOI and status/scope checks; bibliographic truth
requires independent publisher/source review.
"""
from pathlib import Path
import json,re

SOURCE=Path("docs/PAPER_S_74_BIBLIOGRAPHY_SOURCE_EXTRACT_2026-11-23.md")
OUT=Path("docs/PAPER_S_V3_BIBLIOGRAPHY_74_MACHINE_QA_2026-12-07.json")
PATTERN=re.compile(r"^\[(\d+)\]\s+(.+)$",re.M)
DOI=re.compile(r"https?://doi\.org/([^\s)]+)",re.I)
FORM=re.compile(r"^10\.\d{4,9}/\S+$",re.I)

def audit(text):
    records=[(int(m.group(1)),m.group(2)) for m in PATTERN.finditer(text)]
    ids=[id for id,_ in records]
    if len(ids)!=74 or ids!=list(range(1,75)):
        raise ValueError(f"Historical bibliography IDs missing or reordered: {ids}")
    entries=[]
    for id,body in records:
        matches=list(DOI.finditer(body))
        tokens=[m.group(1).rstrip(".,;") for m in matches]
        issues=[]
        if len(matches)>1:issues.append("MULTIPLE_DOI_LINKS_REVIEW")
        if "doi.org/" in body and not matches:
            issues.append("MALFORMED_DOI_URL")
        if matches:
            for m,token in zip(matches,tokens):
                if not FORM.fullmatch(token):
                    issues.append("BAD_DOI_TOKEN")
                if re.match(r"\s+[-\d]",body[m.end():]):
                    issues.append("DOI_MAY_HAVE_INTERNAL_WHITESPACE")
        else:issues.append("NO_DOI_LINK_MAY_BE_EXPECTED_FOR_DATA_OR_REPORT")
        entries.append({"legacy_id":id,"doi_tokens":tokens,"issues":sorted(set(issues)),
                        "status":"UNVERIFIED_METADATA_REQUIRES_PUBLISHER_CHECK"})
    bydoi={}
    for e in entries:
        for token in e["doi_tokens"]:
            bydoi.setdefault(token.lower(),[]).append(e["legacy_id"])
    duplicates={k:v for k,v in bydoi.items() if len(v)>1}
    return {"status":"STRUCTURAL_QA_ONLY_NOT_74_REFERENCES_VERIFIED",
            "count":len(entries),"complete_numbering":True,
            "doi_link_entry_count":sum(bool(e["doi_tokens"]) for e in entries),
            "entries_without_doi_link":[e["legacy_id"] for e in entries if not e["doi_tokens"]],
            "flagged_entries":{str(e["legacy_id"]):e["issues"] for e in entries
                               if "DOI_MAY_HAVE_INTERNAL_WHITESPACE" in e["issues"]
                               or "BAD_DOI_TOKEN" in e["issues"]},
            "duplicate_doi_tokens":duplicates,
            "publisher_metadata_validated_by_this_script":False,
            "entries":entries}

def main():
    result=audit(SOURCE.read_text(encoding="utf-8"))
    OUT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    assert result["count"]==74
    assert result["status"]=="STRUCTURAL_QA_ONLY_NOT_74_REFERENCES_VERIFIED"
    print("PAPER_S_74_REFERENCE_STRUCTURE_QA_PASS")
    print("DOI-linked:",result["doi_link_entry_count"])
    print("No DOI:",result["entries_without_doi_link"])
    print("Flags:",result["flagged_entries"])
if __name__=="__main__":main()
