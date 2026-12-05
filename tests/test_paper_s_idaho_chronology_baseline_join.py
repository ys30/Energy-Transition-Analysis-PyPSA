"""Deterministic synthetic regression tests, not source outcome data."""
import numpy as np
import pandas as pd
import pytest
from energy_transition.paper_s_idaho_chronology_baseline_join import compare

def frames():
    years=list(range(2007,2014))+list(range(2016,2024))
    baseline=pd.DataFrame([
        dict(state=st,weather_year=y,potential_value=1.,
             both_tech_equal_value=1.5,both_tech_equal_shape_effect=.5)
        for st in ("AZ","CO","ID","WY") for y in years])
    pilot=pd.DataFrame([
        dict(weather_year=y,mode=mode,potential_value=1.2,
             fleet_individual_energy_equal_value=1.7+effect,
             shape_effect=.5+effect)
        for y in (2010,2011,2012)
        for mode,effect in (("week_blocks",-.2),("month_stratified_days",.3))])
    return baseline,pilot

def test_exact_pairing_and_change_identity():
    baseline,pilot=frames()
    pairs,s=compare(baseline,pilot)
    assert len(pairs)==6 and len(s)==2
    x=pairs.set_index("mode")
    assert np.allclose(x.loc["week_blocks","delta_shape_effect_permuted_minus_unpermuted"],-.2)
    assert np.allclose(x.loc["month_stratified_days","delta_shape_effect_permuted_minus_unpermuted"],.3)

def test_missing_year_rejected():
    baseline,pilot=frames()
    with pytest.raises(ValueError):
        compare(baseline,pilot.iloc[:-1])

def test_bad_effect_identity_rejected():
    baseline,pilot=frames()
    pilot.loc[0,"shape_effect"]=123
    with pytest.raises(ValueError,match="identity"):
        compare(baseline,pilot)
