"""Paper T reviewer T3/T4: source-derived residual diagnostics and monthly lag scans.

No source-clock certification. T3 compares statistical residual distributions, not
authenticity of cross-product releases. Fixed 24-hour interior avoids lag support bias.
"""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from energy_transition.reeds2022_reference_hdf5_provenance import CHECKSUM,STATES,YEARS,verify_publisher_2012_clock

N=8760
LAGS=range(-12,13)
EDGE=12
COMMON=np.arange(EDGE,N-EDGE)
NON_ID={"AZ":-2,"CO":-2,"MT":-2,"NM":-2,"UT":-2,"WY":-2,"CA":-3,"NV":-3,"OR":-3,"WA":-3}

def compute_pair(a,b,state,year,months):
    a=np.asarray(a,float);b=np.asarray(b,float)
    if a.shape!=(N,) or b.shape!=(N,) or not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("complete finite source arrays required")
    if len(months)!=N:raise ValueError("wrong source-calendar month count")
    if state not in NON_ID:raise ValueError("Idaho handled separately")
    offset=NON_ID[state]
    r=a[COMMON]-b[COMMON-offset]
    core=r[np.abs(r)<=.5]
    n=len(r)
    if len(core)>10:
        ks=stats.kstest(core,"uniform",args=(-.5,1.0))
        # This is a descriptive CONDITIONAL core-only test. Do not
        # interpret as goodness of fit to the full uncompromised sample.
        ks_stat=float(ks.statistic);ks_p=float(ks.pvalue)
    else:ks_stat=ks_p=float("nan")
    precision=dict(state=state,year=year,total_common_hours=n,
        residual_mean_mw=float(r.mean()),residual_mae_mw=float(abs(r).mean()),
        abs_above_half_mw=int((abs(r)>.5).sum()),
        tail_fraction=float((abs(r)>.5).mean()),
        conditional_core_n=len(core),conditional_core_ks_stat=ks_stat,
        conditional_core_ks_p_uncorrected=ks_p,
        full_residual_uniform_support_violations=int((abs(r)>.5).sum()),
        full_uniform_null_rejected_by_support=bool((abs(r)>.5).any()),
        core_test_note="conditional on |residual|<=0.5; postselection and dependence mean p is descriptive only")
    monthly=[]
    months=np.asarray(months)
    for mo in range(1,13):
        indices=COMMON[months[COMMON]==mo]
        if len(indices)<600:raise ValueError("month too short")
        scored=[]
        for lag in LAGS:
            mae=float(np.mean(np.abs(a[indices]-b[indices-lag])))
            scored.append((lag,mae))
        scored.sort(key=lambda z:(z[1],abs(z[0]),z[0]))
        monthly.append(dict(state=state,year=year,month=mo,common_hours=len(indices),
           annual_global_lag_h=offset,monthly_best_lag_h=scored[0][0],
           best_mae_mw=scored[0][1],runnerup_lag_h=scored[1][0],
           runnerup_mae_mw=scored[1][1],agrees_with_global=bool(scored[0][0]==offset)))
    return precision,monthly

def audit(efs_hourly,reeds_h5):
    import h5py
    with reeds_h5.open("rb") as f:
        md5=hashlib.file_digest(f,"md5").hexdigest()
    if md5!=CHECKSUM:raise ValueError("publisher ReEDS checksum mismatch")
    df=pd.read_csv(efs_hourly,compression="infer")
    rows=[];months=[];cal_months=None
    with h5py.File(reeds_h5) as hf:
        for yr in YEARS:
            g=hf[str(yr)]
            raw_dates=g["datetime"][:]
            verify_publisher_2012_clock(raw_dates)
            # Calendar sourced directly from publisher HDF5; 2012 fixed
            # reference clock for all release scenario years.
            ds=pd.to_datetime([x.decode() if isinstance(x,bytes) else str(x) for x in raw_dates])
            source_months=ds.month.to_numpy()
            for state in NON_ID:
                s=df[(df.year==yr)&(df.state==state)].sort_values("local_hour_id")
                if len(s)!=N or not np.array_equal(s.local_hour_id.to_numpy(),np.arange(1,N+1)):
                    raise ValueError("missing original EFS state-year")
                res,detail=compute_pair(s.load_mw.to_numpy(float),g[state][:],state,yr,source_months)
                rows.append(res);months.extend(detail)
    precision=pd.DataFrame(rows);calendar=pd.DataFrame(months)
    assert len(precision)==30 and len(calendar)==360
    return precision,calendar,dict(reeds_md5=md5,efs_sha256=hashlib.sha256(efs_hourly.read_bytes()).hexdigest(),
        states=10,year_cases=30,month_cases=360,
        fixed_nonleap_style_calendar="publisher ReEDS fixed 2012 index; excludes Dec 31 and may contain Feb 29",
        interpretation="monthly consistency is source-index numerical, not physical UTC certification")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--efs-hourly",required=True,type=Path)
    p.add_argument("--reeds-h5",required=True,type=Path)
    p.add_argument("--outdir",required=True,type=Path)
    args=p.parse_args();args.outdir.mkdir(parents=True,exist_ok=True)
    d,m,meta=audit(args.efs_hourly,args.reeds_h5)
    d.to_csv(args.outdir/"t3_30_case_rounding_core_tail.csv",index=False)
    m.to_csv(args.outdir/"t4_360_case_monthly_lags.csv",index=False)
    meta["monthly_lag_agreement"]=int(m.agrees_with_global.sum())
    meta["month_total"]=len(m)
    meta["full_uniform_support_rejections"]=int(d.full_uniform_null_rejected_by_support.sum())
    (args.outdir/"source_manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    print(json.dumps(meta,indent=2))
if __name__=="__main__":main()
