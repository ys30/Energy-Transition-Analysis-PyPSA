import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_hourly_trace_audit import forward_trace, compare_hourly

def make_frozen_trace():
    net=np.array([-3.,-3.,2.,2.,1.,0.])
    greedy=forward_trace(net,2.,4,1.)
    lp=greedy.copy()
    annual={"storage_charge_input_mwh":float(lp.storage_charge_input_mwh.sum()),
            "storage_discharge_to_load_mwh":float(lp.storage_discharge_to_load_mwh.sum()),
            "firm_generation_mwh":0.,
            "objective_illustrative_variable_usd":10.,
            "storage_terminal_soc_mwh":float(lp.soc_end_mwh.iloc[-1])}
    return lp,greedy,annual

def test_identical_hourly_trace_passes():
    lp,gr,annual=make_frozen_trace()
    differences,metrics=compare_hourly(lp,gr,annual,annual,n_hours=6)
    assert len(differences)==6
    assert metrics["max_abs_hourly_soc_end_mwh"]==0.
    assert metrics["hours_different_storage_discharge_to_load_mwh"]==0

def test_equal_annual_energy_can_hide_mismatched_hours():
    lp,gr,annual=make_frozen_trace()
    gr=gr.copy()
    # Move 1 MWh from the first discharge hour to the second, with
    # an adjusted SOC trajectory while preserving annual totals/terminal SOC.
    gr.loc[2,"storage_discharge_to_load_mwh"]-=1
    gr.loc[4,"storage_discharge_to_load_mwh"]+=1
    gr.loc[2:3,"soc_end_mwh"]+=1
    differences,metrics=compare_hourly(lp,gr,annual,annual,n_hours=6)
    assert metrics["hours_different_storage_discharge_to_load_mwh"]==2
    assert metrics["sum_abs_hourly_storage_discharge_to_load_mwh"]==pytest.approx(2.)
    assert metrics["greedy_minus_lp_annual_storage_discharge_to_load_mwh"]==pytest.approx(0.)

def test_frozen_annual_mismatch_rejected():
    lp,gr,annual=make_frozen_trace()
    bad=dict(annual,objective_illustrative_variable_usd=11.)
    with pytest.raises(ValueError,match="Frozen annual mismatch"):
        compare_hourly(lp,gr,annual,bad,n_hours=6)
    with pytest.raises(ValueError,match="Hour identity mismatch"):
        compare_hourly(lp,gr.assign(local_hour_id=0),annual,annual,n_hours=6)
    with pytest.raises(ValueError,match="Wrong hourly trace length"):
        compare_hourly(lp,gr.iloc[:-1],annual,annual,n_hours=6)

def test_forward_trace_energy_and_no_reuse():
    g=forward_trace([-5.,2.,2.,2.],2.,4,1.)
    assert g.storage_charge_input_mwh.sum()==pytest.approx(2.)
    assert g.storage_discharge_to_load_mwh.sum()==pytest.approx(2.)
    assert g.soc_end_mwh.iloc[-1]==pytest.approx(0.)
