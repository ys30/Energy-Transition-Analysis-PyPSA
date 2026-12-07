# Paper S Phase VIII — prospective single-seed hourly LP vs greedy trace audit

Date: 2026-12-06 (Mountain). **Protocol and code committed before inspecting any new hourly replay output.**

## Motivation and status
The 480 original source-authenticated Idaho LP cases archived **annual summaries**, not full 8,760-hour LP schedules. Annual charging, discharge, and terminal SOC match independently implemented greedy schedules for all 480 source cases to <=2.1e-9 modeled MWh. Phase VII demonstrated equal aggregate MWh need not imply identical economic dispatch. This Phase VIII experiment tests *hourly schedule differences* under the original, unchanged Idaho LP objective and resource data.

- Frozen 480 case run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Strict 480 annual-value audit: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47746847266
- Original solver: `efs_cyclic_storage_lp.solve_zone(..., return_trace=True)`.

## Prespecified scope
Reconstruct exactly **four** LP cases from the previously frozen 120 paired permutations, selected *before reviewing hourly results*: original source-weather year **2011**, month-stratified-day intervention, **replicate 0** with original `seed_for(2011, "month_stratified_days", 0)`, two arms (potential vs fleet_both_tech_equal_energy), and 4h vs 8h storage duration. The source replay must authenticate original ReEDS HDF5 wind/PV and supply curve digests, 2030 EFS demand, EIA 2025 county-weight data and the exact seed SHA-256 matched to the 480-LP frozen run. Source inputs, capacity assumptions and the coefficients $5/MWh renewable and $90/MWh firm are unchanged.

**Important:** Running these four source LPs again is a **deterministic reproduction/reconstruction**, not an independently sampled experiment or evidence that the original source artifact already stored hourly LP traces. Retain the original 480-LP results unchanged.

## Admission and diagnostics
Before admitting any reconstructed hourly trace, demand a unique six-field match to one frozen LP row: `weather_year, mode, replicate, seed, arm, duration_h`. For each of the four cases, verify reconstructed LP annual charge MWh, discharge MWh, firm MWh, end SOC, and modeled variable cost against corresponding frozen annual output (tolerance <=1e-5 modeled MWh, <=0.1 illustrative USD). Verify 8,760 consecutive and identical hourly keys, original LP hourly sum against reconstructed annual total, and terminal SOC. Compare independent forward-only greedy hourly source-surplus-only charge, discharge and SOC against each reconstructed LP trace. Report:
- Maximum and summed absolute **hourly** charging, discharging, SOC differences;
- Count of hours with absolute difference >1e-5 MWh;
- Annual charging/discharging differences and terminal SOC for each case;
- Three trace files for each 4-case scenario (LP, greedy and hourly difference) plus a 4-row audit summary.

Do not fail merely because dispatch timing differs: possible objective degeneracy and/or optimal intertemporal dispatch provide meaningful analysis. **Do fail** if reconstructed annual LP outputs differ from the frozen result, or source hash/clock checks fail.

## Inference limitations
- These four cases are a **targeted audit of a single frozen seed**, not a new 480-case hourly equivalence proof.
- Equal 480 annual totals do not imply equal hourly LP and greedy traces; LP's optimal schedule may be nonunique.
- No new physical interval-energy verification is provided by resampling point-like publisher CF into model hours. Source clock interpretation and true electricity-energy integration remain a separate admission gate.
- Three resource weather years (2010–12) and all cross-vintage comparisons remain unchanged.
- Keep PR #2 Draft until scientifically justified source-hour admissibility and paper claims are resolved.

**No new empirical hourly-result claims prior to a completed green Actions run and archived trace audit.**
