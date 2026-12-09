"""Paired source-year percentile bootstrap for original Cc1 separate wind/PV matching.

Reuses proven 120 independent additional LP and 360-LP frozen control
outcomes, not recreated sources. Interval inference is DESCRIPTIVE only.
"""
from pathlib import Path
import numpy as np,pandas as pd,json,hashlib,argparse
YEARS={2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023}
COLS=[
    "original_paired_total",
    "hybrid_total_equal_effect",
    "both_tech_equal_shape_effect",
    "tech_mix_residual_at_equal_total_energy",
    "technology_energy_level_residual",
]

def run(source,out,seed=20261209,draws=20000):
    d=pd.read_csv(source)
    if len(d)!=60 or d[["state","weather_year"]].duplicated().any():raise ValueError("Not unique 60 year/state pairs")
    if set(d.state)!={"AZ","CO","ID","WY"}:raise ValueError("Not four states")
    if not set(COLS).issubset(d.columns):raise ValueError("Missing source-verified effects")
    rng=np.random.default_rng(seed)
    rows=[]
    for state,g in sorted(d.groupby("state")):
        if len(g)!=15 or set(g.weather_year.astype(int))!=YEARS:raise ValueError("Incomplete 15 original weather years")
        g=g.sort_values("weather_year")
        residual=(g["original_paired_total"]-
                  g["both_tech_equal_shape_effect"]-
                  g["technology_energy_level_residual"])
        if not np.allclose(residual,0,rtol=0,atol=1e-8):raise ValueError("Year-level additive identity broken")
        for col in COLS:
            x=g[col].to_numpy(float)
            idx=rng.integers(0,len(x),size=(draws,len(x)))
            m=np.median(x[idx],axis=1)
            ql,qh=np.quantile(m,[.025,.975])
            rows.append({"state":state,"component":col,"n_source_weather_years":15,
                "median":float(np.median(x)),"ci_95_percentile_lo":float(ql),
                "ci_95_percentile_hi":float(qh),
                "positive_years":int((x>0).sum()),"negative_years":int((x<0).sum())})
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    a=pd.DataFrame(rows)
    if len(a)!=20:raise ValueError("Missing 4x5 results")
    anchors={"AZ":-.512654,"CO":-.524095,"ID":.309487,"WY":.707263}
    for state,expected in anchors.items():
        got=a[(a.state==state)&(a.component=="both_tech_equal_shape_effect")]
        if len(got)!=1 or abs(got.iloc[0]["median"]-expected)>.00002:
            raise ValueError(f"Source-frozen technology-equal shape median changed: {state}")
    file=out/"PAPER_S_R2_4STATE_5COMPONENT_CC1_BOOTSTRAP.csv"
    a.to_csv(file,index=False,float_format="%.12g")
    md=["# R2 Cc.1: independently equal-wind-energy and equal-PV-energy matched LP contrasts","",
      "Frozen 2026-12-05 120 new LPs and earlier 360 control LPs; no new optimization.",
      f"Each percentile interval uses {draws} within-15-year bootstrap resamples, fixed seed {seed}.",
      "**Historical source-weather-year composition only**; not calibrated to independent climate, model structure or source-hour physical integration.",
      "**Installed renewable nameplate is changed in separate-tech equal-energy rescaling**; this is an intervention along a specified normalization path, not a unique causal Shapley breakdown.",
      "Exact decomposition holds **within each year**. Separate cross-year medians do not add algebraically.", "",
      "| State | Original median | Tech-equal residual median [95% descriptive interval] | Level residual median [95% descriptive interval] | Tech-equal positive years |",
      "|---|---:|---:|---:|---:|"]
    for st in ["AZ","CO","ID","WY"]:
        q=a[a.state==st].set_index("component")
        origin=q.loc["original_paired_total"]
        shape=q.loc["both_tech_equal_shape_effect"]
        level=q.loc["technology_energy_level_residual"]
        md.append(f"| {st} | {origin['median']:+.4f} | {shape['median']:+.4f} [{shape['ci_95_percentile_lo']:+.4f}, {shape['ci_95_percentile_hi']:+.4f}] | {level['median']:+.4f} [{level['ci_95_percentile_lo']:+.4f}, {level['ci_95_percentile_hi']:+.4f}] | {int(shape['positive_years'])}/15 |")
    (out/"PAPER_S_R2_CC1_TECH_ENERGY_MATCH_INTERVALS.md").write_text("\n".join(md)+"\n",encoding="utf8")
    m={
      "original_matched_run":47494974271,
      "original_matched_artifact":15924645070,
      "source_previous_360_lp_run":47463942745,
      "source_weather_years":15,"states":4,"statistics":len(a),"bootstrap_seed":seed,
      "draws":draws,"source_independent_climate_samples":False,
      "causal_decomposition_unique":False,"renewable_nameplate_preserved":False,
      "pair_level_identity_checked":True,
      "csv_sha256":hashlib.sha256(file.read_bytes()).hexdigest()}
    (out/"PAPER_S_R2_CC1_INTERVALS_MANIFEST.json").write_text(json.dumps(m,indent=2)+"\n")
    print("PAPER_S_R2_CC1_INDIVIDUAL_TECH_EQUAL_BOOTSTRAP_PASS")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.source,args.out)
