# Paper S — wind and PV individually energy matched: source-verified 120 LP follow-up

**Verified GitHub Actions:** [#47494974271](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271), all three five-year LP partitions and final matched-join job passed. Final validation job 145609496574; validated aggregate artifact **15924645070** [download](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271/artifacts/15924645070). This source code is at commit `83e8018e74b5e374925d453ecd2fb72995521e44`.

## What was actually solved

For each four-state × 15-source-weather-year matched pair, use the potential vs EIA 2025 operating-fleet county weights, constant frozen 2030 load, same 4h/8h storage HiGHS problem, reference R=1.5 and 50:50 wind/PV capacity mix. Two *additional independently optimized* LPs per state-year equalize wind **and** PV separately to their corresponding potential-arm annual available-energy integrals. Thus 4 × 15 × 2 = **120 additional LPs**. Other three reference arms (potential, unequal-energy fleet, hybrid-total-equal fleet) are read from the previously successful and separately verified [360-LP artifact](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463942745/artifacts/15911164555). This is not 480 newly solved LPs.

Each technology's effective capacity changes according to its own annual CF ratio, without clipping; the normalized solver source remains within [0,1] while retaining exact physical hybrid availability. The control is **not equal installed renewable capacity**, and is not a unique causal pathway decomposition.

## Source-audited outcomes

Below values are each column's **median of 15 per-year paired valuation differences**, in illustrative model USD per additional battery kWh-year. **Do not subtract or add the medians to assert an exact cross-year identity**; the model's identities hold for each individual year.

| State | Original fleet−potential median | Hybrid-total annual-energy-equal median | Wind/PV separately annual-energy-equal median | Separate-tech positive years | Hybrid-mix residual median (hybrid equal − separately equal) | Energy-level residual median (original fleet − separately equal) |
|---|---:|---:|---:|---:|---:|---:|
| AZ | −0.340861 | −1.861460 | −0.512654 | 1/15 | −1.312342 | +0.351937 |
| CO | +0.410384 | −1.676684 | −0.524095 | 0/15 | −1.171560 | +0.889764 |
| ID | +2.337690 | −0.214235 | **+0.309487** | **14/15** | −0.536797 | +2.034442 |
| WY | +2.636534 | +0.020826 | **+0.707263** | **15/15** | −0.641507 | +2.009045 |

The important scientific correction is that **the hybrid-only energy-equalized fleet output still contains a technology mix/energy allocation difference from potential**, whereas independently equalizing wind and PV energy reveals a smaller but consistently positive residual in ID and WY. On this *specific technology-wise capacity normalization path*, the original positive premiums are substantially diminished (ID 2.338→0.309; WY 2.637→0.707) but not eliminated.

Interpretation: different annual renewable energy levels explain an important part of the original equal-nameplate effect **along this path**, while the independently-normalized shape comparison still reflects the wind and PV's combined chronological mismatch relative to demand and each other. Additional chronology intervention, rather than this comparison alone, is needed to assign any residual to multi-day persistence in particular.

## Additional statistical work required

The new **120-LP** workstream did not itself estimate bootstrap confidence intervals for the independently energy-matched shape contrast or hybrid-mix residual. Before using inferential phrases in the manuscript, compute year-paired source-weather percentile bootstrap intervals from `cc1_60_individual_technology_equal_pairs.csv` with preregistered seed and at least 10,000 draws. Original 15 years are not independent future-climate realizations. Do not borrow old hybrid-only confidence limits.

## Proposed Results wording

> Holding both wind and photovoltaic annual *available* energy individually equal between county-weighting scenarios, while retaining the operating-fleet-weighted within-technology hourly sequences, reduced the original median siting premium from 2.338 to 0.309 model USD/(additional storage kWh-year) in Idaho and from 2.637 to 0.707 in Wyoming. The independently equalized premium remained positive in 14 of 15 Idaho years and all 15 Wyoming years. These results indicate that the difference in modeled annual renewable availability materially influences the original effect, but that smaller differences remain under independently controlled wind and photovoltaic annual availability. They do not uniquely attribute the residual to multiday correlations or establish a capacity-preserving physical intervention.

This report supersedes the prior conjecture that individually matching wind and PV energy would necessarily yield a near-zero effect. The **original 360-LP numerical result remains valid for its own hybrid-total normalization counterfactual**. There is no reason to conceal either result; both must be explicitly distinguished in the revised paper.
