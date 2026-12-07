# Paper S v3 — exhibit allocation, actual artifact provenance and cross-reference gate

Date: 2026-12-07. **Editorial exhibit plan based on existing verified outputs, not a claim that journal-ready figures or captions have been rendered here.**

## Principle

The four-state, 15 historical-weather-year study with 1,080 incremental duration-value cases remains the **main** experimental population. The 2010–2012 Idaho 120 chronologically permuted paired source-sensitivity cases are a **separate falsification cohort**. Do not combine sample counts, forecast probabilities or statistical independence claims. Main v3 is [here](PAPER_S_INTEGRATED_ENGLISH_MANUSCRIPT_V3_2026-12-07.md), SI v3 is [here](PAPER_S_SUPPLEMENTARY_INFORMATION_V3_2026-12-07.md).

## Candidate main exhibits (number assignment pending final target-journal layout)

| Planned slot | Point to communicate | Required native evidence | Proposed main-text mention | Current editorial admission |
|---|---|---|---|---|
| Figure 1 | Original ReEDS county CF and supply-curve weighting versus 2025 EIA operating-county weighting; time source and synthetic 2030 demand flow | Publisher provenance [run 42962740548](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/42962740548), county audit [run 43124063185](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/43124063185) | Methods 2.1–2.3 | **Diagram not yet authored/visually checked**; use explanatory figure only with source assumptions explicitly labeled |
| Figure 2 | Four-state storage value response to source-weather years and county weighting | Historical 96-LP four-year panels [run 43288856607](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/43288856607), artifact [13976367223](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/43288856607/artifacts/13976367223) | Results 3.1 as **illustrative four-year subset**; not 15-year complete population | Verified plot source **but only 2010–2013, and for a specified trapezoidal hour assumption**; must not label as complete 15-year primary figure |
| Figure 3 | Colorado R2.0 25/40/50/60/75% modeled value contrast and nonlinear middle-valley shape | Verified 3×3 [run 44209543001](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001), 40/60% [run 44449229739](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44449229739) | Results 3.2 | **Figure requires specific final artifact choice and visual QA**; report 15-year paired medians and 12/15 local valley without interpolating untested conditions |
| Figure 4 | Main full 15-year 3×3 renewable ratio × wind share × county weighting effect | Verified original 2,880 LPs and 1,080 marginal cases [run 44209543001](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001) | Results 3.1–3.3 | **Main exhibit should prioritize this 15-year grid**. Do not substitute the separately available four-year 96-LP figure without explicit four-year label; final plot artifact and caption need verification |
| Figure 5 / Table 2 | Conditional 2030 ATB marginal storage-extension threshold screening | Verified [run 44463644688](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44463644688) and [source-v2 costs](PAPER_S_ATB2025_V2_2030_SOURCE_VERIFIED_COST_SCREEN_2026-11-14.md) | Results 3.4 | Only illustrative hurdle 16.049 ATB 2023 USD/(added kWh-year), 213/1080 exceedances; model variable-cost numeraire not independently harmonized |
| Figure S1 / Table S10 | Idaho full 120-pair time-integration sensitivity: six-stratum table, 114/120 direction agreement and six flips | Six 80-case conditional LP shards [run 47891963349](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963349), final cross-shard matched archive [run 47904861122](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122), artifact [16097561897](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897) | Results 3.7, SI S10 | **SI table is present, verified**. A new figure is optional; separate from main 15-year study |
| Figure S2 | Four-case 2011 Idaho greedy-vs-optimal hourly SOC disparity | Original four 8,760-hour verified LP traces [run 47760857748](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47760857748) and Phase VIII [report](PAPER_S_PHASE_VIII_2011_FOUR_CASE_HOURLY_DISPATCH_VERIFIED_2026-12-06.md) | SI S10.3 | Optional supplemental visual; source trace provenance exists, **no newly rendered/visually audited figure claimed** |

## Main tables

- **Table 1:** concise source and modeling controls: 15 ReEDS v1 source years **2007–2013, 2016–2023**; 2030 fixed modeled load; 2025 EIA county-weight metadata; AC-normalized installed-renewable ratio R=1/1.5/2; wind share 25/50/75%; 4h/8h storage; RTE 0.90; cost coefficients 5 and 90 model USD/MWh; **custom SciPy/HiGHS copperplate LP**.
- **Table 2:** estimated effects and central scenario results rather than a free-standing investment case. Maintain CO R2 wind50 paired median −2.178 and CO R1.5 wind50 +0.410 as separately calculated medians; do not subtract to claim a directly paired marginal interaction unless matched contrasts actually computed.
- **Table 3:** if journal space permits, ATB screen numerator/denominator 213/1080, separate 19,440 comparisons from 18 labeled (12 numerically distinct) thresholds. Label source cost year and model numeraire mismatch.
- **Table S10:** separate Idaho six-stratum mean/median/positive/sign-flip full table; already in SI v3.

## Required figure-caption qualifiers

1. State **source weather years vs projected-demand year vs observed fleet-weight year**; no synced observed system or 2030 forecast is implied.
2. Say **modeled cost-avoidance / kWh-year**, not real wholesale price, arbitrage profit or investment return.
3. Disclose wind/PV **instantaneous** CF versus hour-ending load for all figures using inferred hourly energy. Trapezoid and endpoint hold are not publisher-certified hour-integral measurements.
4. Tag figure numerators with the appropriate design denominator: 15 source weather years, four-year 96-LP subset, 1,080 main marginal cases, or 120 distinct permuted Idaho model pairs.
5. Explain effective county-weight comparisons refer to historic available resource versus 2025 observed operating county capacity fractions, not contemporaneous causal intervention.
6. Annotate whether plot is newly rendered, older verified artifact, or unrendered editorial proposal. Do not imply this plan itself proves plotted aesthetics or finalized publisher figure standards.

## Completion gate

A separate mapping of exact figure filenames and actual main/SI reference numbers is still required after selecting the target journal and rendering the final draft. The source artifacts above establish provenance but **do not substitute for figure-file inspection, caption QA or cross-reference checks**.
