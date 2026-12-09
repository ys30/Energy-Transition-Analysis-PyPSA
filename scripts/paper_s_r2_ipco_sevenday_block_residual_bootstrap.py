"""Paper S R2 R3: IPCO 2023 original-paired residual monthly-stratified 7-day block bootstrap.

Source: original 2023 IPCO BA EIA-930 adjusted hourly MW and two original
2012-ReEDS publisher native-CF reaggregation schemes from source run 44463644188.
No contemporaneous 2023-only generator fleet is established. Not external
prediction or source-hour-integral validation.
"""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
import pandas as pd

EXPECTED={"solar":(0.819215,0.906099),"wind":(0.699004,0.697541)}
INPUT=("adjusted_mw","source_potential_2012","eia_2025_operating_county_weight")

def original_month_hour_residuals(q):
    q=q.copy().sort_values("utc").reset_index(drop=True)
    utc=pd.to_datetime(q["utc"],utc=True,errors="raise")
    if utc.duplicated().any() or not utc.is_monotonic_increasing:
        raise ValueError("Original IPCO observation-hour alignment invalid")
    local=utc-pd.Timedelta(hours=6) # Source project's fixed UTC-06, not DST adjustment
    q["month"]=local.dt.month
    q["local_hour"]=local.dt.hour
    q["local_day"]=local.dt.floor("D")
    res=[]
    for key in INPUT:
        v=q[key].to_numpy(float)
        if not np.isfinite(v).all() or v.mean()<=0:
            raise ValueError("Original adjusted BA MW/model CF nonfinite or nonpositive mean")
        x=q[key]/v.mean()
        res.append((x-x.groupby([q.month,q.local_hour]).transform("mean")).to_numpy(float))
    return q,np.stack(res,axis=1)

def monthly_week_blocks(q):
    all_blocks=[]
    mm=q.month.to_numpy()
    dd=q.local_day.to_numpy()
    for month in range(1,13):
        index=np.flatnonzero(mm==month)
        if len(index)<28*20:raise ValueError(f"Not enough original observed hours in month {month}")
        starts=np.sort(q.local_day.iloc[index].unique())
        block=[]
        for start in starts:
            if (start+pd.Timedelta(days=7)).month!=int(start.month):
                continue  # True monthly stratification: never cross a month boundary.
            chosen=index[(dd[index]>=start)&(dd[index]<start+pd.Timedelta(days=7))]
            if len(chosen)>=144: # allow rare gaps in original pre-screened BA rows
                block.append(chosen)
        if len(block)<8:raise ValueError(f"Too few true seven-calendar-day candidate blocks {month}")
        all_blocks.append((len(index),block))
    return all_blocks

def corrs(values):
    if values.ndim!=2 or values.shape[1]!=3:raise ValueError("Expected triplet values")
    v=np.corrcoef(values,rowvar=False)
    if not np.isfinite(v).all():raise ValueError("Constant bootstrapped series")
    return float(v[0,1]),float(v[0,2])

