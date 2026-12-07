"""Fail closed before solving additional exploratory source LPs."""
import numpy as np
import pandas as pd
import pytest

from energy_transition.paper_s_six_stratum_interval_lp import KEYS
from energy_transition.paper_s_four_case_interval_assumption_lp import assumed_within_block_interval_energy
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS


def test_six_strata_deterministic_seed_zero_and_24_cases():
    identities={(y,m,seed_for(y,m,0)) for y in YEARS for m in PERMUTATIONS}
    assert len(identities)==6
    assert len(KEYS)==6
    assert {(y,m) for y,m,_ in identities}=={(y,m) for y in YEARS for m in PERMUTATIONS}


def test_interpolation_preserves_24h_permutation_joins():
    a=np.tile(np.linspace(0.,10.,24),365)
    a[24::24]=100.
    b=assumed_within_block_interval_energy(a)
    assert len(b)==8760
    assert np.array_equal(a[::24],b[::24])
    assert np.max(np.abs(b-a))>0.
    assert np.isfinite(b).all() and np.min(b)>=0.


def test_reject_mismatched_hourly_units():
    with pytest.raises(ValueError,match="Invalid"):
        assumed_within_block_interval_energy(np.r_[np.zeros(8759),float("nan")])
