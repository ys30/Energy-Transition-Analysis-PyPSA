"""Predefined synthetic falsification checks; not Idaho source evidence."""
import numpy as np
import pytest
from energy_transition.paper_s_phase_vii_price_counterexample import (
    compare_fixed_profile,controlled_examples,
)


def test_flat_value_equal_optimum_and_energy_budget():
    r=controlled_examples()["flat_deficit_value"]
    assert r["greedy_value"]==pytest.approx(2.)
    assert r["optimal_value"]==pytest.approx(2.)
    assert r["improvement"]==pytest.approx(0.,abs=1e-8)
    assert r["greedy_discharge_mwh"]==pytest.approx(2.)
    assert r["optimal_discharge_mwh"]==pytest.approx(2.)


def test_time_varying_value_breaks_greedy_optimality():
    r=controlled_examples()["late_expensive_deficit"]
    assert r["greedy_value"]==pytest.approx(2.)
    assert r["optimal_value"]==pytest.approx(20.)
    assert r["improvement"]==pytest.approx(18.)
    assert r["greedy_discharge_hourly"]==pytest.approx([0.,2.,0.])
    assert r["optimal_discharge_hourly"]==pytest.approx([0.,0.,2.])
    assert r["terminal_soc_greedy"]==pytest.approx(0.)
    assert r["terminal_soc_optimal"]==pytest.approx(0.)


def test_roundtrip_efficiency_and_power_limits():
    # 2MWh source surplus gives 1.8MWh delivered with eta_c=eta_d=sqrt(.9).
    r=compare_fixed_profile([-2.,2.,2.],[0.,1.,10.],
                            power_mw=2.,duration_h=4,roundtrip_efficiency=.9)
    assert r["greedy_discharge_mwh"]==pytest.approx(1.8)
    assert r["optimal_discharge_mwh"]==pytest.approx(1.8)
    assert r["optimal_value"]==pytest.approx(18.)
    assert r["greedy_value"]==pytest.approx(1.8)


def test_invalid_and_unfair_terminal_comparisons_fail_closed():
    with pytest.raises(ValueError,match="Invalid"):
        compare_fixed_profile([-2.,2.],[0.])
    with pytest.raises(ValueError,match="Invalid"):
        compare_fixed_profile([-2.,2.],[0.,-1.])
    with pytest.raises(ValueError,match="terminal SOC"):
        compare_fixed_profile([-2.,0.],[0.,0.])
