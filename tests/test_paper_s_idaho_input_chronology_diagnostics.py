"""Input-only tests; synthetic fixtures cannot establish empirical mechanism."""
import numpy as np
import pandas as pd
import pytest

from energy_transition.paper_s_idaho_input_chronology_diagnostics import (
    features, longest_true_run, deficit_episode_features, surplus_deficit_adjacency, assemble, KEYS, ARMS, FEATURES,
)
from energy_transition.paper_s_idaho_chronology_seed_replication import seed_for
from energy_transition.paper_s_idaho_chronology_intervention_pilot import HOURS, PERMUTATIONS


def test_longest_nonwrapped_runs_and_lagged_metrics():
    assert longest_true_run([True,True,False,True,True,True]) == 3
    assert longest_true_run([False,False]) == 0
    t=np.arange(HOURS)
    load=120+20*np.sin(t*2*np.pi/24)
    renewable=55+10*np.sin((t-3)*2*np.pi/24)
    f=features(load,renewable)
    assert f["renewable_available_mwh"] == pytest.approx(sum(renewable))
    assert 0 <= f["corr_load_available"] <= 1
    assert f["netload_ramp_up_p95_mw"] >= 0
    assert f["longest_low_resource_50pct_h"] >= 0
    with pytest.raises(ValueError,match="Invalid hourly"):
        features(load[:-1],renewable)


def test_120_stratified_pairs_do_not_pseudo_replicate_weather():
    rows=[];frozen=[];audit=[]
    for year in (2010,2011,2012):
        for mode in PERMUTATIONS:
            for rep in range(20):
                k=dict(weather_year=year,mode=mode,replicate=rep,
                       seed=seed_for(year,mode,rep))
                frozen.append({**k,"fleet_minus_potential":.1*(rep+1)})
                audit.append({**k,"permutation_sha256":"a"*64})
                for arm in ARMS:
                    vals={f:float(rep+(arm==ARMS[1])) for f in FEATURES}
                    rows.append({**k,"arm":arm,"renewable_available_mwh":12345.,**vals})
    paired,stats=assemble(rows,pd.DataFrame(frozen),pd.DataFrame(audit))
    assert len(paired)==120
    assert len(stats)==6
    assert set(stats.n_seeds)=={20}
    assert np.allclose(paired["fleet_minus_potential__mean_netload_mw"],1.)
    with pytest.raises(ValueError,match="Frozen paired value design invalid"):
        assemble(rows,pd.DataFrame(frozen).iloc[:-1],pd.DataFrame(audit))


def test_disjoint_duration_buckets_and_deficit_energy():
    # Exactly 1, 2, 8, 9, 48, 49h episodes separated by one zero each.
    lengths=(1,2,8,9,48,49)
    xs=[]
    for size in lengths:
        xs.extend([2.]*size)
        xs.append(0.)
    x=np.asarray(xs)
    f=deficit_episode_features(x)
    assert f["net_deficit_events_1h"]==1
    assert f["net_deficit_events_2to8h"]==2
    assert f["net_deficit_events_9to48h"]==2
    assert f["net_deficit_events_49plus_h"]==1
    assert f["net_deficit_hours_2to8h"]==10
    assert f["net_deficit_hours_9to48h"]==57
    assert f["net_deficit_hours_49plus_h"]==49
    assert f["net_deficit_mwh_2to8h"]==pytest.approx(20.)
    assert f["net_deficit_mwh_9to48h"]==pytest.approx(114.)
    assert f["net_deficit_mwh_49plus_h"]==pytest.approx(98.)
    assert 1+10+57+49==int(np.sum(x>0))


def test_episodes_no_cyclic_wrap_and_zero_edge_cases():
    assert deficit_episode_features([2.,0.,2.])["net_deficit_events_1h"]==2
    assert deficit_episode_features([0.,0.,0.])["net_deficit_events_2to8h"]==0
    assert deficit_episode_features([0.,0.,0.])["net_deficit_mwh_9to48h"]==0.
    assert deficit_episode_features([2.,2.,0.,0.,2.,2.])["net_deficit_events_2to8h"]==2
    with pytest.raises(ValueError,match="Invalid"):
        deficit_episode_features([1.,float("nan")])


def test_surplus_window_excludes_deficit_and_does_not_wrap():
    # 2h surplus immediately before a 3h episode, plus 9h event without surplus.
    net=np.r_[-3.,-4.,2.,2.,2.,np.zeros(52),np.ones(9)]
    a=surplus_deficit_adjacency(net)
    assert a["adj_episode_count_2to8h"]==1
    assert a["adj_episode_count_9to48h"]==1
    assert a["adj_mean_prior_surplus_4h_2to8h_mwh"]==pytest.approx(7.)
    assert a["adj_mean_prior_surplus_8h_2to8h_mwh"]==pytest.approx(7.)
    assert a["adj_fraction_prior_surplus_4h_2to8h"]==pytest.approx(1.)
    assert a["adj_mean_lag_last_surplus_48h_2to8h_h"]==pytest.approx(1.)
    assert a["adj_mean_prior_surplus_48h_9to48h_mwh"]==pytest.approx(0.)
    assert a["adj_fraction_any_surplus_48h_9to48h"]==0.
    # A surplus at the last hour must not wrap to the first event.
    b=surplus_deficit_adjacency(np.r_[np.ones(2),np.zeros(60),-50.])
    assert b["adj_mean_prior_surplus_48h_2to8h_mwh"]==0.


def test_adjacency_reuses_prior_surplus_only_as_descriptive_proxy():
    # Overlapping lookback windows may refer to the SAME surplus hour.
    # This is deliberately not a storage dispatch or usable-charge estimate.
    net=np.r_[-10.,np.ones(2),0.,np.ones(2)]
    a=surplus_deficit_adjacency(net)
    assert a["adj_episode_count_2to8h"]==2
    assert a["adj_mean_prior_surplus_8h_2to8h_mwh"]==pytest.approx(10.)
    assert a["adj_fraction_prior_surplus_4h_2to8h"]==1.
    with pytest.raises(ValueError,match="Invalid"):
        surplus_deficit_adjacency([1.,float("inf")])
