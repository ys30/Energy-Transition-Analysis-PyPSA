# Paper S Phase VIII — verified four-case original-source hourly trace audit

Date: 2026-12-06 (Mountain). **VERIFIED source-reconstructed hourly comparison, not new meteorological evidence.**

## Source and computation chain

- Frozen 480 original LPs: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093
- Phase VIII reconstructed 4 LPs, publisher-authenticated original HDF5 inputs and original frozen SHA-256 permutation identities: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748 — **success**.
- Source and four full 8,760-h LP/greedy/difference hourly trace CSV sets (17 files total): https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748/artifacts/16035822047
- **Independent lightweight rerun of archived trace CSV conservation and four-case differences, no new LP solve**: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47767537005 — **success**.
- Prospective protocol: [PAPER_S_PHASE_VIII_HOURLY_TRACE_RECONSTRUCTION_PROTOCOL_2026-12-06.md](PAPER_S_PHASE_VIII_HOURLY_TRACE_RECONSTRUCTION_PROTOCOL_2026-12-06.md).

## Prespecified sample

Four reconstructions at **2011** source resource year, **month_stratified_days**, **replicate=0**, **seed=20261316**, two geography arms (Potential, Fleet both-tech equal annual energy), and battery durations 4 h/8 h. The LPs are re-solved using the *original* simple Idaho objective and battery assumptions, then each annual charge MWh, discharge MWh, firm MWh, end SOC and illustrated objective are reconciled against the corresponding uniquely keyed row in the frozen 480-LP archive, with annual energy tolerance 1e-5 MWh and original objective tolerance 0.1 illustrative USD. These reconstructed traces were **not present in the frozen annual-only artifact**.

## Source-verified hourly discrepancies

Differences are **independent forward-only greedy minus reconstructed cost-optimal LP**. All model hours are 1-h support and trace lengths are 8,760. A 'different' hour has absolute discrepancy greater than 1e-5 modeled MWh; all figures are read from the independent, successfully completed report job logs.

| Geography | Duration | Hours with different charge | Hours with different discharge | Hours with different SOC | Max absolute hourly charge MWh | Max absolute hourly discharge MWh | Max absolute hourly SOC MWh | Sum absolute hourly discharge differences MWh | Sum absolute hourly SOC differences MWh |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Potential | 4 h | 575 | 1,192 | 2,933 | 1,301.0 | 1,301.0 | 5,204.000 | 857,914.182 | 4,045,074 |
| Potential | 8 h | 120 | 1,236 | 2,693 | 1,301.0 | 1,301.0 | 8,267.375 | 916,695.437 | 4,068,705 |
| Fleet | 4 h | 637 | 1,100 | 2,652 | 1,301.0 | 1,301.0 | 5,204.000 | 826,449.819 | 4,063,814 |
| Fleet | 8 h | 150 | 1,165 | 2,489 | 1,301.0 | 1,301.0 | 8,254.395 | 913,870.362 | 4,190,889 |

Every case also passes annual charge and discharge reconciliation to the reconstructed LP within 1e-5 MWh (actual printed annual differences effectively zero at 1e-10 MWh). Both greedy and LP end SOC at zero for these four particular cases.

## Key finding

**Annual battery charging, discharge and end SOC agreement does NOT imply equal hourly dispatch, even for the unchanged original Idaho cost-optimal LP objective.** In the four matched scenarios, discharge differs in 1,100–1,236 individual model hours and SOC differs in 2,489–2,933 hours, while the annual totals agree to machine precision. This demonstrates substantial schedule timing differences hidden by the previous 480-case annual-mass agreement.

The residual-load greedy policy uses contemporaneous input surplus-to-deficit charging and discharge, whereas the LP chooses among potential hourly operation schedules based on its linear objective. The LP can have **multiple annual-energy-equivalent optimal hourly solutions**; hourly differences alone cannot establish the LP strictly improves value when the original annual objective already agrees. The data do not prove which hours are uniquely determined by the optimization basis. The Phase VII synthetic time-varying value counterexample addresses *a different objective*, and should not be conflated with this frozen constant-price annual result.

## Manuscript-ready paragraph

> We next assessed whether the 480-case agreement in annual storage-energy totals implied equivalent hourly operation. For a preselected frozen 2011 source-weather seed under within-month day chronology permutations, we reconstructed the original 4-hour and 8-hour optimization cases for two separately normalized siting-weight arms, obtaining four 8,760-hour LP dispatch trajectories after validating the replayed annual cost and energy accounting against the frozen source artifact. Although the independently implemented SOC-constrained greedy schedule agreed with each reconstructed LP in annual charging and discharging to numerical precision, its hourly discharge differed in 1,100–1,236 hours per case and its end-of-hour SOC differed in 2,489–2,933 hours per case. Maximum absolute per-hour discharge differences reached 1,301 modeled MWh; maximum end-of-hour SOC discrepancies ranged from 5,204 to approximately 8,267 modeled MWh. Thus, agreement in annual stored-energy throughput did not establish equivalent hourly dispatch trajectories even under the original modeled operating-cost specification. These results characterize solution timing and degeneracy in the simplified source-replayed LP rather than independently validating the physical hourly energy integration or identifying a causal renewable-siting mechanism.

## Admission limits

- The four LP traces were reconstructed; original 480-case LP archive had annual totals only. A reproducible source/seed/annual admissibility check guards against silent drift but the reconstruction is still a fresh solver solution and can choose a distinct basis in a degenerate LP.
- This is **four cases from one deterministic source-weather seed**, not a 480-case hourly audit, nor 120 independent climate years.
- Annual energy bookkeeping remains conditional on publisher source profile semantics and fixed 2030 demand versus 2010–12 weather and 2025 installed-fleet geography. Original independently verified *hourly energy-integral physics* and civil clock matching remain outstanding.
- Do not claim all 480 hourly pairs differ or that observed hourly differences reflect physical operating outcomes.
- Keep Paper S PR #2 Draft pending source-clock and physical integration admission.
