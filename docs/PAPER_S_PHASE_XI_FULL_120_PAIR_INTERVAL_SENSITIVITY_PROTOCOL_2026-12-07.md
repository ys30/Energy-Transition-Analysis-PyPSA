# Paper S Phase XI — full 120-pair conditional interval assumption LP protocol

Date 2026-12-07; **prospective protocol, not a results claim**.

## Frozen science and new conditional computation

Original source-authenticated Idaho experiment https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093 contains **480 original LPs** and **120 matched Fleet-minus-Potential 4h→8h incremental storage-value pairs**, arranged as 3 source weather years (2010–12) × 2 chronology permutation schemes (month_stratified_days and week_blocks) × 20 fixed permutations each. Original LPs and results are immutable. Phase X audited six deterministic replicate-zero pairs and obtained 6/6 sign retention for one hypothetical within-24h-block point interpolation assumption, **not** a claim about all 120.

Phase XI processes **all 120 original pair identities** using the frozen baseline value and re-solves the **480 matching conditional LPs** under that same hypothetical within-block temporal interpretation. The 480 new LPs are **not** additional original experiment samples; their weather sources, projected 2030 demand, 2025 fleet geography and permutation identities remain the same.

## Authentication gates

The source input replay (https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891692714) re-downloads and checks original ReEDS county wind/PV and EFS demand publisher MD5 values, verifies matching original model timestamps and source capacity denominators, confirms all **120 original permutation SHA256 hashes**, then archives 240 per-arm 8,760-hour available-energy model profiles in `idaho_all_120_pairs_source_hourly.npz` with exact identity/mass manifest and common 2030 load. This is a newly archived interpretation of source CF samples, **not** independently validated physical hour-integrated generation.

Six LP matrix workers (one year × permutation mode each; 20 pairs / 80 alternative LPs per worker) must check each profile identity, expected seed, original source available-energy total, unique frozen original LP row, frozen 4h/8h energy capacity, and optimal/zero-terminal-SOC status. The six workers solve exactly 480 *alternative* LPs and separately retain each original frozen objective and discharge. The alternative only applies `(P[t-1]+P[t])/2` for t strictly **within** the same original source-anchored 24-hour shuffled block, leaving 24h-block first hours unchanged and without interpolating between artificial joins.

## Analysis plan

One merged result for each of the 120 existing pair identities: baseline Potential/Fleet marginal storage values, alternative Potential/Fleet marginal values, original and alternative Fleet−Potential values, change, exact sign indicator and sign-preservation flag.

Summarize:
1. Number retaining sign / changing sign **out of 120**, including explicit baseline-positive/alternative-positive counts; record zeros distinctly if encountered.
2. Per-stratum 20-seed means and medians under both profiles; count within-stratum sign flips and maximum absolute contrast changes.
3. All-ensemble descriptive medians and extremes, **not** 120 independent climate confidence intervals or causal estimates.
4. Check all 120 original contrasts against the frozen paired archive to within `1e-8` model USD/kWh-year, fail if any mismatch or duplicate/missing pair.
5. Do not alter the original 480-LP archive. Distinguish original frozen LP case rows (read-only) from 480 *new* conditional LP solutions.

The source-publisher contract remains **instantaneous wind/PV CF samples on the hour**, compared to EFS hour-ending demand. The interpolation is an **unverified input modeling assumption**, not an empirical source correction. Do not claim observed Idaho energy operations, newly independent weather realizations, or source-admitted physical hour-energy integration.

## Workflow and release policy

- Authenticated 240-arm input export: `.github/workflows/paper-s-idaho-input-chronology-diagnostics.yml`, upstream run **47891692714**.
- Six 80-case LP shards plus all-pairs fail-closed summary: `.github/workflows/paper-s-full-120-interval-lp.yml`.
- Optimizer: `src/energy_transition/paper_s_full_120_interval_lp.py`.
- Frozen-baseline exact-matched aggregation: `src/energy_transition/paper_s_full_120_interval_lp_combine.py`.
- Code tests: `tests/test_paper_s_full_120_interval_lp.py`.
- Initial workflow run: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963349

**No result may be promoted into manuscript unless all six workers and all-120 original-effect reconciliation pass and an archived 120-pair CSV/manifest exists. Keep Paper S PR #2 Draft; empirical hourly physical admission remains BLOCKED.**
