"""Check unique join, per-arm discrepancies and no false equivalence."""
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_soc_lp_individual_audit import audit


def make_data():
    lp=[];paired=[]
    for year in (2010,2011,2012):
        for mode in ("week_blocks","month_stratified_days"):
            for rep in range(20):
                key=dict(weather_year=year,mode=mode,replicate=rep,seed=20000+rep)
                row=dict(key)
                for arm in ("potential","fleet_both_tech_equal_energy"):
                    for duration in (4,8):
                        charge=20.+duration
                        discharge=18.+duration
                        row[f"greedy_{duration}h_storage_charge_mwh__{arm}"]=charge+2
                        row[f"greedy_{duration}h_storage_discharge_mwh__{arm}"]=discharge+1
                        row[f"greedy_{duration}h_storage_terminal_soc_mwh__{arm}"]=0.
                        lp.append({**key,"arm":arm,"duration_h":duration,
                            "solver_status":"optimal","storage_charge_input_mwh":charge,
                            "storage_discharge_to_load_mwh":discharge,
                            "storage_terminal_soc_mwh":0.,
                            "firm_generation_mwh":100.,"objective_illustrative_variable_usd":1000.})
                paired.append(row)
    return pd.DataFrame(lp),pd.DataFrame(paired)


def test_all_480_individual_differences_measured_not_assumed_zero():
    lp,greedy=make_data()
    detail,summary=audit(lp,greedy)
    assert len(detail)==480 and len(summary)==6
    assert set(summary.n_lp_arm_duration)=={80}
    assert set(summary.max_abs_discharge_difference_mwh)=={1.}
    assert set(summary.max_abs_charge_difference_mwh)=={2.}
    assert set(summary.number_discharge_differences_gt_1e_5)=={80}


def test_audit_fail_closed_missing_keys():
    lp,greedy=make_data()
    with pytest.raises(ValueError,match="Invalid frozen LP"):
        audit(lp.iloc[:-1],greedy)
    with pytest.raises(ValueError,match="Invalid greedy paired"):
        audit(lp,greedy.iloc[:-1])


def test_strict_frozen_agreement_gate_rejects_mismatch_and_accepts_noise():
    lp,greedy=make_data()
    # Existing synthetic fixture deliberately differs by 1-2 MWh;
    # strict mode must reject it instead of silently reporting mismatch.
    with pytest.raises(ValueError,match="Frozen agreement drift"):
        audit(lp,greedy,require_frozen_agreement=True)
    for arm in ("potential","fleet_both_tech_equal_energy"):
        for dur in (4,8):
            greedy[f"greedy_{dur}h_storage_discharge_mwh__{arm}"]=18.+dur+1e-7
            greedy[f"greedy_{dur}h_storage_charge_mwh__{arm}"]=20.+dur-1e-7
    detail,stats=audit(lp,greedy,require_frozen_agreement=True)
    assert len(detail)==480 and len(stats)==6
    assert stats.max_abs_discharge_difference_mwh.max()<1e-5
