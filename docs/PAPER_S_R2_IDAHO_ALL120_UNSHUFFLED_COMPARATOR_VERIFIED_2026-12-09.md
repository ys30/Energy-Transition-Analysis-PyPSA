# Paper S R2 — FULL 120 original Idaho shuffles paired with source-year-identical unshuffled 4h→8h LP controls

**CI success:** [48384559402](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48384559402); archived [artifact 16326980256](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48384559402/artifacts/16326980256). Uses read-only [original 480-LP, 120-pair source](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093), independently source-reconciled [Phase XI recovery](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122), separately wind/PV equal-annual-energy [unshuffled 120-LP controls](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271), and exact source-year/single-seed six-pair [pilot verification](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383885203). **No new LP solved.**

## Six original source-year / perturbation-mode strata

| Source weather year | Mode | Unshuffled source-year Δ | 20-seed shuffled mean Δ | Median of shuffled minus matching original-year Δ | Negative changes |
|---|---|---:|---:|---:|---:|
| 2010 | month-stratified days | +0.51979 | +0.28812 | −0.23585 | 19/20 |
| 2010 | week blocks | +0.51979 | +0.16507 | −0.33882 | 20/20 |
| 2011 | month-stratified days | +0.94228 | +0.66078 | −0.28592 | 20/20 |
| 2011 | week blocks | +0.94228 | +0.13751 | −0.77984 | 20/20 |
| 2012 | month-stratified days | +0.28370 | +0.18938 | −0.06116 | 15/20 |
| 2012 | week blocks | +0.28370 | −0.00868 | −0.30358 | 17/20 |

Units: illustrative model USD/(additional storage kWh-year). Δ means Fleet-minus-Potential model duration value after *separately equalizing wind/PV annual available energy*, i.e. a specified source-conditional rescaling intervention **that changes effective renewable technology nameplate**.

Across the three actual source-weather-year ×20 fixed seed replicates per mode, **54/60** within-month day shuffles and **57/60** week-block shuffles had a lower value contrast than the *identical original source year's unshuffled* reference. The respective medians of the 60 paired perturbation-minus-unshuffled contrasts were **−0.228227** and **−0.440086** model USD/(added storage kWh-year). These are descriptive summaries of 60 synthetic transformations within THREE source years, **not** n=60 independent observed years.

The CI verified exactly **120 unique matched original-source permutation cases, 3 actual source weather years, 2 modes, 20 replicates per mode/year**, objective-based Fleet-minus-Potential identity, the year-wise comparison identity, six strata ×20, and that all **six seed-zero original source effects reproduce the independent original 24-LP pilot**, including unshuffled source value identity. Source 120-row CSV SHA256: `5d9e0df27af00848670a7b035ead154b984f6a02176d6825a11b9e1f7b5be7c7`.

## What this adds for uploaded R2 Cc.3

- **Resolved within a specific model-input convention:** the missing **same-source-year, same technological annual-energy normalization, same frozen model** *unshuffled reference* for all original 120 shuffle simulations. This is materially stronger than comparing shuffled three-year effects to a 15-year median of a different design. No historical numerical result was changed.
- **Supports a conditional falsification:** disrupting modeled chronology tends to lower the separate-technology energy-matched fleet-minus-potential duration premium across this particular three-year experiment.
- **Does not establish causal physical mechanism:** permutation disturbs the alignment of available renewable supply and fixed projected 2030 EFS demand and may change seasonal/nonseasonal relationships; weeks and months do not preserve the same global weather structure. The model remains a single-node, fixed-cost SciPy/HiGHS LP. Equal annual wind/PV energy was achieved through scaling effective capacity, not fixing original installed AC nameplate. Only three true source-weather years are present.
- **Not interchangeable with Phase XI 114/120 sign retention:** Phase XI compares two *source point-to-hour input conventions on the same shuffled cases*, whereas the new R2 comparison contrasts **original unshuffled vs shuffled chronology at the original hour convention**. They answer distinct robustness questions and must not be pooled.
- **Still open:** year-level independent confidence region over broader actual climate samples; direct smoothing/correlation/3–7-day variance metrics; source-hour physically certified integration; multi-BA observed validation.

## Cautious manuscript-ready R2 paragraph

> We compared the original Idaho chronology-shuffle LP results with separately wind- and PV-annual-energy-matched, source-year-identical unshuffled controls, rather than with a 15-year pooled contrast from a different scenario. At fixed R=1.5 and 50% wind AC share, 54 of 60 within-month day-block perturbations and 57 of 60 week-block perturbations reduced the Fleet-minus-Potential marginal 4-to-8-hour storage-duration value relative to the unshuffled counterpart of the same source-weather year. The conditional median shuffle-minus-control contrasts were −0.228 and −0.440 model USD per added storage kWh-year, respectively. These 120 deterministic perturbation outcomes originate from only three historical resource-weather years (2010–2012), and no probability of physical climatic performance or unique multi-day mechanism is inferred. The intervention also changes the alignment of renewable resource chronology with fixed projected demand, and original source-time energy integration is an author-defined approximation.

Source reproducibility: [source-only join script](../scripts/paper_s_r2_idaho_full120_unshuffled_control.py) and [workflow](../.github/workflows/paper-s-r2-idaho-full120-unshuffled-control.yml). The corrected review-numbered response must cite this study as **Cc.3, not Phase XI's alternate hourly-energy assumption test**.
