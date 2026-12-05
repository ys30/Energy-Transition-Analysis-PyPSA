"""Reviewer Cc.1 second control: independently equalize wind and PV annual availability.

Supplement to the verified three-arm hybrid-total-normalization run 47463942745.
Solve only the new 4h and 8h optimized scenarios: 15 years x 4 states x 2 = 120 LPs.
Weather-year matched existing potential/fleet/hybrid-equal controls are loaded
from the frozen source-validated 360-LP aggregate at the *final aggregation*.
This is a path-dependent supply-capacity intervention, not a same-nameplate
comparison, and neither shifts source time nor claims actual physical correction.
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
    reaggregate_years, STATES, DESIGNS, POWER, RTE, HOURS
)
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels
)
from energy_transition.efs_cyclic_storage_lp import solve_zone

YEARS_BY_PART={0:WEATHER_YEARS[:5],1:WEATHER_YEARS[5:10],2:WEATHER_YEARS[10:]}
HOUR="trapezoid_with_first_endpoint"
R=1.5
ALPHA=.5
POT, FLEET=DESIGNS


def individually_equalized_supply(pot_w, pot_p, fleet_w, fleet_p):
    """Return representable normalized availability and effective installed ratio.

    Preserve separately each technology's hourly *shape*, while matching its
    annual *available energy* to potential's equal-baseline-capacity output.
    Effective wind and PV capacities are separately modified. The solver's
    normalized CF must be in [0,1]; the common factor max(1,max(raw)) yields
    the exact same physical supply without clipping.
    """
    arrays=[np.asarray(x,dtype=float) for x in (pot_w,pot_p,fleet_w,fleet_p)]
    if any(x.shape!=(HOURS,) for x in arrays):
        raise ValueError("Expected exactly 8760 source hours for all technologies")
    if any((not np.isfinite(x).all()) or (x<0).any() or (x>1+1e-8).any() for x in arrays):
        raise ValueError("Invalid wind/PV source CF")
    pw,pp,fw,fp=arrays
    if fw.sum()<=0 or fp.sum()<=0 or pw.sum()<=0 or pp.sum()<=0:
        raise ValueError("No zero-sum technology may be energy matched")
    wind_scale=float(pw.sum()/fw.sum())
    pv_scale=float(pp.sum()/fp.sum())
    raw=ALPHA*wind_scale*fw+(1-ALPHA)*pv_scale*fp
    norm=max(1.0,float(raw.max()))
    cf=raw/norm
    ratio=R*norm
    if not np.allclose(R*cf, R*raw/norm*norm,rtol=1e-13,atol=1e-13):
        raise ValueError("Scale normalization implementation drift")
    if not np.isclose(wind_scale*fw.sum(),pw.sum(),rtol=2e-13):
        raise ValueError("Wind source energy not matched")
    if not np.isclose(pv_scale*fp.sum(),pp.sum(),rtol=2e-13):
        raise ValueError("PV source energy not matched")
    if not np.isfinite(ratio) or (cf<0).any() or (cf>1).any():
        raise ValueError("Solver representation invalid")
    return cf,ratio,wind_scale,pv_scale,norm


def run(wind_h5,pv_h5,wind_sc,pv_sc,county_shares,wind_ref,pv_ref,demand_h5,partition,out):
    years=YEARS_BY_PART[partition]
    chosen=tuple(sorted(set(years)|{2012}))
    wind,_,wclock=reaggregate_years(wind_h5,wind_sc,"wind",county_shares,wind_ref,years=chosen)
    pv,_,pclock=reaggregate_years(pv_h5,pv_sc,"pv",county_shares,pv_ref,years=chosen)
    if not wclock.equals(pclock):raise ValueError("Official source wind/PV clocks differ")
    verify_official_file(Path(demand_h5))
    with h5py.File(demand_h5,"r") as f:
        g=f["2030"]
        check_fixed_cst_native_labels(g["datetime"][:])
        dclock=pd.DatetimeIndex(pd.to_datetime(
            [v.decode() if isinstance(v,bytes) else str(v) for v in g["datetime"][:]],utc=True))
        if not wclock.equals(dclock):raise ValueError("Fixed-2030 demand clock differs")
        demand={s:np.asarray(g[s][:],dtype=float) for s in STATES}
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    records=[];scales=[]
    for year in years:
        for st in STATES:
            series={}
            for design in DESIGNS:
                w=modeled_hourly_cf(wind[(year,design,st)],HOUR)
                p=normalized_pv_ac_cf(modeled_hourly_cf(pv[(year,design,st)],HOUR))
                series[design]=(w,p)
            cf,ratio,sw,sp,norm=individually_equalized_supply(
                *series[POT],*series[FLEET])
            scales.append(dict(weather_year=int(year),state=st,
                wind_capacity_multiplier=sw,pv_capacity_multiplier=sp,
                solver_cf_normalizer=norm,effective_renewable_ratio=ratio,
                wind_annual_CF_potential=float(series[POT][0].mean()),
                wind_annual_CF_fleet=float(series[FLEET][0].mean()),
                pv_annual_CF_potential=float(series[POT][1].mean()),
                pv_annual_CF_fleet=float(series[FLEET][1].mean())))
            d=demand[st]
            if d.shape!=(HOURS,) or (d<0).any() or not np.isfinite(d).all():
                raise ValueError("Invalid frozen demand")
            for duration in (4,8):
                result=solve_zone(d,cf,duration,renewable_peak_ratio=ratio,
                    battery_power_peak_ratio=POWER,roundtrip_efficiency=RTE,
                    renewable_unit_cost=5.,firm_unit_cost=90.)
                records.append(dict(weather_year=int(year),state=st,
                    duration_h=duration,arm="fleet_both_tech_equal_energy",
                    **result))
        pd.DataFrame(records).to_csv(out/f"part{partition}_checkpoint.csv",index=False)
        print("PAPER_S_Cc1_TECH_YEAR_COMPLETE",year,len(records),flush=True)
    lp=pd.DataFrame(records);audit=pd.DataFrame(scales)
    if len(lp)!=40 or len(audit)!=20 or lp.solver_status.ne("optimal").any():
        raise ValueError("Partition incomplete or LP not optimal")
    if lp.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("LP primal balance error")
    lp.to_csv(out/f"part{partition}_40_new_lp.csv",index=False,float_format="%.12g")
    audit.to_csv(out/f"part{partition}_20_tech_scale_audit.csv",index=False,float_format="%.12g")
    print("PAPER_S_Cc1_TECH_40LP_PART_PASS",partition,flush=True)


def aggregate(directory,prior,out):
    directory=Path(directory);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    files=[directory/f"part{i}_40_new_lp.csv" for i in range(3)]
    scales=[directory/f"part{i}_20_tech_scale_audit.csv" for i in range(3)]
    if any(not f.exists() for f in files+scales):raise ValueError("Missing source partition")
    lp=pd.concat([pd.read_csv(f) for f in files],ignore_index=True)
    sc=pd.concat([pd.read_csv(f) for f in scales],ignore_index=True)
    keys=["weather_year","state","duration_h"]
    expected=pd.MultiIndex.from_product([WEATHER_YEARS,STATES,(4,8)],names=keys)
    actual=pd.MultiIndex.from_frame(lp[keys])
    if (len(lp)!=120 or lp[keys].duplicated().any() or
        len(expected.difference(actual)) or len(actual.difference(expected))):
        raise ValueError("Missing year-state-duration source LPs")
    if lp.solver_status.ne("optimal").any() or lp.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("Bad LP status or primal residual")
    if len(sc)!=60 or sc[["weather_year","state"]].duplicated().any():
        raise ValueError("Missing technology scaling audit")
    old=pd.read_csv(prior)
    cols={"weather_year","state","potential_value","fleet_value",
          "fleet_equal_energy_value"}
    if len(old)!=60 or not cols.issubset(old.columns) or old[["weather_year","state"]].duplicated().any():
        raise ValueError("Frozen source 360 LP comparison incomplete")
    result=[]
    for (year,state),g in lp.groupby(["weather_year","state"],sort=True):
        v=g.set_index("duration_h")
        if set(v.index)!={4,8}:raise ValueError("Missing new 4/8h pair")
        o4=float(v.loc[4,"objective_illustrative_variable_usd"])
        o8=float(v.loc[8,"objective_illustrative_variable_usd"])
        add=1000*(float(v.loc[8,"storage_capacity_mwh"])-float(v.loc[4,"storage_capacity_mwh"]))
        if o8>o4+.1 or add<=0:raise ValueError("Nonmonotone LP or invalid storage energy")
        val=(o4-o8)/add
        a=old[(old.weather_year==year)&(old.state==state)]
        if len(a)!=1:raise ValueError("Missing original 360 LP controls")
        a=a.iloc[0]
        pot=float(a.potential_value);fleet=float(a.fleet_value)
        hybrid=float(a.fleet_equal_energy_value)
        result.append(dict(weather_year=int(year),state=state,
            potential_value=pot,fleet_value=fleet,
            hybrid_total_equal_value=hybrid,
            both_tech_equal_value=val,
            original_paired_total=fleet-pot,
            hybrid_total_equal_effect=hybrid-pot,
            both_tech_equal_shape_effect=val-pot,
            tech_mix_residual_at_equal_total_energy=hybrid-val,
            technology_energy_level_residual=fleet-val))
    p=pd.DataFrame(result)
    if len(p)!=60 or not np.allclose(
        p.original_paired_total,
        p.both_tech_equal_shape_effect+p.technology_energy_level_residual,atol=1e-9):
        raise ValueError("Exact decomposition not closed")
    summary=p.groupby("state").agg(
        years=("weather_year","nunique"),
        original_paired_median=("original_paired_total","median"),
        hybrid_total_equal_median=("hybrid_total_equal_effect","median"),
        both_tech_equal_median=("both_tech_equal_shape_effect","median"),
        both_tech_equal_positive_years=("both_tech_equal_shape_effect",lambda x:int((x>0).sum())),
        tech_mix_residual_median=("tech_mix_residual_at_equal_total_energy","median"),
        energy_level_residual_median=("technology_energy_level_residual","median")).reset_index()
    if not summary.years.eq(15).all():raise ValueError("Incomplete weather cohort")
    lp.to_csv(out/"cc1_120_new_optimal_lp.csv",index=False)
    sc.to_csv(out/"cc1_60_wind_pv_energy_scale_factors.csv",index=False)
    p.to_csv(out/"cc1_60_individual_technology_equal_pairs.csv",index=False)
    summary.to_csv(out/"cc1_4state_individual_technology_equal_summary.csv",index=False)
    manifest=dict(status="PAPER_S_CC1_INDIVIDUAL_WIND_PV_ENERGY_120LP_PASS",
        new_LP=120,source_previous_360_LP_run=47463942745,
        weather_years=list(WEATHER_YEARS),states=list(STATES),
        independent_wind_pv_annual_availability_matching=True,
        installed_wind_and_pv_capacity_changes=True,
        unique_causal_decomposition=False)
    (out/"cc1_individual_tech_manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_CC1_INDIVIDUAL_WIND_PV_ENERGY_120LP_PASS")
    print(summary.to_string(index=False))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--partition",type=int,choices=(0,1,2))
    p.add_argument("--aggregate-dir",type=Path)
    p.add_argument("--prior-verified-pairs",type=Path)
    for n in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares","wind_ref","pv_ref","demand_h5"):
        p.add_argument("--"+n.replace("_","-"),type=Path)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.aggregate_dir is not None:
        if a.prior_verified_pairs is None:p.error("Prior 360-LP source control required")
        aggregate(a.aggregate_dir,a.prior_verified_pairs,a.out)
    else:
        ns=("wind_h5","pv_h5","wind_sc","pv_sc","county_shares","wind_ref","pv_ref","demand_h5")
        if a.partition is None or any(getattr(a,n) is None for n in ns):
            p.error("Source-partition LP requires --partition and eight verified source inputs")
        run(*(getattr(a,n) for n in ns),a.partition,a.out)

if __name__=="__main__":main()
