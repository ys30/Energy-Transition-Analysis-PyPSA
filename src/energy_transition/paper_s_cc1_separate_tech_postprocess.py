"""Bootstrap 15 source-year paired 4-arm contrasts using *verified* 120-LP archive only."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

WEATHER_YEARS=tuple(list(range(2007,2014))+list(range(2016,2024)))
STATES=("AZ","CO","ID","WY")
METRICS=("original_paired_total","hybrid_total_equal_effect",
         "both_tech_equal_shape_effect","tech_mix_residual_at_equal_total_energy",
         "technology_energy_level_residual")
SEED=20261205
N=10000


def summarize(df,n_boot=N,seed=SEED):
    keys=["weather_year","state"]
    if (len(df)!=60 or df[keys].duplicated().any()
        or set(df.weather_year)!=set(WEATHER_YEARS)
        or set(df.state)!=set(STATES)):
        raise ValueError("Expected 60 unique state-year pairs from 15 publisher years")
    if not np.isfinite(df[list(METRICS)].to_numpy(float)).all():
        raise ValueError("Nonfinite paired result")
    if not np.allclose(df.original_paired_total,
                       df.both_tech_equal_shape_effect+df.technology_energy_level_residual,
                       atol=1e-8):
        raise ValueError("Path-specific source accounting not closed")
    if not np.allclose(df.hybrid_total_equal_effect,
                       df.both_tech_equal_shape_effect+df.tech_mix_residual_at_equal_total_energy,
                       atol=1e-8):
        raise ValueError("Hybrid-to-technology-mix residual not closed")
    rng=np.random.default_rng(seed)
    rows=[];draws=[]
    for state in STATES:
        sub=df[df.state.eq(state)].sort_values("weather_year")
        if len(sub)!=15 or not np.array_equal(sub.weather_year.to_numpy(),WEATHER_YEARS):
            raise ValueError("Missing original source years")
        ids=rng.integers(0,15,size=(n_boot,15))
        result={"state":state,"weather_years":15,"n_boot":n_boot,"seed":seed}
        for metric in METRICS:
            x=sub[metric].to_numpy(float)
            boots=np.median(x[ids],axis=1)
            result[metric+"_median"]=float(np.median(x))
            result[metric+"_p025"]=float(np.quantile(boots,.025))
            result[metric+"_p975"]=float(np.quantile(boots,.975))
            result[metric+"_positive_years"]=int((x>0).sum())
            draws.append(pd.DataFrame({"state":state,"replicate":np.arange(n_boot),
                "estimand":metric,"bootstrap_paired_median":boots}))
        rows.append(result)
    return pd.DataFrame(rows),pd.concat(draws,ignore_index=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source-verified-pairs",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    summary,draws=summarize(pd.read_csv(a.source_verified_pairs))
    summary.to_csv(a.out/"cc1_individual_wind_pv_4state_paired_bootstrap.csv",index=False)
    draws.to_csv(a.out/"cc1_individual_wind_pv_200000_bootstrap_medians.csv.gz",
                 index=False,compression="gzip")
    manifest={"status":"PAPER_S_CC1_SEPARATE_TECH_BOOTSTRAP_PASS",
      "source_lp_run":47494974271,"source_artifact":15924645070,
      "n_boot_each_state":N,"seed":SEED,
      "source_weather_years":list(WEATHER_YEARS),
      "source_years_not_iid_future_climate":True,
      "causal_uniqueness_not_established":True}
    (a.out/"cc1_separate_tech_bootstrap_manifest.json").write_text(
        json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_CC1_SEPARATE_TECH_BOOTSTRAP_PASS")
    print(summary.to_string(index=False))

if __name__=="__main__":
    main()
