"""Audit greedy SOC vs frozen LP at ARM x DURATION level.

Never interpret agreement of 120 paired 8-minus-4 differences as agreement of
all 480 individual dispatches; compare both, fail closed on missing keys.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

KEYS=["weather_year","mode","replicate","seed"]
ARMS=("potential","fleet_both_tech_equal_energy")
DURATIONS=(4,8)

def audit(lp,greedy, *, require_frozen_agreement=False, tolerance_mwh=1e-5):
    required=set(KEYS+["arm","duration_h","solver_status","storage_discharge_to_load_mwh",
                       "storage_charge_input_mwh","storage_terminal_soc_mwh",
                       "objective_illustrative_variable_usd","firm_generation_mwh"])
    if not required.issubset(lp.columns):raise ValueError("Incomplete frozen LP evidence")
    if len(lp)!=480 or lp.duplicated(KEYS+["arm","duration_h"]).any():
        raise ValueError("Invalid frozen LP key uniqueness/count")
    if len(greedy)!=120 or greedy.duplicated(KEYS).any():
        raise ValueError("Invalid greedy paired evidence")
    if lp.solver_status.ne("optimal").any():raise ValueError("Failed frozen LP")
    base=[]
    for _,row in greedy.iterrows():
        for arm in ARMS:
            for duration in DURATIONS:
                prefix=f"greedy_{duration}h_"
                base.append({**{k:row[k] for k in KEYS},"arm":arm,"duration_h":duration,
                    "greedy_discharge_mwh":float(row[f"{prefix}storage_discharge_mwh__{arm}"]),
                    "greedy_charge_mwh":float(row[f"{prefix}storage_charge_mwh__{arm}"]),
                    "greedy_terminal_soc_mwh":float(row[f"{prefix}storage_terminal_soc_mwh__{arm}"])})
    f=pd.DataFrame(base)
    merged=lp.merge(f,on=KEYS+["arm","duration_h"],how="outer",validate="one_to_one",indicator=True)
    if len(merged)!=480 or not merged._merge.eq("both").all():
        raise ValueError("Incorrect LP/greedy key match")
    for k,left,right in (
            ("discharge","storage_discharge_to_load_mwh","greedy_discharge_mwh"),
            ("charge","storage_charge_input_mwh","greedy_charge_mwh"),
            ("terminal_soc","storage_terminal_soc_mwh","greedy_terminal_soc_mwh")):
        merged[f"greedy_minus_lp_{k}_mwh"]=merged[right]-merged[left]
    summary=[]
    for (year,mode),g in merged.groupby(["weather_year","mode"],sort=True):
        if len(g)!=80:raise ValueError("Incomplete stratum")
        line={"weather_year":int(year),"mode":str(mode),"n_lp_arm_duration":len(g)}
        for metric in ("discharge","charge","terminal_soc"):
            x=g[f"greedy_minus_lp_{metric}_mwh"].to_numpy(dtype=float)
            line[f"max_abs_{metric}_difference_mwh"]=float(np.max(np.abs(x)))
            line[f"mean_abs_{metric}_difference_mwh"]=float(np.mean(np.abs(x)))
            line[f"number_{metric}_differences_gt_1e_5"]=int(np.sum(np.abs(x)>1e-5))
        summary.append(line)
    if require_frozen_agreement:\n        for metric in ("discharge","charge","terminal_soc"):\n            max_difference=float(np.max(np.abs(merged[f"greedy_minus_lp_{metric}_mwh"].to_numpy(dtype=float))))\n            if not np.isfinite(max_difference) or max_difference>tolerance_mwh:\n                raise ValueError(f"Frozen agreement drift for {metric}: {max_difference} MWh")\n    return merged.drop(columns="_merge"),pd.DataFrame(summary)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--lp",type=Path,required=True)
    p.add_argument("--greedy",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    detail,summary=audit(pd.read_csv(a.lp),pd.read_csv(a.greedy),require_frozen_agreement=True)
    detail.to_csv(a.out/"greedy_vs_lp_480_individual_comparisons.csv",index=False)
    summary.to_csv(a.out/"greedy_vs_lp_6_stratum_audit.csv",index=False)
    (a.out/"greedy_vs_lp_comparison_manifest.json").write_text(json.dumps({
        "status":"GREEDY_LP_ARM_DURATION_AUDIT_COMPLETED",
        "individual_cases":len(detail),"strata":len(summary),
        "greedy_optimality_not_asserted":True,
        "greedy_cyclic_terminal_equivalence_not_asserted":True,
        "comparison_only_no_new_lp_solved":True,\n        "strict_frozen_charge_discharge_soc_agreement_gate_mwh":1e-5},indent=2)+"\n")
    print("PAPER_S_PHASE_VI_GREEDY_480_CASE_AUDIT")
    print(summary.to_string(index=False))

if __name__=="__main__":
    main()
