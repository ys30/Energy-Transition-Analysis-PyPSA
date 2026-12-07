"""Regression tests for non-physical point-to-interval battery sensitivity."""
import numpy as np
import pytest
from energy_transition.paper_s_four_case_interval_assumption_lp import (
    assumed_within_block_interval_energy,
)


def test_trapezoid_only_within_original_permuted_24h_blocks():
    x=np.r_[np.arange(24,dtype=float),np.arange(50,74,dtype=float)]
    y=assumed_within_block_interval_energy(x)
    assert len(y)==48
    assert y[0]==0.
    assert y[1]==pytest.approx(.5)
    assert y[23]==pytest.approx(22.5)
    # No interpolation across an artificially joined source day.
    assert y[24]==50.
    assert y[25]==pytest.approx(50.5)
    assert y[-1]==pytest.approx(72.5)


def test_constant_profile_is_unchanged():
    x=np.ones(8760)*4.
    y=assumed_within_block_interval_energy(x)
    assert np.array_equal(x,y)


@pytest.mark.parametrize("bad",[
    [-1.,0.,0.,0.], [0.,1.,float("nan"),2.],
    [0.,1.,2.,3.,4.],
])
def test_invalid_source_profiles_fail(bad):
    with pytest.raises(ValueError,match="Invalid"):
        assumed_within_block_interval_energy(bad,block_hours=2)
