"""Reviewer Cc.1: annual-energy scaling and identity controls (not empirical values)."""
import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_equal_annual_energy_360lp import (
    HOURS, ARMS, R, energy_equalize, paired_summarize
)


def test_energy_scaling_exact_and_shape_invariant():
    t=np.arange(HOURS)
    potential=0.3+0.07*np.sin(t/63.)
    fleet=0.25+0.09*np.sin(t/77.)
    factor=energy_equalize(potential,fleet)
    assert factor>0
    assert np.isclose(np.sum(R*potential),np.sum(R*factor*fleet),rtol=1e-13)
    # The relative EIA profile and its relative chronology are retained.
    assert np.isclose((factor*fleet)[12]/(factor*fleet)[0],fleet[12]/fleet[0])
    # Do not clip the normalized availability to CF=1, which changes its energy.
    assert np.max(factor*fleet)>0


@pytest.mark.parametrize("bad",["nan","shape","zero","negative","above_one"])
def test_invalid_source_rejected(bad):
    p=np.ones(HOURS)*.2
    e=np.ones(HOURS)*.3
    if bad=="nan":e[0]=np.nan
    elif bad=="shape":e=e[:-1]
    elif bad=="zero":e[:]=0
    elif bad=="negative":e[0]=-.1
    elif bad=="above_one":e[0]=1.01
    with pytest.raises(ValueError):
        energy_equalize(p,e)


def test_counterfactual_accounting_identity_for_each_pair():
    # Synthetic solver summaries exercise identities, not experimental findings.
    rows=[]
    for year in (2007,2008):
        for arm in ARMS:
            val={"potential":3.,"fleet":5.,"fleet_equal_energy":4.}[arm]+.1*(year-2007)
            for duration in (4,8):
                ob=100000. if duration==4 else 100000.-val*4000.
                rows.append(dict(weather_year=year,state="ID",arm=arm,
                    duration_h=duration,solver_status="optimal",
                    max_equality_residual_mwh=0.,
                    objective_illustrative_variable_usd=ob,
                    storage_capacity_mwh=4 if duration==4 else 8))
    _,p=paired_summarize(pd.DataFrame(rows))
    assert len(p)==2
    assert np.allclose(p.total_fleet_minus_potential,2.)
    assert np.allclose(p.shape_effect_equal_energy,1.)
    assert np.allclose(p.energy_level_effect,1.)
    assert np.max(np.abs(p.exact_decomposition_residual))==0.
