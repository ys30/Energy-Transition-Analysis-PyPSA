"""Phase XI: all 120 matched frozen chronology pairs under one conditional interval rule.

Baseline original 480 LPs are READ-ONLY and were already reproduced for all
six fixed-seed Phase X cases. Only 480 alternative-source LPs are solved;
each of six shards processes one source year x permutation mode (80 cases).
No publisher-verified hourly renewable energy is inferred.
"""
from __future__ import annotations
import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
from energy_transition.paper_s_four_case_interval_assumption_lp import (
    assumed_within_block_interval_energy,input_lp,ARMS,DURATIONS)
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS

KEYS=["weather_year","mode","replicate","seed","arm","duration_h"]
ARMS_KEYS=KEYS[:-1]


def evaluate_shard(npz_file,manifest_file,frozen_file,out,year,mode):
    if year not in YEARS or mode not in PERMUTATIONS:
        raise ValueError("Unknown frozen year/mode stratum")
    manifest=pd.read_csv(manifest_file)
    frozen=pd.read_csv(frozen_file)
    if (len(manifest)!=240 or manifest.duplicated(ARMS_KEYS).any()
        or manifest.profile_key.duplicated().any() or
        len(frozen)!=480 or frozen.duplicated(KEYS).any()):
        raise ValueError("Inadequate authenticated evidence coverage")
    source_stratum=manifest.loc[
        manifest.weather_year.eq(year)&manifest["mode"].eq(mode)].copy()
    if len(source_stratum)!=40:
        raise ValueError("Expected 20 source seeds x 2 arm profiles")
    if (set(source_stratum.replicate)!={*range(20)} or
        source_stratum.groupby("replicate").size().ne(2).any()):
        raise ValueError("Incomplete stratum pair assignments")
    original_stratum=frozen.loc[
        frozen.weather_year.eq(year)&frozen["mode"].eq(mode)].copy()
    if len(original_stratum)!=80:
        raise ValueError("Original frozen source LP stratum incomplete")
    records=[]
    with np.load(npz_file,allow_pickle=False) as saved:
        if len(saved.files)!=241:
            raise ValueError("Incomplete source array archive")
        load=np.asarray(saved["demand_mwh"],dtype=float)
        if load.shape!=(8760,) or not np.isfinite(load).all() or (load<=0).any():
            raise ValueError("Invalid publisher-authenticated source demand")
        for rep in range(20):
            seed=seed_for(year,mode,rep)
            for arm in ARMS:
                key=dict(weather_year=year,mode=mode,replicate=rep,seed=seed,arm=arm)
                row=source_stratum.loc[np.logical_and.reduce([
                    source_stratum[k].eq(v).to_numpy() for k,v in key.items()])]
                if len(row)!=1:
                    raise ValueError(f"Missing source arm: {key}")
                name=f"{year}__{mode}__rep{rep}__{arm}"
                if str(row.iloc[0].profile_key)!=name or name not in saved.files:
                    raise ValueError("Source profile index/name mismatch")
                a=np.asarray(saved[name],dtype=float)
                if a.shape!=(8760,) or not np.isfinite(a).all() or (a<0).any():
                    raise ValueError("Invalid renewable availability")
                if abs(float(a.sum())-float(row.iloc[0].available_mwh))>1e-5:
                    raise ValueError("Source profile not equal to verified manifest")
                # Original available mass and power/time support identity
                # is checked against BOTH 4h and 8h frozen LP source totals.
                alt_available=assumed_within_block_interval_energy(a)
                for duration in DURATIONS:
                    ref=original_stratum.loc[
                        (original_stratum.replicate==rep)&
                        (original_stratum.seed==seed)&
                        (original_stratum.arm==arm)&
                        (original_stratum.duration_h==duration)]
                    if len(ref)!=1:raise ValueError("Unique frozen case missing")
                    r=ref.iloc[0]
                    if abs(float(r.renewable_available_mwh)-float(a.sum()))>1e-5:
                        raise ValueError("Frozen annual original resource mass mismatch")
                    expected_capacity=float(load.max())*.25*duration
                    if abs(float(r.storage_capacity_mwh)-expected_capacity)>1e-6:
                        raise ValueError("Frozen battery capacity drift")
                    if str(r.solver_status)!="optimal" or abs(float(
                            r.storage_terminal_soc_mwh))>1e-5:
                        raise ValueError("Unadmitted frozen LP case")
                    v=input_lp(load,alt_available,duration)
                    records.append({**key,"duration_h":duration,
                        "permutation_sha256":str(row.iloc[0].permutation_sha256),
                        "baseline_objective_usd":float(r.objective_illustrative_variable_usd),
                        "assumed_interval_objective_usd":float(v["objective_illustrative_variable_usd"]),
                        "baseline_discharge_mwh":float(r.storage_discharge_to_load_mwh),
                        "assumed_interval_discharge_mwh":float(v["storage_discharge_to_load_mwh"]),
                        "baseline_renewable_available_mwh":float(r.renewable_available_mwh),
                        "assumed_interval_renewable_available_mwh":float(v["renewable_available_mwh"]),
                        "storage_capacity_mwh":float(r.storage_capacity_mwh)})
            print("PHASE_XI_STRATUM_SEED_COMPLETE",year,mode,rep,flush=True)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    cases=pd.DataFrame(records)
    if len(cases)!=80 or cases.duplicated(KEYS).any():
        raise ValueError("Incomplete 80-case stratum")
    paired=[]
    for rep,block in cases.groupby("replicate",sort=True):
        if len(block)!=4:raise ValueError("Unmatched four-case block")
        x=dict(weather_year=year,mode=mode,replicate=int(rep),
               seed=seed_for(year,mode,int(rep)))
        for version in ("baseline","assumed_interval"):
            values={}
            for arm in ARMS:
                armcases=block.loc[block.arm.eq(arm)].set_index("duration_h")
                if set(armcases.index)!={4,8}:
                    raise ValueError("Missing battery duration pair")
                delta_kwh=1000.*(float(armcases.loc[8,"storage_capacity_mwh"])-
                                  float(armcases.loc[4,"storage_capacity_mwh"]))
                if delta_kwh<=0:raise ValueError("No incremental battery energy")
                values[arm]=(float(armcases.loc[4,f"{version}_objective_usd"])-
                             float(armcases.loc[8,f"{version}_objective_usd"]))/delta_kwh
            x[f"{version}_fleet_minus_potential"]=values[ARMS[1]]-values[ARMS[0]]
            x[f"{version}_potential_value"]=values[ARMS[0]]
            x[f"{version}_fleet_value"]=values[ARMS[1]]
        x["alternative_minus_baseline_fleet_advantage"]=(
            x["assumed_interval_fleet_minus_potential"]-
            x["baseline_fleet_minus_potential"])
        x["baseline_positive"]=bool(x["baseline_fleet_minus_potential"]>0)
        x["alternative_positive"]=bool(x["assumed_interval_fleet_minus_potential"]>0)
        x["sign_preserved"]=bool(x["baseline_positive"]==x["alternative_positive"])
        paired.append(x)
    result=pd.DataFrame(paired)
    if len(result)!=20:raise ValueError("20 paired effects missing")
    tag=f"{year}_{mode}"
    cases.to_csv(out/f"phase_xi_lp_cases_{tag}.csv",index=False)
    result.to_csv(out/f"phase_xi_paired_{tag}.csv",index=False)
    m=dict(status="PHASE_XI_STRATUM_CONDITIONAL_SENSITIVITY_PASS",
        weather_year=year,mode=mode,n_seed_pairs=20,baseline_frozen_cases=80,
        new_assumption_lp_solutions=80,sign_retention_count=int(result.sign_preserved.sum()),
        sign_flip_count=int((~result.sign_preserved).sum()),
        baseline_positive_count=int(result.baseline_positive.sum()),
        alternative_positive_count=int(result.alternative_positive.sum()),
        mean_baseline_fleet_minus_potential=float(result.baseline_fleet_minus_potential.mean()),
        mean_alternative_fleet_minus_potential=float(result.assumed_interval_fleet_minus_potential.mean()),
        physically_integrated_hourly_wind_pv_verified=False,
        original_480_LP_modified=False,
        original_frozen_lp_run=47594689093)
    (out/f"phase_xi_manifest_{tag}.json").write_text(json.dumps(m,indent=2)+chr(10))
    print("PHASE_XI_STRATUM_80_ALTERNATIVE_LP_PASS",json.dumps(m),flush=True)
    return cases,result,m


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-npz",type=Path,required=True)
    p.add_argument("--source-manifest",type=Path,required=True)
    p.add_argument("--frozen-lp",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--year",type=int,required=True)
    p.add_argument("--mode",required=True)
    a=p.parse_args()
    evaluate_shard(a.source_npz,a.source_manifest,a.frozen_lp,a.out,a.year,a.mode)


if __name__=="__main__":main()
