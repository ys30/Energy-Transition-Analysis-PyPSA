"""Paper T T1: bounded injected-lag validation on independent EIA-930 BA data.

The injected target is SYNTHETIC, but the unmodified reference is real,
publisher-derived Ruggles/EIA-930 cleaned demand. Not physical-clock validation.
All lags scored on the same 8,736-hour interior support, no cyclic wrapping.
"""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from energy_transition.paper_t_ruggles_release_pair import BAS, download, validate

N = 8760
LAGS = tuple(range(-12, 13))
INTERIOR = np.arange(12, N - 12)
SEED = 20261209

def inject(reference, lag, noise_pct=0., seed=SEED):
    """target[i] = reference[i-lag], with missing unsupported edges."""
    ref = np.asarray(reference, float)
    if ref.shape != (N,) or not np.isfinite(ref).all() or (ref < 0).any():
        raise ValueError("expected finite nonnegative 8760-hour source")
    if lag not in LAGS:
        raise ValueError("out-of-range lag")
    target = np.full(N, np.nan)
    i = np.arange(N)
    valid = (i - lag >= 0) & (i - lag < N)
    target[valid] = ref[i[valid] - lag]
    if noise_pct:
        rng = np.random.default_rng(seed)
        target[valid] += rng.normal(0, noise_pct / 100 * np.mean(ref), valid.sum())
    return target

def inject_mixture(reference, lag1=2, lag2=3, weight=.65, noise_pct=0., seed=SEED):
    if lag1 == lag2 or not (0 <= weight <= 1):
        raise ValueError("invalid mixture")
    first = inject(reference,lag1)
    second = inject(reference,lag2)
    both = np.isfinite(first) & np.isfinite(second)
    out = np.full(N,np.nan)
    out[both] = weight * first[both] + (1-weight) * second[both]
    if noise_pct:
        rng = np.random.default_rng(seed)
        out[both] += rng.normal(0,noise_pct / 100 * np.mean(reference),both.sum())
    return out

def scan(reference,target):
    """Common-support MAE ranking, same n observations for all candidates."""
    ref = np.asarray(reference,float)
    tgt = np.asarray(target,float)
    if ref.shape!=(N,) or tgt.shape!=(N,) or not np.isfinite(tgt[INTERIOR]).all():
        raise ValueError("incomplete common support")
    scores = []
    for lag in LAGS:
        error = tgt[INTERIOR] - ref[INTERIOR-lag]
        scores.append((lag,float(np.abs(error).mean())))
    scores.sort(key=lambda t:(t[1],abs(t[0]),t[0]))
    return {"best_lag_h":int(scores[0][0]),"best_mae_mw":scores[0][1],
            "runnerup_lag_h":int(scores[1][0]),
            "runnerup_mae_mw":scores[1][1],"n_common":len(INTERIOR)}

def recover_mixture(reference,target,lag1=2,lag2=3):
    """Conditioned two-lag coefficient: not a discovered geographic weight."""
    ref = np.asarray(reference,float); tgt=np.asarray(target,float)
    x=ref[INTERIOR-lag1]-ref[INTERIOR-lag2]
    y=tgt[INTERIOR]-ref[INTERIOR-lag2]
    if not np.isfinite(y).all() or float(x@x)<=1e-10:
        raise ValueError("uninformative paired signals")
    w=float(np.clip((x@y)/(x@x),0,1))
    error=y-w*x
    return {"assumed_lags_h":[lag1,lag2],"estimated_first_weight":w,
            "mae_mw":float(np.abs(error).mean()),
            "weight_is_geographic_share":False,
            "lag_pair_discovered_independently":False}

def experiment(ref,ba):
    rows=[]
    for lag in (0,-3,-2,2,3):
        for noise in (0.,.25,1.):
            target=inject(ref,lag,noise,seed=SEED+lag+int(noise*100))
            r=scan(ref,target)
            rows.append(dict(ba=ba,case="single",truth_lag_h=lag,noise_pct=noise,
                             recovered=int(r["best_lag_h"]==lag),
                             false_positive=int(lag==0 and r["best_lag_h"]!=0),**r))
    for noise in (0.,.25,1.):
        target=inject_mixture(ref,noise_pct=noise,seed=SEED+int(noise*100))
        r=scan(ref,target)
        m=recover_mixture(ref,target)
        rows.append(dict(ba=ba,case="conditioned_2_3_mixture",truth_lag_h="2+3",
                         noise_pct=noise,recovered=int(abs(m["estimated_first_weight"]-.65)<=.05),
                         false_positive=0,estimated_weight=m["estimated_first_weight"],**r))
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--outdir",required=True,type=Path)
    p.add_argument("--ba",nargs="+",choices=BAS,default=list(BAS))
    args=p.parse_args();args.outdir.mkdir(parents=True,exist_ok=True)
    rows=[];sources=[]
    for ba in args.ba:
        old,meta_old=download(ba,"release_2019_Oct")
        new,meta_new=download(ba,"release_2020_Oct")
        pair=validate(old,new)
        # 8,760 contiguous UTC-labelled demand values from genuine release.
        ref=np.asarray([r[1] for r in pair[:N]],float)
        if not np.isfinite(ref).all():raise ValueError("bad BA source")
        rows += experiment(ref,ba)
        sources.extend([meta_old,meta_new])
    out=args.outdir/"injected_lag_validation.csv"
    with out.open("w",newline="",encoding="utf8") as f:
        fields=list(dict.fromkeys(k for r in rows for k in r))
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    summary={}
    for case in ("single","conditioned_2_3_mixture"):
        subset=[r for r in rows if r["case"]==case]
        summary[case]={"cases":len(subset),"recovery_fraction":sum(r["recovered"] for r in subset)/len(subset)}
    zero=[r for r in rows if r["case"]=="single" and r["truth_lag_h"]==0]
    summary["zero_lag_false_positive_fraction"]=sum(r["false_positive"] for r in zero)/len(zero)
    (args.outdir/"injection_manifest.json").write_text(json.dumps(
        {"study":"KNOWN-TRUTH SYNTHETIC TRANSFORMATION of independent real BA series",
         "sources":sources,"source_hours_per_BA":N,"common_scored_hours":len(INTERIOR),
         "seed":SEED,"noise_pct_of_source_mean":[0,.25,1],
         "lags_tested":list(LAGS),"injected_single_lags":[0,-3,-2,2,3],
         "conditional_mixture_lags":[2,3],"true_weight":.65,
         "limitation":"Mixture weight fitted with pre-specified true pair; no blind mixture discovery or publisher UTC certification.",
         "results":summary},indent=2)+"\n",encoding="utf8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
