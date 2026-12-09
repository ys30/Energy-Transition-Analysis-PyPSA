import numpy as np
from energy_transition.paper_t_t2_idaho_bootstrap import N,bootstrap,fit_two

def test_bootstrap_exact_two_lag_mixture():
    h=np.arange(N,dtype=float)
    src=2000+130*np.sin(h*2*np.pi/24)+65*np.sin(h*2*np.pi/139)+.002*h
    dst=src.copy()
    dst[4:]=.8*src[2:-2]+.2*src[1:-3]
    a=bootstrap(dst,src,block_hours=24,n_boot=50)
    assert abs(a["two_lag_w_point"]-.8)<1e-6
    assert a["two_lag_w_ci_95"][0]<=.8<=a["two_lag_w_ci_95"][1]
    assert abs(sum(a["four_lag_point"])-1)<1e-6
    assert a["weight_is_geographic_share"] is False
