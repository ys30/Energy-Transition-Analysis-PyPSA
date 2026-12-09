"""Paper S R2: reproducible paired-weather-year uncertainty, explicitly descriptive.

Source: frozen successful 2880-LP run's 540 unique paired siting-effect rows.
Never treat 15 historical source-years as independently drawn future climate.
Never bootstrap 120 Idaho chronology permutations as independent weather years.
"""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,pandas as pd

YEARS={2007,2008,2009,2010,2011,2012,2013,2016,2017,2018,2019,2020,2021,2022,2023}
STATES={"AZ","CO","ID","WY"}
RATIOS={1.,1.5,2.}
SHARES={.25,.5,.75}
KEYS=["state","weather_year","renewable_peak_ratio","wind_share_ac"]
COL="siting_effect_eia_minus_potential"

def analyze(path,out,draws=20000,seed=20261209):
    raw=pd.read_csv(path)
    if not set(KEYS+[COL]).issubset(raw):raise ValueError("missing paired row columns")
    if len(raw)!=540 or raw.duplicated(KEYS).any() or raw[COL].isna().any():raise ValueError("not unique complete 540 pairs")
    if set(raw.state)!=STATES or set(raw.weather_year.astype(int))!=YEARS:raise ValueError("unexpected state/weather-year support")
    if set(raw.renewable_peak_ratio)!=RATIOS or set(raw.wind_share_ac)!=SHARES:raise ValueError("unexpected 3x3 design")
    rng=np.random.default_rng(seed)
    result=[]
    for (state,ratio,share),g in sorted(raw.groupby(["state","renewable_peak_ratio","wind_share_ac"])):
        g=g.sort_values("weather_year")
        if len(g)!=15 or set(g.weather_year.astype(int))!=YEARS:raise ValueError("incomplete stratum")
        x=g[COL].to_numpy(float)
        samples=rng.choice(x,size=(draws,len(x)),replace=True)
        meds=np.median(samples,axis=1)
        lower,upper=np.quantile(meds,[.025,.975])
        result.append(dict(state=state,renewable_peak_ratio=ratio,wind_share_ac=share,
            source_weather_years=15,point_median=float(np.median(x)),point_mean=float(np.mean(x)),
            percentile_95_lo=float(lower),percentile_95_hi=float(upper),
            positive_source_years=int((x>0).sum()),negative_source_years=int((x<0).sum()),
            weather_year_samples=draws))
    o=Path(out);o.mkdir(parents=True,exist_ok=True)
    df=pd.DataFrame(result).sort_values(["state","renewable_peak_ratio","wind_share_ac"])
    assert len(df)==36
    check={"AZ":-.340861,"CO":.410384,"ID":2.337690,"WY":2.636534}
    for state,median in check.items():
        x=df[(df.state==state)&(df.renewable_peak_ratio==1.5)&(df.wind_share_ac==.5)]
        if len(x)!=1 or abs(float(x.point_median.iloc[0])-median)>.00002:
            raise ValueError(f"Frozen common-R median changed: {state}")
    df.to_csv(o/"paper_s_r2_36cells_15year_paired_median_percentile_intervals.csv",index=False,float_format="%.12g")
    summary=df[(df.renewable_peak_ratio==1.5)&(df.wind_share_ac==.5)]
    text=[
      "# Paper S R2: 15-source-weather-year paired-effect interval supplement",
      "",
      "Each 95% interval is a seeded nonparametric **percentile bootstrap of the median of 15 within-year EIA2025-minus-ReEDS-potential paired model values**.",
      "This measures **descriptive year-composition sensitivity under treating the 15 fixed historical ReEDS source-years as exchangeable**.",
      "**Not:** a predictive probability for future climate, IID weather sampling, causal evidence for temporal alignment, a confidence region that accounts for input-source/systematic uncertainty, or an independently validated hourly MWh input.",
      f"Frozen source run: 44209543001; 540 paired cases; {draws} resamples per 36 design cells; fixed seed {seed}.",
      "",
      "| State | Median model USD/(added kWh-year) | Percentile 95% interval | Positive / 15 source years |",
      "|---|---:|---:|---:|"]
    for _,x in summary.iterrows():
        text.append(f"| {x.state} | {x.point_median:+.4f} | [{x.percentile_95_lo:+.4f}, {x.percentile_95_hi:+.4f}] | {int(x.positive_source_years)}/15 |")
    (o/"PAPER_S_R2_PAIRED_BOOTSTRAP_EDITORIAL_NOTE.md").write_text("\n".join(text)+"\n",encoding="utf8")
    manifest={
      "source_run":44209543001,"source_artifact":14388326204,
      "n_paired_years_per_cell":15,"cells":36,"resamples":draws,"seed":seed,
      "interval":"percentile bootstrap median under exchangeable historical source-years",
      "replicates_independent_future_climates":False,
      "idaho_120_permutations_included":False,
      "input_physical_hour_energy_validated":False,
      "csv_sha256":hashlib.sha256((o/"paper_s_r2_36cells_15year_paired_median_percentile_intervals.csv").read_bytes()).hexdigest()}
    (o/"PAPER_S_R2_BOOTSTRAP_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_R2_36_CELL_PAIRED_YEAR_BOOTSTRAP_PASS")
    return df
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    analyze(args.source,args.out)
