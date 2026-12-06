# Paper S Phase V — preregistered surplus–deficit adjacency audit

Date: 2026-12-06 (Mountain). STATUS: protocol committed **before viewing new source result**.

## Target
Assess whether source-model renewable surplus occurring shortly **before** a positive-net-load deficit episode varies by geography-weighting arm and chronology intervention, and whether that paired difference covaries with the frozen 4h→8h battery operating-value contrast. This is a descriptive input-level sensitivity analysis, **not a claim of causality, feasible energy shifting, or empirical site value**.

Frozen LP result: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
Existing verified 120-pair deficit-duration run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47674283897

## Prespecified definitions
- Available modeled hourly renewable power = fixed load peak MW × resource share ratio × county-weighted available wind/PV CF, under exactly the original 120 shuffled seed IDs and publisher resource timestamps.
- Net load = 2030 model demand MW − renewable available MW. At one-hour intervals, the sum of MW over hours is numerically MWh, **subject to unresolved publisher point-vs-integral temporal semantics**.
- Positive-net-load episodes are maximal strict `netload > 0` runs, never wrapping calendar ends. Analyze 2–8h and 9–48h event strata separately.
- For every event starting at hour `t`, preceding surplus in window W∈{4,8,24,48}h is `sum(max(0,-netload[j]))` over `j=max(0,t-W),...,t-1`. Event and future hours excluded.
- For each arm, report (a) mean prior surplus MWh *per eligible event* and (b) fraction of eligible events with any (greater than 1e-8 MWh) preceding surplus. Also report number of eligible events and the time since latest positive prior surplus within 48h, conditional on having one.
- If there are no episodes in a bin, conventionally report zero for per-event means and fractions **with explicit zero event count**; do not interpret as physical zero supply.
- **Crucial**: overlapping event lookback windows can reuse surplus energy. This is **not physically allocatable battery charging**, a SOC-feasible schedule, or unique surplus-energy conservation. It neglects power/energy charge rate, efficiency and competition between adjacent deficit episodes; interpretation is only temporal proximity.
- Compute Fleet minus Potential within each same-year × mode × seed; match the 120 frozen values and SHA-256 permutations. Summarize **within** each of six year/mode strata (20 conditional seeds each), not across 120 as independent weather samples.

## Quality gates
- Original ReEDS wind/PV, EIA county weight and EFS demand files authenticated using existing workflow digest checks.
- 120 permutation hashes exactly reproduce the frozen successful run; original technology-specific annual resource energy controls still match.
- New synthetic tests cover predecessor-window exclusivity, year non-wrapping, no-episode conventions, and double-counted proximity caveat.
- Never rerun optimization; record manifest `battery_charge_feasibility_tested=false`, `causal_mechanism_established=false`.
- Full Python CI and source replay job must pass before any numerical interpretation.

## Interpretation plan
Inspect (1) mean prior 8h surplus at starts of 2–8h deficit events, (2) fraction of events with any surplus in the preceding 8h, (3) corresponding 24/48h features for 9–48h events; examine signs and counterexamples relative to Fleet − Potential storage value for 2011 within-month and 2012 week-block. Do not fit explanatory claims from correlations if signs are inconsistent. Subsequent tests should be controlled charging-feasibility counterfactuals, accounting for SOC and energy allocation.
