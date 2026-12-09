"""R2 reviewer interval response for 15-year SOC-horizon correlations.

Uses only authenticated raw within-weather-year siting-effect pairs, never
bootstrap published summary r values. These are source-year-composition
descriptive intervals, NOT independent climate-population confidence bounds.
"""
import argparse,json,hashlib
from pathlib import Path
import numpy as np,pandas as pd
from scipy.stats import spearmanr
YEARS={2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023}
STATES={"AZ","CO","ID","WY"}
HORIZONS=("daily","weekly","annual")
SOURCE="lp_spatial_effect_usd_kwh_year"

def bootstrap(pairs,summary,out,draws=20000,seed=20261209):
    p=pd.read_csv(pairs);a=pd.read_csv(summary)
    needed={"state","renewable_peak_ratio","weather_year",SOURCE}|{f"{h}_spatial_effect_mwh" for h in HORIZONS}
    if not needed.issubset(p.columns) or len(p)!=60 or p[["state","weather_year"]].duplicated().any():
        raise ValueError("Expected full source-verified raw 60 paired annual cases")
    if set(p.state)!=STATES or len(a)!=4 or set(a.state)!=STATES:
        raise ValueError("Wrong four-state 15-year population")
    if not a.n_matched_weather_years.eq(15).all():
        raise ValueError("Summary does not cover 15 source-years per state")
    ratios={"AZ":1.5,"CO":1.5,"ID":1.5,"WY":1.5}
    rng=np.random.default_rng(seed)
    rows=[]
    for state in sorted(STATES):
        q=p[p.state==state].sort_values("weather_year")
        m=a[a.state==state].iloc[0]
        if len(q)!=15 or set(q.weather_year.astype(int))!=YEARS:
            raise ValueError("Original weather-year cohort missing")
        if not np.allclose(q.renewable_peak_ratio,ratios[state]):
            raise ValueError("Common R=1.5 comparator drift")
        y=q[SOURCE].to_numpy(float)
        if not np.isfinite(y).all() or np.std(y)<1e-12:
            raise ValueError("Insufficient LP variance")
        for h in HORIZONS:
            x=q[f"{h}_spatial_effect_mwh"].to_numpy(float)
            if not np.isfinite(x).all() or np.std(x)<1e-12:
                raise ValueError("Nonfinite or constant horizon effects")
            obs=float(np.corrcoef(x,y)[0,1])
            expected=float(m[f"{h}_pearson_spatial_effect"])
            if not np.isclose(obs,expected,atol=2e-6,rtol=0):
                raise ValueError(f"Original Pearson mismatch {state}/{h} {obs} != {expected}")
            rho=float(spearmanr(x,y).statistic)
            idx=rng.integers(0,len(x),size=(draws,len(x)))
            # Explicitly retain paired year indexes; zero-variance bootstrap draws
            # are rare for 15 diverse source-years, but may occur; flag and count.
            xx=x[idx];yy=y[idx]
            dx=xx-xx.mean(axis=1,keepdims=True);dy=yy-yy.mean(axis=1,keepdims=True)
            den=np.sqrt(np.sum(dx*dx,axis=1)*np.sum(dy*dy,axis=1))
            valid=np.isfinite(den)&(den>1e-12)
            r=(dx[valid]*dy[valid]).sum(axis=1)/den[valid]
            if valid.mean()<.999:raise ValueError("Too many constant bootstrap resamples")
            lo,hi=np.quantile(r,[.025,.975])
            if not lo-1e-9<=obs<=hi+1e-9:raise ValueError("Observed Pearson unexpectedly outside bootstrap range")
            rows.append({"state":state,"R":ratios[state],"horizon":h,
                         "weather_years":15,"pearson_r":obs,"spearman_rho":rho,
                         "pearson_percentile_95_lo":float(lo),
                         "pearson_percentile_95_hi":float(hi),
                         "bootstrap_draws":draws,"discarded_constant_draws":int((~valid).sum())})
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    result=pd.DataFrame(rows)
    assert len(result)==12
    csv=out/"PAPER_S_R2_COMMON_R15_SOC_CORRELATIONS_INTERVALS.csv"
    result.to_csv(csv,index=False,float_format="%.12g")
    md=["# R2: common-penetration source-year internal SOC correlations and intervals","",
        "Original 60 raw source-year paired cases from four-state R=1.5 50% wind 720 physical-source LP group, with 20,000 fixed-seed paired-year bootstrap resamples per state and SOC horizon. **Descriptive only**.", "",
        "| State | SOC reset | Original Pearson r | 95% source-year-composition percentile interval | Spearman rho |",
        "|---|---|---:|---|---:|"]
    for _,v in result.iterrows():
        md.append(f"| {v.state} | {v.horizon} | {v.pearson_r:+.4f} | [{v.pearson_percentile_95_lo:+.4f}, {v.pearson_percentile_95_hi:+.4f}] | {v.spearman_rho:+.4f} |")
    md+=["","The continuous annual SOC horizon shares linear energy and cost structure with the original cost-minimization LP. Pearson r near exactly 1 is **structural identity**, not independent mechanistic validation.",
         "Within a state, these source-year resampling intervals do not account for time dependence among source years, EIA generator-vintage uncertainty, model parameters or publisher-certified physical hourly renewable-energy conversion.",
         "If a 95% interval is narrow because the two optimization objectives are mathematically equivalent, it must NOT be promoted as evidence of external predictive reliability."]
    (out/"PAPER_S_R2_SOC_CORRELATION_INTERVALS_REPORT.md").write_text("\n".join(md)+"\n",encoding="utf8")
    man={"source_run":44919128370,"source_artifact":14714718140,
         "source_input":"Y2_common_R15_60_siting_effect_pairs.csv",
         "source_summary":"Y3_common_R15_four_state_summary.csv",
         "states":4,"source_years_per_state":15,"source_year_effect_pairs":60,
         "soc_horizons":3,"correlations":12,"bootstrap_seed":seed,"draws":draws,
         "independent_climate_inference":False,
         "annual_r_one_is_structural_objective_equivalence":True,
         "physical_hour_integral_verified":False,
         "csv_sha256":hashlib.sha256(csv.read_bytes()).hexdigest()}
    (out/"PAPER_S_R2_SOC_CORRELATION_INTERVALS_MANIFEST.json").write_text(json.dumps(man,indent=2)+"\n")
    print("PAPER_S_R2_12_SOC_CORRELATIONS_ORIGINAL_YEAR_BOOTSTRAP_PASS")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--pairs",type=Path,required=True);p.add_argument("--summary",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args();bootstrap(args.pairs,args.summary,args.out)
