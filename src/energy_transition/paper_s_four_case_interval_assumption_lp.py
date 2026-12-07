"""Four-case LP sensitivity to an UNVERIFIED point-to-interval interpolation.

Original 480-case outputs are immutable. Each of four source-reconstructed
Idaho 2011/month/seed0 cases is re-solved from its archived original
source-verified available-MW vector; only an *assumed* within-24-hour-block
trapezoid is changed. No synthetic block boundary is interpolated.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
from energy_transition.efs_cyclic_storage_lp import solve_zone
from energy_transition.reeds2022_four_weather_year_siting_lp import POWER, RTE

ARMS=("potential","fleet_both_tech_equal_energy")
DURATIONS=(4,8)
KEYS=("weather_year","mode","replicate","seed","arm","duration_h")


def assumed_within_block_interval_energy(point_mw, *, block_hours=24):
    a=np.asarray(point_mw,dtype=float)
    if (a.ndim!=1 or not len(a) or len(a)%block_hours or
            not np.isfinite(a).all() or (a<0).any() or block_hours<2):
        raise ValueError("Invalid model-point input for within-block assumption")
    v=a.copy()
    idx=np.arange(1,len(a))
    inside=idx[idx%block_hours!=0]
    v[inside]=.5*(a[inside-1]+a[inside])
    if np.any(v<0) or not np.array_equal(v[::block_hours],a[::block_hours]):
        raise ValueError("Synthetic 24-hour block boundary must remain untouched")
    return v


def input_lp(demand,available,duration):
    d=np.asarray(demand,dtype=float)
    a=np.asarray(available,dtype=float)
    if (d.shape!=a.shape or d.ndim!=1 or len(d)!=8760 or
            not np.isfinite(d).all() or (d<=0).any() or
            not np.isfinite(a).all() or (a<0).any() or a.max()<=0):
        raise ValueError("Invalid original LP input reconstruction")
    # Original LP takes 'installed renewable peak ratio × capacity factor'.
    # The exact product peak(d) × ratio × cf is therefore available[t].
    ratio=float(a.max()/d.max())
    cf=a/float(a.max())
    result=solve_zone(d,cf,int(duration),renewable_peak_ratio=ratio,
        battery_power_peak_ratio=POWER,roundtrip_efficiency=RTE,
        renewable_unit_cost=5.,firm_unit_cost=90.)
    if not np.isclose(result["renewable_available_mwh"],a.sum(),
                      rtol=1e-11,atol=1e-5):
        raise ValueError("LP renewable source energy reconstruction drift")
    return result


def audit(data_dir,frozen_lp,out_dir):
    data_dir=Path(data_dir);out_dir=Path(out_dir)
    frozen=pd.read_csv(frozen_lp)
    if not set(KEYS).issubset(frozen.columns) or frozen.duplicated(list(KEYS)).any():
        raise ValueError("Ambiguous frozen source-LP keys")
    rows=[]
    for arm in ARMS:
        for dur in DURATIONS:
            tag=f"2011_month_rep0_{arm}_{dur}h"
            p=data_dir/f"lp_hourly_{tag}.csv"
            trace=pd.read_csv(p)
            if len(trace)!=8760 or not np.array_equal(
                    trace.local_hour_id.to_numpy(),np.arange(1,8761)):
                raise ValueError("Missing authenticated model-hour order")
            original_avail=trace.renewable_available_mwh.to_numpy(float)
            demand=trace.demand_mwh.to_numpy(float)
            mask=(frozen.weather_year==2011)&(frozen["mode"]=="month_stratified_days")&(
                frozen.replicate==0)&(frozen.seed==20261316)&(
                frozen.arm==arm)&(frozen.duration_h==dur)
            reference=frozen.loc[mask]
            if len(reference)!=1:
                raise ValueError("Missing unique original frozen reference LP")
            ref=reference.iloc[0]
            base=input_lp(demand,original_avail,dur)
            for key in ("storage_charge_input_mwh",
                        "storage_discharge_to_load_mwh","firm_generation_mwh",
                        "storage_terminal_soc_mwh"):
                if abs(float(base[key])-float(ref[key]))>1e-5:
                    raise ValueError(f"Original source-LP baseline reproduction failed: {key}")
            if abs(float(base["objective_illustrative_variable_usd"])-
                   float(ref["objective_illustrative_variable_usd"]))>0.1:
                raise ValueError("Original frozen objective reproduction failed")
            candidate_avail=assumed_within_block_interval_energy(original_avail)
            # The original 24-hour block boundaries are not smoothed.
            candidate=input_lp(demand,candidate_avail,dur)
            rows.append(dict(weather_year=2011,mode="month_stratified_days",
                replicate=0,seed=20261316,arm=arm,duration_h=dur,
                baseline_objective_usd=base["objective_illustrative_variable_usd"],
                assumed_interval_objective_usd=candidate["objective_illustrative_variable_usd"],
                assumed_minus_baseline_objective_usd=(
                    candidate["objective_illustrative_variable_usd"]-
                    base["objective_illustrative_variable_usd"]),
                baseline_discharge_mwh=base["storage_discharge_to_load_mwh"],
                assumed_interval_discharge_mwh=candidate["storage_discharge_to_load_mwh"],
                assumed_minus_baseline_discharge_mwh=(
                    candidate["storage_discharge_to_load_mwh"]-
                    base["storage_discharge_to_load_mwh"]),
                baseline_renewable_available_mwh=base["renewable_available_mwh"],
                assumed_interval_renewable_available_mwh=candidate["renewable_available_mwh"],
                assumed_minus_baseline_available_mwh=(
                    candidate["renewable_available_mwh"]-
                    base["renewable_available_mwh"])))
    results=pd.DataFrame(rows)
    if len(results)!=4 or results.duplicated(["arm","duration_h"]).any():
        raise ValueError("Wrong controlled LP sample")
    effects={}
    for version in ("baseline","assumed_interval"):
        values={}
        for arm in ARMS:
            g=results[results.arm==arm].set_index("duration_h")
            capacity_4=4*POWER*float(
                pd.read_csv(data_dir/f"lp_hourly_2011_month_rep0_{arm}_4h.csv"
                            ).demand_mwh.max())
            # The 4h -> 8h added battery energy is four hours of the
            # unchanged installed battery power.
            added_kwh=1000.*capacity_4
            val=(float(g.loc[4,f"{version}_objective_usd"])-
                 float(g.loc[8,f"{version}_objective_usd"]))/added_kwh
            values[arm]=val
        effects[version]=dict(potential_value_usd_per_kwh_year=values[ARMS[0]],
            fleet_value_usd_per_kwh_year=values[ARMS[1]],
            fleet_minus_potential_usd_per_kwh_year=values[ARMS[1]]-values[ARMS[0]])
    out_dir.mkdir(parents=True,exist_ok=True)
    results.to_csv(out_dir/"paper_s_four_case_interval_assumption_lp_audit.csv",index=False)
    manifest=dict(status="CONTROLLED_INTEGRATION_ASSUMPTION_LP_REPLAY_PASS",
        source_reconstructed_hourly_run=47760857748,
        frozen_original_480_lp_run=47594689093,
        reproduced_frozen_cases=4,
        reoptimized_hypothetical_cases=4,
        synthetic_block_boundaries_interpolated=False,
        original_frozen_lp_modified=False,
        publisher_authorized_hourly_energy_integral=False,
        independent_physical_energy_validation=False,
        incremental_value=effects,
        change_in_fleet_minus_potential_usd_per_kwh_year=(
            effects["assumed_interval"]["fleet_minus_potential_usd_per_kwh_year"]-
            effects["baseline"]["fleet_minus_potential_usd_per_kwh_year"]))
    (out_dir/"paper_s_four_case_interval_assumption_lp_manifest.json").write_text(
        json.dumps(manifest,indent=2)+chr(10))
    print("PAPER_S_FOUR_CASE_ASSUMED_INTERVAL_LP_REPLAY_PASS")
    print(results.to_string(index=False))
    print(json.dumps(effects,indent=2))
    return results,manifest


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--frozen-lp",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    audit(a.input,a.frozen_lp,a.out)


if __name__=="__main__":
    main()
