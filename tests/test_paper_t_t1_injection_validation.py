"""Zero-download regression tests. Synthetic fixtures are never empirical results."""
import numpy as np
import pytest
from energy_transition.paper_t_t1_injection_validation import (
 N,INTERIOR,inject,inject_mixture,scan,recover_mixture,experiment
)

def signal():
    x=np.arange(N,dtype=float)
    return 1200 + 75*np.sin(2*np.pi*x/24) + 37*np.sin(2*np.pi*x/168) + .005*x

@pytest.mark.parametrize("lag",[-3,-2,0,2,3])
def test_nonwrapping_exact_recovery(lag):
    base=signal()
    result=scan(base,inject(base,lag))
    assert result["best_lag_h"]==lag
    assert result["best_mae_mw"]<1e-9
    assert result["n_common"]==N-24

def test_mixture_weight_conditional():
    base=signal()
    target=inject_mixture(base)
    fit=recover_mixture(base,target)
    assert abs(fit["estimated_first_weight"]-.65)<1e-9
    assert fit["mae_mw"]<1e-9
    assert fit["lag_pair_discovered_independently"] is False

def test_reject_bad_source():
    with pytest.raises(ValueError,match="8760"):
        inject(np.ones(20),2)
    with pytest.raises(ValueError,match="incomplete"):
        scan(signal(),np.full(N,np.nan))

def test_injected_experiment_fixture_only():
    rows=experiment(signal(),"SYNTHETIC")
    assert len(rows)==18
    assert all(r["n_common"]==N-24 for r in rows)
    exact=[r for r in rows if r["noise_pct"]==0]
    assert all(r["recovered"] for r in exact)
