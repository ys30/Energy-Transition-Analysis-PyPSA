"""Synthetic 480-row contract checks; does not pretend to be source evidence."""
import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_480lp_dispatch_diagnostics import analyze


def fixture():
    lp=[]
    pairs=[]
    for year in (2010,2011,2012):
        for mode in ("week_blocks","month_stratified_days"):
            for rep in range(20):
                key=dict(weather_year=year,mode=mode,replicate=rep,seed=20261205+rep*1000)
                values={}
                for arm in ("potential","fleet_both_tech_equal_energy"):
                    vals={}
                    for duration in (4,8):
                        firm=50.-duration-(1. if arm.startswith("fleet") else 0.)
                        unused=10.
                        direct=60.
                        charge=30.
                        discharge=100.-direct-firm
                        available=direct+charge+unused
                        objective=1000.-duration*(2. if arm.startswith("fleet") else 1.)
                        vals[duration]=objective
                        lp.append({**key,"arm":arm,"duration_h":duration,
                            "solver_status":"optimal","max_equality_residual_mwh":0.,
                            "firm_generation_mwh":firm,"unused_renewable_mwh":unused,
                            "renewable_direct_mwh":direct,"storage_charge_input_mwh":charge,
                            "storage_discharge_to_load_mwh":discharge,
                            "renewable_available_mwh":available,"demand_mwh":100.,
                            "storage_capacity_mwh":duration*10.,"objective_illustrative_variable_usd":objective})
                    values[arm]=(vals[4]-vals[8])/40000.
                pairs.append({**key,"fleet_minus_potential":values["fleet_both_tech_equal_energy"]-values["potential"]})
    return pd.DataFrame(lp),pd.DataFrame(pairs)


def test_all_120_pairs_and_six_strata_reconcile():
    lp,paired=fixture()
    detail,stats=analyze(lp,paired)
    assert len(detail)==120 and len(stats)==6
    assert (stats.n_pairs==20).all()
    assert np.allclose(detail.fleet_minus_potential,0.0001)


def test_reject_corrupt_value_and_missing_duration():
    lp,paired=fixture()
    with pytest.raises(ValueError,match="do not reproduce"):
        bad=paired.copy()
        bad.loc[0,"fleet_minus_potential"]+=1.
        analyze(lp,bad)
    with pytest.raises(ValueError,match="precisely"):
        analyze(lp.iloc[:-1],paired)


def test_reject_unbalanced_dispatch():
    lp,paired=fixture()
    lp.loc[0,"unused_renewable_mwh"]+=1.
    with pytest.raises(ValueError,match="mass balance"):
        analyze(lp,paired)
