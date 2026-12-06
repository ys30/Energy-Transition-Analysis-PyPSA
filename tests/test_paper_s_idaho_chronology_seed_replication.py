"""Synthetic unit tests: seeded pairing and uncertainty summary, no source LP claim."""
import numpy as np
import pandas as pd
import pytest

from energy_transition.paper_s_idaho_chronology_seed_replication import (
    seed_for, summarize,
)
from energy_transition.paper_s_idaho_chronology_intervention_pilot import (
    YEARS, PERMUTATIONS, BASE_SEED,
)


def test_first_seed_reproduces_frozen_pilot_seed_contract():
    for year in YEARS:
        for i, mode in enumerate(PERMUTATIONS):
            assert seed_for(year, mode, 0) == BASE_SEED+(year-2000)*10+i
            assert seed_for(year, mode, 1) != seed_for(year, mode, 0)


def test_paired_seed_effect_is_not_pooled_across_modes():
    rows=[]
    for mode, fleet_o8 in (("week_blocks", 99.), ("month_stratified_days", 92.)):
        for rep in (0,1):
            seed=seed_for(2010, mode, rep)
            for arm, o8 in (("potential", 98.), ("fleet_both_tech_equal_energy", fleet_o8)):
                for dur, objective, capacity in ((4,100., 10.), (8,o8, 20.)):
                    rows.append(dict(weather_year=2010,mode=mode,replicate=rep,
                        seed=seed,arm=arm,duration_h=dur,solver_status="optimal",
                        max_equality_residual_mwh=0.,objective_illustrative_variable_usd=objective,
                        storage_capacity_mwh=capacity))
    paired, stats=summarize(pd.DataFrame(rows))
    assert len(paired)==4
    assert len(stats)==2
    assert stats.set_index("mode").loc["week_blocks", "mean"] < 0
    assert stats.set_index("mode").loc["month_stratified_days", "mean"] > 0
    assert (stats.n_seeds==2).all()


def test_fail_closed_when_one_duration_is_missing():
    rows=[]
    for arm in ("potential", "fleet_both_tech_equal_energy"):
        for dur in (4,8):
            rows.append(dict(weather_year=2010,mode="week_blocks",replicate=0,
                seed=seed_for(2010,"week_blocks",0),arm=arm,duration_h=dur,
                solver_status="optimal",max_equality_residual_mwh=0.,
                objective_illustrative_variable_usd=100.-dur,storage_capacity_mwh=dur))
    with pytest.raises(ValueError, match="Incomplete"):
        summarize(pd.DataFrame(rows[:-1]))
