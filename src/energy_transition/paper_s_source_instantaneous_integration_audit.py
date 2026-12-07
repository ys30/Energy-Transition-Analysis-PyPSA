"""Fail-closed sensitivity of instantaneous source points versus demand-hour intervals.

This is NOT publisher-verified hourly renewable energy. A piecewise linear
trapezoid between adjacent output samples is only a hypothetical alternative.
For chronology-permuted samples, block boundaries are synthetic jumps and
the trapezoid there has no physical basis. No LP is solved or modified.
"""
from __future__ import annotations
import numpy as np
import pandas as pd


def integration_sensitivity(available, demand, *, block_hours=24):
    a=np.asarray(available,dtype=float)
    d=np.asarray(demand,dtype=float)
    if (a.ndim!=1 or d.shape!=a.shape or len(a)<3 or
            not np.isfinite(a).all() or not np.isfinite(d).all() or
            (a<0).any() or (d<0).any() or not isinstance(block_hours,int) or
            block_hours<2):
        raise ValueError("Invalid instantaneous-point integration sensitivity inputs")
    # Source CF at timestamps is an instantaneous value, NOT an observed
    # integration of power over the hour ending at the timestamp.
    # Hour 0 has no previous *sample within this reconstructed year*, so do
    # not wrap from the final hour or invent an unobserved preceding point.
    point_end=a[1:]
    linear_half=(a[:-1]+a[1:])/2
    demand_ending=d[1:]
    transitions=np.arange(1,len(a))
    is_boundary=(transitions % block_hours)==0
    # 24h source blocks were re-ordered in this intervention; interpolation
    # over a block join is particularly unsupported. Report separately.
    comparable=~is_boundary
    point_total=float(point_end.sum())
    midpoint_total=float(linear_half.sum())
    difference=linear_half-point_end
    deficit_point=np.maximum(demand_ending-point_end,0.)
    deficit_linear=np.maximum(demand_ending-linear_half,0.)
    return dict(
        n_source_sample_points=int(len(a)),
        n_comparable_ending_hours=int(len(transitions)),
        n_synthetic_24h_block_boundaries=int(is_boundary.sum()),
        n_within_block_transitions=int(comparable.sum()),
        point_hold_total_mwh=point_total,
        hypothetical_linear_total_mwh=midpoint_total,
        hypothetical_linear_minus_point_total_mwh=float(difference.sum()),
        relative_total_change_vs_point=float(difference.sum()/point_total)
            if point_total>0 else None,
        within_block_point_total_mwh=float(point_end[comparable].sum()),
        within_block_linear_minus_point_total_mwh=float(difference[comparable].sum()),
        boundary_point_total_mwh=float(point_end[is_boundary].sum()),
        boundary_linear_minus_point_total_mwh=float(difference[is_boundary].sum()),
        total_abs_hourly_difference_mwh=float(np.abs(difference).sum()),
        max_abs_hourly_difference_mwh=float(np.abs(difference).max()),
        max_abs_boundary_difference_mwh=float(np.abs(difference[is_boundary]).max())
            if is_boundary.any() else 0.,
        deficit_energy_difference_linear_minus_point_mwh=float(
            (deficit_linear-deficit_point).sum()),
        opposite_deficit_sign_hours=int(np.sum(
            (demand_ending>point_end)!=(demand_ending>linear_half))),
        point_hour_zero_excluded=True,
        linear_interpolation_is_physical_hour_energy_verified=False,
        source_order_contiguous_native_weather=False,
        note="Conditional source-point integration approximation on synthetically permuted model blocks",
    )


def summarize_archived_reconstruction(root):
    from pathlib import Path
    root=Path(root)
    rows=[]
    for arm in ("potential","fleet_both_tech_equal_energy"):
        key=f"2011_month_rep0_{arm}_4h"
        path=root/f"lp_hourly_{key}.csv"
        if not path.is_file():
            raise FileNotFoundError(path)
        df=pd.read_csv(path)
        required={"local_hour_id","renewable_available_mwh","demand_mwh"}
        if not required.issubset(df.columns) or len(df)!=8760 or not np.array_equal(
                df.local_hour_id.to_numpy(),np.arange(1,8761)):
            raise ValueError("Unauthenticated, incomplete or shuffled source-hour record")
        result=integration_sensitivity(
            df.renewable_available_mwh.to_numpy(),
            df.demand_mwh.to_numpy())
        rows.append(dict(weather_year=2011,mode="month_stratified_days",
                         replicate=0,arm=arm,source_hourly_reference=key,**result))
    return pd.DataFrame(rows)
