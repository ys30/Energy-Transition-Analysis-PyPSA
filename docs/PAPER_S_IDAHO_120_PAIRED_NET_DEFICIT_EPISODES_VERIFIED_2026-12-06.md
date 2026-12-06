# Paper S — Idaho positive-net-load episode duration audit (verified)

Date: 2026-12-06.  Status: **verified source-replayed input-only diagnostic; not a causal mechanism estimate**.

## Immutable verified evidence
- 480 source-backed optimization LPs (frozen): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Full CI (success): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47674283915
- Input episode replay (success): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47674283897
- 240 input arm rows / 120 paired differences and 6 strata, ZIP: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47674283897/artifacts/15998389078
- Source code revision: `5e9e7c999b1e646b5bcbaaec1da957084c3a3097`.

The analysis replays the original 2010–2012 publisher ReEDS county-class wind/solar source profiles, externally weighted by ReEDS potential versus EIA 2025 observed fleet geography, against fixed EFS 2030 Idaho demand. Exactly 120 SHA-256 permutation identities were matched to the frozen source run. Each weather-year × permutation-mode stratum has 20 deterministic seeds and two corresponding geography arms. **No new LP was solved.**

## Prior-to-result definition and edge-case testing
For each 8,760-hour model sequence, define positive net load `net_t = demand_t - available_renewable_t > 0`. A maximal run of consecutive positive-net-load hours is one episode. Four mutually exclusive duration categories are **1h, 2–8h, 9–48h, and >=49h**. Runs are never cyclically joined across the year boundary. Count events, sum their hours, and sum their positive net-load MWh. Unit tests cover the exact 1/2/8/9/48/49h thresholds, disjoint counts, and MWh conservation. These are source-model hours, not independently measured physical energy intervals.

## Verified source log values

Each cell below is the Fleet-minus-Potential **mean of 20 matched-seed contrasts**, calculated within the fixed source-weather-year stratum. Negative values imply less of the corresponding input deficit under Fleet spatial weights. Operating-value contrast = difference between Fleet and Potential modeled 4h→8h incremental storage operating-value ceilings, in USD/(additional kWh·year).

| Weather source | Chronology intervention | Value contrast | Delta 2–8h episode events | Delta 2–8h hours | Delta 2–8h deficit MWh | Delta 9–48h episode events | Delta 9–48h hours | Delta 9–48h deficit MWh | Delta >=49h hours |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | within-month days | +0.288117 | +7.25 | +32.20 | +10,840.552 | +10.85 | +142.35 | +205,233.449 | -175.00 |
| 2010 | 7-day blocks | +0.165074 | +3.00 | +8.80 | +5,103.292 | +7.10 | +203.45 | +244,626.786 | -189.70 |
| 2011 | within-month days | +0.660778 | +1.60 | -5.85 | -16,394.505 | +8.65 | +216.90 | +177,172.150 | -127.95 |
| 2011 | 7-day blocks | +0.137514 | +3.90 | +2.80 | -4,938.146 | +7.40 | +284.20 | +338,358.621 | -236.50 |
| 2012 | within-month days | +0.189382 | +4.00 | +15.30 | +7,494.945 | -4.35 | -32.65 | -67,536.682 | +96.15 |
| 2012 | 7-day blocks | -0.008678 | +6.50 | +21.55 | +12,229.132 | +0.95 | +113.95 | +204,006.447 | -79.30 |

Additional verified strata statistics and seed-conditional correlations are available in the archived `idaho_input_6_stratum_summary.csv`. For example, the within-stratum Pearson correlation between the 2–8h deficit-hours Fleet-minus-Potential difference and value difference is -0.260978 in 2011 within-month, +0.270197 in 2010 week-block, and -0.382464 in 2012 week-block. Signs are not uniform. These descriptive seed correlations should not be pooled into significance tests of independent years.

## Interpretable falsification findings
1. **A monotonic "more 2–8h shortfall hours => more 4h→8h value" explanation is contradicted across the six strata.** The strongest mean value contrast (2011 within-month, +0.661) occurs with *fewer* 2–8h deficit hours (-5.85) in Fleet; the 2012 week-block contrast has more 2–8h deficit hours (+21.55) but near-zero and slightly negative value (-0.009).
2. **Longer-duration shortfalls cannot be treated as the uniquely identifying variable either.** For example 2011 within-month and 2011 week-block both feature >200 additional 9–48h deficit hours for Fleet, yet their incremental value contrasts differ by roughly 0.523 USD/kWh-year.
3. **Counts, durations, and deficit-energy magnitudes are distinct.** In 2011 within-month, Fleet has +1.60 more 2–8h events on average but -5.85 fewer hours and -16.4 GWh less shortfall in that duration band. Do not interpret event count as duration or deficit magnitude.
4. A fixed-year conditional randomized reorder can scramble weather–demand alignment, month and multi-day sequences. This is sensitivity to modeled intervention design, not exogenous observed weather or siting causality.
5. **Annual technology-specific available energy matching is a design constraint, not a demonstration of physical source-time integration or independent meteorological samples.** Source-year diversity is three, regardless of the 20 intervention seeds each.

## Recommended next mechanism test — precommit before analysis

The next priority is not another unconstrained battery parameter sweep. Estimate the *upstream* time-varying positive-deficit energy immediately adjacent to modeled renewable surplus, before any dispatch optimization, on predeclared non-wrapping intervals. Report pre-dispatch potential storage-charge availability, 4–8h deficit/surplus adjacency, 8–48h renewable scarcity, and seasonal load alignment. Control for common permutation and absolute load. Compare within each source year/mode; use the three source weather years as the outer sensitivity axis.

For further mechanism discrimination, a new controlled intervention should preserve season and daily resource envelope while perturbing **one** clock-alignment characteristic at a time. Retain original unpermuted source chronology as anchor. Never call this an observed climate causality experiment.

## Manuscript-safe summary

> An independently replayed input-only episode audit used the 120 frozen Idaho geography contrasts without rerunning optimization. At fixed 2030 demand, positive-net-load episodes were defined as non-wrapping maximal runs with durations of 1, 2–8, 9–48, or at least 49 modeled hours. The geographic contrast in 2–8-hour shortfall duration did not show a monotonic relationship with the incremental 4-to-8-hour storage operating value across the six weather-year × chronology-intervention strata. The 2011 within-month intervention exhibited the greatest positive operating-value contrast (+0.661 USD/kWh-year) despite 5.85 fewer Fleet 2–8-hour deficit hours, while the 2012 week-block intervention showed 21.55 additional Fleet shortfall hours but approximately zero operating-value contrast (-0.009 USD/kWh-year). The results reject a simple shortfall-duration-only explanation and motivate direct testing of pre-dispatch surplus–deficit adjacency and chargeability. They do not identify the physical or causal contribution of geographic siting under independently verified hourly energy timing.

**Status:** keep Paper S PR #2 Draft; no unqualified mechanism or real-grid empirical claim.
