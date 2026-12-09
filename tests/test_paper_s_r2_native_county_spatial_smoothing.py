"""Input-only source-hour smoothing diagnostics: synthetic falsification tests."""
import numpy as np
import pytest
from scripts.paper_s_r2_native_county_spatial_smoothing import spectral_power,N

def test_fft_3_7_day_band_versus_daily_wave():
    hours=np.arange(N)
    slow=np.sin(2*np.pi*hours/120.0)
    fast=np.sin(2*np.pi*hours/24.0)
    total,band,bins=spectral_power(slow)
    assert bins>0 and abs(total-.5)<.01
    assert band/total>.95
    total2,band2,_=spectral_power(fast)
    assert abs(total2-.5)<1e-10 and band2/total2<1e-10

def test_parseval_and_jensen_county_smoothing_nontrivial():
    h=np.arange(N)
    x=np.sin(2*np.pi*h/120)
    # County #2 anticorrelated with #1, so equal-weight aggregation cancels.
    county=np.column_stack([.5+.3*x,.5-.3*x])
    w=np.array([.5,.5])
    aggregate=county@w
    variance=float(w@county.var(axis=0))
    assert variance>0
    assert np.var(aggregate)<1e-20
    assert 1-np.var(aggregate)/variance>.999999
    t,p,_=spectral_power(county[:,0])
    assert t>0 and p>0

def test_bad_hour_count_and_nonfinite_rejected():
    with pytest.raises(ValueError):
        spectral_power(np.ones(8759))
    bad=np.zeros(N)
    bad[10]=np.nan
    with pytest.raises(ValueError):
        spectral_power(bad)

def test_zero_variance_is_zero_spectral_energy():
    variance,energy,bins=spectral_power(np.ones(N)*.234)
    assert variance<1e-20 and energy<1e-20 and bins>0
