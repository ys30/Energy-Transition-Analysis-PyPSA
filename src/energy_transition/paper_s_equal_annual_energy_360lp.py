"""Paper S Cc.1: 15-year four-state energy-vs-timing counterfactual.

Three independently solved 4/8h arms per state-weather-year:
potential, fleet, fleet_equal_energy. The equal-energy counterfactual rescales
*total hybrid wind+PV availability* through renewable_peak_ratio, preserving
the original EIA hourly normalized profile. This does not preserve installed
AC nameplate. It is a controlled energy-level intervention, NOT a unique
physical or causal decomposition, and no forced CF clipping is applied.

15 x 4 x 3 x 2 = 360 independent HiGHS LP solves. Three 5-year partitions.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from energy_transition.reeds2022_all_weather_year_720lp import WEATHER_YEARS
from energy_transition.reeds2022_four_weather_year_siting_lp import (
    reaggregate_years, STATES, DESIGNS, POWER, RTE, HOURS,
)
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels,
)
from energy_transition.efs_cyclic_storage_lp import solve_zone

HOUR="trapezoid_with_first_endpoint"
R=1.5
WIND_SHARE=.5
DURATIONS=(4,8)
ARMS=("potential","fleet","fleet_equal_energy")
PARTS={0:WEATHER_YEARS[:5],1:WEATHER_YEARS[5:10],2:WEATHER_YEARS[10:]}
ORIGINAL, OPERATING=DESIGNS


def energy_equalize(potential, fleet):
    """Preserve fleet shape, set its hybrid annual energy to potential's.

    Scale effective renewable capacity (R), not per-hour CF, to avoid
    unphysical clipping or invalid CF > 1 in the existing solver.
    """
    pot=np.asarray(potential,dtype=float)
    fle=np.asarray(fleet,dtype=float)
    if pot.shape!=fle.shape or pot.shape!=(HOURS,):
        raise ValueError("Expected paired complete 8760-hour renewable CF")
    if (not np.isfinite(pot).all() or not np.isfinite(fle).all()
        or (pot<0).any() or (fle<0).any()
        or (pot>1).any() or (fle>1).any()):
        raise ValueError("Invalid original renewable CF range")
    den=float(np.sum(fle))
    if den<=0 or float(np.sum(pot))<=0:
        raise ValueError("Cannot equalize zero or negative energy")
    scale=float(np.sum(pot)/den)
    assert abs(scale*den/float(np.sum(pot))-1.)<1e-12
    return scale


def paired_summarize(frame):
    keys=["weather_year","state","arm","duration_h"]
    if frame[keys].duplicated().any() or frame.empty:
        raise ValueError("Incomplete or duplicated energy-arm identifiers")
    if frame.solver_status.ne("optimal").any() or frame.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("Nonoptimal or infeasible LP")
    vals=[]
    for k,g in frame.groupby(keys[:-1],sort=True):
        v=g.set_index("duration_h")
        if set(v.index)!={4,8}:raise ValueError("Missing 4h/8h source pair")
        ob4=float(v.loc[4,"objective_illustrative_variable_usd"])
        ob8=float(v.loc[8,"objective_illustrative_variable_usd"])
        if ob8>ob4+.1:raise ValueError("8h worse than 4h")
        add=1000.*(float(v.loc[8,"storage_capacity_mwh"])-float(v.loc[4,"storage_capacity_mwh"]))
        if add<=0:raise ValueError("Invalid energy capacity")
        vals.append(dict(zip(keys[:-1],k),duration_value=(ob4-ob8)/add,
            avoided_variable_cost_usd=ob4-ob8,additional_storage_kwh=add))
    duration=pd.DataFrame(vals)
    rows=[]
    for (year,state),group in duration.groupby(["weather_year","state"],sort=True):
        v=group.set_index("arm")
        if set(v.index)!=set(ARMS):raise ValueError("Three arms required")
        pot=float(v.loc["potential","duration_value"])
        eia=float(v.loc["fleet","duration_value"])
        eq=float(v.loc["fleet_equal_energy","duration_value"])
        rows.append(dict(weather_year=year,state=state,
            potential_value=pot,fleet_value=eia,fleet_equal_energy_value=eq,
            total_fleet_minus_potential=eia-pot,
            shape_effect_equal_energy=eq-pot,
            energy_level_effect=eia-eq,
            exact_decomposition_residual=(eia-pot)-(eq-pot)-(eia-eq)))
    pairs=pd.DataFrame(rows)
    if pairs.exact_decomposition_residual.abs().max()>1e-10:
        raise ValueError("Counterfactual accounting identity drift")
    return duration,pairs


def solve(wind_h5,pv_h5,wind_sc,pv_sc,county_shares,wind_ref,pv_ref,
          demand_h5,partition,out):
    if partition not in PARTS:raise ValueError("Unsupported partition")
    years=PARTS[partition]
    # 2012 source baseline mandatory for full HDF5 county-reconstruction audit.
    with2012=tuple(sorted(set(years)|{2012}))
    wind,_,clockw=reaggregate_years(wind_h5,wind_sc,"wind",county_shares,wind_ref,years=with2012)
    pv,_,clockp=reaggregate_years(pv_h5,pv_sc,"pv",county_shares,pv_ref,years=with2012)
    if not clockw.equals(clockp):raise ValueError("Publisher wind and solar calendars differ")
    verify_official_file(Path(demand_h5))
    with h5py.File(demand_h5,"r") as f:
        g=f["2030"]
        check_fixed_cst_native_labels(g["datetime"][:])
        idx=pd.DatetimeIndex(pd.to_datetime(
            [v.decode() if isinstance(v,bytes) else str(v) for v in g["datetime"][:]],utc=True))
        if not clockw.equals(idx):raise ValueError("Demand and renewable clocks mismatch")
        load={s:np.asarray(g[s][:],dtype=float) for s in STATES}
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    rows=[];cf_records=[]
    for year in years:
        for state in STATES:
            if load[state].shape!=(HOURS,) or (load[state]<0).any() or not np.isfinite(load[state]).all():
                raise ValueError("Invalid state 2030 demand")
            mix={}
            for scheme in DESIGNS:
                w=modeled_hourly_cf(wind[(year,scheme,state)],HOUR)
                p=normalized_pv_ac_cf(modeled_hourly_cf(pv[(year,scheme,state)],HOUR))
                mix[scheme]=WIND_SHARE*w+(1-WIND_SHARE)*p
                cf_records.append(dict(weather_year=int(year),state=state,
                    scheme=scheme,mean_wind_ac_cf=float(np.mean(w)),
                    mean_pv_ac_cf=float(np.mean(p)),
                    mean_hybrid_ac_cf=float(np.mean(mix[scheme])),
                    annual_hybrid_cf_hours=float(np.sum(mix[scheme]))))
            scale=energy_equalize(mix[ORIGINAL],mix[OPERATING])
            arms={"potential":(mix[ORIGINAL],R),
                  "fleet":(mix[OPERATING],R),
                  "fleet_equal_energy":(mix[OPERATING],R*scale)}
            for arm,(cf,r_eff) in arms.items():
                for dur in DURATIONS:
                    result=solve_zone(load[state],cf,dur,renewable_peak_ratio=r_eff,
                        battery_power_peak_ratio=POWER,roundtrip_efficiency=RTE,
                        renewable_unit_cost=5.,firm_unit_cost=90.)
                    rows.append(dict(weather_year=int(year),state=state,arm=arm,
                        duration_h=dur,reference_renewable_ratio=R,
                        effective_renewable_ratio=r_eff,
                        equal_energy_multiplier=scale if arm=="fleet_equal_energy" else 1.,
                        **result))
        pd.DataFrame(rows).to_csv(out/f"part{partition}_checkpoint_lp.csv",index=False)
        print("PAPER_S_EQUAL_ENERGY_YEAR_COMPLETE",partition,year,len(rows),flush=True)
    lp=pd.DataFrame(rows);cf=pd.DataFrame(cf_records)
    duration,pairs=paired_summarize(lp)
    if (len(lp),len(duration),len(pairs),len(cf))!=(120,60,20,40):
        raise ValueError("Incomplete five-year source partition")
    lp.to_csv(out/f"part{partition}_120_lp.csv",index=False,float_format="%.12g")
    duration.to_csv(out/f"part{partition}_60_duration.csv",index=False,float_format="%.12g")
    pairs.to_csv(out/f"part{partition}_20_pairs.csv",index=False,float_format="%.12g")
    cf.to_csv(out/f"part{partition}_40_annual_cf.csv",index=False,float_format="%.12g")
    meta=dict(partition=partition,years=list(map(int,years)),new_lp=120,
        duration_values=60,paired_siting_years=20,
        CF_rows=40,energy_equalization_by_effective_renewable_ratio=True,
        constant_nameplate_in_equal_energy_arm=False,
        no_hourly_CF_clipping=True,unique_causal_decomposition=False)
    (out/f"part{partition}_manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print("PAPER_S_EQUAL_ENERGY_PART_PASS",json.dumps(meta),flush=True)


def aggregate(directory,out):
    directory=Path(directory);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    def load(pattern):
        files=[directory/f"part{i}_{pattern}.csv" for i in range(3)]
        if any(not f.exists() for f in files):raise ValueError("Missing completed source artifact")
        return pd.concat([pd.read_csv(f) for f in files],ignore_index=True)
    lp=load("120_lp");dur=load("60_duration");pairs=load("20_pairs");cf=load("40_annual_cf")
    if (len(lp),len(dur),len(pairs),len(cf))!=(360,180,60,120):
        raise ValueError("Missing planned 360-LP experiment")
    expected=pd.MultiIndex.from_product([WEATHER_YEARS,STATES,ARMS,DURATIONS],
        names=["weather_year","state","arm","duration_h"])
    actual=pd.MultiIndex.from_frame(lp[expected.names])
    if len(expected.difference(actual)) or len(actual.difference(expected)) or lp[expected.names].duplicated().any():
        raise ValueError("Experiment identity coverage drift")
    if lp.solver_status.ne("optimal").any() or lp.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("Some LPs failed")
    if pairs.exact_decomposition_residual.abs().max()>1e-9:
        raise ValueError("Decomposition drift")
    summaries=[]
    for s,g in pairs.groupby("state"):
        summaries.append(dict(state=s,weather_years=len(g),
            paired_total_median=float(g.total_fleet_minus_potential.median()),
            paired_equal_energy_shape_median=float(g.shape_effect_equal_energy.median()),
            paired_energy_level_median=float(g.energy_level_effect.median()),
            total_positive_years=int((g.total_fleet_minus_potential>0).sum()),
            shape_positive_years=int((g.shape_effect_equal_energy>0).sum()),
            shape_sign_reversals_vs_total=int((np.sign(g.shape_effect_equal_energy)!=np.sign(g.total_fleet_minus_potential)).sum()),
            # Median totals need not equal sum of two marginal medians.
            note="Do not sum separate medians"))
    summary=pd.DataFrame(summaries)
    for filename,data in [
        ("paper_s_360_equal_energy_lp.csv",lp),
        ("paper_s_180_duration_values.csv",dur),
        ("paper_s_60_counterfactual_pairs.csv",pairs),
        ("paper_s_120_mean_annual_CF.csv",cf),
        ("paper_s_4state_15year_counterfactual_summary.csv",summary)]:
        data.to_csv(out/filename,index=False)
    meta=dict(status="PAPER_S_Cc1_EQUAL_ANNUAL_ENERGY_360_LP_PASS",
        new_lp=360,source_weather_years=list(WEATHER_YEARS),
        state_count=4,pair_count=60,annual_cf_count=120,
        iplot=False,not_a_physical_clock_correction=True,
        2025_operating_county_weights_not_2030_buildout=True,
        equal_energy_arm_changes_effective_nameplate=True,
        exact_total_equals_shape_plus_level_on_each_weather_year=True,
        medians_do_not_decompose_additively=True)
    (out/"paper_s_Cc1_manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print("PAPER_S_Cc1_EQUAL_ANNUAL_ENERGY_360_LP_PASS",json.dumps(meta),flush=True)
    print(summary.to_string(index=False),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--partition",type=int,choices=(0,1,2))
    p.add_argument("--aggregate-dir",type=Path)
    for name in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares","wind_ref","pv_ref","demand_h5"):
        p.add_argument("--"+name.replace("_","-"),type=Path)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.aggregate_dir is not None:
        aggregate(a.aggregate_dir,a.out)
    else:
        missing=[n for n in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares","wind_ref","pv_ref","demand_h5") if getattr(a,n) is None]
        if missing or a.partition is None:p.error("Missing pinned source inputs or partition: "+str(missing))
        solve(a.wind_h5,a.pv_h5,a.wind_sc,a.pv_sc,a.county_shares,a.wind_ref,a.pv_ref,
              a.demand_h5,a.partition,a.out)

if __name__=="__main__":main()
