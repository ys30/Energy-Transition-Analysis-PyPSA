# Paper S — independent wind/PV annual-availability control (reviewer Cc.1 follow-up)

## Current status
New **120-LP source-authenticated GitHub workflow submitted**: [run #47494974271](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271). As of submission, its status was **queued**, and it has **no verified final results**. Earlier malformed job-ID workflow run #47494935742 failed validation *before any compute*; corrected job ID in commit `83e8018e74b5e374925d453ecd2fb72995521e44`. Do not infer successful numeric results from queue status.

## Scientific design and why this is different
The original 360-LP Cc.1 counterfactual matches **total hybrid** annual available renewable energy by applying one common capacity multiplier to the operating-fleet hybrid series; thus, although total wind+PV energy matches, the *relative annual share of energy supplied by wind and PV can differ*. This second experiment matches the energy of **each technology separately** under EIA-operating county weights and independently solved 4h/8h batteries.

For state s, year y and technology j, set `k_j(s,y)=sum_t CF_j,potential(t) / sum_t CF_j,fleet(t)` and construct annual-energy-equalized fleet renewable availability `A_t = R L_peak [0.5 k_w CF_w,fleet(t) + 0.5 k_PV CF_PV,fleet(t)]`. Both available wind and PV annual energy are individually exactly matched to the potential-reference under the original 50:50 *installed-capacity* assumption. Because the solver expects a CF capped at 1, reexpress any composite supply exceeding this as `R'=R*max(1,max_t composite)` and `CF'=composite / max(1,max_t composite)`, preserving *exact* supply energy rather than clipping it. The third arm therefore **changes effective wind/PV installed capacities separately**.

The new intervention carries no timezone fix, no source-hour reordering, and no physical claim about realized 2025/2030 output. A county-weight scenario is not an observed true 2030 fleet.

## LP budget and audit
- Four states: AZ, CO, ID, WY
- Original 15 ReEDS source years 2007–2013 and 2016–2023, fixed 2030 demand
- Three independent five-year partitions × 40 LP = **120 additional 4h/8h LPs**
- Source loader and input digests recycled from successful 360-LP Cc.1 workstream [run #47463942745](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463942745)
- At final aggregation, download the original *validated* 60 state×weather-year trio of `potential`, `fleet`, `fleet_equal_hybrid_energy` results; reject missing source years, nonoptimal LP, excessive primal residual, or incomplete 4/8h pair. New 120 LP + existing validated 360 controls form four-arm side-by-side analysis **without spuriously claiming 480 new solves**.

## Key falsification comparison
1. `original total = V_fleet - V_potential`
2. `total-hybrid equal = V_fleet_equal_hybrid - V_potential` (old equal-energy analysis)
3. `separate-tech equal = V_fleet_wind_and_PV_separately_equal - V_potential` (new comparison)
4. `hybrid-mix residual = V_fleet_equal_hybrid - V_fleet_wind_and_PV_separately_equal`
5. `technology-availability residual = V_fleet - V_fleet_wind_and_PV_separately_equal`

All five are *path-dependent stylized-model comparisons*, not unique causal parameters. If the new separate-tech-equal shape effect remains near zero in Idaho and Wyoming, the original conclusion about energy-quality confounding strengthens. If it changes materially, the wind/PV energy-mix imbalance is itself important. Never subtract medians when the inferential target is the paired median; avoid causal claims from association-only weekly horizon correlations.

## Publication gate
The source 360-LP Cc.1 result with the original total-hybrid normalization remains validated; the new control is **not yet validated**. Until this run passes and produces a 60-pair artifact, neither the Abstract nor Supplementary should contain numerical claims about separately matched wind and PV energy. Keep manuscript's revised key finding: fleet siting weights change both average renewable availability and time structure.
