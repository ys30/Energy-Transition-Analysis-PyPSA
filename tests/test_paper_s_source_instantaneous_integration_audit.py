"""Hour-ending input mismatch sensitivity tests (no empirical admission)."""
import numpy as np
import pytest
from energy_transition.paper_s_source_instantaneous_integration_audit import integration_sensitivity


def test_exact_trapezoid_without_cyclic_first_hour():
    r=integration_sensitivity([0.,2.,4.,6.,8.],[3.]*5,block_hours=2)
    # Ending-hour point values: 2,4,6,8 => 20
    # Trapezoids: 1,3,5,7 => 16
    assert r["point_hold_total_mwh"]==pytest.approx(20.)
    assert r["hypothetical_linear_total_mwh"]==pytest.approx(16.)
    assert r["hypothetical_linear_minus_point_total_mwh"]==pytest.approx(-4.)
    assert r["n_synthetic_24h_block_boundaries"]==2
    assert r["n_within_block_transitions"]==2
    assert r["point_hour_zero_excluded"] is True
    assert r["linear_interpolation_is_physical_hour_energy_verified"] is False


def test_constant_source_has_no_artificial_difference():
    r=integration_sensitivity([5.]*48,[7.]*48)
    assert r["total_abs_hourly_difference_mwh"]==0.
    assert r["opposite_deficit_sign_hours"]==0
    assert r["n_synthetic_24h_block_boundaries"]==1


def test_permutation_block_boundary_explicitly_separated():
    a=np.r_[np.zeros(24),np.full(24,10.)]
    r=integration_sensitivity(a,np.full(48,5.))
    assert r["n_synthetic_24h_block_boundaries"]==1
    assert r["within_block_linear_minus_point_total_mwh"]==pytest.approx(0.)
    assert r["boundary_linear_minus_point_total_mwh"]==pytest.approx(-5.)
    assert r["deficit_energy_difference_linear_minus_point_mwh"]==pytest.approx(0.)
    assert r["opposite_deficit_sign_hours"]==0


def test_invalid_arrays_rejected():
    with pytest.raises(ValueError,match="Invalid"):
        integration_sensitivity([0.,1.],[1.,2.])
    with pytest.raises(ValueError,match="Invalid"):
        integration_sensitivity([0.,-1.,1.],[1.,1.,1.])
    with pytest.raises(ValueError,match="Invalid"):
        integration_sensitivity([0.,float("nan"),1.],[1.,1.,1.])
