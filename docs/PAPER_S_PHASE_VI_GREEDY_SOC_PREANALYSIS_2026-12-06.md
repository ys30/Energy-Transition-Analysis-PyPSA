# Paper S — Phase VI preanalysis and fixed storage chargeability protocol

Date: 2026-12-06. Status: implementation submitted; empirical execution pending CI.

## Scientific question and frozen reference

Test whether a **simple feasible, single-use SOC schedule** built from source-model renewable surplus and unmet net-load deficit has a similar *within-stratum paired direction* to the frozen LP 4h→8h incremental storage operating-value contrast. This improves on the Phase V lookback proxy by disallowing surplus-energy reuse; it is **not** an identification of the optimum dispatch or of a causal siting effect.

Frozen source run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
Phase V verified run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47692262054

## Fixed greedy schedule before source results

At every model hour t, compute net load N_t = EFS2030 Idaho demand minus modeled renewable *available* power from original ReEDS publisher year (2010/11/12) and each spatial weight (potential or EIA860 2025 fleet), under one of two previously frozen matching chronology permutations.

Use one battery with installed MW equal to `POWER * max(load)` as in the 480 LP, duration 4 or 8 hours, energy capacity E = duration × MW, round-trip efficiency `RTE` as in the 480 LP and symmetric charge/discharge efficiency sqrt(RTE). Begin with SOC = 0. Strictly `N_t < 0`: charge min(surplus, MW, (E−SOC)/eta), adding eta times charged MWh to SOC. Strictly `N_t > 0`: discharge min(deficit, MW, SOC*eta), subtracting discharge/eta from SOC. Never simultaneously charge and discharge. Never allocate a charge to two deficit hours. Inspect bounds, annual energy accounting and source demand/hour matching.

**Difference from the LP**: this is an explicitly **forward-only, myopic, pre-dispatch residual-load greedy** schedule, not an optimal dispatch. Terminal SOC **need not be zero**, and is reported. The frozen LP used zero initial/terminal SOC and endogenous renewable direct supply, charge, and discharge. Consequently, greedy incremental discharge MWh is **not** a numerically interchangeable version of the LP objective or a formal bound on the LP *incremental* value. It is a feasible schedule under its stated surplus-only residual-load assumptions, not a validated real-grid battery dispatch.

## Primary predeclared metrics

For each year × chronology mode × seed × geographic arm, report greedy charge MWh, deficit-displacing discharge MWh, maximum SOC and end SOC for 4h and 8h. Primary upstream proxy: 8h − 4h *greedy delivered deficit energy* (MWh). Paired stratum contrast: Fleet minus Potential of this 8h−4h proxy, mean across 20 matched seed permutations. Secondary controls: incremental charge and terminal SOC. Compare the sign/relative rank against previously frozen Fleet − Potential LP USD/kWh-year, separately for all six year × intervention strata, **especially 2011 within-month (+0.661) and 2012 7-day blocks (-0.009)**. No pooled independent-year p-value.

Reconstruct and validate all 120 original permutation SHA-256 identities. Files must retain original total annual available resource energy normalization. Tests must cover MW charge/discharge caps, energy capacity differences, one-surplus/two-deficit non-double-spending, roundtrip accounting, and nonzero terminal SOC.

## Scientific admissibility

- Positive result: this *particular* feasible charge-first greedy proxy resembles the LP value contrast within a stratum. It does not prove the physical causal mechanism because optimization decisions and curtailment remain different.
- Negative result: the greedy proxy does not universally reproduce optimum LP patterns; that is a legitimate sensitivity finding, not code failure.
- 20 seeds per weather year are conditionally deterministic chronology interventions; effective source-year diversity remains three.
- Publisher ReEDS point-vs-hour-integrated generation semantics, weather-resource/load temporal alignment in historical reality, and cross-vintage 2010–12 resource / 2025 siting / 2030 projected load remain unresolved.
- Do not mark Phase VI SUCCESS or update quantitative Results until CI and source replay finish.
- Keep Paper S PR #2 Draft and frozen 480 LP results unchanged.
