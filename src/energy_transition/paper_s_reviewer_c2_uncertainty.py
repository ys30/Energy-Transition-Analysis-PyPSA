"""Reviewer Cc.2: transparent weather-year paired percentile bootstrap.

This provides *descriptive between-source-year resampling intervals*, not
frequentist CIs for physical climate futures: years are not iid. The two
weightings are resampled together within each state. Recomputed relative
difference = (median(EIA)-median(potential))/median(potential).
"""
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

EXPECTED_YEARS=tuple(list(range(2007,2014))+list(range(2016,2024)))
SEED=20261203
N_BOOT=10000


def bootstrap(data, repetitions=N_BOOT, seed=SEED):
    keys=("weather_year","state","hour_approximation",
        "source_potential_usd_kwh_year","eia_county_usd_kwh_year",
        "eia_minus_potential_usd_kwh_year")
    if not set(keys).issubset(data.columns):
        raise ValueError("Source only 120-pair audit expected, not independent medians")
    x=data[data.hour_approximation.eq("trapezoid_with_first_endpoint")].copy()
    if len(x)!=60 or x[["weather_year","state"]].duplicated().any():
        raise ValueError("Exactly 60 unique state-year baseline rows required")
    if set(x.weather_year)!=set(EXPECTED_YEARS) or set(x.state)!={"AZ","CO","ID","WY"}:
        raise ValueError("Year or state coverage incomplete")
    check=x.eia_county_usd_kwh_year-x.source_potential_usd_kwh_year
    if not np.allclose(check,x.eia_minus_potential_usd_kwh_year,rtol=0,atol=1e-8):
        raise ValueError("Within-year contrast inconsistent")
    rng=np.random.default_rng(seed)
    rows=[];all_samples=[]
    for state,g in x.groupby("state",sort=True):
        g=g.sort_values("weather_year")
        p=g.source_potential_usd_kwh_year.to_numpy(float)
        e=g.eia_county_usd_kwh_year.to_numpy(float)
        delta=e-p
        if np.any(~np.isfinite(p+e)) or np.median(p)<=0:
            raise ValueError("Nonfinite or invalid baseline value")
        draws=rng.integers(0,len(p),size=(repetitions,len(p)))
        p_samples=np.median(p[draws],axis=1)
        e_samples=np.median(e[draws],axis=1)
        d_samples=np.median(delta[draws],axis=1)
        rel_samples=100.*(e_samples/p_samples-1.)
        rows.append(dict(state=state,weather_years=len(g),
            paired_siting_effect_median=float(np.median(delta)),
            paired_effect_p2p5=float(np.quantile(d_samples,.025)),
            paired_effect_p97p5=float(np.quantile(d_samples,.975)),
            positive_years=int((delta>0).sum()),
            relative_scheme_median_change_pct=float(100.*(np.median(e)/np.median(p)-1.)),
            relative_scheme_median_change_p2p5=float(np.quantile(rel_samples,.025)),
            relative_scheme_median_change_p97p5=float(np.quantile(rel_samples,.975)),
            n_boot=repetitions,bootstrap_seed=seed,
            interval_type="paired descriptive percentile bootstrap; 15 weather years not iid"))
        all_samples.append(pd.DataFrame(dict(state=state,replicate=np.arange(repetitions),
            boot_pair_median=d_samples,boot_scheme_median_pct=rel_samples)))
    return pd.DataFrame(rows),pd.concat(all_samples,ignore_index=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--original-siting-csv",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    src=pd.read_csv(a.original_siting_csv)
    result,draws=bootstrap(src)
    result.to_csv(a.out/"paper_s_Cc2_4states_paired_uncertainty.csv",index=False)
    draws.to_csv(a.out/"paper_s_Cc2_40000_boot_draws.csv.gz",index=False,compression="gzip")
    (a.out/"paper_s_Cc2_manifest.json").write_text(json.dumps(dict(
        status="PAPER_S_Cc2_SOURCE_PAIRED_BOOTSTRAP_PASS",
        n_boot_per_state=N_BOOT,seed=SEED,states=4,weather_years=15,
        two_source_schemes_resampled_together=True,
        source_interval_not_independent_climate_uncertainty=True),indent=2)+"\n")
    print("PAPER_S_Cc2_SOURCE_PAIRED_BOOTSTRAP_PASS",flush=True)
    print(result.to_string(index=False),flush=True)


if __name__=="__main__":main()
