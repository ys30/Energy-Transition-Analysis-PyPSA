"""Postprocess the VERIFIED 480-LP artifact; never re-solve or alter source LPs.

Descriptive annual dispatch diagnostics only. Objective and firm generation are
algebraically related under fixed marginal costs; do not call correlations causal.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

KEYS = ["weather_year", "mode", "replicate", "seed"]
ARMS = ("potential", "fleet_both_tech_equal_energy")
FLOW = ("firm_generation_mwh", "unused_renewable_mwh",
        "storage_charge_input_mwh", "storage_discharge_to_load_mwh",
        "renewable_direct_mwh")
NEEDED = set(KEYS+["arm", "duration_h", "solver_status",
    "objective_illustrative_variable_usd", "storage_capacity_mwh",
    "renewable_available_mwh", "demand_mwh", "renewable_direct_mwh",
    "storage_charge_input_mwh", "storage_discharge_to_load_mwh",
    "firm_generation_mwh", "unused_renewable_mwh",
    "max_equality_residual_mwh"])


def analyze(lp, paired):
    if not NEEDED.issubset(lp.columns) or not set(KEYS+["fleet_minus_potential"]).issubset(paired.columns):
        raise ValueError("Missing source evidence columns")
    if len(lp) != 480 or len(paired) != 120:
        raise ValueError("Requires precisely the verified 480-LP and 120-pair design")
    if lp.solver_status.ne("optimal").any() or lp.max_equality_residual_mwh.max() > 1e-5:
        raise ValueError("Nonoptimal or infeasible source LP")
    if lp.duplicated(KEYS+["arm", "duration_h"]).any() or paired.duplicated(KEYS).any():
        raise ValueError("Duplicated source LP or pair key")
    if not np.isfinite(lp[list(FLOW)+["renewable_available_mwh",
        "objective_illustrative_variable_usd", "demand_mwh"]].to_numpy(dtype=float)).all():
        raise ValueError("Nonfinite source values")
    if not np.allclose(lp.renewable_direct_mwh+lp.storage_charge_input_mwh+
                       lp.unused_renewable_mwh,lp.renewable_available_mwh,atol=1e-5):
        raise ValueError("Renewable mass balance mismatch")
    if not np.allclose(lp.renewable_direct_mwh+lp.storage_discharge_to_load_mwh+
                       lp.firm_generation_mwh,lp.demand_mwh,atol=1e-5):
        raise ValueError("Load mass balance mismatch")
    outputs=[]
    for k,g in lp.groupby(KEYS,sort=True):
        if len(g)!=4 or set(g.arm)!=set(ARMS):
            raise ValueError("Incomplete paired replicate")
        row=dict(zip(KEYS,k))
        for arm,tag in ((ARMS[0],"potential"),(ARMS[1],"fleet")):
            one=g[g.arm==arm].set_index("duration_h")
            if set(one.index)!={4,8} or len(one)!=2:
                raise ValueError("Incomplete duration pair")
            if not np.isclose(one.loc[4,"renewable_available_mwh"],
                              one.loc[8,"renewable_available_mwh"],rtol=1e-12):
                raise ValueError("Different renewable availability across durations")
            for flow in FLOW:
                row[f"{tag}_delta_8minus4_{flow}"]=float(one.loc[8,flow]-one.loc[4,flow])
            row[f"{tag}_available_mwh"]=float(one.loc[4,"renewable_available_mwh"])
            row[f"{tag}_value_per_kwh_year"]=float(
                (one.loc[4,"objective_illustrative_variable_usd"]-
                 one.loc[8,"objective_illustrative_variable_usd"])/
                (1000*(one.loc[8,"storage_capacity_mwh"]-one.loc[4,"storage_capacity_mwh"])))
        for flow in FLOW:
            row[f"fleet_minus_potential_delta_{flow}"]=(
                row[f"fleet_delta_8minus4_{flow}"]-
                row[f"potential_delta_8minus4_{flow}"])
        row["fleet_minus_potential_value_recomputed"]=(
            row["fleet_value_per_kwh_year"]-row["potential_value_per_kwh_year"])
        outputs.append(row)
    delta=pd.DataFrame(outputs)
    merged=paired.merge(delta,on=KEYS,validate="one_to_one")
    if len(merged)!=120 or not np.allclose(
        merged.fleet_minus_potential,merged.fleet_minus_potential_value_recomputed,atol=1e-9,rtol=1e-9):
        raise ValueError("Paired operating values do not reproduce frozen source artifact")
    checks=[]
    for (year,mode),g in merged.groupby(["weather_year","mode"],sort=True):
        r=dict(weather_year=int(year),mode=mode,n_pairs=len(g),
            mean_value_effect=float(g.fleet_minus_potential.mean()))
        for field in ("firm_generation_mwh","unused_renewable_mwh",
                      "storage_charge_input_mwh","storage_discharge_to_load_mwh"):
            col=f"fleet_minus_potential_delta_{field}"
            r[f"mean_{col}"]=float(g[col].mean())
            # Correlation is descriptive only. It is not an identified mechanism,
            # and firm generation partly determines the cost objective by identity.
            r[f"corr_value_{col}"]=(float(g.fleet_minus_potential.corr(g[col]))
                if g[col].std()>0 and g.fleet_minus_potential.std()>0 else None)
        checks.append(r)
    return merged,pd.DataFrame(checks)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--lp",type=Path,required=True)
    p.add_argument("--paired",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    merged,summary=analyze(pd.read_csv(a.lp),pd.read_csv(a.paired))
    merged.to_csv(a.out/"idaho_480lp_dispatch_delta_pairs.csv",index=False)
    summary.to_csv(a.out/"idaho_480lp_dispatch_delta_strata.csv",index=False)
    (a.out/"idaho_480lp_dispatch_delta_manifest.json").write_text(json.dumps({
        "status":"VERIFIED_POSTPROCESSING_ONLY","source_run":47594689093,
        "LPs_inherited":480,"pair_count":len(merged),"stratum_count":len(summary),
        "does_not_resolve_hourly_alignment":True,
        "no_new_LP_solved":True,"no_mechanism_causally_identified":True,
        "objective_firm_energy_algebraic_coupling":True,
    },indent=2)+"\n")
    print("PAPER_S_IDAHO_480LP_DISPATCH_POSTPROCESS_PASS")
    print(summary.to_string(index=False))


if __name__=="__main__":
    main()