def calculate(df,output,draws=2000,seed=20261209):
    if len(df)!=17486 or set(df.fuel)!={"wind","solar"} or not df.ba_code.eq("IPCO").all():
        raise ValueError("Original source has exactly 8743 matched hours per IPCO fuel")
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    allrows=[]
    details=[]
    for fuel in ("solar","wind"):
        original=df[df.fuel==fuel]
        if len(original)!=8743:raise ValueError("Source fuel not 8743 exactly matched hours")
        source,values=original_month_hour_residuals(original)
        pot,fleet=corrs(values)
        if not np.allclose([pot,fleet],EXPECTED[fuel],atol=2e-6,rtol=0):
            raise ValueError(f"Original publisher source residual r drift for {fuel}: {pot},{fleet}")
        month_blocks=monthly_week_blocks(source)
        rng=np.random.default_rng(seed+(0 if fuel=="solar" else 1))
        sample=np.empty((draws,3),float)
        for i in range(draws):
            indices=[]
            for target,blocks in month_blocks:
                picks=[]
                total=0
                while total<target:
                    j=int(rng.integers(len(blocks)))
                    ids=blocks[j]
                    picks.append(ids)
                    total+=len(ids)
                indices.append(np.concatenate(picks)[:target])
            # Precomputed original full-2023 month×hour climatologies are
            # FIXED under the bootstrap; do not refit on repeated 7d blocks.
            a,b=corrs(values[np.concatenate(indices)])
            sample[i]=[a,b,b-a]
        # bootstrap distribution of *paired delta*, not subtraction of CI endpoints
        limits=np.quantile(sample,[.025,.975],axis=0)
        allrows.append(dict(fuel=fuel,ba="IPCO",source_year=2023,
            source_matched_hours=8743,
            source_operating_generator_county_weight_year=2025,
            source_original_reeds_resource_weight_year=2012,
            potential_residual_pearson_r=pot,
            fleet_residual_pearson_r=fleet,
            fleet_minus_potential_residual_delta_r=fleet-pot,
            potential_r_95_lo=float(limits[0,0]),potential_r_95_hi=float(limits[1,0]),
            fleet_r_95_lo=float(limits[0,1]),fleet_r_95_hi=float(limits[1,1]),
            delta_r_95_lo=float(limits[0,2]),delta_r_95_hi=float(limits[1,2]),
            bootstrap_replicates=draws,blocks_calendar_days=7,
            n_original_months=12,source_weather_years=1))
        details.append(dict(fuel=fuel,month_groups=12,
            min_candidate_week_blocks=min(len(x[1]) for x in month_blocks),
            max_candidate_week_blocks=max(len(x[1]) for x in month_blocks),
            draw_indices_paired=True,refit_original_month_hour_climatology=False))
    result=pd.DataFrame(allrows)
    csv=out/"PAPER_S_R2_IPCO_2023_SEVENDAY_MONTH_STRATIFIED_RESIDUAL_BOOTSTRAP.csv"
    result.to_csv(csv,index=False,float_format="%.12g")
    report=[
      "# IPCO 2023 observed BA residual-shape matched 7-calendar-day block intervals",
      "",
      "Source: verified hourly EIA-930 IPCO **adjusted** BA MW and paired original ReEDS 2012-potential/EIA2025-fleet county-resource CF, original successful workflow run 44463644188, 17,486 original fuel-hour rows.",
      "Year 2023 is **ONE observed year**, and the spatial fleet-weight scenario remains **2025 EIA-860 operating-generator geography, NOT a matched 2023 IPCO generator fleet**.",
      f"Each fuel: {draws} seed-stable, month-stratified calendar 7-day moving-block resamples; each month is filled to its original number of available observed hours, with a possible truncated final block. 2023 original month×fixed-UTC−06 local-hour climatologies were estimated ONCE and held fixed across resamples. All three residual series were jointly resampled by the same source-hour indices, preserving observed/model pairing.",
      "",
      "| Fuel | Original potential residual r | 2025 fleet-weight residual r | Fleet minus potential Δr | Seven-day bootstrap 95% Δr interval |",
      "|---|---:|---:|---:|---:|"]
    for _,x in result.iterrows():
        report.append(f"| {x.fuel} | {x.potential_residual_pearson_r:+.6f} | {x.fleet_residual_pearson_r:+.6f} | {x.fleet_minus_potential_residual_delta_r:+.6f} | [{x.delta_r_95_lo:+.6f}, {x.delta_r_95_hi:+.6f}] |")
    report += ["",
      "**Original point estimate identity:** source 0.819215/0.906099 (IPCO solar) and 0.699004/0.697541 (IPCO wind) is recomputed, not transferred from a screenshot or published narrative.",
      "**Statistical scope:** intervals are conditional seven-day block resampling within the one observed 2023 BA/fuel series and fixed original deseasonalization. They are not independent weather-year uncertainty or a formal comparison with 2023 installed generator geography. BA != Idaho state, and raw source-hour instantaneous CF != measured hourly energy integration.",
      "**No automatically justified external validation:** EIA930 reporting, BA membership/generator vintage, source timestamp semantics and seasonally restricted profiles may change the inference; a second BA and 2023-vintage operating plant series remain required.",
      "The current published project 1-day monthly stratified bootstrap interval is a distinct, shorter-block comparator; do not compare its uncertainty to 7-day as if both were independent observed datasets."]
    (out/"PAPER_S_R2_IPCO_2023_SEVENDAY_BLOCK_EDITORIAL_REPORT.md").write_text("\n".join(report)+"\n",encoding="utf8")
    manifest={"original_verified_source_run":44463644188,"original_hour_artifact":14506529618,
       "original_file":"ipco/I6_IPCO_original2023_matched_pairs.csv.gz",
       "paired_hours_per_fuel":8743,"fuels":2,"n_true_observed_years":1,
       "block_days":7,"block_stratification":"local month, fixed CST UTC-06",
       "climatology_refit_per_bootstrap":False,"draws":draws,"seed":seed,
       "matched_2023_fleet_geography":False,
       "independent_future_climate_year_inference":False,
       "physically_integrated_hour_energy":False,
       "raw_csv_sha256":hashlib.sha256(csv.read_bytes()).hexdigest(),
       "calendar_block_counts":details}
    (out/"PAPER_S_R2_IPCO_WEEK_BLOCK_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_R2_IPCO_2023_WEEK_BLOCK_SOURCE_PAIRED_QA_PASS")
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--matched-csv",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    calculate(pd.read_csv(args.matched_csv),args.out)
