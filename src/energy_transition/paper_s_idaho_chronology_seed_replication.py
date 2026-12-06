"""Idaho chronology seed replication; never overwrites the frozen 24-LP pilot."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

from energy_transition.paper_s_idaho_chronology_intervention_pilot import (
    HOURS, YEARS, STATE, PERMUTATIONS, POT, FLEET, BASE_SEED,
    permutation_indices, provenance_hash, build_permuted_controls,
)
from energy_transition.reeds2022_four_weather_year_siting_lp import (
    reaggregate_years, DESIGNS, POWER, RTE,
)
from energy_transition.reeds2022_county_full_state_lp import modeled_hourly_cf
from energy_transition.reeds2022_county_ac_normalized_2030 import normalized_pv_ac_cf
from energy_transition.reeds_2022_clocked_demand_branch import (
    verify_official_file, check_fixed_cst_native_labels,
)
from energy_transition.paper_s_cc1_individual_tech_energy_match_120lp import HOUR
from energy_transition.efs_cyclic_storage_lp import solve_zone

ARMS = ("potential", "fleet_both_tech_equal_energy")
DURATIONS = (4, 8)


def seed_for(year, mode, replicate):
    """First replicate reuses the pilot seed, for exact anchor comparison."""
    if year not in YEARS or mode not in PERMUTATIONS or replicate < 0:
        raise ValueError("Invalid stratum or replicate")
    return BASE_SEED + (year - 2000) * 10 + PERMUTATIONS.index(mode) + replicate * 1000


def summarize(lp):
    required = {"weather_year", "mode", "replicate", "seed", "arm", "duration_h",
                "solver_status", "max_equality_residual_mwh",
                "objective_illustrative_variable_usd", "storage_capacity_mwh"}
    if not required.issubset(lp.columns):
        raise ValueError("Missing source LP diagnostics")
    if lp.solver_status.ne("optimal").any() or lp.max_equality_residual_mwh.max() > 1e-5:
        raise ValueError("Nonoptimal or unbalanced LP")
    pairs = []
    for key, group in lp.groupby(["weather_year", "mode", "replicate", "seed"], sort=True):
        if len(group) != 4:
            raise ValueError("Incomplete four-LP matched replicate")
        m = {}
        for arm in ARMS:
            g = group[group.arm == arm].set_index("duration_h")
            if len(g) != 2 or set(g.index) != set(DURATIONS):
                raise ValueError("Incomplete matched duration/arm")
            o4 = float(g.loc[4, "objective_illustrative_variable_usd"])
            o8 = float(g.loc[8, "objective_illustrative_variable_usd"])
            added = 1000. * (float(g.loc[8, "storage_capacity_mwh"]) -
                              float(g.loc[4, "storage_capacity_mwh"]))
            if added <= 0 or o8 > o4 + 0.1:
                raise ValueError("Invalid incremental duration value")
            m[arm] = (o4 - o8) / added
        pairs.append(dict(zip(("weather_year", "mode", "replicate", "seed"), key),
                          potential_value=m[ARMS[0]], fleet_value=m[ARMS[1]],
                          fleet_minus_potential=m[ARMS[1]]-m[ARMS[0]]))
    paired = pd.DataFrame(pairs)
    stats = []
    for (year, mode), g in paired.groupby(["weather_year", "mode"], sort=True):
        a = g.fleet_minus_potential.to_numpy()
        stats.append(dict(weather_year=year, mode=mode, n_seeds=len(a),
                          mean=float(np.mean(a)), median=float(np.median(a)),
                          min=float(np.min(a)), max=float(np.max(a)),
                          q025=float(np.quantile(a, .025)),
                          q975=float(np.quantile(a, .975)),
                          positive_count=int((a > 0).sum()),
                          negative_count=int((a < 0).sum())))
    return paired, pd.DataFrame(stats)


def run(args):
    if not 1 <= args.seeds <= 100:
        raise ValueError("--seeds must be between 1 and 100")
    wind, _, wc = reaggregate_years(
        args.wind_h5, args.wind_sc, "wind", args.county_shares, args.wind_ref, years=YEARS)
    pv, _, pc = reaggregate_years(
        args.pv_h5, args.pv_sc, "pv", args.county_shares, args.pv_ref, years=YEARS)
    if not wc.equals(pc):
        raise ValueError("Original weather source clock mismatch")
    verify_official_file(Path(args.demand_h5))
    with h5py.File(args.demand_h5, "r") as f:
        base = f["2030"]
        check_fixed_cst_native_labels(base["datetime"][:])
        dc = pd.DatetimeIndex(pd.to_datetime(
            [v.decode() if isinstance(v, bytes) else str(v) for v in base["datetime"][:]],
            utc=True))
        if not wc.equals(dc):
            raise ValueError("Demand/resource clock disagreement")
        load = np.asarray(base[STATE][:], dtype=float)
    if len(load) != HOURS or not np.isfinite(load).all() or (load < 0).any():
        raise ValueError("Invalid hourly load")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, audits = [], []
    for year in YEARS:
        tech = {}
        for scheme in DESIGNS:
            w = modeled_hourly_cf(wind[(year, scheme, STATE)], HOUR)
            p = normalized_pv_ac_cf(modeled_hourly_cf(pv[(year, scheme, STATE)], HOUR))
            tech[scheme] = (w, p)
        for mode in PERMUTATIONS:
            for rep in range(args.seeds):
                seed = seed_for(year, mode, rep)
                idx = permutation_indices(wc, mode, seed)
                pot, fleet, normalization = build_permuted_controls(
                    *tech[POT], *tech[FLEET], idx)
                audits.append(dict(weather_year=year, mode=mode, replicate=rep, seed=seed,
                                   permutation_sha256=provenance_hash(idx),
                                   common_permutation=True,
                                   per_technology_annual_available_energy_matched=True,
                                   **normalization))
                for arm, (profile, ratio) in zip(ARMS, (pot, fleet)):
                    for duration in DURATIONS:
                        result = solve_zone(
                            load, profile, duration, renewable_peak_ratio=ratio,
                            battery_power_peak_ratio=POWER, roundtrip_efficiency=RTE,
                            renewable_unit_cost=5., firm_unit_cost=90.)
                        rows.append(dict(weather_year=year, state=STATE, mode=mode,
                                         replicate=rep, seed=seed, arm=arm,
                                         duration_h=duration, **result))
                pd.DataFrame(rows).to_csv(out/"idaho_chronology_seed_lp_checkpoint.csv",
                                          index=False)
                print("IDAHO_REPLICATION_BLOCK", year, mode, rep, flush=True)
    lp = pd.DataFrame(rows)
    expected = len(YEARS)*len(PERMUTATIONS)*args.seeds*len(ARMS)*len(DURATIONS)
    if len(lp) != expected:
        raise ValueError("Incomplete seeded LP sweep")
    paired, stats = summarize(lp)
    assert len(paired) == expected // 4
    lp.to_csv(out/"idaho_chronology_seed_lp.csv", index=False)
    pd.DataFrame(audits).to_csv(out/"idaho_chronology_seed_audit.csv", index=False)
    paired.to_csv(out/"idaho_chronology_seed_paired_effects.csv", index=False)
    stats.to_csv(out/"idaho_chronology_seed_stratum_summary.csv", index=False)
    manifest = dict(status="PASS_SOURCE_LP_PAIRED_SEED_SWEEP", n_seeds=args.seeds,
                    years=list(YEARS), modes=list(PERMUTATIONS), LPs=expected,
                    paired_effects=len(paired), independently_sampled_weather_years=3,
                    seed_quantiles_not_climate_confidence_intervals=True,
                    source_time_integration_not_independently_verified=True)
    (out/"idaho_chronology_seed_manifest.json").write_text(
        json.dumps(manifest, indent=2)+"\n")
    print("PASS_SOURCE_LP_PAIRED_SEED_SWEEP", expected, flush=True)
    print(stats.to_string(index=False), flush=True)


def main():
    p = argparse.ArgumentParser()
    for key in ("wind_h5", "pv_h5", "wind_sc", "pv_sc", "county_shares",
                "wind_ref", "pv_ref", "demand_h5"):
        p.add_argument("--"+key.replace("_", "-"), type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--seeds", type=int, default=20)
    run(p.parse_args())


if __name__ == "__main__":
    main()
