# Paper S — Phase X six-stratum replicate-zero interval-assumption LP sensitivity

Date: 2026-12-07. Status: **prospective design committed; no results assumed before green CI and verified artifact**.

## Scope and previously verified motivating result
- Original **480 source LPs** with **120 paired 4h→8h Fleet-minus-Potential value contrasts**, across three independent source weather years (2010–2012) × two chronology permutation modes × 20 seeds per stratum, are frozen from https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093.
- A single preselected 2011/month-stratified replicate-0 four-case sensitivity passed in https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47857489067. Under one hypothetical within-block source-CF interpolation, Fleet−Potential moved from +0.7890030739 to +0.7693610640 illustrative USD/kWh-year.
- Phase X extends this fixed **replicate 0** design to all six year × mode strata. Replicate 0 is a deterministic chronology-shuffle realization, **not** a new weather year.

## Source evidence and deterministic selection
- Reuse the existing ReEDS v1 county wind/PV and EFS2030 demand with source MD5 verification, authenticated EIA2025 weighting and frozen permutation SHA256 comparisons across all 120 pre-existing input pairs.
- Source replay workflow: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47871027437.
- A new archived `idaho_six_stratum_rep0_source_hourly.npz` stores the common 8,760 hourly demand values and **12 source-verified hourly renewable-availability profiles**: three weather years × two modes × two arms. A separate CSV records exact year/mode/seed/arm and original input-energy mass plus permutation SHA256.
- Six selected frozen year × mode strata, all replicate=0: (2010, month_stratified_days), (2010, week_blocks), (2011, month_stratified_days), (2011, week_blocks), (2012, month_stratified_days), (2012, week_blocks).
- Source run and original 480-LP artifact are accessed read-only; no original source artifact changes.

## Two-stage optimizer admission
For each of 6 × 2 arms × 2 battery durations = **24 original baseline LP cases**, reconstruct original point-held source available energy and demand and solve using the unchanged original source `solve_zone` implementation, cost coefficients and battery parameters. Verify individually against the corresponding uniquely keyed frozen source row: annual charging, discharging, firm generation and terminal SOC each within 1e-5 modeled MWh, objective cost within 0.1 illustrative USD, and storage capacity within 1e-7 MWh. Any mismatch **fails the full experiment** rather than passing only a summary comparison.

For the same 24 matched cases, retain original chronological load and **hypothetically** transform only renewable point samples within each original *permuted* 24h block by `0.5 × [P(t-1)+P(t)]`; never interpolate across artificial 24h joins. Re-solve an additional **24 new conditional-sensitivity LPs**, preserving each power/energy capacity, round-trip efficiency and objective coefficients.

**48 LP solutions computed, 24 of which reproduce frozen evidence and 24 of which are hypothetical new sensitivity scenarios.** These are not additional original 480-LP runs or independent climatological replication.

## Summary and decision metrics
Report 24 individually keyed LP records and six fixed-seed paired rows. For each stratum compare: baseline and hypothetical marginal value of adding 4h→8h battery energy separately for Potential and Fleet; original versus sensitivity **Fleet−Potential** contrast in illustrative USD/kWh-year; difference; whether each contrast retained its sign. Summarize sign-retention count over the **six deterministic selected seeds** and a per-stratum descriptive range. Report no p-value or climate-confidence interval. The precise effect may be zero, positive, negative, or reverse sign: do not presuppose preservation.

## Source-hour boundary: not admitted
The publisher describes wind/PV CF at **instantaneous clock points** and demand as **hour-ending MWh/h**. The interpolated model does not reconstruct a source-verified physical energy integral, especially not across randomized chronology block boundaries. The experiment's manifest explicitly reports `independently_verified_hour_integral=False`, `physical_source_hour_energy_admitted=False`. Do not describe any result as observed electricity prices, physically corrected weather time integration or validated Idaho grid operation.

## Workflow
- Analysis: `src/energy_transition/paper_s_six_stratum_interval_lp.py`
- Tests: `tests/test_paper_s_six_stratum_interval_lp.py`
- Source replay: `.github/workflows/paper-s-idaho-input-chronology-diagnostics.yml`
- LP: `.github/workflows/paper-s-six-stratum-interval-lp.yml`; waits fail-closed for authenticated source replay run 47871027437.

**Paper S PR #2 remains Draft until source interval-energy admission and broader limitations are addressed.**
