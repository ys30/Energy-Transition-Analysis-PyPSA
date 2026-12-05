"""Postprocess the *verified* 360-LP Cc.1 artifact without solving new LPs.

Descriptive paired year bootstrap for the path-specific three-arm contrasts,
plus year-by-year and four-state mean CF comparisons. No causal claim.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
# This artifact-only postprocessor needs no HDF5/solver/source-loader imports.
# Freeze the 15 explicitly authenticated weather-year identifiers here.
WEATHER_YEARS=tuple(list(range(2007,2014))+list(range(2016,2024)))

SEED=20261204
N=10000
STATES=("AZ","CO","ID","WY")
METRICS=("total_fleet_minus_potential","shape_effect_equal_energy","energy_level_effect")


def postprocess(pairs, annual_cf, n_boot=N, seed=SEED):
    pk=["weather_year","state"]
    if len(pairs)!=60 or pairs[pk].duplicated().any() or set(pairs.state)!=set(STATES):
        raise ValueError("Need 60 distinct weather-year and state pairs")
    if len(annual_cf)!=120 or annual_cf[pk+["scheme"]].duplicated().any():
        raise ValueError("Need 120 original weather-year state scheme mean CF rows")
    for d in (pairs,annual_cf):
        if set(d.weather_year)!=set(WEATHER_YEARS) or set(d.state)!=set(STATES):
            raise ValueError("Original 15 ReEDS years x four states required")
    residual=(pairs[METRICS[0]]-pairs[METRICS[1]]-pairs[METRICS[2]])
    if residual.abs().max()>1e-8:raise ValueError("Exact per-year path decomposition violation")
    if not np.isfinite(pairs[list(METRICS)].to_numpy(float)).all():
        raise ValueError("Nonfinite original source effects")
    schemes=set(annual_cf.scheme.unique())
    if schemes!={"source_potential_2012","eia_2025_operating_county_weight"}:
        raise ValueError("Source geography scheme IDs differ")
    c=annual_cf.pivot(index=pk,columns="scheme",
        values=["mean_wind_ac_cf","mean_pv_ac_cf","mean_hybrid_ac_cf","annual_hybrid_cf_hours"])
    if len(c)!=60 or c.isna().any().any():raise ValueError("CF pair missing")
    cr=c.reset_index()
    rows_cf=[]
    for (yr,state),group in annual_cf.groupby(pk,sort=True):
        g=group.set_index("scheme")
        if set(g.index)!=schemes:raise ValueError("Unpaired source means")
        row=dict(weather_year=int(yr),state=state)
        for metric in ("mean_wind_ac_cf","mean_pv_ac_cf","mean_hybrid_ac_cf","annual_hybrid_cf_hours"):
            p=float(g.loc["source_potential_2012",metric])
            f=float(g.loc["eia_2025_operating_county_weight",metric])
            if p<=0 or f<=0:raise ValueError("Nonpositive mean CF")
            row[metric+"_potential"]=p
            row[metric+"_fleet"]=f
            row[metric+"_fleet_minus_potential"]=f-p
            row[metric+"_fleet_to_potential"]=f/p
        rows_cf.append(row)
    cf_pairs=pd.DataFrame(rows_cf)
    rng=np.random.default_rng(seed)
    summaries=[]
    draws=[]
    for state in STATES:
        g=pairs[pairs.state.eq(state)].sort_values("weather_year")
        d=cf_pairs[cf_pairs.state.eq(state)].sort_values("weather_year")
        if len(g)!=15 or not np.array_equal(g.weather_year.to_numpy(),d.weather_year.to_numpy()):
            raise ValueError("Year-to-year CF and value alignment mismatch")
        idx=rng.integers(0,15,size=(n_boot,15))
        row=dict(state=state,weather_years=15,n_boot=n_boot,seed=seed)
        for metric in METRICS:
            x=g[metric].to_numpy(float)
            bs=np.median(x[idx],axis=1)
            row[metric+"_median"]=float(np.median(x))
            row[metric+"_CI_lo"]=float(np.quantile(bs,.025))
            row[metric+"_CI_hi"]=float(np.quantile(bs,.975))
            row[metric+"_positive_years"]=int((x>0).sum())
            draws.append(pd.DataFrame(dict(state=state,replicate=np.arange(n_boot),
                estimand=metric,bootstrap_paired_median=bs)))
        for metric in ("mean_wind_ac_cf","mean_pv_ac_cf","mean_hybrid_ac_cf"):
            for scheme in ("potential","fleet"):
                row[metric+"_"+scheme+"_15yr_average"]=float(d[metric+"_"+scheme].mean())
            row[metric+"_fleet_to_potential_15yr_ratio"]=float(
                d[metric+"_fleet"].mean()/d[metric+"_potential"].mean())
        summaries.append(row)
    return pd.DataFrame(summaries),cf_pairs,pd.concat(draws,ignore_index=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--pairs",type=Path,required=True)
    p.add_argument("--annual-cf",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    summary,cf_pairs,draws=postprocess(pd.read_csv(a.pairs),pd.read_csv(a.annual_cf))
    summary.to_csv(a.out/"paper_s_Cc1_4state_counterfactual_paired_bootstrap_and_CF.csv",index=False)
    cf_pairs.to_csv(a.out/"paper_s_Cc1_60_state_year_paired_CF.csv",index=False)
    draws.to_csv(a.out/"paper_s_Cc1_120000_bootstrap_draws.csv.gz",index=False,compression="gzip")
    audit=dict(status="PAPER_S_CC1_COUNTERFACTUAL_PAIRED_INTERVALS_VERIFIED",
        source_run=47463942745,source_artifact=15911164555,seed=SEED,
        bootstrap_per_state=N,intervals="descriptive paired source-weather-year percentile",
        annual_energy_counterfactual_changes_effective_renewable_capacity=True,
        source_years_are_not_iid_climate_samples=True)
    (a.out/"paper_s_Cc1_postprocess_manifest.json").write_text(json.dumps(audit,indent=2)+"\n")
    print("PAPER_S_CC1_COUNTERFACTUAL_PAIRED_INTERVALS_VERIFIED")
    print(summary.to_string(index=False))


if __name__=="__main__":main()
