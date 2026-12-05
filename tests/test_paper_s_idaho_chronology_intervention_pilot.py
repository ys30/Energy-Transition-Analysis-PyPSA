"""Synthetic-only checks of auditable chronology intervention, no LP outputs."""
import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_chronology_intervention_pilot import (
    HOURS, R, PERMUTATIONS, permutation_indices, provenance_hash,
    build_permuted_controls,
)

CLOCK=pd.date_range("2011-01-01",periods=HOURS,freq="h")


@pytest.mark.parametrize("mode",PERMUTATIONS)
def test_bijective_day_blocks_and_deterministic(mode):
    a=permutation_indices(CLOCK,mode,20261205)
    b=permutation_indices(CLOCK,mode,20261205)
    assert np.array_equal(a,b)
    assert len(np.unique(a))==HOURS
    assert provenance_hash(a)==provenance_hash(b)
    assert len(provenance_hash(a))==64
    # Every changed block remains a whole day with original intra-day ordering.
    for j in range(0,HOURS,24):
        np.testing.assert_array_equal(a[j:j+24],a[j]+np.arange(24))
    if mode=="week_blocks":
        np.testing.assert_array_equal(a[-24:],np.arange(HOURS-24,HOURS))
        for i in range(52):
            np.testing.assert_array_equal(a[168*i:168*(i+1)],
                a[168*i]+np.arange(168))
    else:
        assert np.array_equal(
            CLOCK[a[::24]].month.to_numpy(),CLOCK[::24].month.to_numpy())


def test_independent_wind_pv_energy_exactly_preserved_under_permutation():
    t=np.arange(HOURS)
    pw=.25+.05*np.sin(t/49.)
    pp=.30+.06*np.cos(t/33.)
    fw=.31+.04*np.sin(t/79.)
    fp=.36+.05*np.cos(t/66.)
    idx=permutation_indices(CLOCK,"month_stratified_days",99)
    pot,fleet,audit=build_permuted_controls(pw,pp,fw,fp,idx)
    assert np.isclose((pot[0]*pot[1]).sum(),(fleet[0]*fleet[1]).sum(),
                      rtol=1e-12)
    assert audit["wind_capacity_multiplier"]>0
    assert audit["pv_capacity_multiplier"]>0


def test_invalid_calendar_and_invalid_indices_rejected():
    with pytest.raises(ValueError):
        permutation_indices(CLOCK[:-24],"week_blocks",1)
    ones=np.ones(HOURS)*.3
    bad=np.arange(HOURS)
    bad[-1]=bad[0]
    with pytest.raises(ValueError):
        build_permuted_controls(ones,ones,ones,ones,bad)
