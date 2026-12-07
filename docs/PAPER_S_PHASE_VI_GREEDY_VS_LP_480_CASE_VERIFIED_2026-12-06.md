# Paper S — Phase VI individual-case SOC feasible greedy vs frozen 480 LP audit

Date: 2026-12-06 (Mountain Time). **VERIFIED; restricted to this model and original 480 inputs.**

## Immutable evidence

- Frozen independently optimal 480 LPs: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Source-backed 240 greedy arm-seed profiles and 120 comparisons: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47698319060/artifacts/16010050844
- **Completed 480 individually joined LP vs greedy audit:** https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47702887444
- Per-case and six-stratum audit artifact: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47702887444/artifacts/16010932850
- Full CI at exact audit workflow commit: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47702887394

The new audit joins individual model outputs by `weather_year, mode, replicate, seed, arm, duration_h`. It checks unique 480-case completeness and preserves original frozen optimization artifacts. Each of 3 source years × 2 reorder modes contains 20 seeds × 2 spatial arms × 2 battery durations = 80 case comparisons.

## Verified numerical agreement

These are **maximal absolute per-case annual MWh differences**, not percentage errors and not per-hour trace differences.

| Source weather year | Chronology intervention | Cases | Max |greedy − LP| discharge MWh | Max |greedy − LP| charging MWh | Max |greedy − LP| ending SOC MWh |
|---|---|---:|---:|---:|---:|
| 2010 | month_stratified_days | 80 | 1.746230e-9 | 1.164153e-9 | 0 |
| 2010 | week_blocks | 80 | 1.862645e-9 | 1.280569e-9 | 0 |
| 2011 | month_stratified_days | 80 | 1.746230e-9 | 8.149073e-10 | 0 |
| 2011 | week_blocks | 80 | 1.862645e-9 | 1.396984e-9 | 0 |
| 2012 | month_stratified_days | 80 | 1.513399e-9 | 1.513399e-9 | 0 |
| 2012 | week_blocks | 80 | 2.095476e-9 | 1.979060e-9 | 0 |

No individual case has absolute charge/discharge differences exceeding 1e-5 MWh. The ending SOC difference is zero for all cases. Consequently the previously observed 120-pair equality is **not solely a cancellation artifact**: the annual charge/discharge outputs match at all 480 individual case levels in this model and parameterization.

## Interpretation and limits

1. This is a **substantial internal consistency test**: an independent, forward-only surplus-to-deficit greedy SOC simulator reproduces the totals output by a full-year cost-optimal LP for the 480 frozen source inputs, within numerical precision.
2. The greedy simulation used initial SOC=0, terminal SOC *not constrained*, whereas the frozen LP enforced cyclic zero-terminal accounting. **Observed** zero ending SOC across 480 cases resolves the final-state discrepancy for these inputs only.
3. The agreement is **at annual totals**, not a certified identity of all 8,760 hourly charge, discharge, SOC or curtailment trajectories. Such a claim would require archiving and comparing hourly solutions.
4. Exact equality of these energy quantities does **not establish** a universal theorem equating greedy dispatch and the LP for arbitrary prices, charge/discharge costs, hourly renewable scarcity or different storage constraints. In other conditions, a greedy charge-now decision may harm later dispatch and be suboptimal. The full 480 LP original optimality remains the authoritative economics benchmark.
5. As the LP objective uses fixed variable costs, the fleet-minus-potential value and the matched differences in firm supply / charging / discharging are algebraically coupled; do **not** use their perfect seed correlation as independent causal mechanism identification.
6. All source years remain 2010–2012 publisher resource profiles paired with 2025 geography and projected 2030 load. Input point-versus-hour-integrated generation interpretation, cross-vintage weather/load physical validation and one-state copperplate simplifications are unresolved. The conditional 20 seed permutations per year are not 20 independent meteorological replicates.

## Manuscript-ready result

> To distinguish an accounting artifact from dispatch behavior, we independently replayed a forward-only, state-of-charge-constrained greedy surplus-to-deficit schedule for each of the 480 frozen Idaho LP cases. The independent implementation enforced the same 4- or 8-hour energy capacity, storage power, and symmetric round-trip efficiency assumptions as the optimization, without repeating the original LP solve. Across all 480 individually keyed case comparisons, the maximum absolute disagreement in annual battery discharge was 2.10 × 10⁻⁹ MWh and in annual charging was 1.98 × 10⁻⁹ MWh; terminal SOC agreed exactly at zero. Therefore the previously observed equivalence of the 120 paired geography contrasts was not produced only by subtraction. This agreement validates modeled annual energy accounting under the tested scenarios, but it does not certify equivalent hourly dispatch trajectories, generalized greedy optimality, or independently identified weather/geography causality.

## Next controlled falsification

An explicit experiment should vary *one* source-model assumption at a time while preserving the same load/resource input and storage capacities: (a) terminal SOC control; (b) storage-specific charging/discharging penalty or explicit variable price profile; (c) asymmetric initial state or limited charging conditions. Compare **per-hour** dispatch trajectories as well as annual totals, and verify the optimizer remains optimal on each new scenario. Any resulting breakdown is a meaningful boundary on the observed equality, not a failure of frozen source baseline.

**Remain on Draft PR #2; do not merge on this internal consistency result alone.**
