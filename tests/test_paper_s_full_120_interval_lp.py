"""Phase XI fixed-design invariants, no external source downloads in tests."""
import pytest
import numpy as np
from energy_transition.paper_s_full_120_interval_lp import KEYS,evaluate_shard
from energy_transition.paper_s_idaho_chronology_intervention_pilot import YEARS,PERMUTATIONS
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for


def test_full_matched_120_pair_design():
    keys={(year,mode,r,seed_for(year,mode,r))
          for year in YEARS for mode in PERMUTATIONS for r in range(20)}
    assert len(keys)==120
    assert len(KEYS)==6
    assert len({seed for _,_,_,seed in keys})==120


def test_no_unprespecified_stratum(tmp_path):
    with pytest.raises(ValueError,match="Unknown frozen"):
        evaluate_shard(tmp_path/"missing.npz",tmp_path/"missing.csv",
                       tmp_path/"missing_frozen.csv",tmp_path,2017,"week_blocks")
    with pytest.raises(ValueError,match="Unknown frozen"):
        evaluate_shard(tmp_path/"missing.npz",tmp_path/"missing.csv",
                       tmp_path/"missing_frozen.csv",tmp_path,2010,"civil_days")


def test_synthetic_hourly_boundary_not_interpolated():
    from energy_transition.paper_s_four_case_interval_assumption_lp import (
        assumed_within_block_interval_energy)
    point=np.tile(np.arange(24,dtype=float),365)
    alt=assumed_within_block_interval_energy(point)
    assert np.array_equal(point[::24],alt[::24])
    assert alt[1]==pytest.approx(.5)
    assert alt[23]==pytest.approx(22.5)
