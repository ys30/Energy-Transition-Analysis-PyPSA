# Paper S — four-case controlled LP response to point-to-interval assumptions

Date: 2026-12-07. **Protocol registered before empirical LP sensitivity results.**

## Research question
Does the original Idaho LP conclusion for one prespecified weather-year × permutation-seed stratum respond materially when renewable instantaneous CF samples are interpreted using a different hypothetical rule for hour-ending energy? This is a **model-input-assumption test**, not source-certified physical hourly generation or evidence of true interval averages.

## Frozen sources and cases
- Frozen 480 optimized LP record: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093.
- Independently reconstructed 8,760-hour input/LP traces: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748.
- **2011** source weather, **month_stratified_days**, replicate **0**, frozen permutation seed **20261316**; two geographically matched arms (Potential, Fleet both-technology energy-normalized), storage durations **4h** and **8h**.
- Publisher time contracts: wind/PV source at **instantaneous hour marks** versus EFS2030 demand **hour-ending MWh/h**. Original immutable MD5 hashes and source annotations: [PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md](PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md).

## Prespecified interventions
*Baseline reproduction:* From each original, uniquely matched 8,760-row hourly LP trace, reconstruct source demand and available renewable MW, independently re-solve using the frozen paper's `solve_zone` with original cost parameters (renewable $5/MWh, firm $90/MWh), battery installed-power fraction, round-trip efficiency, cyclic initial/terminal SOC and 4h/8h battery duration. Do not proceed to the alternative unless **each** of four baseline reconstructions agrees with its frozen summary in annual charge/discharge, firm generation, terminal SOC (absolute tolerance 1e-5 MWh) and variable objective (absolute tolerance 0.1 model dollars). Traces' source sample order and annual key identities must also pass unique matching.

*Hypothetical alternative:* Keep each original source-anchored 24h permuted block intact and **do not** interpolate across artificial day joins. Retain the first sample of every 24h block unchanged. For every later hour within that same block, replace available renewable power `P_t` with the assumed endpoint average `(P_{t-1}+P_t)/2` as a surrogate for its hour-ending integrated power. Retain demand, total installed battery MW, 4h/8h durations, efficiency, cost coefficients, geographical source weights and original time-permutation seed. The alternative **does not conserve annual renewable energy** and is explicitly an assumption sensitivity.

## Decision metrics
- For each of four original scenarios: reproduced baseline objective, alternative-model objective, difference in renewable available MWh and discharged MWh.
- For each of the two geographic arms: 4h→8h incremental battery value (USD / added kWh-year) computed under each profile assumption.
- Main comparison: the **Fleet−Potential** difference in 4h→8h value under baseline versus hypothetical alternative. Compare the sign and numerical shift to the original fixed-seed result.
- No p-values: a single previously fixed weather year and chronology seed.
- No claim of true hourly physical energy; output manifest must retain `publisher_authorized_hourly_energy_integral=False` and `independent_physical_energy_validation=False`.

## Limitations and release gates
The original 2011 weather observations have been stochastically rearranged in whole 24-hour blocks relative to projected 2030 demand, so neither scenario describes observed synchronized weather/load or an empirical price series. The point-sample sum and blockwise trapezoid approximate an unobserved integral using different assumptions; neither is publisher-endorsed interval generation. The four new LP sensitivity solutions are **not** additions to the frozen 480-LP original scenario sweep. Any sign change or magnitude change is conditional evidence of modeling sensitivity, not independent climate replication or a corrected physical electricity grid result.

**Keep Paper S PR #2 Draft; no empirical hourly-energy admission unless a documented interval-integrated wind/PV source becomes available.**
