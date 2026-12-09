import numpy as np
import pytest
from energy_transition.paper_t_t3_t4_diagnostics import N,compute_pair

def reference():
    i=np.arange(N,dtype=float)
    return 2000+150*np.sin(i*2*np.pi/24)+80*np.sin(i*2*np.pi/167)

def test_month_lag_detection():
    ref=reference()
    a=np.empty(N)
    a[:2]=ref[:2]
    a[2:]=ref[:-2]
    months=np.repeat(np.arange(1,13),730)
    x,table=compute_pair(a,ref,"AZ",2030,months)
    assert len(table)==12
    assert all(r["monthly_best_lag_h"]==2 for r in table)  # injected +2 is recovered in all months\n    assert not any(r["agrees_with_global"] for r in table)  # source hypothesis for AZ is -2
    assert x["total_common_hours"]==8736

def test_reject_invalid_pair():
    with pytest.raises(ValueError,match="finite"):
        compute_pair(np.ones(20),np.ones(N),"AZ",2030,np.ones(N))
