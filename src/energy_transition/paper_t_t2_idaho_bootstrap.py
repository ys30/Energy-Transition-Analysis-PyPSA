"""Paper T reviewer T2: Idaho source-index mixture day/week block bootstrap.

ReEDS[h] vs EFS[h-2] / EFS[h-3]; weights are non-causal fitting
coefficients, not geographic proportions. Four-lag convex simplex uses
EFS[h-1..h-4] on the same 8756 original ordinals.
"""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from energy_transition.reeds2022_reference_hdf5_provenance import CHECKSUM,YEARS,verify_publisher_2012_clock

N=8760
H=np.arange(4,N)
LAGS=np.array([1,2,3,4],int)
SEED=20261209

def fit_two(reference,target):
    x=target[H-2]-target[H-3]
    y=reference[H]-target[H-3]
    d=float(x@x)
    if d<=1e-9:raise ValueError("source contains no distinguishable lag signal")
    return float(np.clip((x@y)/d,0,1))

def fit_four(reference,target):
    x=np.stack([target[H-l] for l in LAGS],axis=1)
    y=reference[H]
    # scale for numerical stability; constrained quadratic objective
    baseline=x[:,2]
    xc=x-baseline[:,None]
    yc=y-baseline
    h=xc.T@xc
    g=xc.T@yc
    return convex_qp(h,g)

def convex_qp(h,g):
    """Scale the 4D quadratic before optimization; use valid simplex seeds.

    Absolute objective scales of millions can cause SLSQP directional
    derivative failure despite a feasible exact mixture.
    """
    h=np.asarray(h,dtype=float)
    g=np.asarray(g,dtype=float)
    scale=max(float(np.max(np.abs(h))),float(np.max(np.abs(g))),1.0)
    hh=h/scale;gg=g/scale
    def f(w):return float(.5*w@hh@w-gg@w)
    def jac(w):return hh@w-gg
    constraint={"type":"eq","fun":lambda w: float(np.sum(w)-1),
                "jac":lambda w: np.ones(4)}
    guesses=[np.array([0.,.65,.35,0.]),np.full(4,.25)]
    guesses += [np.eye(4)[j] for j in range(4)]
    feasible=[]
    for guess in guesses:
        opt=minimize(f,guess,jac=jac,method="SLSQP",bounds=[(0.,1.)]*4,
          constraints=[constraint],options={"maxiter":500,"ftol":1e-12})
        if abs(opt.x.sum()-1)<1e-6 and np.min(opt.x)>-1e-7:
            w=np.maximum(opt.x,0)
            w=w/w.sum()
            feasible.append((f(w),w))
    if not feasible:
        raise ValueError("four-lag simplex failed every feasible optimization")
    return min(feasible,key=lambda r:r[0])[1]

def bootstrap(reference,target,block_hours=24,n_boot=400,seed=SEED):
    """Resample consecutive indexed day/week blocks; real input fixed."""
    y=np.asarray(reference,float);t=np.asarray(target,float)
    if y.shape!=(N,) or t.shape!=(N,) or not np.isfinite(y).all() or not np.isfinite(t).all():
        raise ValueError("complete original hourly arrays required")
    if block_hours not in (24,168):raise ValueError("day/week blocks only")
    x=t[H-2]-t[H-3]
    z=y[H]-t[H-3]
    four=np.stack([t[H-l] for l in LAGS],axis=1)
    delta=four-four[:,[2]]
    outcome=y[H]-four[:,2]
    boundaries=list(range(0,len(H),block_hours))
    chunks=[np.arange(start,min(start+block_hours,len(H))) for start in boundaries]
    two_n=np.array([np.dot(x[c],z[c]) for c in chunks])
    two_d=np.array([np.dot(x[c],x[c]) for c in chunks])
    gram=np.stack([delta[c].T@delta[c] for c in chunks])
    rhs=np.stack([delta[c].T@outcome[c] for c in chunks])
    rng=np.random.default_rng(seed)
    weights2=[];weights4=[]
    for _ in range(n_boot):
        draw=rng.integers(0,len(chunks),len(chunks))
        den=float(two_d[draw].sum())
        if den<=1e-9:raise ValueError("resampling singularity")
        weights2.append(float(np.clip(two_n[draw].sum()/den,0,1)))
        weights4.append(convex_qp(gram[draw].sum(axis=0),rhs[draw].sum(axis=0)))
    a=np.asarray(weights2);b=np.asarray(weights4)
    q2=np.quantile(a,[.025,.5,.975]);q4=np.quantile(b,[.025,.5,.975],axis=0)
    out={"block_hours":block_hours,"replicates":n_boot,"blocks":len(chunks),
         "two_lag_w_point":fit_two(y,t),
         "two_lag_w_ci_95":[float(q2[0]),float(q2[2])],
         "four_lag_point":fit_four(y,t).tolist(),
         "four_lag_ci_95":[[float(q4[0,j]),float(q4[2,j])] for j in range(4)],
         "four_lag_order":"ReEDS[h] versus EFS[h-1], EFS[h-2], EFS[h-3], EFS[h-4]",
         "physical_clock_validated":False,"weight_is_geographic_share":False}
    return out

def audit(efs_csv,reeds_h5,n_boot=400):
    import h5py
    with reeds_h5.open("rb") as f:md5=hashlib.file_digest(f,"md5").hexdigest()
    if md5!=CHECKSUM:raise ValueError("ReEDS publisher MD5 mismatch")
    data=pd.read_csv(efs_csv,compression="infer")
    rows=[]
    with h5py.File(reeds_h5) as f:
        for yr in YEARS:
            group=f[str(yr)]
            verify_publisher_2012_clock(group["datetime"][:])
            s=data[(data.year==yr)&(data.state=="ID")].sort_values("local_hour_id")
            if len(s)!=N or not np.array_equal(s.local_hour_id,np.arange(1,N+1)):
                raise ValueError("missing exact Idaho year")
            a=group["ID"][:].astype(float)
            t=s.load_mw.to_numpy(dtype=float)
            for block in (24,168):
                out=bootstrap(a,t,block_hours=block,n_boot=n_boot,seed=SEED+yr+block)
                rows.append({"year":yr,**out})
    return rows,{"efs_archive_sha256":hashlib.sha256(efs_csv.read_bytes()).hexdigest(),
        "reeds_hdf5_publisher_md5":md5,"n_boot":n_boot,"years":list(YEARS),
        "independence":"block-resampling within a fixed modeled year; three planning years are related scenarios",
        "external_county_share_not_directly_estimated":True}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--efs-hourly",type=Path,required=True)
    p.add_argument("--reeds-h5",type=Path,required=True)
    p.add_argument("--outdir",type=Path,required=True)
    p.add_argument("--replicates",type=int,default=400)
    a=p.parse_args()
    if not 50<=a.replicates<=1000:raise ValueError("bounded 50-1000 replicates")
    rows,meta=audit(a.efs_hourly,a.reeds_h5,a.replicates)
    a.outdir.mkdir(parents=True,exist_ok=True)
    (a.outdir/"t2_idaho_day_week_block_ci.json").write_text(json.dumps({"rows":rows,"source":meta},indent=2)+"\n")
    print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
