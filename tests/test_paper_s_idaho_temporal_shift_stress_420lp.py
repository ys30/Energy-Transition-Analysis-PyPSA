"""Fail-closed controls for the Idaho nonwrapping alignment sensitivity."""
import numpy as np
import pytest
from energy_transition.paper_s_idaho_temporal_shift_stress_420lp import (
    HOURS, BEGIN, END, COMMON_HOURS, OFFSETS, DESIGNS,
    aligned_windows, evaluate_cases
)


def test_same_load_clock_no_annual_wrap():
    a=np.arange(HOURS,dtype=float)
    d=a+100
    w=a / (HOURS + 1)
    pv=w / 2
    for offset in OFFSETS:
        ld,cf=aligned_windows(d,w,pv,offset)
        assert len(ld)==len(cf)==COMMON_HOURS==8754
        np.testing.assert_array_equal(ld,d[BEGIN:END])
        expected=0.5*w[BEGIN+offset:END+offset]+0.5*pv[BEGIN+offset:END+offset]
        np.testing.assert_allclose(cf,expected,rtol=0,atol=0)
        assert cf[0]>=0 and cf[-1]<=1


def test_both_potential_and_eia_shift_identically():
    t=np.arange(HOURS,dtype=float)
    d=100+t/100.
    w=np.sin(t/8.)**2
    pv=np.cos(t/12.)**2
    for shift in OFFSETS:
        assert np.array_equal(
            aligned_windows(d,w,pv,shift)[0],
            aligned_windows(d,pv,w,shift)[0])


@pytest.mark.parametrize("shift",[-4,4,1.2,"-1"])
def test_unsupported_shift_rejected(shift):
    with pytest.raises(ValueError):
        aligned_windows(np.ones(HOURS),np.ones(HOURS),np.ones(HOURS),shift)


def test_missing_hours_and_invalid_cf_fail_closed():
    a=np.ones(HOURS)
    with pytest.raises(ValueError):
        aligned_windows(a[:-1],a,a,0)
    bad=a.copy()
    bad[42]=np.nan
    with pytest.raises(ValueError):
        aligned_windows(a,bad,a,0)


def test_paired_summary_uses_within_year_differences_not_difference_of_medians():
    # Only the pattern and numerical gates are mocked, not claimed as real LP output.
    rows=[]
    for year in (2007,2008):
        for shift in OFFSETS:
            for scheme in DESIGNS:
                for duration in (4,8):
                    factor=1 if scheme==DESIGNS[0] else (0.9 if year==2008 and shift==2 else 1.1)
                    obj=1000-(10 if duration==8 else 0)*factor
                    rows.append(dict(weather_year=year,shift_h=shift,
                        county_weight_scheme=scheme,duration_h=duration,
                        solver_status="optimal",max_equality_residual_mwh=0.,
                        common_h=COMMON_HOURS,state="ID",
                        objective_illustrative_variable_usd=obj,
                        storage_capacity_mwh=(4 if duration==4 else 8)))
    _,val,geo=evaluate_cases(rows)
    assert len(val)==len(OFFSETS)*2*2
    assert len(geo)==len(OFFSETS)*2
    assert geo.loc[(geo.weather_year==2008)&(geo.shift_h==2),
                  "rank_reversal_against_zero_shift"].iloc[0]
    assert not geo.loc[(geo.weather_year==2007)&(geo.shift_h==2),
                      "rank_reversal_against_zero_shift"].iloc[0]
    assert geo.loc[geo.shift_h==0,"rank_reversal_against_zero_shift"].sum()==0
