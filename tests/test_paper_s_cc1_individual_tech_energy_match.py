"""Fail closed independently matched annual wind and PV source-energy tests."""
import numpy as np
import pytest
from energy_transition.paper_s_cc1_individual_tech_energy_match_120lp import (
    HOURS, R, ALPHA, individually_equalized_supply
)

def test_exact_per_technology_annual_energies_and_power_identity():
    t=np.arange(HOURS)
    pw=.25+.05*np.sin(t/49.)
    pp=.28+.07*np.cos(t/51.)
    fw=.32+.08*np.sin(t/71.)
    fp=.38+.03*np.cos(t/63.)
    cf,ratio,sw,sp,norm=individually_equalized_supply(pw,pp,fw,fp)
    assert len(cf)==HOURS and np.all(cf>=0) and np.all(cf<=1)
    assert np.isclose(sw*fw.sum(),pw.sum(),rtol=1e-13)
    assert np.isclose(sp*fp.sum(),pp.sum(),rtol=1e-13)
    np.testing.assert_allclose(ratio*cf,R*(ALPHA*sw*fw+(1-ALPHA)*sp*fp),atol=1e-13)
    assert np.isclose((ratio*cf).sum(),(R*(ALPHA*pw+(1-ALPHA)*pp)).sum())

def test_solver_normalizer_avoids_clipping_without_dropping_power():
    pw=np.ones(HOURS)*.98
    pp=np.ones(HOURS)*.91
    fw=np.ones(HOURS)*.15
    fp=np.ones(HOURS)*.25
    cf,ratio,sw,sp,norm=individually_equalized_supply(pw,pp,fw,fp)
    assert norm>=1 and np.max(cf)<=1
    assert np.isclose(ratio*cf[0],R*(ALPHA*.98+(1-ALPHA)*.91))

@pytest.mark.parametrize("bad",["missing","nan","negative","zero"])
def test_reject_invalid_series(bad):
    a=np.ones(HOURS)*.25
    b=a.copy()
    if bad=="missing":b=b[:-1]
    if bad=="nan":b[10]=np.nan
    if bad=="negative":b[10]=-.1
    if bad=="zero":b[:]=0.
    with pytest.raises(ValueError):
        individually_equalized_supply(a,a,b,a)
