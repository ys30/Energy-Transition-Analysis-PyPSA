"""Repository-wide static inventory of PV conversions and LP cost coefficients.

An inventory is not proof of correctness: it enumerates parseable Python source
paths, AST calls, literal defaults and contextual conversions, and flags unknowns.
No LP is run; publication manuscript is not stored in this repository.
"""
from __future__ import annotations
import ast, argparse, csv, json, hashlib
from pathlib import Path

WATCH={"solve_zone","normalized_pv_ac_cf","modeled_hourly_cf"}
PRICE={"renewable_unit_cost","firm_unit_cost"}
CONVERSION={"normalized_pv_ac_cf","ILR","pv_ac","pv_dc","photovoltaic"}

def name(f):
    if isinstance(f,ast.Name):return f.id
    if isinstance(f,ast.Attribute):return f.attr
    return ""

def inventory(root):
    paths=sorted((root/"src"/"energy_transition").rglob("*.py"))
    rows=[];parse_errors=[]
    for path in paths:
        text=path.read_text(encoding="utf-8")
        try:tree=ast.parse(text,filename=str(path))
        except SyntaxError as e:
            parse_errors.append({"path":str(path.relative_to(root)),"error":str(e)})
            continue
        lines=text.splitlines()
        for node in ast.walk(tree):
            if not isinstance(node,ast.Call):continue
            target=name(node.func)
            if target not in WATCH:continue
            kws={k.arg:k.value for k in node.keywords}
            def literal(k):
                v=kws.get(k)
                return v.value if isinstance(v,ast.Constant) else ("<default/derived>" if v is None else "<dynamic>")
            snippet=" ".join(lines[max(node.lineno-2,0):min(node.end_lineno+1,len(lines))])
            indicators=[v for v in CONVERSION if v.lower() in snippet.lower()]
            rows.append(dict(path=str(path.relative_to(root)),line=node.lineno,call=target,
                 renewable_unit_cost=literal("renewable_unit_cost"),
                 firm_unit_cost=literal("firm_unit_cost"),
                 conversion_context=";".join(indicators),
                 source_line=lines[node.lineno-1].strip()[:240]))
    return paths,rows,parse_errors

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--repo",default=".");ap.add_argument("--out",required=True);a=ap.parse_args()
    root=Path(a.repo);out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    paths,rows,errors=inventory(root)
    if not paths or errors:raise ValueError(f"No source files or source AST parse failures: {errors}")
    if not any(x["call"]=="solve_zone" for x in rows):raise ValueError("LP solve call not inventoried")
    if not any(x["call"]=="normalized_pv_ac_cf" for x in rows):raise ValueError("PV AC call not inventoried")
    csvpath=out/"PAPER_S_R34_REPOSITORY_LP_PV_CALL_INVENTORY.csv"
    with csvpath.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["path","line","call","renewable_unit_cost","firm_unit_cost","conversion_context","source_line"])
        w.writeheader();w.writerows(rows)
    hist={}
    for x in rows:hist[x["call"]]=hist.get(x["call"],0)+1
    unknown_price=[x for x in rows if x["call"]=="solve_zone" and (x["renewable_unit_cost"] in ("<default/derived>","<dynamic>") or x["firm_unit_cost"] in ("<default/derived>","<dynamic>"))]
    report={"status":"STATIC_INVENTORY_NOT_RUNTIME_CERTIFICATION",
      "source_python_files":len(paths),"calls_by_type":hist,
      "solve_zone_paths_with_default_or_dynamic_cost":len(unknown_price),
      "unverified_calls_must_be_traced":True,
      "not_physical_hourly_MWh_certification":True,
      "not_price_year_certification":True,
      "csv_sha256":hashlib.sha256(csvpath.read_bytes()).hexdigest()}
    (out/"PAPER_S_R34_REPOSITORY_LP_PV_CALL_INVENTORY_MANIFEST.json").write_text(json.dumps(report,indent=2)+"\n")
    print("PAPER_S_R34_REPOSITORY_LP_PV_CALL_INVENTORY_QA_PASS",hist,report["solve_zone_paths_with_default_or_dynamic_cost"])
if __name__=="__main__":main()
