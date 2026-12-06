"""Small auditable Idaho mechanism pilot: preserve per-tech annual energy, alter chronology.

3 source years (2010, 2011, 2012), two jointly-indexed randomized chronology
interventions, two weight schemes and 4h/8h = 24 source LPs. This is a
*pilot*, not evidence of an externally validated multiday causal mechanism.
Uses source-verified 2012 reference profiles, original ReEDS native weather
CF and fixed 2030 demand. No physically correct timezone inference.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from energy_transition.reeds2022_four_weather_year_siting_lp import (
    reaggregate_years, DESIGNS, POWER, RTE, HOURS
)
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels
)
from energy_transition.efs_cyclic_storage_lp import solve_zone
from energy_transition.paper_s_cc1_individual_tech_energy_match_120lp import (
    individually_equalized_supply, R, ALPHA, HOUR
)

YEARS=(2010,2011,2012)
STATE="ID"
BASE_SEED=20261205
PERMUTATIONS=("week_blocks","month_stratified_days")
POT,FLEET=DESIGNS


def permutation_indices(clock,mode,seed):
    """One deterministic *common* permutation for both arms and both technologies.

    Clock is the publisher-anchored 8760 h matching the fixed-demand support;
    use 365 consecutive 24h *model* blocks anchored at the first source hour
    (not necessarily midnight), then preserve order inside each block.
    The last block is fixed under 7-block shuffling. Month strata are labeled
    by the first hour in each 24h source-anchored model block, not civil days.
    """
    clock=pd.DatetimeIndex(clock)
    if len(clock)!=HOURS or HOURS!=8760:
        raise ValueError("Expected 8760 mapped source-hour clock")
    # Publisher-validated native model clock may begin partway through a
    # civil day. Use 365 consecutive 24h blocks anchored at first model hour:
    # NOT midnight-to-midnight civil days. Never reject a source-authenticated
    # clock merely because 24h model blocks cross midnight.
    if clock.isna().any() or clock.has_duplicates or not clock.is_monotonic_increasing:
        raise ValueError("Invalid model-hour calendar chronology")
    # pandas may store DatetimeIndex at s/ms/us/ns resolution. asi8 uses
    # that native unit, so comparing it directly with nanoseconds is unsafe.
    # Normalize to nanoseconds first, preserving timezone-aware instants.
    increments=np.diff(clock.as_unit("ns").asi8)
    if len(increments)!=HOURS-1 or not np.all(increments==pd.Timedelta(hours=1).value):
        raise ValueError("Clock must be 8760 contiguous physical hourly stamps")
    gen=np.random.default_rng(seed)
    days=np.arange(365).reshape(365,1)*24+np.arange(24)
    if mode=="week_blocks":
        order=gen.permutation(52)
        idx=days[:364].reshape(52,7,24)[order].reshape(-1)
        idx=np.concatenate((idx,days[364]))
    elif mode=="month_stratified_days":
        month_ids=np.array([clock[i*24].month for i in range(365)])
        pieces=[]
        for month in sorted(set(month_ids)):
            selected=np.flatnonzero(month_ids==month)
            pieces.append(days[gen.permutation(selected)].reshape(-1))
        idx=np.concatenate(pieces)
    else:
        raise ValueError("Unknown chronology perturbation")
    if idx.shape!=(HOURS,) or len(set(idx.tolist()))!=HOURS:
        raise ValueError("Invalid non-bijective permutation")
    return idx


def provenance_hash(idx):
    return hashlib.sha256(np.asarray(idx,dtype="<i8").tobytes()).hexdigest()


def build_permuted_controls(pot_w,pot_p,fleet_w,fleet_p,idx):
    """Individually equalize original wind and PV annual availability first."""
    cf_pot=ALPHA*np.asarray(pot_w)+(1-ALPHA)*np.asarray(pot_p)
    fleet_cf,ratio,sw,sp,norm=individually_equalized_supply(
        pot_w,pot_p,fleet_w,fleet_p)
    if np.asarray(idx).shape!=(HOURS,):
        raise ValueError("Missing permutation")
    if not np.array_equal(np.sort(idx),np.arange(HOURS)):
        raise ValueError("Shuffling must be a bijection")
    if not np.isclose(float((R*cf_pot).sum()),float((ratio*fleet_cf).sum()),
                      rtol=1e-12):
        raise ValueError("Available hybrid yearly energies not equal")
    if not np.isclose(float(cf_pot[idx].sum()),float(cf_pot.sum()),rtol=1e-12):
        raise ValueError("Potential available energy not preserved")
    if not np.isclose(float(fleet_cf[idx].sum()),float(fleet_cf.sum()),rtol=1e-12):
        raise ValueError("Fleet available energy not preserved")
    return (cf_pot[idx],R),(fleet_cf[idx],ratio),dict(
        wind_capacity_multiplier=sw,pv_capacity_multiplier=sp,
        fleet_solver_normalizer=norm)


def run(args):
    years=YEARS
    paths=tuple(getattr(args,k) for k in (
        "wind_h5","pv_h5","wind_sc","pv_sc","county_shares",
        "wind_ref","pv_ref"))
    wind,_,clockw=reaggregate_years(
        paths[0],paths[2],"wind",paths[4],paths[5],years=years)
    pv,_,clockp=reaggregate_years(
        paths[1],paths[3],"pv",paths[4],paths[6],years=years)
    if not clockw.equals(clockp):
        raise ValueError("Original source clock disagreement")
    verify_official_file(Path(args.demand_h5))
    with h5py.File(args.demand_h5,"r") as h5:
        base=h5["2030"]
        check_fixed_cst_native_labels(base["datetime"][:])
        dc=pd.DatetimeIndex(pd.to_datetime(
            [v.decode() if isinstance(v,bytes) else str(v)
             for v in base["datetime"][:]],utc=True))
        if not clockw.equals(dc):
            raise ValueError("Load and resource calendars do not match")
        load=np.asarray(base[STATE][:],dtype=float)
    if len(load)!=HOURS or (load<0).any() or not np.isfinite(load).all():
        raise ValueError("Invalid state demand")
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    rows=[];audit=[]
    for year in years:
        tech={}
        for scheme in DESIGNS:
            w=modeled_hourly_cf(wind[(year,scheme,STATE)],HOUR)
            p=normalized_pv_ac_cf(modeled_hourly_cf(pv[(year,scheme,STATE)],HOUR))
            tech[scheme]=(w,p)
        for mode in PERMUTATIONS:
            # Same deterministic day/week index for both siting schemes,
            # wind and PV within one given weather year.
            seed=BASE_SEED+(year-2000)*10+PERMUTATIONS.index(mode)
            idx=permutation_indices(clockw,mode,seed)
            potential,fleet,adjust=build_permuted_controls(
                *tech[POT],*tech[FLEET],idx)
            audit.append(dict(weather_year=year,mode=mode,seed=seed,
                permutation_sha256=provenance_hash(idx),
                common_index_for_both_weight_schemes=True,
                both_tech_annual_available_energy_preserved=True,**adjust))
            for arm,(profile,ratio) in (("potential",potential),
                                        ("fleet_both_tech_equal_energy",fleet)):
                for duration in (4,8):
                    result=solve_zone(
                        load,profile,duration,renewable_peak_ratio=ratio,
                        battery_power_peak_ratio=POWER,roundtrip_efficiency=RTE,
                        renewable_unit_cost=5.,firm_unit_cost=90.)
                    rows.append(dict(weather_year=year,state=STATE,mode=mode,
                        arm=arm,duration_h=duration,seed=seed,
                        **result))
            pd.DataFrame(rows).to_csv(out/"idaho_chronology_pilot_checkpoint.csv",
                                      index=False)
            print("PAPER_S_CHRONOLOGY_PILOT_BLOCK_COMPLETE",year,mode,flush=True)
    lp=pd.DataFrame(rows)
    if len(lp)!=24 or lp.solver_status.ne("optimal").any():
        raise ValueError("Incomplete or nonoptimal chronology pilot")
    if lp.max_equality_residual_mwh.max()>1e-5:
        raise ValueError("Original LP primal balance failed")
    pairs=[]
    for (year,mode,arm),g in lp.groupby(["weather_year","mode","arm"],sort=True):
        v=g.set_index("duration_h")
        if set(v.index)!={4,8}:raise ValueError("Incomplete 4h or 8h pair")
        o4=float(v.loc[4,"objective_illustrative_variable_usd"])
        o8=float(v.loc[8,"objective_illustrative_variable_usd"])
        add=1000*(float(v.loc[8,"storage_capacity_mwh"])-float(
            v.loc[4,"storage_capacity_mwh"]))
        if add<=0 or o8>o4+.1:raise ValueError("Invalid duration value")
        pairs.append(dict(weather_year=year,mode=mode,arm=arm,
                          value=(o4-o8)/add))
    v=pd.DataFrame(pairs)
    effects=[]
    for (year,mode),g in v.groupby(["weather_year","mode"],sort=True):
        m=g.set_index("arm").value
        if set(m.index)!={"potential","fleet_both_tech_equal_energy"}:
            raise ValueError("Missing paired weight arms")
        effects.append(dict(weather_year=year,mode=mode,
            shape_effect=float(m.loc["fleet_both_tech_equal_energy"]-
                               m.loc["potential"]),
            potential_value=float(m.loc["potential"]),
            fleet_individual_energy_equal_value=float(
                m.loc["fleet_both_tech_equal_energy"])))
    d=pd.DataFrame(effects)
    lp.to_csv(out/"idaho_chronology_pilot_24_optimal_lp.csv",index=False)
    pd.DataFrame(audit).to_csv(out/"idaho_chronology_pilot_6_seed_audit.csv",index=False)
    d.to_csv(out/"idaho_chronology_pilot_6_paired_effects.csv",index=False)
    manifest=dict(status="PAPER_S_IDAHO_CHRONOLOGY_PILOT_24_LP_PASS",
        years=list(YEARS),modes=list(PERMUTATIONS),LPs=24,pairs=6,
        only_idaho=True,randomizations_per_mode_per_year=1,
        results_not_sufficient_for_inferential_mechanism_claim=True)
    (out/"idaho_chronology_pilot_manifest.json").write_text(
        json.dumps(manifest,indent=2)+"\n")
    print("PAPER_S_IDAHO_CHRONOLOGY_PILOT_24_LP_PASS")
    print(d.to_string(index=False),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ("wind_h5","pv_h5","wind_sc","pv_sc","county_shares",
              "wind_ref","pv_ref","demand_h5"):
        p.add_argument("--"+k.replace("_","-"),type=Path,required=True)
    p.add_argument("--out",required=True,type=Path)
    run(p.parse_args())

if __name__=="__main__":main()
