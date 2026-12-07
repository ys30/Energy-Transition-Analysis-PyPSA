"""Combine six successful Phase XI shards and enforce all 120 frozen pairs.

Cross-check all 120 paired contrast rows against the 480 ORIGINAL frozen
LP case values already embedded in the six independently authenticated
and successfully completed shard artifacts. No old blob download required.
Reject missing shards, duplicate keys, or unsupported physical admission.
"""
from __future__ import annotations
import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS

KEYS=["weather_year","mode","replicate","seed"]
def combine(root,out):
    root=Path(root);out=Path(out)
    paths=list(root.rglob("phase_xi_paired_*.csv"))
    if len(paths)!=6:
        raise ValueError("Expected exactly six successful Phase XI paired artifacts")
    frames=[pd.read_csv(p) for p in paths]
    all_pairs=pd.concat(frames,ignore_index=True)
    if len(all_pairs)!=120 or all_pairs.duplicated(KEYS).any():
        raise ValueError("120 matched pairs incomplete or duplicated")
    if set(zip(all_pairs.weather_year,all_pairs["mode"]))!={
        (year,mode) for year in YEARS for mode in PERMUTATIONS}:
        raise ValueError("Missing original year/chronology strata")
    if all_pairs.groupby(["weather_year","mode"]).size().ne(20).any():
        raise ValueError("Wrong per-stratum seed count")
    # Reconstruct original frozen paired value independently from the
    # 480 read-only source LP case rows retained in the successful six shards.
    # Each shard previously verified case identity, source mass, frozen LP
    # status, capacity and terminal SOC before solving its alternatives.
    cases_paths=list(root.rglob("phase_xi_lp_cases_*.csv"))
    if len(cases_paths)!=6:
        raise ValueError("Expected six 80-case frozen-baseline source archives")
    cases=pd.concat([pd.read_csv(p) for p in cases_paths],ignore_index=True)
    if len(cases)!=480 or cases.duplicated(KEYS+["arm","duration_h"]).any():
        raise ValueError("Incomplete 480 original-source per-case audit")
    reconstructed=[]
    for key,block in cases.groupby(KEYS,sort=True):
        if len(block)!=4:
            raise ValueError("Original four-LP source pair incomplete")
        values={}
        for arm in ("potential","fleet_both_tech_equal_energy"):
            group=block.loc[block.arm.eq(arm)].set_index("duration_h")
            if set(group.index)!={4,8}:
                raise ValueError("Missing original frozen storage duration")
            delta=1000.*(float(group.loc[8,"storage_capacity_mwh"])-
                         float(group.loc[4,"storage_capacity_mwh"]))
            if delta<=0:
                raise ValueError("Invalid original battery size")
            values[arm]=(float(group.loc[4,"baseline_objective_usd"])-
                         float(group.loc[8,"baseline_objective_usd"]))/delta
        reconstructed.append(dict(zip(KEYS,key),
            independently_recomputed_frozen_contrast=(
                values["fleet_both_tech_equal_energy"]-values["potential"])))
    independently=pd.DataFrame(reconstructed)
    merged=all_pairs.merge(independently,on=KEYS,
                           how="outer",validate="one_to_one",indicator=True)
    if len(merged)!=120 or not merged._merge.eq("both").all():
        raise ValueError("Original source four-LP pairing mismatch")
    discrepancy=np.abs(merged.baseline_fleet_minus_potential-
                       merged.independently_recomputed_frozen_contrast)
    if not np.isfinite(discrepancy).all() or (discrepancy>1e-8).any():
        raise ValueError("Frozen per-case baseline disagree with independently recalculated pair")
    if not np.isfinite(merged.assumed_interval_fleet_minus_potential).all():
        raise ValueError("Missing finite sensitivity values")
    # The paired CSV is not sufficient evidence on its own: validate
    # alternative pair values and all sign labels independently from the
    # 480 original+conditional 4h/8h source-case records.
    alt_recomputed=[]
    for key,block in cases.groupby(KEYS,sort=True):
        values={}
        for arm in ("potential","fleet_both_tech_equal_energy"):
            group=block.loc[block.arm.eq(arm)].set_index("duration_h")
            delta=1000.*(float(group.loc[8,"storage_capacity_mwh"])-
                          float(group.loc[4,"storage_capacity_mwh"]))
            if delta<=0:
                raise ValueError("Invalid added battery capacity")
            values[arm]=(float(group.loc[4,"assumed_interval_objective_usd"])-
                         float(group.loc[8,"assumed_interval_objective_usd"]))/delta
        alt_recomputed.append(dict(zip(KEYS,key),
            independently_recomputed_alternative_contrast=(
                values["fleet_both_tech_equal_energy"]-values["potential"])))
    alt=pd.DataFrame(alt_recomputed)
    merged=merged.merge(alt,on=KEYS,how="outer",validate="one_to_one",indicator="alt_join")
    if len(merged)!=120 or not merged.alt_join.eq("both").all():
        raise ValueError("Alternative source four-LP pairing mismatch")
    if (np.abs(merged.assumed_interval_fleet_minus_potential-
               merged.independently_recomputed_alternative_contrast)>1e-8).any():
        raise ValueError("Alternative pair disagree with independently recomputed LP objectives")
    expected_original=merged.baseline_fleet_minus_potential>0.
    expected_alt=merged.assumed_interval_fleet_minus_potential>0.
    if ((merged.baseline_positive!=expected_original).any() or
            (merged.alternative_positive!=expected_alt).any() or
            (merged.sign_preserved!=(expected_original==expected_alt)).any()):
        raise ValueError("Paired sign flags inconsistent with independently checked values")
    if (np.abs((merged.assumed_interval_fleet_minus_potential-
                merged.baseline_fleet_minus_potential)-
               merged.alternative_minus_baseline_fleet_advantage)>1e-8).any():
        raise ValueError("Paired change inconsistent with case values")
    if ((merged.baseline_fleet_minus_potential.abs()<1e-10) |
        (merged.assumed_interval_fleet_minus_potential.abs()<1e-10)).any():
        raise ValueError("Near-zero paired contrast: nonbinary sign gate required")
    all_pairs=all_pairs.sort_values(KEYS).reset_index(drop=True)
    stats=[]
    for (year,mode),group in all_pairs.groupby(["weather_year","mode"],sort=True):
        stats.append(dict(weather_year=int(year),mode=mode,n_pairs=len(group),
            baseline_mean=float(group.baseline_fleet_minus_potential.mean()),
            alternative_mean=float(group.assumed_interval_fleet_minus_potential.mean()),
            baseline_median=float(group.baseline_fleet_minus_potential.median()),
            alternative_median=float(group.assumed_interval_fleet_minus_potential.median()),
            baseline_positive=int(group.baseline_positive.sum()),
            alternative_positive=int(group.alternative_positive.sum()),
            sign_flip_count=int((~group.sign_preserved).sum()),
            max_abs_contrast_change=float(np.abs(group.alternative_minus_baseline_fleet_advantage).max())))
    summary=pd.DataFrame(stats)
    final=dict(status="PAPER_S_PHASE_XI_ALL_120_PAIRS_FROZEN_BASELINE_MATCHED",
        original_480_frozen_lp_run=47594689093,
        original_120_pair_frozen_reference_verified_via_shard_case_evidence=True,
        alternative_120_pair_values_independently_recomputed=True,
        sign_flags_and_changes_recomputed_from_lp_objectives=True,
        direct_frozen_120_pair_csv_redownloaded=False,
        n_weather_source_years=3,n_strata=6,n_randomization_pairs=120,
        baseline_lp_case_rows_read_only=480,new_conditional_lp_solutions=480,
        sign_retention_count=int(all_pairs.sign_preserved.sum()),
        sign_flip_count=int((~all_pairs.sign_preserved).sum()),
        baseline_positive_count=int(all_pairs.baseline_positive.sum()),
        alternative_positive_count=int(all_pairs.alternative_positive.sum()),
        baseline_mean=float(all_pairs.baseline_fleet_minus_potential.mean()),
        alternative_mean=float(all_pairs.assumed_interval_fleet_minus_potential.mean()),
        median_effect_shift=float(all_pairs.alternative_minus_baseline_fleet_advantage.median()),
        maximum_abs_frozen_baseline_discrepancy=float(discrepancy.max()),
        original_frozen_480_lp_modified=False,
        publisher_verified_wind_pv_hour_integrals=False,
        physical_hour_ending_renewable_join_admitted=False,
        not_120_independent_climate_samples=True)
    out.mkdir(parents=True,exist_ok=True)
    all_pairs.to_csv(out/"paper_s_phase_xi_full_120_paired_interval_effects.csv",index=False)
    summary.to_csv(out/"paper_s_phase_xi_six_strata_summary.csv",index=False)
    (out/"paper_s_phase_xi_manifest.json").write_text(json.dumps(final,indent=2)+chr(10))
    print("PAPER_S_PHASE_XI_ALL_120_PAIRS_PASS")
    print(summary.to_string(index=False))
    print(json.dumps(final,indent=2))
    return all_pairs,summary,final

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--shards",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    combine(a.shards,a.out)
if __name__=="__main__":main()
