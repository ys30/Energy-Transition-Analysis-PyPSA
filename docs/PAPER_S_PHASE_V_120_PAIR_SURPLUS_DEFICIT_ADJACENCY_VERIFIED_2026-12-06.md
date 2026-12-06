# Paper S Phase V — verified nonwrapping surplus-to-deficit adjacency (120 paired contrasts)

Date: 2026-12-06. Status **SOURCE-REPLAYED INPUT ANALYSIS PASS; descriptive sensitivity only**.

## Provenance
- Successful Phase V source-replay workflow: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47692262054
- Verified 240 input arm rows, 120 paired value contrasts, six fixed-weather-year strata: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47692262054/artifacts/16007505352
- Frozen 480 LPs: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Prospective Phase V protocol: [PAPER_S_PHASE_V_SURPLUS_DEFICIT_ADJACENCY_PREANALYSIS_2026-12-06.md](PAPER_S_PHASE_V_SURPLUS_DEFICIT_ADJACENCY_PREANALYSIS_2026-12-06.md)

## Definitions
Net load equals EFS2030 model demand MW minus modeled source-available renewable MW under matched resource-potential versus 2025 EIA fleet county weights. For each maximal nonwrapping positive-netload episode of 2–8h or 9–48h, the prior window W∈{4,8,24,48}h sums `max(available - demand, 0)` across the *preceding* W hours only. This is **input-only modeled renewable surplus**; not feasible battery charging or deliverable electricity. Overlapping events may count the same prior surplus; the mean metric has units of modeled MWh per event. All differences below are Fleet minus Potential averaged over 20 matched permuted chronology seeds *conditional on the individual source year*.

## Verified six-stratum results

| Weather year | Intervention | Modeled incremental storage value contrast ($/kWh-year) | Before 2–8h deficit: 8h prior surplus difference (MWh/event) | 24h prior surplus difference (MWh/event) | 48h prior surplus difference (MWh/event) | Before 9–48h deficit: 8h prior surplus difference (MWh/event) | 24h prior surplus difference (MWh/event) | 48h prior surplus difference (MWh/event) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2010 | month-stratified days | +0.288117 | -397.835673 | +3.833971 | -263.568347 | -38.528293 | +160.042677 | +256.230617 |
| 2010 | week blocks | +0.165074 | -729.079563 | -1534.886914 | -773.657247 | -29.831029 | +218.301902 | +204.991916 |
| 2011 | month-stratified days | +0.660778 | -656.485021 | -338.229028 | +33.930755 | +160.689910 | +350.199381 | +458.969370 |
| 2011 | week blocks | +0.137514 | -1181.156257 | -1049.806385 | -49.324604 | +69.550027 | +241.866086 | +244.269159 |
| 2012 | month-stratified days | +0.189382 | +61.872926 | +1104.853404 | +2392.313252 | +343.336630 | +729.528281 | +1101.043017 |
| 2012 | week blocks | -0.008678 | -180.905032 | -780.614244 | -864.620498 | +238.173113 | +572.307237 | +815.867907 |

All figures directly transcribed from the successfully archived Phase V job log at six-decimal precision. Other available metrics in the source artifact include 4h predecessor windows, fractions of episodes with positive prior surplus, and lag to the most recent positive surplus in 48h.

## What is—and is not—supported

- The *simple* claim that larger Fleet prior-8h renewable surplus immediately before 2–8h deficits must yield larger Fleet 4h→8h operating value is inconsistent with all six results: 2011 month-stratified shows the largest positive value effect (+0.661) but *less* prior-8h surplus (-656.5 MWh/event); 2012 week blocks yields near-zero value (-0.009) and negative prior-8h surplus (-180.9 MWh/event).
- Context windows matter: for 2011 month-stratified 2–8h events, 8h and 24h predecessor differences are negative (-656.5, -338.2 MWh/event), whereas 48h is slightly positive (+33.9). The 9–48h episode group also has positive predecessor differences (+160.7/+350.2/+459.0 MWh/event for 8/24/48h). This supports **window-dependent input sensitivity**, not an independently identified battery mechanism.
- In all six groups, a 9–48h episode's preceding 24h and 48h surplus difference favors Fleet, yet 2012 week-block storage-value difference is effectively zero. These observational contrasts also falsify any unqualified monotonic mapping from this predecessor surplus proxy to modeled value.
- Do **not** infer a strong predictor from event-class conditional averages alone. Event sets differ between arms, denominators change, and preceding windows may overlap and reuse the same physical modeled MWh.
- The source chronology is publisher-referenced but still not externally established as hour-integrated physical generation matching historical weather-demand. The 2010–2012 resource profiles, 2025 observed geography and EFS 2030 load are deliberately cross-vintage. LP model is simplified one-state copperplate dispatch, not a grid OPF or market price model.
- Three weather source years ≠ 120 independent meteorological years. No inferential climate uncertainty, p-value for years or causal siting effect is claimed.

## Next controlled experiment

The next scientifically discriminating test should explicitly model chargeability. A useful next *model-based* intervention would hold demand and wind/PV profiles fixed, then compare two charge-availability scenarios at identical installed storage MW/MWh, charging efficiency, discharge efficiency, and cyclic boundary assumptions. For example, compute a physically constrained SOC-feasible upper bound on captured predecessor surplus, disallow allocating one surplus MWh to multiple deficit episodes, and test whether that bound improves within-year/mode value ranking. This requires new computation—not supplied by the current input-only proxy—and must be specified in advance.

## Manuscript-ready result

> We extended the authenticated Idaho chronology replay to input-level renewable-surplus adjacency metrics around positive-net-load events. For each of the 120 frozen matched geography contrasts, we quantified surplus within 4-, 8-, 24-, and 48-hour lookbacks preceding 2–8-hour and 9–48-hour deficit episodes, without joining year boundaries or recomputing storage LPs. Across six source-year × permutation strata, the mean Fleet-minus-Potential 8-hour prior-surplus contrast for 2–8-hour deficit episodes ranged from -1,181 to +62 modeled MWh per event. The largest positive storage operating-value contrast, in 2011 under within-month day permutations (+0.661 USD per additional kWh-year), coincided with *lower* Fleet prior-8-hour surplus (-656 MWh/event); the near-zero 2012 week-block value contrast (-0.009 USD/kWh-year) likewise did not support a simple monotonic mapping. Window selection and event classification modified the pattern, making an input-only predecessor-surplus proxy insufficient for independent mechanism identification. Future controlled charging-feasibility tests must account for storage power/energy limits and prevent surplus-energy double allocation.

Retain Paper S PR #2 as Draft. Do not merge based solely on this source-input analysis.
