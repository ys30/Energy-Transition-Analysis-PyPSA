"""Reviewer Cc.1 archive-only statistics: executable synthetic regression checks.

These fixtures are NOT scientific measurements; final numeric claims require
the successful source-attested 360-LP archive from run 47463942745.
"""
import numpy as np
import pandas as pd
import pytest

from energy_transition.paper_s_review_cc1_equal_energy_postprocess import (
    METRICS, STATES, WEATHER_YEARS, postprocess,
)


def fixtures():
    rows,cfrows=[],[]
    for state in STATES:
        for year in WEATHER_YEARS:
            # Exact within-year controlled accounting identity: 2 == -1 + 3
            rows.append(dict(state=state,weather_year=year,
                total_fleet_minus_potential=2.0,
                shape_effect_equal_energy=-1.0,
                energy_level_effect=3.0))
            for scheme,fac in (("source_potential_2012",1.),
                               ("eia_2025_operating_county_weight",1.2)):
                cfrows.append(dict(state=state,weather_year=year,scheme=scheme,
                    mean_wind_ac_cf=fac*.30,mean_pv_ac_cf=fac*.20,
                    mean_hybrid_ac_cf=fac*.25,annual_hybrid_cf_hours=fac*.25*8760))
    return pd.DataFrame(rows),pd.DataFrame(cfrows)


def test_complete_source_keys_energy_identity_and_confidence_intervals():
    pairs,annual_cf=fixtures()
    s,c,b=postprocess(pairs,annual_cf,n_boot=50,seed=3)
    assert len(s)==4 and len(c)==60 and len(b)==4*3*50
    assert s.weather_years.eq(15).all()
    for key,expected in zip(METRICS,(2.,-1.,3.)):
        assert np.allclose(s[key+"_median"],expected)
        assert np.allclose(s[key+"_CI_lo"],expected)
        assert np.allclose(s[key+"_CI_hi"],expected)
    assert np.allclose(s["mean_hybrid_ac_cf_fleet_to_potential_15yr_ratio"],1.2)


def test_duplicate_or_incomplete_source_is_rejected():
    pairs,annual_cf=fixtures()
    with pytest.raises(ValueError):
        postprocess(pd.concat([pairs,pairs.iloc[[0]]]),annual_cf,n_boot=3)
    with pytest.raises(ValueError):
        postprocess(pairs,annual_cf.iloc[:-1],n_boot=3)


def test_corrupted_path_decomposition_is_rejected():
    pairs,annual_cf=fixtures()
    pairs.loc[0,"shape_effect_equal_energy"]=5
    with pytest.raises(ValueError,match="decomposition"):
        postprocess(pairs,annual_cf,n_boot=5)


def test_missing_cf_pair_is_rejected_even_when_row_count_unchanged():
    pairs,annual_cf=fixtures()
    annual_cf.loc[0,"weather_year"]=2008
    with pytest.raises(ValueError):
        postprocess(pairs,annual_cf,n_boot=5)
