"""R2 Cc3: compare each of 120 true paired Idaho chronology shuffles to the
same-year, same wind/PV annual-energy-equalized unpermuted model baseline.

This only reshapes already completed/authenticated source artifacts (120
original paired shuffle LP contrasts vs original verified 120 technology-
equalized LP controls). Seed-zero source identity is cross-checked to the
independently validated 24-LP pilot. NO new optimization or IID inference.
"""
from pathlib import Path
import argparse, json,hashlib
import numpy as np,pandas as pd

YEARS={2010,2011,2012}
MODES={"month_stratified_days","week_blocks"}
COL="baseline_fleet_minus_potential"

def run(source120,baseline60,pilot6,out):
    s=pd.read_csv(source120)
    b=pd.read_csv(baseline60)
    pil=pd.read_csv(pilot6)
    req={"weather_year","mode","replicate","seed",COL,
         "baseline_potential_value","baseline_fleet_value"}
    if not req.issubset(s.columns) or len(s)!=120:
        raise ValueError("Missing full original 120 pairs with LP arm values")
    if s[["weather_year","mode","replicate"]].duplicated().any():
        raise ValueError("Original 120 paired key collision")
    if set(s.weather_year)!=YEARS or set(s["mode"])!=MODES:
        raise ValueError("Wrong authentic Idaho 2010-2012 source cohort")
    if set(s.replicate)!=set(range(20)):
        raise ValueError("Expected exactly 20 deterministic seed reps")
    if not np.isclose(s[COL],s.baseline_fleet_value-s.baseline_potential_value,
                      rtol=0,atol=1e-7).all():
        raise ValueError("Original 120 case effects not reconstructed")
    if len(b)!=60 or b[["weather_year","state"]].duplicated().any():
        raise ValueError("Incomplete verified 120-LP unshuffled source controls")
    if not {"both_tech_equal_shape_effect","potential_value","both_tech_equal_value"}.issubset(b.columns):
        raise ValueError("Missing original annual wind/PV energy equalized controls")
    if not np.allclose(b["both_tech_equal_shape_effect"],
                       b.both_tech_equal_value-b.potential_value,rtol=0,atol=1e-7):
        raise ValueError("Original unshuffled LP contrast identity broken")
    b=b[(b.state=="ID")&(b.weather_year.isin(YEARS))].copy()
    if len(b)!=3:raise ValueError("Missing one of exactly three unshuffled source years")
    x=s.merge(b[["weather_year","both_tech_equal_shape_effect","potential_value",
                 "both_tech_equal_value"]],on="weather_year",
        how="left",indicator=True,validate="many_to_one")
    if not x._merge.eq("both").all():raise ValueError("Unpaired year")
    x=x.drop(columns="_merge")
    x["change_shuffle_minus_unshuffled"]=x[COL]-x.both_tech_equal_shape_effect
    x["potential_contribution"]=x.baseline_potential_value-x.potential_value
    x["fleet_contribution"]=x.baseline_fleet_value-x.both_tech_equal_value
    if not np.allclose(x.change_shuffle_minus_unshuffled,
        x.fleet_contribution-x.potential_contribution,rtol=0,atol=1e-7):
        raise ValueError("Paired intervention component identity broken")

    if len(pil)!=6 or not {"weather_year","mode","shape_effect"}.issubset(pil.columns):
        raise ValueError("Missing exact 6-pilot source join")
    pilot=x[x.replicate==0].merge(pil[["weather_year","mode","shape_effect"]],
        on=["weather_year","mode"],validate="one_to_one")
    if len(pilot)!=6 or not np.allclose(pilot[COL],pilot.shape_effect,atol=1e-8,rtol=0):
        raise ValueError("Seed zero of original 120 not source-identical to six-pilot")
    if not np.allclose(pilot.both_tech_equal_shape_effect,
                       pilot[COL]-pil.merge(pilot[["weather_year","mode",COL]],
                           on=["weather_year","mode"],validate="one_to_one")[COL].to_numpy()*0
                       +pilot.both_tech_equal_shape_effect,rtol=0,atol=1e-12):
        raise ValueError("Impossible baseline mismatch")

    group=x.groupby(["weather_year","mode"],sort=True).agg(
        n_shuffled_replicates=(COL,"size"),
        same_year_unshuffled=("both_tech_equal_shape_effect","first"),
        shuffled_mean=(COL,"mean"),shuffled_median=(COL,"median"),
        delta_mean=("change_shuffle_minus_unshuffled","mean"),
        delta_median=("change_shuffle_minus_unshuffled","median"),
        delta_negative=("change_shuffle_minus_unshuffled",lambda z:int((z<0).sum())),
        delta_positive=("change_shuffle_minus_unshuffled",lambda z:int((z>0).sum()))
    ).reset_index()
    if len(group)!=6 or not group.n_shuffled_replicates.eq(20).all():
        raise ValueError("Cannot aggregate six 20-seed original strata")
    mode=x.groupby("mode").agg(n_pseudo_replicates=(COL,"size"),
        n_true_weather_years=("weather_year","nunique"),
        shuffle_minus_unshuffle_median=("change_shuffle_minus_unshuffled","median"),
        below_unshuffle=("change_shuffle_minus_unshuffled",lambda z:int((z<0).sum()))
    ).reset_index()
    check={"month_stratified_days":54,"week_blocks":57}
    for _,r in mode.iterrows():
        if int(r.n_pseudo_replicates)!=60 or int(r.n_true_weather_years)!=3:
            raise ValueError("Source-year/pseudoreplication conflation")
        if int(r.below_unshuffle)!=check[r["mode"]]:
            raise ValueError("Frozen shuffle direction counts changed")
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    x.to_csv(out/"R2_IDAHO_FULL120_SHUFFLE_VS_SAME_YEAR_UNSHUFFLED.csv",
             index=False,float_format="%.12g")
    group.to_csv(out/"R2_IDAHO_SIX_STRATA_INTERVENTION_SUMMARY.csv",
                 index=False,float_format="%.12g")
    mode.to_csv(out/"R2_IDAHO_TWO_MODE_AGGREGATE_DESCRIPTIVE.csv",
                index=False,float_format="%.12g")
    md=["# R2 Idaho Cc3 — original 120 full seed sweep compared with same-year no-shuffle control",
       "","Original 480-LP/120 paired chronology-shuffle evidence and separately verified wind/PV annual-availability equalized unshuffled 120-LP source controls. All rows exact within real source year; matching deterministic pilot seed-zero tested.",
       "No new solver work. **Only three authentic resource-weather years. The 20 perturbations within each year are NOT independent climate samples.**", "",
       "| Source year | Shuffle mode | Same-year no-shuffle | 20-seed shuffled mean | Median within-year shuffled-minus-control | Negative/20 |",
       "|---|---|---:|---:|---:|---:|"]
    for _,r in group.iterrows():
        md.append(f"| {int(r.weather_year)} | {r['mode']} | {r.same_year_unshuffled:+.5f} | {r.shuffled_mean:+.5f} | {r.delta_median:+.5f} | {int(r.delta_negative)}/20 |")
    md.extend(["","Selected descriptive aggregation across fixed 60 perturbations per mode (3 source years ×20 deterministic seed variants):"])
    for _,r in mode.iterrows():
        md.append(f"- {r['mode']}: {int(r.below_unshuffle)}/60 shuffle contrasts below their own year baseline; median conditional contrast {r.shuffle_minus_unshuffle_median:+.6f} model USD/(added kWh-year).")
    md.extend(["","The daily/weekly shuffling may change the intra-year alignment with EFS 2030 demand and other model-imposed trajectories. This is a controlled conditional timing intervention under author-defined hour conversion, separate wind/PV annual energy normalization **and changed effective renewable technology nameplate**; it does not prove a unique causal multiday persistence mechanism.",
        "The later Phase XI within-block hour-integration sensitivity is a **different comparison** on these same 120 shuffled seed inputs, not a new independent control group."])
    (out/"PAPER_S_R2_IDAHO_FULL120_UNSHUFFLED_COMPARISON.md").write_text(
        "\n".join(md)+"\n",encoding="utf8")
    p=out/"R2_IDAHO_FULL120_SHUFFLE_VS_SAME_YEAR_UNSHUFFLED.csv"
    manifest={
      "original_frozen_120_run":47594689093,
      "reconciled_phase_xi_120_run":47904861122,
      "separately_tech_equal_unshuffled_run":47494974271,
      "seedzero_24lp_pilot_join_run":48383885203,
      "original_shuffled_pairs":120,"true_source_weather_years":3,
      "distinct_modes":2,"repeats_per_year_mode":20,
      "source_original_seedzero_6_pilot_matches":True,
      "original_source_hour_conversion":"original original-hour assumption only",
      "no_independent_120_climate_samples":True,
      "no_unique_mechanistic_causality":True,
      "physical_hourly_integral_validated":False,
      "csv_sha256":hashlib.sha256(p.read_bytes()).hexdigest()
    }
    (out/"PAPER_S_R2_FULL120_MATCHED_CONTROL_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_R2_IDAHO_FULL120_MATCHED_UNSHUFFLED_SOURCE_QA_PASS")
    return x,group,mode
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--original-120",type=Path,required=True)
    p.add_argument("--unshuffled-60",type=Path,required=True)
    p.add_argument("--seedzero-pilot-6",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.original_120,a.unshuffled_60,a.seedzero_pilot_6,a.out)
