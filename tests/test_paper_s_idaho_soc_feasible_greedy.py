"""Independent bounded-greedy chargeability regression checks."""
import numpy as np
import pytest
from energy_transition.paper_s_idaho_soc_feasible_greedy import (
    greedy_surplus_only,storage_greedy_features,
)


def test_roundtrip_soc_and_discharging_are_physically_bounded():
    n=np.array([-10.,-10.,5.,5.,5.,5.,-10.,5.])
    r=greedy_surplus_only(n,power_mw=3.,duration_h=4,roundtrip_efficiency=.9)
    assert r["storage_charge_mwh"]<=9.
    assert r["storage_discharge_mwh"]<=sum(np.maximum(n,0.))
    assert r["storage_max_soc_mwh"]<=12.+1e-10
    assert r["storage_terminal_soc_mwh"]>=-1e-10
    assert r["storage_discharge_mwh"]==pytest.approx(.9*r["storage_charge_mwh"]-np.sqrt(.9)*r["storage_terminal_soc_mwh"])
    assert r["storage_discharge_mwh"]<=sum(np.maximum(n,0.))
    assert r["charging_hours"]==3


def test_one_surplus_mwh_cannot_serve_two_events():
    # One charge opportunity of 10 MWh, separated two 10 MWh shortages.
    # With unit efficiency, only 10 MWh total discharge is possible.
    n=np.r_[-10.,10.,0.,10.]
    r=greedy_surplus_only(n,power_mw=10.,duration_h=4,roundtrip_efficiency=1.)
    assert r["storage_charge_mwh"]==pytest.approx(10.)
    assert r["storage_discharge_mwh"]==pytest.approx(10.)
    assert r["storage_terminal_soc_mwh"]==pytest.approx(0.)


def test_duration_controls_energy_capacity_not_power():
    n=np.r_[np.repeat(-12.,8),np.repeat(10.,8)]
    a=greedy_surplus_only(n,power_mw=3.,duration_h=4,roundtrip_efficiency=1.)
    b=greedy_surplus_only(n,power_mw=3.,duration_h=8,roundtrip_efficiency=1.)
    assert a["storage_power_mw"]==b["storage_power_mw"]==3.
    assert a["storage_capacity_mwh"]==12.
    assert b["storage_capacity_mwh"]==24.
    assert b["storage_discharge_mwh"]>a["storage_discharge_mwh"]
    f=storage_greedy_features(n,3.,1.)
    assert f["greedy_8minus4_discharge_mwh"]==pytest.approx(
        b["storage_discharge_mwh"]-a["storage_discharge_mwh"])


def test_terminal_soc_exposed_not_falsely_cyclic():
    r=greedy_surplus_only([-5.,-5.],power_mw=5.,duration_h=4,roundtrip_efficiency=1.)
    assert r["storage_terminal_soc_mwh"]==pytest.approx(10.)
    assert r["storage_discharge_mwh"]==0.


def test_greedy_invalid_inputs_are_rejected():
    with pytest.raises(ValueError,match="Invalid"):
        greedy_surplus_only([float("nan")],power_mw=5.,duration_h=4)
    with pytest.raises(ValueError,match="Invalid"):
        greedy_surplus_only([-5.],power_mw=-1.,duration_h=4)
    with pytest.raises(ValueError,match="Invalid"):
        greedy_surplus_only([-5.],power_mw=1.,duration_h=8,roundtrip_efficiency=0.)
