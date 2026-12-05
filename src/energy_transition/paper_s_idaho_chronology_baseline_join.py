"""Source-attested pilot: paired comparison of permuted and unpermuted Idaho.

Read only fully verified LP artifacts. Never compare the randomized three-year
pilot against the 15-year pooled median, and never call this a causal estimate.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

YEARS=(2010,2011,2012)
MODES=("month_stratified_days","week_blocks")
TOL=1e-7


def compare(baseline: pd.DataFrame,pilot: pd.DataFrame):
    keys=["weather_year","state"]
    wanted={"weather_year","state","both_tech_equal_shape_effect",
            "potential_value","both_tech_equal_value"}
    if not wanted.issubset(baseline.columns):
        raise ValueError("120-LP verified baseline columns missing")
    if len(baseline)!=60 or baseline[keys].duplicated().any():
        raise ValueError("Full source 120-LP 60-pair baseline required")
    if set(baseline.state)!={"AZ","CO","ID","WY"}:
        raise ValueError("Source baseline state coverage drift")
    source=set(baseline.weather_year)
    if source != set(list(range(2007,2014))+list(range(2016,2024))):
        raise ValueError("Source baseline year cohort drift")
    required={"weather_year","mode","shape_effect","potential_value",
              "fleet_individual_energy_equal_value"}
    if not required.issubset(pilot.columns):
        raise ValueError("Pilot CSV lacks source effect and original arm values")
    if (len(pilot)!=6 or pilot[["weather_year","mode"]].duplicated().any()
        or set(pilot.weather_year)!=set(YEARS) or set(pilot["mode"])!=set(MODES)):
        raise ValueError("Need exactly six source year by intervention observations")
    if (not np.isfinite(pilot[["shape_effect","potential_value",
                            "fleet_individual_energy_equal_value"]].to_numpy(float)).all()
        or not np.isfinite(baseline[["both_tech_equal_shape_effect",
                                    "potential_value","both_tech_equal_value"]].to_numpy(float)).all()):
        raise ValueError("Nonfinite verified source result")
    if not np.allclose(pilot["shape_effect"],
        pilot["fleet_individual_energy_equal_value"]-pilot["potential_value"],
        atol=TOL,rtol=0):
        raise ValueError("Pilot source pairing identity violation")
    if not np.allclose(baseline["both_tech_equal_shape_effect"],
        baseline["both_tech_equal_value"]-baseline["potential_value"],
        atol=TOL,rtol=0):
        raise ValueError("Baseline pairing identity violation")
    un=baseline[(baseline.state=="ID")&baseline.weather_year.isin(YEARS)].copy()
    if len(un)!=3:
        raise ValueError("All three unpermuted Idaho weather years required")
    paired=pilot.merge(
        un[["weather_year","potential_value","both_tech_equal_value",
            "both_tech_equal_shape_effect"]].rename(columns={
                "potential_value":"unpermuted_potential_value",
                "both_tech_equal_value":"unpermuted_fleet_value",
                "both_tech_equal_shape_effect":"unpermuted_shape_effect"}),
        on="weather_year",validate="many_to_one",how="left",indicator=True)
    if len(paired)!=6 or not paired["_merge"].eq("both").all():
        raise ValueError("Missing exact year baseline in verified source")
    paired=paired.drop(columns=["_merge"]).sort_values(["weather_year","mode"])
    paired["delta_shape_effect_permuted_minus_unpermuted"]=(
        paired["shape_effect"]-paired["unpermuted_shape_effect"])
    paired["delta_potential_duration_value"]=(
        paired["potential_value"]-paired["unpermuted_potential_value"])
    paired["delta_fleet_duration_value"]=(
        paired["fleet_individual_energy_equal_value"]-paired["unpermuted_fleet_value"])
    if not np.allclose(
        paired["delta_shape_effect_permuted_minus_unpermuted"],
        paired["delta_fleet_duration_value"]-paired["delta_potential_duration_value"],
        atol=TOL,rtol=0):
        raise ValueError("Within-year change-of-contrast identity violated")
    summary=paired.groupby("mode").agg(
        source_years=("weather_year","nunique"),
        unpermuted_shape_effect_median=("unpermuted_shape_effect","median"),
        permuted_shape_effect_median=("shape_effect","median"),
        paired_intervention_delta_median=("delta_shape_effect_permuted_minus_unpermuted","median"),
        paired_intervention_delta_min=("delta_shape_effect_permuted_minus_unpermuted","min"),
        paired_intervention_delta_max=("delta_shape_effect_permuted_minus_unpermuted","max"),
        delta_positive_years=("delta_shape_effect_permuted_minus_unpermuted",lambda z:int((z>0).sum()))).reset_index()
    return paired,summary


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--verified-120lp-pairs",type=Path,required=True)
    p.add_argument("--verified-24lp-pilot",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    paired,summary=compare(pd.read_csv(a.verified_120lp_pairs),
                           pd.read_csv(a.verified_24lp_pilot))
    paired.to_csv(a.out/"idaho_pilot_6_exact_weather_year_paired_intervention_changes.csv",
                  index=False,float_format="%.12g")
    summary.to_csv(a.out/"idaho_pilot_2_mode_intervention_paired_summary.csv",
                   index=False,float_format="%.12g")
    manifest=dict(status="PAPER_S_IDAHO_24LP_EXACT_SOURCE_YEAR_BASELINE_JOIN_PASS",
        baseline_run=47494974271,baseline_artifact=15924645070,
        pilot_run=47571115886,pilot_artifact=15955595859,
        source_years=list(YEARS),n_paired_observations=6,
        inferential_mechanism_conclusion_not_supported=True,
        do_not_compare_against_15yr_pooled_median=True)
    (a.out/"idaho_pilot_baseline_join_manifest.json").write_text(
        json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_IDAHO_24LP_EXACT_SOURCE_YEAR_BASELINE_JOIN_PASS",flush=True)
    print(paired[["weather_year","mode","unpermuted_shape_effect",
        "shape_effect","delta_shape_effect_permuted_minus_unpermuted"]].to_string(index=False),flush=True)
    print(summary.to_string(index=False),flush=True)


if __name__=="__main__":main()
