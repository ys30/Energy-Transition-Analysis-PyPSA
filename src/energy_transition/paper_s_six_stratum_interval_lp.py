"""Six-stratum, 24-frozen-LP baseline and 24-assumption-LP sensitivity.

Each stratum uses ONLY replicate=0 of a frozen 20-replicate stratum.
All original 480 LP records are immutable and are never overwritten.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from energy_transition.paper_s_four_case_interval_assumption_lp import (
    ARMS, DURATIONS, assumed_within_block_interval_energy, input_lp,
)
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS, PERMUTATIONS
from energy_transition.reeds2022_four_weather_year_siting_lp import POWER

KEYS=["weather_year","mode","replicate","seed","arm","duration_h"]
MODEL_METRICS=["storage_charge_input_mwh","storage_discharge_to_load_mwh",
               "firm_generation_mwh","storage_terminal_soc_mwh"]


def evaluate(source_npz,source_manifest,frozen_lp,out):
    manifest=pd.read_csv(source_manifest)
    frozen=pd.read_csv(frozen_lp)
    if (len(manifest)!=12 or manifest.duplicated(KEYS[:-1]).any() or
            len(frozen)!=480 or frozen.duplicated(KEYS).any() or
            not set(KEYS+MODEL_METRICS+["objective_illustrative_variable_usd",
                                       "storage_capacity_mwh"]).issubset(frozen.columns)):
        raise ValueError("Incomplete or ambiguous source/frozen evidence")
    rows=[]
    with np.load(source_npz,allow_pickle=False) as saved:
        if len(saved.files)!=13:
            raise ValueError("Expected exactly 12 selected arm inputs and common load")
        load=saved["demand_mwh"]
        if load.shape!=(8760,) or not np.isfinite(load).all() or (load<=0).any():
            raise ValueError("Invalid common source load")
        for year in YEARS:
            for mode in PERMUTATIONS:
                seed=seed_for(year,mode,0)
                for arm in ARMS:
                    key=dict(weather_year=year,mode=mode,replicate=0,seed=seed,arm=arm)
                    audit=manifest.loc[np.logical_and.reduce(
                        [manifest[k].eq(v).to_numpy() for k,v in key.items()])]
                    if len(audit)!=1:
                        raise ValueError(f"Missing authenticated arm manifest: {key}")
                    label=f"{year}__{mode}__{arm}"
                    if label not in saved.files:
                        raise ValueError(f"Missing selected source profile: {label}")
                    available=saved[label]
                    if available.shape!=(8760,) or not np.isfinite(available).all() or (available<0).any():
                        raise ValueError("Invalid 8760-hour renewable profile")
                    if abs(float(available.sum())-float(audit.iloc[0].available_mwh))>1e-5:
                        raise ValueError("Original source-manifest mass mismatch")
                    candidate_avail=assumed_within_block_interval_energy(available)
                    for duration in DURATIONS:
                        case={**key,"duration_h":duration}
                        ref=frozen.loc[np.logical_and.reduce(
                            [frozen[k].eq(v).to_numpy() for k,v in case.items()])]
                        if len(ref)!=1:
                            raise ValueError("Original 480-case unique reference missing")
                        ref=ref.iloc[0]
                        baseline=input_lp(load,available,duration)
                        for m in MODEL_METRICS:
                            if abs(float(baseline[m])-float(ref[m]))>1e-5:
                                raise ValueError(f"Frozen baseline mismatch {case} {m}")
                        if abs(float(baseline["objective_illustrative_variable_usd"])-
                               float(ref["objective_illustrative_variable_usd"]))>0.1:
                            raise ValueError(f"Frozen cost mismatch {case}")
                        if abs(float(baseline["storage_capacity_mwh"])-
                               float(ref["storage_capacity_mwh"]))>1e-7:
                            raise ValueError(f"Frozen storage sizing mismatch {case}")
                        alt=input_lp(load,candidate_avail,duration)
                        rows.append({**case,
                            "permutation_sha256":str(audit.iloc[0].permutation_sha256),
                            "baseline_objective_usd":baseline["objective_illustrative_variable_usd"],
                            "assumed_interval_objective_usd":alt["objective_illustrative_variable_usd"],
                            "baseline_discharge_mwh":baseline["storage_discharge_to_load_mwh"],
                            "assumed_interval_discharge_mwh":alt["storage_discharge_to_load_mwh"],
                            "baseline_renewable_available_mwh":baseline["renewable_available_mwh"],
                            "assumed_interval_renewable_available_mwh":alt["renewable_available_mwh"],
                            "storage_capacity_mwh":baseline["storage_capacity_mwh"]})
                        print("VERIFIED_FROZEN_AND_ALTERNATIVE_LP",year,mode,arm,duration,flush=True)
    results=pd.DataFrame(rows)
    if len(results)!=24 or results.duplicated(KEYS).any():
        raise ValueError("Incomplete 24 frozen matched scenarios")
    pairs=[]
    for (year,mode),group in results.groupby(["weather_year","mode"],sort=True):
        if len(group)!=4:
            raise ValueError("Incomplete four-case stratum")
        r=dict(weather_year=int(year),mode=mode,replicate=0,seed=seed_for(year,mode,0))
        for version in ("baseline","assumed_interval"):
            values={}
            for arm in ARMS:
                g=group[group.arm==arm].set_index("duration_h")
                if set(g.index)!={4,8}:raise ValueError("Missing matched storage duration")
                added_kwh=1000.*(float(g.loc[8,"storage_capacity_mwh"])-
                                  float(g.loc[4,"storage_capacity_mwh"]))
                if added_kwh<=0:raise ValueError("Invalid incremental battery capacity")
                values[arm]=(float(g.loc[4,f"{version}_objective_usd"])-
                             float(g.loc[8,f"{version}_objective_usd"]))/added_kwh
            r[f"{version}_potential_value"]=values[ARMS[0]]
            r[f"{version}_fleet_value"]=values[ARMS[1]]
            r[f"{version}_fleet_minus_potential"]=values[ARMS[1]]-values[ARMS[0]]
        r["alternative_minus_baseline_fleet_advantage"]=(
            r["assumed_interval_fleet_minus_potential"]-
            r["baseline_fleet_minus_potential"])
        r["baseline_positive"]=bool(r["baseline_fleet_minus_potential"]>0)
        r["alternative_positive"]=bool(r["assumed_interval_fleet_minus_potential"]>0)
        r["sign_preserved"]=bool(r["baseline_positive"]==r["alternative_positive"])
        pairs.append(r)
    paired=pd.DataFrame(pairs)
    if len(paired)!=6:
        raise ValueError("Missing one or more original frozen strata")
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    results.to_csv(out/"paper_s_six_stratum_24case_lp_interval_audit.csv",index=False)
    paired.to_csv(out/"paper_s_six_stratum_rep0_6paired_interval_value.csv",index=False)
    meta=dict(status="SIX_STRATUM_REPLICATE_ZERO_CONDITIONAL_LP_SENSITIVITY_PASS",
        source_hourly_input_original_run="SOURCE_REPLAY_ARCHIVE",
        frozen_source_run=47594689093,
        n_weather_source_years=3,n_permutation_modes=2,n_seed_replicates_per_stratum=1,
        matched_paired_comparisons=6,baseline_reproductions=24,hypothetical_lp_solutions=24,
        sign_preserved_count=int(paired.sign_preserved.sum()),
        baseline_positive_count=int(paired.baseline_positive.sum()),
        assumption_positive_count=int(paired.alternative_positive.sum()),
        synthetic_block_boundaries_interpolated=False,
        independently_verified_hour_integral=False,
        physical_source_hour_energy_admitted=False,
        original_480_LP_modified=False,
        inference="six deterministic seed-zero strata, not independent climate replicates")
    (out/"paper_s_six_stratum_interval_sensitivity_manifest.json").write_text(
        json.dumps(meta,indent=2)+chr(10))
    print("PAPER_S_SIX_STRATUM_REP0_ASSUMED_INTERVAL_LP_PASS")
    print(paired.to_string(index=False))
    return results,paired,meta


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-npz",type=Path,required=True)
    p.add_argument("--source-manifest",type=Path,required=True)
    p.add_argument("--frozen-lp",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    evaluate(args.source_npz,args.source_manifest,args.frozen_lp,args.out)


if __name__=="__main__":
    main()
