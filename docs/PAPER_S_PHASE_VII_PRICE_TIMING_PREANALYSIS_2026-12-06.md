# Paper S Phase VII — Controlled price-timing falsification protocol

Date: 2026-12-06. This is a **synthetic modeling experiment**, not empirical Idaho evidence.

## Motivation
The independently implemented surplus-only greedy SOC model matched frozen LP **annual** charging, discharging and terminal SOC for all 480 Idaho chronology scenarios, with maximum absolute annual charge/discharge discrepancy <2.10e-9 modeled MWh. These annual totals do **not** establish generalized greedy optimality or identical hourly schedules.

Verified 480-case strict audit: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47746847266

## Controlled specification
Fix three source-model hourly residual loads `[-2, +2, +2]` MW, battery power 2 MW, 4h duration (8 MWh), round-trip efficiency 1, initial SOC 0 and final SOC 0. A common discharge rule applies to *both* optimizers: no discharge in surplus hours, no charging from non-surplus energy, no simultaneous charging/discharging.

- **Control A: flat avoided-firm value:** deficit hour values `[0, 1, 1]`. Greedy discharges at the first deficit, but the LP may pick either deficit; both can earn 2 units of illustrative model value.
- **Treatment B: late high avoided-firm value:** `[0, 1, 10]`. Greedy discharges 2 MWh at value 1, yielding 2 illustrative currency units; linear optimization saves it for the last deficit at value 10, yielding 20. Thus expected gap = 18, with the **same 2 MWh annual discharge total** and both ending at SOC 0.
- Unit tests additionally check `roundtrip_efficiency=0.9`, charging constraints, exact hourly solutions, and invalid/terminal-SOC comparisons.
- Solve comparator with independent `scipy.optimize.linprog(method="highs")`. Report hourly discharge and SOC of both policies and status.
- This is a **falsification of blanket optimality**. Synthetic hourly price weights are *not* observed market prices nor the objective of the original Idaho LP. It is **not** a new run of the 480 source optimization scenarios.

## Decision rule
If the controlled high-late-value LP produces objective 20 and greedy 2, Phase VII establishes a concrete condition under which *equal annual MWh and terminal SOC do not imply equal dispatch value*. If the implementation or test fails, do not promote results into the manuscript. Keep Paper S PR #2 Draft pending full hourly original source-clock admission work.
