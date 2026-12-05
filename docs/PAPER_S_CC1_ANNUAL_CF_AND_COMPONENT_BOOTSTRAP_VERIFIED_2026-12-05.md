# Paper S — Cc.1 reviewer-required annual CF and energy-vs-shape intervals (verified)

**Successful source-attested CI:** [run #47494028903](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494028903), job 145592950800, artifact **15921614564** `paper-s-reviewer-Cc1-verified-CF-energy-shape-bootstrap`. The inputs came directly from the *successfully re-optimized* 360-LP annual-energy intervention [run #47463942745](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47463942745), artifact **15911164555**, and not from guessed or regenerated values. The postprocessor checks all 60 state-year triples, all 120 CF records, exact per-year path identity, and 15 original source weather years. Reproducible descriptive paired bootstrap (10,000 draws/state, seed 20261204).

## Verified 15-year AC mean capacity factors

Hybrid is 50% wind / 50% AC-normalized utility-scale PV, R=1.5, fixed 2030 demand. Entries are averages of the fifteen annual average CF values (not necessarily observed 2025 fleet output). The two wind and PV scheme values are in the same hybrid capacity basis.

| State | Potential wind | Fleet wind | Potential PV | Fleet PV | Potential hybrid | Fleet hybrid | Fleet / potential hybrid |
|---|---:|---:|---:|---:|---:|---:|---:|
| AZ | 0.223140 | 0.251360 | 0.337985 | 0.342978 | 0.280563 | 0.297169 | 1.059188 |
| CO | 0.282297 | 0.336719 | 0.300205 | 0.301471 | 0.291251 | 0.319095 | 1.095601 |
| ID | 0.231169 | 0.277653 | 0.265030 | 0.278607 | 0.248099 | 0.278130 | 1.121043 |
| WY | 0.340460 | 0.412035 | 0.274203 | 0.281071 | 0.307331 | 0.346553 | 1.127621 |

## Verified descriptive uncertainty of the *path-specific* LP intervention

Units model USD per added battery kWh-year. The original unscaled contrast `total` equals `shape + energy-level` **for each matched state-year**. The entries below are individual distributions' **separate 15-year medians**, so their medians **must not be added together**. CF is held at its source year 8760h series; fleet-equal-energy reweights *effective renewable power* using the ratio of potential to fleet annual availability, thus it does **not** hold installed nameplate fixed in that third arm.

| State | Original total median [95% resampling interval] | Equal-energy normalized shape median [95% resampling interval] | Energy-level residual median [95% resampling interval] | Shape positive years /15 | Energy positive years /15 |
|---|---|---|---|---:|---:|
| AZ | -0.340861 [-0.557030, +0.169151] | -1.861460 [-2.140140, -1.462363] | +1.471866 [+1.376954, +1.738455] | 0 | 15 |
| CO | +0.410384 [-0.168801, +0.640985] | -1.676684 [-2.115406, -1.501001] | +1.925340 [+1.713075, +2.347498] | 0 | 15 |
| ID | +2.337690 [+2.096872, +2.660434] | -0.214235 [-0.468682, +0.062763] | +2.530824 [+2.293920, +2.721268] | 5 | 15 |
| WY | +2.636534 [+2.403476, +2.870342] | +0.020826 [-0.138290, +0.168922] | +2.650553 [+2.380147, +3.096493] | 9 | 15 |

**Caveats:** The 15 years are not independent future climate samples. Bootstrap intervals are descriptive; do not treat zero-crossing as a stand-alone test of a physical mechanism. These are deterministic, paired LP scenario comparisons under two different fleet-aggregation schemes. The positive energy-level residual reflects this normalization path, not a universal causal allocation invariant to the order of interventions. Neither a verified physical Idaho clock nor 2023-vintage location-weighted external BA check is established by this experiment.

## Direct impact on the manuscript and referee reply

- Cc.1: **resolved for annual CF reporting and specified equal-energy controlled LP experiment**; explanatory interpretation must be substantially revised.
- Cc.2: Cc.1 component uncertainty now **descriptively quantified**. Pearson-r uncertainty and time-matched external validation still pending.
- Abstract, §1.5, §3.2–3.3, §4.1–4.3, §4.6, Conclusions: withdraw causal wording that the +67–77% value difference is driven mainly by multi-day temporal alignment. The earlier weekly horizon correlations describe a characteristic of *original unequal-energy scenario inputs*; they cannot uniquely identify a timing channel.
- New robust model result: All four EIA-weighted annual mean hybrid CFs are higher (5.9% AZ, 9.6% CO, 12.1% ID, 12.8% WY). Under equal annual renewable availability, Idaho and Wyoming's positive original siting premium no longer appears at comparable magnitudes (ID shape median -0.214; WY +0.021), and their shape intervals include zero.
- Do not describe this as economic returns from actual facilities or as a physical weather attribution. The source data reflect ReEDS potential and EIA 2025 operating fleet county *weights*, not 2030 operating geography.

## Reproduction

[Artifact download](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494028903/artifacts/15921614564)

Includes `paper_s_Cc1_4state_counterfactual_paired_bootstrap_and_CF.csv`, `paper_s_Cc1_60_state_year_paired_CF.csv`, `paper_s_Cc1_120000_bootstrap_draws.csv.gz` and `paper_s_Cc1_postprocess_manifest.json`. The source 360-LP audit includes `paper_s_360_equal_energy_lp.csv`, `paper_s_60_counterfactual_pairs.csv` and `paper_s_120_mean_annual_CF.csv`.
