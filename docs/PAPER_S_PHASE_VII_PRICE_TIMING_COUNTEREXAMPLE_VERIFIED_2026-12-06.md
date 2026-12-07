# Paper S Phase VII — controlled price-timing counterexample: verified result

Date: 2026-12-06 (US Mountain time). Status: **SUCCESS — synthetic falsification of generalized greedy optimality**, *not an empirical Idaho market result*.

## Provenance and acceptance
- Dedicated benchmark: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47755199869 — success, four independent pytest checks passed.
- Archived controlled-results JSON: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47755199869/artifacts/16030934016
- Full repository CI: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47755199863 — success.
- Prespecified protocol: [PAPER_S_PHASE_VII_PRICE_TIMING_PREANALYSIS_2026-12-06.md](PAPER_S_PHASE_VII_PRICE_TIMING_PREANALYSIS_2026-12-06.md).
- Frozen 480 original Idaho LPs unchanged: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093.

## Synthetic experiment (controlled, identical battery constraints)
The toy residual net load is [-2, +2, +2] MW at consecutive 1-h intervals, with 2 MW storage power, 4 h duration (8 MWh energy capacity), 100% round-trip efficiency, and zero initial and terminal SOC. Both greedy and the independently solved SciPy/HiGHS LP charge exclusively against modeled renewable surplus, discharge exclusively against modeled deficits, and cannot simultaneously charge and discharge.

| Scenario | Model deficit-hour value weights | Greedy dispatch (surplus, first deficit, second deficit) MWh | Optimal dispatch (same) MWh | Greedy weighted avoided-firm value | LP optimal weighted avoided-firm value | Gap |
|---|---|---|---|---:|---:|---:|
| Flat | 0, 1, 1 | 0, 2, 0 | optimizer may choose any 2 MWh among equal-value deficits | 2 | 2 | 0 |
| Late valuable deficit | 0, 1, 10 | 0, 2, 0 | 0, 0, 2 | 2 | 20 | 18 |

The second scenario has the same **2 MWh aggregate discharge** and **zero ending SOC** for both methods, but the LP waits for the more valuable deficit hour. The greedy model instead discharges as soon as a deficit appears. The test suite also independently checks the 90%-round-trip-efficiency case and verifies hourly constraints and the complete SOC energy balance.

These values are arbitrary illustrative **model-value units**, not observed Idaho dollars, electricity prices or empirically estimated benefits. The test changes the synthetic *value weight*, not any of the frozen 480 Idaho source profiles.

## Scope of inference

1. The verified 480-case Idaho greedy-versus-LP agreement of annual charge/discharge and end SOC is an **internal consistency result under the frozen model's particular objective and input conditions**.
2. The controlled counterexample proves a **specific failure mode for generalized greedy economic optimality**: changing only avoided-firm value timing can change the best hour to release energy without changing total annual discharge, source surplus, power/energy caps, efficiencies, or terminal SOC.
3. It does **not** refute the original 480 LP optimality, establish real Idaho energy price effects, or show that annual output equality certifies matching **hourly SOC traces** in those original cases.
4. The chronology/source clock and independently valid hour-integral physical-energy admission gates remain unresolved for Paper S; this bounded synthetic experiment cannot close them.
5. Source weather years are three (2010–12), despite 20 paired chronology seeds in each of six fixed-year/mode strata. Do not claim 120 independent climates.

## Manuscript-safe wording

> A controlled counterexample delineated the scope of the 480-case greedy–LP annual energy agreement. Under a synthetic three-hour residual-load series, both an independent SOC-constrained greedy schedule and a HiGHS linear program delivered 2 MWh while satisfying identical 2-MW power, 8-MWh energy capacity, and zero-terminal-SOC restrictions. With equal unit benefit across the two deficit hours, the methods had equal optimized value (2 illustrative units). Raising the second deficit hour's value weight tenfold, without changing resource supply, demand, or storage constraints, caused the greedy schedule to discharge at the first opportunity (value 2), whereas the LP deferred discharge and earned value 20. This demonstrates that identical aggregate storage-energy flows do not imply economic dispatch equivalence under time-varying marginal values. It does not constitute empirical electricity market evidence or challenge the frozen Idaho LP solutions.

## Next source-backed priority

Before submission, distinguish *annual aggregate equality* from *hourly schedule equality* for the original frozen Idaho runs; only make such a comparison if the full 8,760-hour archived LP dispatch and matching greedy hourly traces can be retrieved or deterministically reproduced at exactly the original input and solver specifications. A later scenario sweep may vary an illustrative time-of-use value signal while keeping source profiles and model constraints fixed, but must not be presented as real prices or an empirical weather causal estimate.

**Maintain Paper S PR #2 as Draft until external source-clock and hour-integral gates are independently verified.**
