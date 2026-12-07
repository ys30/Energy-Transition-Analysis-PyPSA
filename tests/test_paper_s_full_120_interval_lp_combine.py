"""Offline, complete six-shard reconciliation tests without GitHub downloads."""
import pandas as pd
import pytest

from energy_transition.paper_s_full_120_interval_lp_combine import combine
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for


def make_fixture(root):
    for year in YEARS:
        for mode in PERMUTATIONS:
            cases=[];pairs=[]
            for rep in range(20):
                key=dict(weather_year=year,mode=mode,replicate=rep,
                         seed=seed_for(year,mode,rep))
                baseline_values={"potential":2.,"fleet_both_tech_equal_energy":2.1}
                # Reproduce both preserved and reversed signs as test fixtures.
                delta=-.2 if (year==2012 and mode=="week_blocks" and rep==0) else .02
                alternative_values={"potential":2., "fleet_both_tech_equal_energy":2.1+delta}
                for arm in baseline_values:
                    for dur in (4,8):
                        cap=float(dur*25)
                        base=10_000_000. if dur==4 else (
                            10_000_000.-1000*100*baseline_values[arm])
                        alt=10_000_000. if dur==4 else (
                            10_000_000.-1000*100*alternative_values[arm])
                        cases.append({**key,"arm":arm,"duration_h":dur,
                            "storage_capacity_mwh":cap,
                            "baseline_objective_usd":base,
                            "assumed_interval_objective_usd":alt})
                b=baseline_values["fleet_both_tech_equal_energy"]-baseline_values["potential"]
                a=alternative_values["fleet_both_tech_equal_energy"]-alternative_values["potential"]
                pairs.append({**key,"baseline_fleet_minus_potential":b,
                    "assumed_interval_fleet_minus_potential":a,
                    "alternative_minus_baseline_fleet_advantage":a-b,
                    "baseline_positive":b>0,"alternative_positive":a>0,
                    "sign_preserved":(b>0)==(a>0)})
            shard=root/f"{year}-{mode}"
            shard.mkdir(parents=True,exist_ok=True)
            pd.DataFrame(cases).to_csv(shard/f"phase_xi_lp_cases_{year}_{mode}.csv",index=False)
            pd.DataFrame(pairs).to_csv(shard/f"phase_xi_paired_{year}_{mode}.csv",index=False)


def test_complete_six_strata_reconcile_and_one_flip(tmp_path):
    root=tmp_path/"shards";make_fixture(root)
    cases,stats,meta=combine(root,tmp_path/"out")
    assert len(cases)==120 and len(stats)==6
    assert meta["sign_retention_count"]==119
    assert meta["sign_flip_count"]==1
    assert meta["alternative_120_pair_values_independently_recomputed"] is True
    assert meta["sign_flags_and_changes_recomputed_from_lp_objectives"] is True
    assert meta["maximum_abs_frozen_baseline_discrepancy"]<1e-8


def test_tampered_alternative_pair_rejected(tmp_path):
    root=tmp_path/"shards";make_fixture(root)
    p=root/"2010-week_blocks"/"phase_xi_paired_2010_week_blocks.csv"
    df=pd.read_csv(p)
    df.loc[0,"assumed_interval_fleet_minus_potential"]+=0.05
    df.to_csv(p,index=False)
    with pytest.raises(ValueError,match="Alternative pair disagree"):
        combine(root,tmp_path/"out")


def test_missing_shard_rejected(tmp_path):
    root=tmp_path/"shards";make_fixture(root)
    p=root/"2010-week_blocks"/"phase_xi_paired_2010_week_blocks.csv"
    p.unlink()
    with pytest.raises(ValueError,match="exactly six"):
        combine(root,tmp_path/"out")
