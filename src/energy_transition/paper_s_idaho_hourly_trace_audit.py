"""One frozen Idaho seed: reconstruct LP hourly traces, compare with greedy.

Re-solving 4 LP cases is explicitly a reproduction of previously frozen
annual results, not a new independent trial or original archived hourly data.
Hourly differences are diagnostic and may reflect LP degeneracy.
"""
from __future__ import annotations
import numpy as np
import pandas as pd

TRACE_KEYS=("storage_charge_input_mwh","storage_discharge_to_load_mwh","soc_end_mwh")
ANNUAL_KEYS=("storage_charge_input_mwh","storage_discharge_to_load_mwh",
             "firm_generation_mwh","objective_illustrative_variable_usd",
             "storage_terminal_soc_mwh")


def forward_trace(net, power_mw, duration_h, rte):
    n=np.asarray(net,dtype=float)
    if n.ndim!=1 or len(n)==0 or not np.isfinite(n).all():
        raise ValueError("Invalid net load")
    if not (np.isfinite(power_mw) and power_mw>0 and duration_h>0 and
            np.isfinite(rte) and 0<rte<=1):
        raise ValueError("Invalid battery")
    eta=float(np.sqrt(rte));capacity=power_mw*duration_h
    soc=0.;rows=[]
    for i,v in enumerate(n):
        charge=0.;discharge=0.
        if v<0:
            charge=min(-float(v),power_mw,(capacity-soc)/eta)
            soc+=eta*charge
        elif v>0:
            discharge=min(float(v),power_mw,soc*eta)
            soc-=discharge/eta
        rows.append(dict(local_hour_id=i+1,
                         storage_charge_input_mwh=charge,
                         storage_discharge_to_load_mwh=discharge,
                         soc_end_mwh=soc))
    return pd.DataFrame(rows)


def compare_hourly(lp_trace, greedy_trace, lp_summary, frozen_row,
                   *, n_hours=8760, annual_tol_mwh=1e-5, objective_tol_usd=0.1):
    if len(lp_trace)!=n_hours or len(greedy_trace)!=n_hours:
        raise ValueError("Wrong hourly trace length")
    if not set(("local_hour_id",)+TRACE_KEYS).issubset(lp_trace.columns) or not set(
            ("local_hour_id",)+TRACE_KEYS).issubset(greedy_trace.columns):
        raise ValueError("Missing trace columns")
    ids=np.arange(1,n_hours+1)
    if not np.array_equal(lp_trace.local_hour_id.to_numpy(),ids) or not np.array_equal(
            greedy_trace.local_hour_id.to_numpy(),ids):
        raise ValueError("Hour identity mismatch")
    for col in ANNUAL_KEYS:
        a=float(lp_summary[col]);b=float(frozen_row[col])
        atol=objective_tol_usd if col=="objective_illustrative_variable_usd" else annual_tol_mwh
        if not np.isfinite(a) or not np.isfinite(b) or abs(a-b)>atol:
            raise ValueError(f"Frozen annual mismatch: {col} reconstructed={a}, frozen={b}")
    for col in TRACE_KEYS[:2]:
        if not np.isclose(float(lp_trace[col].sum()),float(lp_summary[col]),
                          rtol=1e-10,atol=annual_tol_mwh):
            raise ValueError(f"LP hourly sum mismatch: {col}")
    if not np.isclose(float(lp_trace.soc_end_mwh.iloc[-1]),
                      float(lp_summary["storage_terminal_soc_mwh"]),atol=annual_tol_mwh):
        raise ValueError("LP terminal SOC does not reconcile")
    diffs=pd.DataFrame({"local_hour_id":ids})
    metrics={}
    for col in TRACE_KEYS:
        a=lp_trace[col].to_numpy(float);b=greedy_trace[col].to_numpy(float)
        if not np.isfinite(a).all() or not np.isfinite(b).all():
            raise ValueError("Nonfinite hourly trace")
        delta=b-a
        diffs["greedy_minus_lp_"+col]=delta
        metrics["max_abs_hourly_"+col]=float(np.max(np.abs(delta)))
        metrics["sum_abs_hourly_"+col]=float(np.sum(np.abs(delta)))
        metrics["hours_different_"+col]=int(np.sum(np.abs(delta)>annual_tol_mwh))
    for col in TRACE_KEYS[:2]:
        metrics["greedy_minus_lp_annual_"+col]=float(
            greedy_trace[col].sum()-lp_trace[col].sum())
    metrics["greedy_terminal_soc_mwh"]=float(greedy_trace.soc_end_mwh.iloc[-1])
    metrics["lp_terminal_soc_mwh"]=float(lp_trace.soc_end_mwh.iloc[-1])
    return diffs,metrics
