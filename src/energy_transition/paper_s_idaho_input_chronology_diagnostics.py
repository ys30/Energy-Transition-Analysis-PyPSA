"""Upstream input-only chronology metrics matched to the frozen 480-LP seed audit.

No LP rerun. No causal mechanism claim: conditional association under
common permutations and historical source resource vs fixed future demand.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

from energy_transition.paper_s_idaho_chronology_intervention_pilot import (
    HOURS, YEARS, STATE, PERMUTATIONS, POT, FLEET,
    permutation_indices, provenance_hash, build_permuted_controls,
)
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for
from energy_transition.paper_s_idaho_soc_feasible_greedy import storage_greedy_features
from energy_transition.paper_s_idaho_hourly_trace_audit import forward_trace, compare_hourly
from energy_transition.efs_cyclic_storage_lp import solve_zone
from energy_transition.reeds2022_four_weather_year_siting_lp import POWER, RTE
from energy_transition.reeds2022_four_weather_year_siting_lp import reaggregate_years, DESIGNS
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.paper_s_cc1_individual_tech_energy_match_120lp import HOUR
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels,
)

KEYS=["weather_year","mode","replicate","seed"]
ARMS=("potential","fleet_both_tech_equal_energy")
FEATURES=("corr_load_available","corr_load_available_lag24",
          "corr_load_available_lead24","mean_netload_mw",
          "netload_ramp_up_p95_mw","netload_ramp_up_p99_mw",
          "netload_24h_up_p95_mw","deficit_hours",
          "longest_low_resource_20pct_h","longest_low_resource_50pct_h",
          "net_deficit_events_1h","net_deficit_hours_1h","net_deficit_mwh_1h",
          "net_deficit_events_2to8h",
          "net_deficit_events_9to48h","net_deficit_events_49plus_h",
          "net_deficit_hours_2to8h","net_deficit_hours_9to48h",
          "net_deficit_mwh_2to8h","net_deficit_mwh_9to48h",
          "net_deficit_hours_49plus_h","net_deficit_mwh_49plus_h",
          "adj_episode_count_2to8h","adj_episode_count_9to48h",
          "adj_mean_prior_surplus_4h_2to8h_mwh",
          "adj_mean_prior_surplus_8h_2to8h_mwh",
          "adj_mean_prior_surplus_24h_2to8h_mwh",
          "adj_mean_prior_surplus_48h_2to8h_mwh",
          "adj_mean_prior_surplus_4h_9to48h_mwh",
          "adj_mean_prior_surplus_8h_9to48h_mwh",
          "adj_mean_prior_surplus_24h_9to48h_mwh",
          "adj_mean_prior_surplus_48h_9to48h_mwh",
          "adj_fraction_prior_surplus_4h_2to8h",
          "adj_fraction_prior_surplus_8h_2to8h",
          "adj_fraction_prior_surplus_24h_2to8h",
          "adj_fraction_prior_surplus_48h_2to8h",
          "adj_fraction_prior_surplus_4h_9to48h",
          "adj_fraction_prior_surplus_8h_9to48h",
          "adj_fraction_prior_surplus_24h_9to48h",
          "adj_fraction_prior_surplus_48h_9to48h",
          "adj_fraction_any_surplus_48h_2to8h",
          "adj_fraction_any_surplus_48h_9to48h",
          "adj_mean_lag_last_surplus_48h_2to8h_h",
          "adj_mean_lag_last_surplus_48h_9to48h_h",
          "greedy_4h_storage_charge_mwh","greedy_4h_storage_discharge_mwh",
          "greedy_4h_storage_terminal_soc_mwh","greedy_4h_storage_max_soc_mwh",
          "greedy_8h_storage_charge_mwh","greedy_8h_storage_discharge_mwh",
          "greedy_8h_storage_terminal_soc_mwh","greedy_8h_storage_max_soc_mwh",
          "greedy_8minus4_discharge_mwh","greedy_8minus4_charge_mwh",
          "greedy_8minus4_terminal_soc_mwh")


def longest_true_run(a):
    a=np.asarray(a,dtype=bool)
    if not a.any(): return 0
    x=np.flatnonzero(np.diff(np.r_[False,a,False]))
    return int((x[1::2]-x[::2]).max())


def deficit_episode_features(net):
    """Non-wrapping maximal runs of strictly positive net load (MW).

    Hourly grid: summing positive net-load MW over episode hours gives MWh.
    Event bins are disjoint: 1h, 2–8h inclusive, 9–48h inclusive, >=49h.
    Never join December's end to January's beginning.
    """
    n=np.asarray(net,dtype=float)
    if n.ndim!=1 or not len(n) or not np.isfinite(n).all():
        raise ValueError("Invalid net-load episode array")
    positive=n>0.
    bounds=np.flatnonzero(np.diff(np.r_[False,positive,False]))
    starts,ends=bounds[::2],bounds[1::2]
    lengths=ends-starts
    totals=np.array([float(n[a:b].sum()) for a,b in zip(starts,ends)],dtype=float)
    result={}
    bins=(("1h",lengths==1),("2to8h",(lengths>=2)&(lengths<=8)),
          ("9to48h",(lengths>=9)&(lengths<=48)),("49plus_h",lengths>=49))
    for label,mask in bins:
        result[f"net_deficit_events_{label}"]=int(mask.sum())
        result[f"net_deficit_hours_{label}"]=int(lengths[mask].sum())
        result[f"net_deficit_mwh_{label}"]=float(totals[mask].sum())
    if sum(result[f"net_deficit_events_{label}"] for label,_ in bins)!=len(lengths):
        raise ValueError("Episodes not partitioned")
    if sum(result[f"net_deficit_hours_{label}"] for label,_ in bins)!=int(positive.sum()):
        raise ValueError("Positive-deficit hours not conserved")
    if not np.isclose(sum(result[f"net_deficit_mwh_{label}"] for label,_ in bins),
                      float(np.maximum(n,0.).sum()),rtol=1e-12,atol=1e-8):
        raise ValueError("Positive-deficit MWh not conserved")
    return result


def surplus_deficit_adjacency(net):
    """Input-only charge-opportunity proxy before positive net-load episodes.

    At each maximal deficit episode start, inspect the immediately preceding
    W=4,8,24,48 model hours, excluding the deficit event itself. No cyclic
    wrap. Prior surplus = sum(max(-net, 0)) in MWh over that lookback.
    These overlapping event windows can reuse surplus: the metrics are NOT
    feasible battery charge/discharge, attributable energy, or causal effects.
    """
    n=np.asarray(net,dtype=float)
    if n.ndim!=1 or not len(n) or not np.isfinite(n).all():
        raise ValueError("Invalid input net load for adjacency")
    deficit=n>0
    bounds=np.flatnonzero(np.diff(np.r_[False,deficit,False]))
    starts,ends=bounds[::2],bounds[1::2]
    length=ends-starts
    surplus=np.maximum(-n,0.)
    prefix=np.r_[0.,np.cumsum(surplus)]
    result={}
    for label,mask in (("2to8h",(length>=2)&(length<=8)),
                       ("9to48h",(length>=9)&(length<=48))):
        selected=starts[mask]
        result[f"adj_episode_count_{label}"]=int(len(selected))
        for window in (4,8,24,48):
            prior=np.array([
                max(0.,float(prefix[t]-prefix[max(0,t-window)]))
                for t in selected],dtype=float)
            result[f"adj_mean_prior_surplus_{window}h_{label}_mwh"]=(
                float(prior.mean()) if len(prior) else 0.)
            result[f"adj_fraction_prior_surplus_{window}h_{label}"]=(
                float(np.mean(prior>1e-8)) if len(prior) else 0.)
        # The lag is measured on nonwrapping source model hours; -1 if
        # no surplus exists in the previous 48h, otherwise 1..48 hours.
        lags=[]
        for t in selected:
            recent=np.flatnonzero(surplus[max(0,t-48):t]>1e-8)
            lags.append(int(t-(max(0,t-48)+recent[-1])) if len(recent) else -1)
        eligible=[lag for lag in lags if lag>0]
        result[f"adj_fraction_any_surplus_48h_{label}"]=(
            len(eligible)/len(selected) if len(selected) else 0.)
        result[f"adj_mean_lag_last_surplus_48h_{label}_h"]=(
            float(np.mean(eligible)) if eligible else 0.)
    return result


def correlation(a,b):
    if len(a)<2 or np.std(a)==0 or np.std(b)==0: return np.nan
    return float(np.corrcoef(a,b)[0,1])


def features(load, available):
    load=np.asarray(load,dtype=float); available=np.asarray(available,dtype=float)
    if len(load)!=HOURS or len(available)!=HOURS or not np.isfinite(load).all() or not np.isfinite(available).all():
        raise ValueError("Invalid hourly inputs")
    if (load<=0).any() or (available<0).any():raise ValueError("Invalid power")
    net=load-available
    ramp=np.diff(net); ramp24=net[24:]-net[:-24]
    return dict(
        corr_load_available=correlation(load,available),
        corr_load_available_lag24=correlation(load[24:],available[:-24]),
        corr_load_available_lead24=correlation(load[:-24],available[24:]),
        mean_netload_mw=float(np.mean(net)),
        netload_ramp_up_p95_mw=float(np.quantile(np.maximum(ramp,0),.95)),
        netload_ramp_up_p99_mw=float(np.quantile(np.maximum(ramp,0),.99)),
        netload_24h_up_p95_mw=float(np.quantile(np.maximum(ramp24,0),.95)),
        deficit_hours=int(np.sum(net>0)),
        **deficit_episode_features(net),
        **surplus_deficit_adjacency(net),
        **storage_greedy_features(net, float(load.max())*POWER, RTE),
        longest_low_resource_20pct_h=longest_true_run(available<.2*load),
        longest_low_resource_50pct_h=longest_true_run(available<.5*load),
        renewable_available_mwh=float(available.sum()))


def assemble(rows, frozen, audit):
    df=pd.DataFrame(rows)
    if len(df)!=240 or df.duplicated(KEYS+["arm"]).any():
        raise ValueError("Expected exactly 240 input-feature arm rows")
    if len(frozen)!=120 or frozen.duplicated(KEYS).any():
        raise ValueError("Frozen paired value design invalid")
    if len(audit)!=120 or audit.duplicated(KEYS).any():
        raise ValueError("Frozen seed audit invalid")
    idx=df.pivot(index=KEYS,columns="arm",values=list(FEATURES)+["renewable_available_mwh"])
    idx.columns=[f"{feature}__{arm}" for feature,arm in idx.columns]
    idx=idx.reset_index()
    out=frozen.merge(idx,on=KEYS,how="left",validate="one_to_one",indicator=True)
    if len(out)!=120 or not out._merge.eq("both").all():
        raise ValueError("Missing matched frozen values")
    out=out.drop(columns="_merge")
    for feature in FEATURES:
        out[f"fleet_minus_potential__{feature}"]=(
            out[f"{feature}__{ARMS[1]}"]-out[f"{feature}__{ARMS[0]}"])
    if not np.allclose(out[f"renewable_available_mwh__{ARMS[1]}"],
                       out[f"renewable_available_mwh__{ARMS[0]}"],rtol=1e-11):
        raise ValueError("Annual total available-energy mismatch")
    summary=[]
    for (year,mode),g in out.groupby(["weather_year","mode"],sort=True):
        if len(g)!=20: raise ValueError("Incomplete 20 seed stratum")
        line=dict(weather_year=int(year),mode=mode,n_seeds=len(g),
                  mean_value_effect=float(g.fleet_minus_potential.mean()))
        for feature in FEATURES:
            x=g[f"fleet_minus_potential__{feature}"].to_numpy(dtype=float)
            y=g.fleet_minus_potential.to_numpy(dtype=float)
            line[f"mean_delta__{feature}"]=float(np.mean(x))
            line[f"corr_seed_value_delta__{feature}"]=correlation(y,x)
        summary.append(line)
    return out,pd.DataFrame(summary)


def run(args):
    frozen=pd.read_csv(args.frozen_pairs)
    audit=pd.read_csv(args.frozen_audit)
    frozen_lp=pd.read_csv(args.frozen_lp)
    wind,_,wc=reaggregate_years(args.wind_h5,args.wind_sc,"wind",
                               args.county_shares,args.wind_ref,years=YEARS)
    pv,_,pc=reaggregate_years(args.pv_h5,args.pv_sc,"pv",
                             args.county_shares,args.pv_ref,years=YEARS)
    if not wc.equals(pc):raise ValueError("Wind and PV source clocks differ")
    verify_official_file(args.demand_h5)
    with h5py.File(args.demand_h5,"r") as f:
        base=f["2030"]
        check_fixed_cst_native_labels(base["datetime"][:])
        dc=pd.DatetimeIndex(pd.to_datetime([
            v.decode() if isinstance(v,bytes) else str(v)
            for v in base["datetime"][:]],utc=True))
        if not wc.equals(dc):raise ValueError("Load source clock differs")
        load=np.asarray(base[STATE][:],dtype=float)
    peak=float(np.max(load))
    rows=[]; hashes=[]; hourly_audits=[]; selected_source_profiles={}; selected_source_hashes=[]; all_source_profiles={}; all_source_hashes=[]
    for year in YEARS:
        tech={}
        for scheme in DESIGNS:
            w=modeled_hourly_cf(wind[(year,scheme,STATE)],HOUR)
            p=normalized_pv_ac_cf(modeled_hourly_cf(pv[(year,scheme,STATE)],HOUR))
            tech[scheme]=(w,p)
        for mode in PERMUTATIONS:
            for rep in range(20):
                seed=seed_for(year,mode,rep)
                index=permutation_indices(wc,mode,seed)
                hash_value=provenance_hash(index)
                key=dict(weather_year=year,mode=mode,replicate=rep,seed=seed)
                hashes.append({**key,"permutation_sha256":hash_value})
                pot,fleet,_=build_permuted_controls(*tech[POT],*tech[FLEET],index)
                for arm,(cf,ratio) in zip(ARMS,(pot,fleet)):
                    rows.append({**key,"arm":arm,**features(load,peak*ratio*cf)})
                    full_label=f"{year}__{mode}__rep{rep}__{arm}"
                    all_source_profiles[full_label]=np.asarray(peak*ratio*cf,dtype=np.float64)
                    all_source_hashes.append({**key,"arm":arm,
                        "permutation_sha256":hash_value,
                        "available_mwh":float(np.asarray(peak*ratio*cf).sum()),
                        "profile_key":full_label})
                    if rep==0:
                        label=f"{year}__{mode}__{arm}"
                        selected_source_profiles[label]=np.asarray(peak*ratio*cf,dtype=np.float64)
                        selected_source_hashes.append({**key,"arm":arm,
                            "permutation_sha256":hash_value,
                            "available_mwh":float(np.asarray(peak*ratio*cf).sum())})
                    # Preselected frozen replicate: four source LP reconstructions
                    # for a single weather-year/mode/seed, not new trials.
                    if year==2011 and mode=="month_stratified_days" and rep==0:
                        for duration in (4,8):
                            lp_summary,lp_trace=solve_zone(
                                load,cf,duration,renewable_peak_ratio=ratio,
                                battery_power_peak_ratio=POWER,roundtrip_efficiency=RTE,
                                renewable_unit_cost=5.,firm_unit_cost=90.,
                                return_trace=True)
                            frow=frozen_lp.loc[
                                (frozen_lp.weather_year==year)&
                                (frozen_lp["mode"]==mode)&
                                (frozen_lp.replicate==rep)&
                                (frozen_lp.seed==seed)&
                                (frozen_lp.arm==arm)&
                                (frozen_lp.duration_h==duration)]
                            if len(frow)!=1:
                                raise ValueError("Frozen LP selected case must be unique")
                            greedy_trace=forward_trace(load-peak*ratio*cf,
                                                        peak*POWER,duration,RTE)
                            difference,metrics=compare_hourly(
                                lp_trace,greedy_trace,lp_summary,frow.iloc[0],
                                n_hours=HOURS)
                            tag=f"2011_month_rep0_{arm}_{duration}h"
                            hourly_audits.append({**key,"arm":arm,
                                "duration_h":duration,**metrics})
                            outdir=args.out
                            outdir.mkdir(parents=True,exist_ok=True)
                            lp_trace.to_csv(outdir/f"lp_hourly_{tag}.csv",index=False)
                            greedy_trace.to_csv(outdir/f"greedy_hourly_{tag}.csv",index=False)
                            difference.to_csv(outdir/f"hourly_difference_{tag}.csv",index=False)
    if len(hourly_audits)!=4:
        raise ValueError("Required four preselected frozen hourly trace comparisons")
    if len(all_source_profiles)!=240 or len(all_source_hashes)!=240:
        raise ValueError("Incomplete source profile coverage for frozen 120 pairs")
    all_dir=args.out
    all_dir.mkdir(parents=True,exist_ok=True)
    # 240 profiles are the 120 source-verified randomizations x two arms.
    # Not source-certified hour-integrated renewable generation.
    np.savez_compressed(all_dir/"idaho_all_120_pairs_source_hourly.npz",
                        demand_mwh=np.asarray(load,dtype=np.float64),
                        **all_source_profiles)
    pd.DataFrame(all_source_hashes).to_csv(
        all_dir/"idaho_all_120_pairs_source_profile_manifest.csv",index=False)
    if len(selected_source_profiles)!=12 or len(selected_source_hashes)!=12:
        raise ValueError("Incomplete selected six-stratum two-arm source profiles")
    source_dir=args.out
    source_dir.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(source_dir/"idaho_six_stratum_rep0_source_hourly.npz",
                        demand_mwh=np.asarray(load,dtype=np.float64),
                        **selected_source_profiles)
    pd.DataFrame(selected_source_hashes).to_csv(
        source_dir/"idaho_six_stratum_rep0_source_profile_manifest.csv",index=False)
    hashes=pd.DataFrame(hashes)
    merged=hashes.merge(audit[KEYS+["permutation_sha256"]],on=KEYS,
                        how="outer",validate="one_to_one",suffixes=("_replayed","_frozen"),indicator=True)
    if len(merged)!=120 or not merged._merge.eq("both").all() or not (
        merged.permutation_sha256_replayed==merged.permutation_sha256_frozen).all():
        raise ValueError("Permutation provenance mismatch against frozen run")
    paired,summary=assemble(rows,frozen,audit)
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(hourly_audits).to_csv(out/"idaho_2011_month_rep0_4case_hourly_trace_audit.csv",index=False)
    pd.DataFrame(rows).to_csv(out/"idaho_input_240_arm_features.csv",index=False)
    paired.to_csv(out/"idaho_input_120_paired_features.csv",index=False)
    summary.to_csv(out/"idaho_input_6_stratum_summary.csv",index=False)
    (out/"idaho_input_mechanism_manifest.json").write_text(json.dumps({
        "status":"SOURCE_REPLAYED_INPUT_FEATURES_PASS",
        "frozen_source_run":47594689093,
        "arm_rows":len(rows),"pairs":len(paired),"strata":len(summary),
        "weather_years":list(YEARS),"permutation_hashes_reconciled":120,
        "no_new_LPs":False,"lp_source_reproductions_for_hourly_audit":4,
        "not_new_independent_lp_trials":True,"hourly_audited_frozen_cases":4,
        "six_stratum_rep0_selected_arm_profiles":12,
        "all_120_pairs_selected_arm_profiles":240,
        "causal_mechanism_established":False,
        "episode_definition":"maximal nonwrapping netload>0 MW runs, 1h, 2-8h, 9-48h, >=49h",
        "adjacency_definition":"source input-only prior surplus within 4/8/24/48h, no wrap, windows may overlap",
        "battery_charge_feasibility_tested":True,
        "battery_charge_feasibility_method":"forward-only greedy surplus-to-deficit; zero initial SOC, terminal SOC reported and not constrained to zero",
        "directly_comparable_with_cyclic_cost_optimal_LP":False,
        "source_interval_physics_verified":False},indent=2)+"\n")
    print("PAPER_S_IDAHO_120_INPUT_FEATURE_PAIRS_PASS")
    print(summary.to_string(index=False))


def main():
    p=argparse.ArgumentParser()
    for key in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares",
                "wind_ref","pv_ref","demand_h5","frozen_pairs","frozen_audit","frozen_lp","out"):
        p.add_argument("--"+key.replace("_","-"),type=Path,required=True)
    run(p.parse_args())


if __name__=="__main__":main()
