"""Synthetic-only checks of auditable chronology intervention, no LP outputs."""
import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_chronology_intervention_pilot import (
    HOURS, R, PERMUTATIONS, permutation_indices, provenance_hash,
    build_permuted_controls,
)

CLOCK=pd.date_range("2011-01-01",periods=HOURS,freq="h")


@pytest.mark.parametrize("mode",PERMUTATIONS)
def test_bijective_day_blocks_and_deterministic(mode):
    a=permutation_indices(CLOCK,mode,20261205)
    b=permutation_indices(CLOCK,mode,20261205)
    assert np.array_equal(a,b)
    assert len(np.unique(a))==HOURS
    assert provenance_hash(a)==provenance_hash(b)
    assert len(provenance_hash(a))==64
    # Every changed block remains a whole day with original intra-day ordering.
    for j in range(0,HOURS,24):
        np.testing.assert_array_equal(a[j:j+24],a[j]+np.arange(24))
    if mode=="week_blocks":
        np.testing.assert_array_equal(a[-24:],np.arange(HOURS-24,HOURS))
        for i in range(52):
            np.testing.assert_array_equal(a[168*i:168*(i+1)],
                a[168*i]+np.arange(168))
    else:
        assert np.array_equal(
            CLOCK[a[::24]].month.to_numpy(),CLOCK[::24].month.to_numpy())


def test_independent_wind_pv_energy_exactly_preserved_under_permutation():
    t=np.arange(HOURS)
    pw=.25+.05*np.sin(t/49.)
    pp=.30+.06*np.cos(t/33.)
    fw=.31+.04*np.sin(t/79.)
    fp=.36+.05*np.cos(t/66.)
    idx=permutation_indices(CLOCK,"month_stratified_days",99)
    pot,fleet,audit=build_permuted_controls(pw,pp,fw,fp,idx)
    assert np.isclose((pot[0]*pot[1]).sum(),(fleet[0]*fleet[1]).sum(),
                      rtol=1e-12)
    assert audit["wind_capacity_multiplier"]>0
    assert audit["pv_capacity_multiplier"]>0


def test_invalid_calendar_and_invalid_indices_rejected():
    with pytest.raises(ValueError):
        permutation_indices(CLOCK[:-24],"week_blocks",1)
    ones=np.ones(HOURS)*.3
    bad=np.arange(HOURS)
    bad[-1]=bad[0]
    with pytest.raises(ValueError):
        build_permuted_controls(ones,ones,ones,ones,bad)


@pytest.mark.parametrize("mode",PERMUTATIONS)
def test_native_nonmidnight_clock_anchored_24h_blocks(mode):
    # The real joined source can begin at a non-midnight UTC hour; original
    # synthetic test used midnight and missed the previous CI failure.
    clock=pd.date_range("2012-01-01 07:00:00+00:00",periods=HOURS,freq="h")
    idx=permutation_indices(clock,mode,20261205)
    assert len(np.unique(idx))==HOURS
    for j in range(0,HOURS,24):
        np.testing.assert_array_equal(idx[j:j+24],idx[j]+np.arange(24))
    if mode=="month_stratified_days":
        assert np.array_equal(clock[idx[::24]].month.to_numpy(),
                              clock[::24].month.to_numpy())


def test_reject_noncontiguous_hour_even_if_8760_timestamps():
    clock=pd.date_range("2012-01-01 07:00:00+00:00",periods=HOURS,freq="h")
    bad=clock.copy().to_numpy()
    # 30-minute offset keeps the clock sorted and nonduplicate, but violates
    # the required strict 1-hour cadence. This exercises the cadence gate.
    bad[123]=bad[123]+np.timedelta64(30,"m")
    with pytest.raises(ValueError,match="contiguous"):
        permutation_indices(pd.DatetimeIndex(bad),"week_blocks",7)


@pytest.mark.parametrize("unit", ["s", "ms", "us", "ns"])
def test_clock_resolution_independent_of_contiguous_hourly_validation(unit):
    """Pandas timestamp storage precision must not alter physical-hour cadence."""
    clock=pd.date_range("2011-01-01 07:00:00+00:00",periods=HOURS,freq="h").as_unit(unit)
    idx=permutation_indices(clock,"week_blocks",20261205)
    assert idx.shape==(HOURS,)
    assert len(np.unique(idx))==HOURS
    # Offset remains invalid at every timestamp precision.
    broken=clock.copy()
    values=broken.to_numpy().copy()
    values[123]+=np.timedelta64(30,"m")
    with pytest.raises(ValueError,match="contiguous"):
        permutation_indices(pd.DatetimeIndex(values), "week_blocks", 20261205)
