"""Idaho-only 15-weather-year, seven-relative-hour-shift Paper S stress test.

NO timezone correction is inferred. ±3h are hypothetical supply-relative-to-
load alignment stress perturbations, not a physical clock reconstruction.
All shifts share *identical* 8754 demand hours: positions [3, 8757).
For shift k, sample source renewables at positions [3+k, 8757+k).
No circular wrap, no synthetic boundary hours, no reusing full-year objectives.
Both geographic schemes share the identical hour/LP constants in each case.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from energy_transition.reeds2022_all_weather_year_720lp import WEATHER_YEARS
from energy_transition.reeds2022_four_weather_year_siting_lp import (
    reaggregate_years, DESIGNS, POWER, RTE, HOURS
)
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels
)
from energy_transition.efs_cyclic_storage_lp import solve_zone

STATE = "ID"
OFFSETS = tuple(range(-3, 4))
DURATIONS = (4, 8)
HOUR = "trapezoid_with_first_endpoint"
RATIO = 1.5
WIND_SHARE = .50
BEGIN = 3
END = HOURS - 3
COMMON_HOURS = END - BEGIN
YEARS_BY_PART = {
    0: WEATHER_YEARS[:5],
    1: WEATHER_YEARS[5:10],
    2: WEATHER_YEARS[10:15],
}
SCHEME_POTENTIAL, SCHEME_EIA = DESIGNS


def aligned_windows(load, wind, solar, shift):
    """Shift *both* wind and PV relative to unshifted load, no wrap anywhere."""
    if shift not in OFFSETS:
        raise ValueError("Only fixed -3..+3 exploratory shifts are admitted")
    load = np.asarray(load, dtype=float)
    wind = np.asarray(wind, dtype=float)
    solar = np.asarray(solar, dtype=float)
    if not all(a.shape == (HOURS,) for a in (load, wind, solar)):
        raise ValueError("All source series must have 8760 reference rows")
    if any(not np.isfinite(a).all() for a in (load, wind, solar)):
        raise ValueError("Invalid source time series")
    if (load < 0).any() or (wind < 0).any() or (solar < 0).any():
        raise ValueError("Negative source value")
    start, stop = BEGIN + shift, END + shift
    if start < 0 or stop > HOURS:
        raise ValueError("Source boundary crossed")
    d = load[BEGIN:END].copy()
    w = wind[start:stop].copy()
    p = solar[start:stop].copy()
    if len(d) != COMMON_HOURS or len(w) != COMMON_HOURS or len(p) != COMMON_HOURS:
        raise ValueError("Common overlap differs")
    cf = WIND_SHARE * w + (1. - WIND_SHARE) * p
    if not np.isfinite(cf).all() or (cf < 0).any() or (cf > 1 + 1e-8).any():
        raise ValueError("Invalid shifted AC renewable capacity factor")
    return d, np.clip(cf, 0., 1.)


def evaluate_cases(rows):
    lp = pd.DataFrame(rows)
    keys = ["weather_year", "shift_h", "county_weight_scheme", "duration_h"]
    if lp.empty or lp[keys].duplicated().any():
        raise ValueError("Empty or duplicate solve records")
    if not lp.solver_status.eq("optimal").all():
        raise ValueError("An LP failed")
    if lp.max_equality_residual_mwh.max() > 1e-5:
        raise ValueError("LP primal balance residual too large")
    if not lp.common_h.eq(COMMON_HOURS).all() or not lp.state.eq(STATE).all():
        raise ValueError("Wrong state/hour cohort")
    vals = []
    for k, g in lp.groupby(keys[:-1], sort=True):
        v = g.set_index("duration_h")
        if set(v.index) != set(DURATIONS):
            raise ValueError("Missing 4h or 8h result")
        ob4, ob8 = (float(v.loc[h, "objective_illustrative_variable_usd"]) for h in DURATIONS)
        if ob8 > ob4 + .1:
            raise ValueError("8h should not worsen optimal objective")
        kwh = 1000. * (float(v.loc[8, "storage_capacity_mwh"]) -
                        float(v.loc[4, "storage_capacity_mwh"]))
        if kwh <= 0:
            raise ValueError("Invalid added storage denominator")
        vals.append(dict(zip(keys[:-1], k),
            duration_value_model_usd_per_added_kwh_year=(ob4 - ob8) / kwh,
            avoided_variable_cost_model_usd=ob4-ob8, additional_storage_kwh=kwh))
    dur = pd.DataFrame(vals)
    contrasts = []
    for (year, shift), g in dur.groupby(["weather_year", "shift_h"], sort=True):
        v = g.set_index("county_weight_scheme")
        if set(v.index) != set(DESIGNS):
            raise ValueError("Unpaired geographic comparison")
        pot = float(v.loc[SCHEME_POTENTIAL, "duration_value_model_usd_per_added_kwh_year"])
        eia = float(v.loc[SCHEME_EIA, "duration_value_model_usd_per_added_kwh_year"])
        contrasts.append(dict(weather_year=int(year), shift_h=int(shift),
            potential_model_usd_per_added_kwh_year=pot,
            eia_model_usd_per_added_kwh_year=eia,
            paired_eia_minus_potential_model_usd_per_added_kwh_year=eia-pot,
            eia_value_higher=bool(eia > pot),
            rank_reversal_against_zero_shift=False))
    geo = pd.DataFrame(contrasts)
    base = geo.loc[geo.shift_h.eq(0), ["weather_year",
            "paired_eia_minus_potential_model_usd_per_added_kwh_year"]].set_index("weather_year")
    if len(base) != geo.weather_year.nunique():
        raise ValueError("Missing reference zero shift")
    b = geo.weather_year.map(base.iloc[:, 0])
    geo["rank_reversal_against_zero_shift"] = (
        np.sign(geo.paired_eia_minus_potential_model_usd_per_added_kwh_year) != np.sign(b)
    )
    return lp, dur, geo


def run(wind_h5, pv_h5, wind_sc, pv_sc, county_shares, wind_ref, pv_ref,
        demand_h5, partition, out):
    if partition not in YEARS_BY_PART:
        raise ValueError("Invalid five-year partition")
    yrs = YEARS_BY_PART[partition]
    # Existing reaggregator requires a publisher-checked 2012 baseline anchor.
    source_years = tuple(sorted(set(yrs) | {2012}))
    wind, wa, tw = reaggregate_years(
        wind_h5, wind_sc, "wind", county_shares, wind_ref, years=source_years)
    pv, pa, tp = reaggregate_years(
        pv_h5, pv_sc, "pv", county_shares, pv_ref, years=source_years)
    if not tw.equals(tp):
        raise ValueError("Wind and solar official source reference clocks differ")
    verify_official_file(Path(demand_h5))
    with h5py.File(demand_h5, "r") as f:
        base = f["2030"]
        check_fixed_cst_native_labels(base["datetime"][:])
        native = pd.DatetimeIndex(pd.to_datetime(
            [v.decode() if isinstance(v, bytes) else str(v) for v in base["datetime"][:]], utc=True))
        if not native.equals(tw):
            raise ValueError("Demand and source renewable reference clocks differ")
        load = np.asarray(base[STATE][:], dtype=float)
    if load.shape != (HOURS,) or np.any(load < 0) or not np.isfinite(load).all():
        raise ValueError("Invalid original 2030 Idaho load")

    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for year in yrs:
        for scheme in DESIGNS:
            w = modeled_hourly_cf(wind[(year, scheme, STATE)], HOUR)
            s = normalized_pv_ac_cf(modeled_hourly_cf(pv[(year, scheme, STATE)], HOUR))
            for offset in OFFSETS:
                d, cf = aligned_windows(load, w, s, offset)
                for duration in DURATIONS:
                    opt = solve_zone(d, cf, duration,
                        renewable_peak_ratio=RATIO,
                        battery_power_peak_ratio=POWER,
                        roundtrip_efficiency=RTE,
                        renewable_unit_cost=5., firm_unit_cost=90.)
                    rows.append(dict(weather_year=int(year), state=STATE,
                        county_weight_scheme=scheme, shift_h=int(offset),
                        duration_h=duration, common_h=COMMON_HOURS,
                        renewable_peak_ratio=RATIO, wind_share_ac=WIND_SHARE,
                        **opt))
        # Checkpoint for a timed-out run; do not imply full partition complete.
        pd.DataFrame(rows).to_csv(out / f"part{partition}_checkpoint_lp.csv",index=False)
        print("PAPER_S_ID_SHIFT_YEAR_SOLVED",partition,year,len(rows),flush=True)

    lp, duration, geo = evaluate_cases(rows)
    if (len(lp),len(duration),len(geo)) != (140,70,35):
        raise ValueError("Five-year part must contain 140 LP, 70 values, 35 pairs")
    lp.to_csv(out / f"part{partition}_140_lp.csv",index=False,float_format="%.12g")
    duration.to_csv(out / f"part{partition}_70_duration_values.csv",index=False,float_format="%.12g")
    geo.to_csv(out / f"part{partition}_35_paired_siting.csv",index=False,float_format="%.12g")
    audit = dict(partition=partition, weather_years=list(yrs), total_lp=len(lp),
        duration_values=len(duration), paired_siting=len(geo),
        shifted_cf_relative_to_load_not_physical_correction=True,
        nonwrapping_same_8754_hour_window=True,
        source_index_trimmed_both_ends_three_hours=True,
        fixed_2012_shape_2030_demand=True,
        physical_UTC_clock_certified=False)
    (out / f"part{partition}_manifest.json").write_text(json.dumps(audit,indent=2)+"\n")
    print("PAPER_S_ID_SHIFT_PARTITION_PASS",json.dumps(audit),flush=True)


def aggregate(directory, out):
    directory=Path(directory)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    paths=[directory/f"part{i}_35_paired_siting.csv" for i in range(3)]
    if not all(p.exists() for p in paths):
        raise ValueError("Missing completed source partition artifact")
    geo=pd.concat([pd.read_csv(p) for p in paths],ignore_index=True)
    if len(geo)!=105 or geo[["weather_year","shift_h"]].duplicated().any():
        raise ValueError("Exactly 15 years × 7 offsets required")
    exp=pd.MultiIndex.from_product([WEATHER_YEARS,OFFSETS],
        names=["weather_year","shift_h"])
    got=pd.MultiIndex.from_frame(geo[["weather_year","shift_h"]])
    if len(exp.difference(got)) or len(got.difference(exp)):
        raise ValueError("Missing or extra year/offset")
    val=pd.concat([pd.read_csv(directory/f"part{i}_70_duration_values.csv") for i in range(3)])
    lp=pd.concat([pd.read_csv(directory/f"part{i}_140_lp.csv") for i in range(3)])
    if (len(val),len(lp))!=(210,420):
        raise ValueError("Missing 210 duration values or 420 independent LPs")
    if not lp.solver_status.eq("optimal").all() or lp.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("Full 420-LP conservation check failed")
    summary=(geo.groupby("shift_h",sort=True)
        .agg(weather_years=("weather_year","nunique"),
          median_year_paired_siting_effect=("paired_eia_minus_potential_model_usd_per_added_kwh_year","median"),
          mean_year_paired_siting_effect=("paired_eia_minus_potential_model_usd_per_added_kwh_year","mean"),
          positive_weather_years=("eia_value_higher","sum"),
          rank_reversals_vs_zero_shift=("rank_reversal_against_zero_shift","sum"),
          median_potential_value=("potential_model_usd_per_added_kwh_year","median"),
          median_eia_value=("eia_model_usd_per_added_kwh_year","median")).reset_index())
    if len(summary)!=7 or not summary.weather_years.eq(15).all():
        raise ValueError("Every shift needs 15 verified weather years")
    summary["eia_above_potential_median"]=summary.median_year_paired_siting_effect>0.
    geo.to_csv(out/"idaho_15year_105_shift_paired_effects.csv",index=False)
    summary.to_csv(out/"idaho_7offset_15year_summary.csv",index=False)
    lp.to_csv(out/"idaho_420_optimal_lp.csv",index=False)
    val.to_csv(out/"idaho_210_duration_values.csv",index=False)
    audit=dict(status="IDAHO_TEMPORAL_ALIGNMENT_420LP_STRESS_PASS",
        years=list(WEATHER_YEARS),offsets=list(OFFSETS),
        state=STATE,renewable_peak_ratio=RATIO,wind_share_ac=WIND_SHARE,
        source_LP=len(lp),duration_values=len(val),paired_siting_year_offsets=len(geo),
        common_load_hours=COMMON_HOURS,
        demand_reference_year=2012,demand_projection_year=2030,
        no_circular_roll=True,relative_CF_shift_only_not_a_clock_correction=True,
        excluded_source_year_edges=True,
        not_same_as_full_8760_hour_original_baseline=True,
        state_copperplate_model_not_observed_grid=True)
    (out/"idaho_stress_manifest.json").write_text(json.dumps(audit,indent=2)+"\n")
    print("PAPER_S_IDAHO_TEMPORAL_ALIGNMENT_420LP_STRESS_PASS",json.dumps(audit),flush=True)
    print(summary.to_string(index=False),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--aggregate-dir",type=Path)
    p.add_argument("--partition",type=int,choices=(0,1,2))
    for arg in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares","wind_ref","pv_ref","demand_h5"):
        p.add_argument("--"+arg.replace("_","-"),type=Path)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args()
    if a.aggregate_dir is not None:
        aggregate(a.aggregate_dir,a.out)
    else:
        missing=[k for k in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares",
                              "wind_ref","pv_ref","demand_h5") if getattr(a,k) is None]
        if missing or a.partition is None:
            p.error("Source solve requires --partition plus eight pinned input files: "+str(missing))
        run(a.wind_h5,a.pv_h5,a.wind_sc,a.pv_sc,a.county_shares,
            a.wind_ref,a.pv_ref,a.demand_h5,a.partition,a.out)

if __name__=="__main__":
    main()
