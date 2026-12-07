"""Combine six successful Phase XI shards and enforce all 120 frozen pairs.

The 120 frozen original LP summaries must be matched to the alternative
24h-within-block LP results. Reject missing shards, duplicate keys,
mis-registered original baselines, or any unsupported physical admission.
"""
from __future__ import annotations
import argparse,json
from pathlib import Path
import numpy as np
import pandas as pd
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS

KEYS=["weather_year","mode","replicate","seed"]
def combine(root,frozen_pairs,out):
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
    frozen=pd.read_csv(frozen_pairs)
    if len(frozen)!=120 or frozen.duplicated(KEYS).any():
        raise ValueError("Frozen value evidence not unique")
    merged=all_pairs.merge(frozen[KEYS+["fleet_minus_potential"]],
        on=KEYS,how="outer",validate="one_to_one",indicator=True)
    if len(merged)!=120 or not merged._merge.eq("both").all():
        raise ValueError("Original source matched-pair identity mismatch")
    discrepancy=np.abs(merged.baseline_fleet_minus_potential-
                       merged.fleet_minus_potential)
    if not np.isfinite(discrepancy).all() or (discrepancy>1e-8).any():
        raise ValueError("Original frozen baseline value differs from source archive")
    if not np.isfinite(merged.assumed_interval_fleet_minus_potential).all():
        raise ValueError("Missing finite sensitivity values")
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
        original_120_pair_frozen_reference_verified=True,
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
    p.add_argument("--frozen-pairs",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    combine(a.shards,a.frozen_pairs,a.out)
if __name__=="__main__":main()
