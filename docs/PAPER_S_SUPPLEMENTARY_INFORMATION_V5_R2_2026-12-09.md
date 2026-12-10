# Paper S — Supplementary Information v5 R2 (source-verified author-review candidate, 2026-12-09)

**Companion main text:** [Paper S v5 R2 manuscript](PAPER_S_R2_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V5_2026-12-09.md). The R2 additional tables below are supplementary analyses, not a replacement of previously frozen SI S1–S11. Original SI v3 and earlier files remain unchanged for audit history. **Not yet authorized for journal upload:** full figure embeds, exact physical source-hour integral, author approvals and final source archive still open.

**Scope:** technical audit and robustness tables for the 15-weather-year hypothetical four-state copperplate LP, not independently validated grid dispatch or financial returns. This SI should not be labeled journal-submission ready until figures, references, source hashes and manuscript Word render are reviewed.

## S1. Frozen experimental populations and non-interchangeability

| Cohort | Main comparison | Source-backed scope | Data identity |
|---|---|---|---|
| Original 2010–2013 | county-weight source and hour conversion sensitivity | 96 LPs plus separate 192 LP hour-method comparison | historical four-year subexperiment |
| Full weather-year source | 15 original weather years 2007–2013 and 2016–2023 | source-authenticated 720-LP fixed-demand and separate 720-LP weather-matched-load cohorts | distinct fixed vs historical demand normalization |
| Frozen 3×3 grid | R=1.0, 1.5, 2.0 × AC wind 25%, 50%, 75% | 2,880 freshly optimized LPs, plus source-based reuse; 1,080 4h-to-8h incremental value cases | 4 states, 15 weather years, 2 county weighting schemes |
| CO wind continuity | R=2.0 and 40%, 60% wind AC | 720 new LPs | original 50% retained independently |
| CO hourly dispatch | R=2.0 and wind 40%, 50%, 60% | 180 independently solved optimal LPs; hourly 2012/2023 traces | descriptive SOC/bound and dispatch accounting |
| Annual source-only SOC | state-prescribed R (CO=2.0, others=1.5), wind 50% | 120 8,760-hour source cases, 720 energy-delivery LPs | 24h, 168h, 8760h SOC horizons |
| Common-R SOC sensitivity | R=1.5 in all four states at wind 50% | CO: 180 new LPs; other states: 540 reused LPs | 120 source cases, 60 siting-year pairs |
| ATB screen | 2030 battery extension costs against frozen 3×3 | 19,440 comparisons of same 1,080 duration values to 18 source-labeled hurdles | 12 unique numerical cost thresholds |

| Idaho chronology falsification (Phase VI–XI; separate population) | 2010–2012 historical source weather × two permutation schemes × 20 fixed seeds | 480 original Idaho LPs + **480 new conditional input-integration LPs**; 120 paired value contrasts | **Not** nested within or added to the four-state 1,080-case design |

The four-year 96/192 subexperiments must not be added as additional years of a 15-year source cohort. A positive or negative median difference is not a claim about an empirically installed 2030 fleet.

## S2. County/fleet/source-clock definitions

ReEDS 2022 original wind/utility PV county-class data and county supply curves use authenticated publisher files with MD5 pins in source-backed CI. Resource shapes are historical, and source hourly labels have a native fixed-CST convention requiring careful point-to-hour treatment. Demand is from an authenticated EFS reference HDF5. County potential is based on original resource supply curves; EIA-860 operating-generator county weights refer to the 2025 fleet. Applying them as spatial aggregation alternatives does not reproduce the actual 2023 balancing-authority fleet.

## S3. Colorado R=2 wind-mix local sensitivity

Median within-source-year paired EIA-minus-potential geography contrasts, 15 years; units are illustrative model USD/(additional kWh-year).

| AC wind share | 25% | 40% | 50% | 60% | 75% |
|---|---:|---:|---:|---:|---:|
| CO paired median at R=2.0 | -0.164 | -1.819 | -2.178 | -0.301 | +2.615 |

At 50% wind, the paired effect is lower than both 40% and 60% in 12/15 source weather years; all 15 weather years have negative sampled midpoint curvature. This is not an estimate of a smooth optimum or proof of a unique SOC saturation threshold. The 40/60 cases are actual new source-authenticated LP solves, not accounting-based approximations.

## S4. Colorado hourly descriptive diagnostics

Across Colorado source-year optima, median number of 8h LP hours with charging at rated power and SOC at its energy limit:

| Wind share | EIA charging-bound h | ReEDS charging-bound h | EIA SOC maximum h | ReEDS SOC maximum h |
|---|---:|---:|---:|---:|
| 40% | 1733 | 1872 | 196 | 237 |
| 50% | 1154 | 1333 | 139 | 168 |
| 60% | 624 | 638 | 104 | 90 |

Matched 15-year median EIA-minus-ReEDS *incremental* firm displacement differences (MWh) are -246,794.80, -295,403.17 and -40,894.41 at 40%, 50%, 60%. These are internal LP accounting indicators with solution nonuniqueness caveats, not an exogenous causal mechanism.

## S5. Four-state common-R=1.5 analysis

| State | R | Median EIA minus ReEDS modeled value | Daily r | Weekly r | Annual r | Daily sign | Weekly sign | Annual sign |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AZ | 1.5 | -0.340861 | 0.019414 | 0.958747 | 1.0 | 9/15 | 13/15 | 15/15 |
| CO | 1.5 | +0.410384 | 0.368747 | 0.919659 | 1.0 | 12/15 | 15/15 | 15/15 |
| ID | 1.5 | +2.337690 | 0.143886 | 0.963586 | 1.0 | 15/15 | 15/15 | 15/15 |
| WY | 1.5 | +2.636534 | 0.826549 | 0.952937 | 1.0 | 15/15 | 15/15 | 15/15 |

Original CO R=2.0 at 50% wind: -2.177855 median modeled siting contrast versus CO R=1.5 +0.410384. These medians' sign difference is a conditional scenario observation. Do not report it as a weather-year paired R difference, a p-value, or a real-world fleet siting effect.

## S6. Exact cost screening population and currency limitations

At the lowest 2030 ATB source-pinned hurdle (Advanced, 4% rate), crossings in the 1,080 duration case grid are 213 total: AZ=89, CO=60, ID=34, WY=30. By penetration/wind design: R2.0/wind25% 120/120; R1.5/wind25% 61/120; R2.0/wind50% 32/120; every R1.0, 75%-wind and other unlisted design 0. Moderate 7% hurdle 27.869 has 0 crossings. The 18 labeled hurdles include repeated values; raw 954 crossed rows across 19,440 comparisons are not independent observations. The model firm-generator $90/MWh value is illustrative and not reconciled to ATB 2023 USD.

**Prior SI S7 correction:** In the separate frozen 2,160-row ATB screen the AZ/2020 source-potential Advanced/4% value is **15.122061** model USD/(additional kWh-year), its source-pinned cost threshold is **16.049194** in 2023 USD/(additional kWh-year), and the ratio H/V is **1.06131001**. The superseded incorrectly printed value 3.732231 must not appear in a final submission or Zenodo package. This example belongs to a distinct original baseline population.

## S7. Source-only SOC horizon scope and limits

In the original 120 annual cases, correlations of the input-only siting effect and economic LP paired value effect at daily/weekly/annual SOC horizons were AZ 0.0194/0.9587/1, CO 0.3884/0.9546/1, ID 0.1439/0.9636/1, WY 0.8265/0.9529/1. All four original cohorts combined agreed on signs in 53/60, 58/60, 60/60 years across daily, weekly, annual horizons. Perfect annual correlation follows near-structural objective equivalence, not external causal identification. Fixed-duration deliverable energy must satisfy annual >= weekly >= daily; incremental 8h−4h delivered energy need not.

## S8. EIA-930 diagnostic is only a different-geography source shape comparison

IPCO 2023 BA observed shape, 8,743 valid zero-shift UTC-hour observations: wind Pearson 0.7344 (ReEDS potential weights) versus 0.7335 (EIA 2025 county weights); solar 0.9539 versus 0.9694. A +1-hour solar placebo can increase the correlation and must not be selected as verified clock without source-label confirmation. Idaho state resources and IPCO BA reported generation are not coterminous. These statistics do not validate installed capacity, generation by class or a 2030 electricity market forecast.

## S10. Separate Idaho source-hour chronology and full 120-pair conditional LP audit (Phase VI–XI)

### S10.1. Experimental population, source version and objective

This Idaho-only dataset is analytically separate from the four-state 15-year experimental grid. It uses original publisher ReEDS wind and utility-PV **instantaneous capacity-factor samples on the hour** and 2030 EFS demand **hour-ending MWh/h**, all with native fixed-CST clock labeling. Study designs use three source-weather years **2010–2012** and two chronology-permutation modes (month-stratified days and week blocks), with 20 deterministic permutations per stratum. There are **120 matched pairs**, each containing four frozen optimization cases (Potential/Fleet spatial weighting × 4h/8h storage), totaling 480 *original* LP cases. The new conditional point-to-interval sensitivity consists of 480 additional LP solutions **on the same case identities**. These are not 120 independent weather years or additions to the main study's 1,080 marginal cases.

The hypothetical alternative replaces each renewable point `P[t]` by the mean of `P[t−1]` and `P[t]` **within the same shuffled 24-hour source block**, retaining the original point at the start of each artificial join. The resulting hourly power/energy profile is not an independently measured or publisher-authorized hour-integrated renewable series. Battery power, duration, RTE, fixed projected load and illustrative LP objective remain unchanged.

### S10.2. Six original-versus-assumed-interval matched contrasts

Units: **model USD per added kWh-year** for Fleet minus Potential 4h→8h marginal variable operating-value contrast, not empirical tariffs or monetary returns. Each row contains **20** matched chronology-shuffle seeds.

| Source weather year | Permutation | Original mean | Alternative mean | Original median | Alternative median | Original Fleet-positive /20 | Alternative Fleet-positive /20 | Sign flips /20 | Largest absolute within-seed contrast shift |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2010 | month-stratified day | +0.288117 | +0.297730 | +0.283942 | +0.282862 | 20 | 20 | 0 | 0.088954 |
| 2010 | week blocks | +0.165074 | +0.192718 | +0.180973 | +0.215230 | 17 | 18 | 1 | 0.090240 |
| 2011 | month-stratified day | +0.660778 | +0.651157 | +0.656369 | +0.659901 | 20 | 20 | 0 | 0.102650 |
| 2011 | week blocks | +0.137514 | +0.155968 | +0.162444 | +0.163332 | 15 | 16 | 1 | 0.090770 |
| 2012 | month-stratified day | +0.189382 | +0.220326 | +0.222544 | +0.243618 | 18 | 18 | 0 | 0.077628 |
| 2012 | week blocks | −0.008678 | +0.030752 | −0.019878 | +0.028146 | 7 | 11 | **4** | 0.084126 |

Across all 120 matched pairs, **114 retain** and **6 reverse** the sign under the alternative (95.0% retention). Original Fleet-positive cases number **97/120**; alternative Fleet-positive cases number **103/120**. Equally weighted six-stratum mean contrast changes from **+0.2386978297** to **+0.2581084684**, a difference of **+0.0194106387** model USD/(added kWh-year). The median of *pairwise changes* is +0.0215879650 in the same units and should not be mistaken for the median underlying contrast.

A 2012 week-block **mean sign reversal** (−0.008678 to +0.030752) and four individual sign reversals do not imply a probability of positive impact across future weather years. The 20 seeds represent repeated chronology shuffles using fixed source-year inputs. Phase X's six replicate-zero cases all retained their signs but did not sample the six reversals in the complete study.

### S10.3. Independently reconstructed hourly dispatch and annual-value limits

In a prespecified subset comprising 2011 source weather, month-stratified days, replicate 0, Potential/Fleet and 4h/8h, the original 8,760-hour cost-LP trajectories and independent forward-only greedy schedules match annual battery discharge to numerical precision. Nevertheless, the greedy versus LP discharge schedules differ in **1,100–1,236 hours**, with end-of-hour SOC differing in **2,489–2,933 hours**. Agreement in annual energy accounting does not imply equality of hour-level operation. The LP may have degenerate optima under simplified fixed costs, so hourly differences alone cannot quantify independently verified economic gains or observed dispatch.

### S10.4. Frozen-evidence checks and data availability

The [original 480 LPs (run 47594689093)](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47594689093) are immutable. Publisher MD5 and fixed original 120 permutation SHA256 identities were checked in [source replay 47891692714](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891692714); [six 80-case LP sensitivity shards 47891963349](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47891963349) all passed. [Final recovery audit 47904861122](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122) recomputed each original and alternative pair value from LP objectives and capacities, checked signs and pairwise differences, and reconciled frozen original case evidence to maximum absolute error **9.714451465×10⁻¹⁷** model USD/kWh-year.

The [accepted 120-pair CSV, six-stratum CSV and manifest](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897) are archived separately; the recovered audit avoided downloading a historical frozen ZIP that had returned HTTP 503. The 480 original LP cases were not reoptimized in this recovery. This all-pair audit only establishes **model-internal consistency**, not the validity of hourly physical generation integration, electricity price assumptions, or the relationship between a state copperplate model and an actual BA system.

## S9. Audit references and source artifact identities

- Full 3×3 source: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001
- Wind 40/60 source: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44449229739
- Colorado hourly: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44453880808
- Cost screen: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44463644688
- Annual source-only recovered: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44861775851 (artifact 14692567952)
- Common-R physical comparison: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44919128370 (artifact 14714718140)
- 720×720 fixed/matched comparison: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44919128403 (artifact 14712877100)
- Original SI S7 2020 AZ correction: https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/43678422986
- Original published input data reference hashes and licensing: see `PAPER_S_ORIGINAL_REEDS_DATASET_BIBLIOGRAPHY_74_REFERENCES_QA_2026-11-18.md` in this branch.

**Unresolved gates:** journal-specific reference list and author declaration, matching final figure IDs/numbering, exact internal DOCX and PDF visual QA, third-party license scoping, source/release checksum, and durable deposited DOI. Freeze original solved LP cases and all other projects.

## S11. Pre-submission review boundary, figure/reference provenance and release checklist

- Main version: [v4 pre-submission candidate](PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md); principal cohort four-state, 15 ReEDS v1 weather years, 1,080 4h→8h value scenarios. This differs from Idaho-only 120 matched randomized source-hour cases from three original weather years.
- The [verified Phase XI all-120 recovery artifact](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897) verifies source identities and numerical transformations, **not** measured hourly energy nor independently varying climate years.
- [Existing figure-source map](PAPER_S_V3_EXHIBIT_PROVENANCE_AND_CROSS_REFERENCE_PLAN_2026-12-07.md) distinguishes validated four-year source plots from the required complete 15-year main factorial plot. Do not label the older four-year figure as full 15-year evidence.
- [Corrected 74-reference audit register](PAPER_S_ALL_74_BIBLIOGRAPHY_AUDIT_AND_CORRECTED_REGISTER_2026-12-09.md) preserves legacy numbering, corrects entries [4], [41], [48], [49], [66], and [74], and keeps uncited methodological background separate from actual manuscript References.
- **Open before journal submission:** exact publisher-certified source-hour wind/PV generation integral (or target-journal-approved conditional framing), publisher-specific final numbered figures/tables and accessible source assets, author disclosures, citation final style, source redistribution scope, archival DOI and independently inspected DOCX/PDF.

**SI v4 is a pre-submission author-review candidate, not an accepted journal supplement.**

## S12. R2 uncertainty and annual-energy versus temporal-source evidence (new, source-verified)

### S12.1. Exact 15-source-year paired bootstrap

The existing 540 original year-matched scenario comparisons were resampled 20,000 times within each of 36 (state, R, wind share) cells. Quantiles are descriptive *year-composition* intervals conditional on exchangeability among 15 genuine historical publisher source-weather years. See [original sample manifest and 36-row full CSV](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48382974998/artifacts/16324878177) and [bounded analysis note](PAPER_S_R2_36_CELL_PAIRED_BOOTSTRAP_VERIFIED_2026-12-09.md).

| State | Common R 1.5, 50% wind median | 95% paired-source-year bootstrap interval | Sign-positive weather years |
|---|---:|---|---:|
| AZ | −0.3409 | [−0.5570, +0.0696] | 6/15 |
| CO | +0.4104 | [−0.1688, +0.6410] | 11/15 |
| ID | +2.3377 | [+1.8069, +2.6604] | 15/15 |
| WY | +2.6365 | [+2.4035, +2.8703] | 15/15 |

### S12.2. Wind- and PV-separately energy-matched LP counterfactual

Original sources are the independently verified **360 LP** across original potential, actual-fleet and total-hybrid-energy-equalized treatment, supplemented by another **120 independently solved LPs** with wind and PV separately equalized on **each of four states × 15 source-years**. Thus source-year paired values comprise 60 year-state cells. This path changes **effective renewable capacity** rather than preserving the installed AC nameplate and is not a unique Shapley, causal, or climate inference.

| State | Original Fleet–Potential median | Individually wind/PV energy-equal median residual and 95% source-year interval | Technology annual-energy-level residual median and 95% interval | Tech-equal positive years |
|---|---:|---|---|---:|
| AZ | −0.3409 | −0.5127 [−0.7392, −0.1758] | +0.3519 [+0.2048, +0.4261] | 1/15 |
| CO | +0.4104 | −0.5241 [−0.8573, −0.3986] | +0.8898 [+0.5627, +1.1949] | 0/15 |
| ID | +2.3377 | +0.3095 [+0.0608, +0.5280] | +2.0344 [+1.6385, +2.1329] | 14/15 |
| WY | +2.6365 | +0.7073 [+0.5509, +0.7694] | +2.0090 [+1.7179, +2.2523] | 15/15 |

Source-level numeric identities hold per year, **not** when medians of different component distributions are added. Reuse [original 120-LP source artifact](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271/artifacts/15924645070) and [new independently checked paired-year intervals, 20,000 resamples](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383540768/artifacts/16324718871). The 2025 generator geography, fixed 2030 EFS demand and historic 15 source-weather-year inputs are not physically contemporaneous.

### S12.3. Full original 120 Idaho shuffled results versus exact source-year no-shuffle model controls

The full 120 source-authenticated original shuffled cases (3 actual source-weather years ×2 modes ×20 seeded perturbations) were joined with each source year's separately wind- and PV-energy-matched **unshuffled** LP value. Independently verified seed-zero original 24-LP pilot pairs exactly matched, and the within-source-year counterfactual identity was checked. Each row is Fleet-minus-Potential model USD per additional storage kWh-year.

| Weather source year | Perturbation | Same-year unshuffled | Mean of 20 shuffled | Median shuffled minus same-year unshuffled | 20 seeded changes below control |
|---|---|---:|---:|---:|---:|
| 2010 | month-stratified day blocks | +0.51979 | +0.28812 | −0.23585 | 19/20 |
| 2010 | week blocks | +0.51979 | +0.16507 | −0.33882 | 20/20 |
| 2011 | month-stratified day blocks | +0.94228 | +0.66078 | −0.28592 | 20/20 |
| 2011 | week blocks | +0.94228 | +0.13751 | −0.77984 | 20/20 |
| 2012 | month-stratified day blocks | +0.28370 | +0.18938 | −0.06116 | 15/20 |
| 2012 | week blocks | +0.28370 | −0.00868 | −0.30358 | 17/20 |

Across each mode's 60 synthetic perturbations (NOT independent climates), the median matched time-order change was −0.228227 (54/60 below original) for day blocks and −0.440086 (57/60 below original) for week blocks. These are source-conditioned comparisons whose permutations additionally change renewable versus fixed projected demand alignment. See [full 120-year-paired source artifact and manifest](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48384559402/artifacts/16326980256), [full Cc3 note](PAPER_S_R2_IDAHO_ALL120_UNSHUFFLED_COMPARATOR_VERIFIED_2026-12-09.md). This is **not** the same test as the earlier two-source-hour-integration-convention 114/120 sign retention; the two experiments must remain distinguishable.

### S12.4. R2 caveats and remaining methodological admissions

- Main 15 historical ReEDS source-weather years are fixed samples, not a probability distribution over future climates; 20 seeded Idaho perturbations within each of only three years are pseudo-replicates for climate inference.
- The technology-by-technology annual-energy normalization intervention changes effective renewable nameplate and cannot uniquely attribute any residual to multiday scarcity, geography or smoothing.
- No independently verified **physical hour-integrated** wind/PV energy corresponding to the fixed EFS hour-ending MWh/h load has been admitted. All source point-to-interval schemes remain model assumptions.
- The single-node custom SciPy/HiGHS LP omits nodal transmission constraints, demand uncertainty, resource investment portfolio endogenous choice and actual observed battery profits.
- Figure and table references from the uploaded **different-version** Applied Energy-style R2 review are not directly substitutable for current source-stable v5 figures. The review's Shapley Figure 3/Table 8 and 43–77% summary are *not* present in the currently frozen source v4 study.
- External EIA-930 2023 IPCO BA test versus 2025 installed-fleet county weights remains mismatched; 2023-only generator vintage and 7-day block comparison/second BA have not been admitted.
- Coauthor/author approval, journal layout, cost currency conversion, third-party archive license and archival DOI remain independently required.

### S12.5. Original raw-year SOC correlation intervals and Spearman rank sensitivity

A new [source-verification report](PAPER_S_R2_SOC_HORIZON_CORRELATION_INTERVALS_VERIFIED_2026-12-09.md) and [original 60-pair source artifact](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48387097932/artifacts/16326873275) report 12 Pearson original-year descriptive percentile intervals and independently calculated Spearman rank correlations. Each state has 15 **within-weather-year** matched geography effects under common **R=1.5, wind 50%**, not the earlier state-specific R=2 Colorado horizon analysis. All percentile intervals use 20,000 seeded resamples of real paired source-year rows, never randomizations of published summary r or 120 Idaho pseudo-weather permutations.

| State | SOC reset window | Original Pearson r | 95% descriptive source-year bootstrap interval | Spearman ρ |
|---|---|---:|---:|---:|
| AZ | 24 h | +0.0194 | [−0.6802, +0.4697] | −0.1429 |
| AZ | 168 h | +0.9587 | [+0.9204, +0.9843] | +0.9464 |
| AZ | 8760 h | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| CO | 24 h | +0.3687 | [−0.1971, +0.8357] | +0.3536 |
| CO | 168 h | +0.9197 | [+0.7952, +0.9692] | +0.9107 |
| CO | 8760 h | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| ID | 24 h | +0.1439 | [−0.3647, +0.5992] | +0.1321 |
| ID | 168 h | +0.9636 | [+0.9149, +0.9894] | +0.9643 |
| ID | 8760 h | +1.0000 | [+1.0000, +1.0000] | +1.0000 |
| WY | 24 h | +0.8265 | [+0.4664, +0.9505] | +0.6750 |
| WY | 168 h | +0.9529 | [+0.8270, +0.9848] | +0.9107 |
| WY | 8760 h | +1.0000 | [+1.0000, +1.0000] | +1.0000 |

**Critical noncausal identity:** The 8760 h original source-transfer maximizing problem is nearly a linearly equivalent fixed-cost optimization to the original annual economic objective; the perfect r is a model algebra check and must **not** be portrayed as independent evidence of a physical hourly persistence mechanism, climate sampling confidence or external grid validation.

[CI source run](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48387097932), [12-result CSV and source SHA manifest](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48387097932/artifacts/16326873275). Physical source-point-to-hour integral and observed-generator vintage matching remain unverified.

### S12.6. IPCO BA observed-2023 deseasonalized source-shape and seven-day block intervals

The 2023 IPCO source-hour verification [CI 48395243117](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48395243117) used exactly 8,743 original valid UTC matched source-hour pairs **per fuel**, with EIA-930 IPCO adjusted reported solar/wind MW versus original native ReEDS source-weighted instantaneous county wind/PV CF. The 2025 county distribution was extracted only from EIA-860 generators of **OP** status; this does **not** imply 2023-vintage in-service fleet reconstruction or equal Idaho/IPCO boundaries. Each original source series was normalized by its 2023 matched-hour mean; the residual was computed from original month × fixed CST UTC−06 local-hour climatology, held fixed in subsequent resamples.

For each fuel, 2,000 seed-stable bootstrap resamples retained the same observed and modeled paired hour indexes, sampling **contiguous 7-calendar-day moving windows within each original local month** until each month contained its original number of available source hour records (possibly truncating the last drawn window). Correlations were calculated on resampled original pre-deseasonalized residual triplets, and intervals are percentile 2.5/97.5 quantiles of **the directly paired EIA-minus-potential Δr distribution**, not the difference of separate correlation CI bounds.

| Fuel | Original source-potential residual Pearson r | EIA2025 county-weight residual Pearson r | EIA−potential Δr | 95% month-stratified 7-day block percentile interval |
|---|---:|---:|---:|---:|
| Solar | +0.819215 | +0.906099 | **+0.086884** | **[+0.069592, +0.104568]** |
| Wind | +0.699004 | +0.697541 | **−0.001463** | **[−0.016615, +0.021923]** |

The previously source-verified **one-day** block residualization sensitivity returned solar [+0.069617,+0.107404] and wind [−0.022566,+0.020352], conditional on the *same single observed 2023 BA series*. Seven-day and one-day intervals are not independent experiments, and neither accounts for uncertain month×hour climatology fitting.

This addresses the reviewer request for a **seven-day serial-correlation-aware descriptive interval** only. The source holds **one observed 2023 weather year and a 2025 generator geography**; 2023 same-vintage BA-coded site capacities, a comparable second BA, and physically harmonized original instantaneous ReEDS samples versus EIA hour-ending adjusted MW remain separate **OPEN** requirements. There is no claim of measured 2030 battery value or general model deployment accuracy. Source details and SHA manifest: [R2 seven-day verified evidence](PAPER_S_R2_IPCO_2023_SEVENDAY_RESIDUAL_INTERVALS_VERIFIED_2026-12-09.md); [authentic CSV artifact](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48395243117/artifacts/16330552735).


### S12.7. Original-source county smoothing and 72–168 h spectral diagnostics: narrow 2012/2023 pilot (R2 T7)

A source-authenticated, input-only pilot evaluates four states (AZ, CO, ID, WY), two technologies (wind, PV), two genuine source years (2012 and 2023), and two county-weight schemes (original ReEDS resource-potential county weights versus **2025 EIA-860 OP-only operating-generator county weights**). These yield **32 original-source cells and 16 exactly matched within-state/technology/year contrasts**; they do *not* imply 16 independent source-weather years. County resource-class CF were within-county potential-capacity weighted; the final county distribution is varied without changing each county's within-class composition. Original publisher on-the-hour instantaneous CF samples are used without endpoint or trapezoidal hour integration.

The spatial damping estimand is `S = 1 − Var_t(Σ_i w_i C_i(t)) / Σ_i w_i Var_t(C_i(t))`, reported alongside effective county number `N_eff = 1/Σ_i w_i²`. For 72–168 h temporal frequencies, a Parseval-consistent one-sided spectrum gives both absolute variance within the band and the fraction of overall series variance in that band. All source classes, time arrays, and EIA OP-status county-share inputs passed original-data QA; four synthetic tests and the 32-cell/16-pair structural and source SHA checks passed in [run 48393865087](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48393865087), [CSV/manifest artifact 16332346152](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48393865087/artifacts/16332346152).

| Technology | Median S, ReEDS potential (8 source-year/state cells) | Median S, 2025 OP-fleet weights (8 cells) | Median *paired* ΔS (fleet minus potential) | Median paired Δ absolute 72–168 h band variance | Median paired Δ band-fraction |
|---|---:|---:|---:|---:|---:|
| Wind | 0.460768 | 0.277588 | −0.210938 | +0.004300 | −0.009308 |
| PV | 0.072492 | 0.041339 | −0.022141 | +0.000117 | +0.001227 |

Across all 16 contrasts the county-weight substitution **reduced S in 16/16** (ΔS range −0.240453 to −0.015579), reduced N_eff in 16/16 (range −28.9853 to −5.0207), and **increased mean instantaneous source CF in 16/16** (ΔCF range +0.000517 to +0.084177). Absolute 72–168 h band variance increased in **15/16**; the band share increased in only **9/16**. Reported median values are descriptive summaries of the original input cohorts; medians of separate schemes are not the median paired Δ, and these observations do not constitute independent external validation or confidence intervals for future climates. Wind AC and PV DC CF denominators remain separate.

**Mechanistic limit:** the 2025 OP-fleet weighting simultaneously changes source CF mean, weight concentration (N_eff), direct spatial smoothing, and spectrum; no independent intervention isolates a unique multi-day effect. These 16 records have **not been paired to the independently optimized LP storage-value changes in the same design**. Therefore do not interpret the 72–168 h spectral effects as demonstrated *causes* of 4→8 h storage value differences. ReEDS instantaneous CF are not publisher-certified hour-integrated MWh; the 2025 fleet weights do not describe observed generator locations in 2012 or 2023. Full 15-year expansion, matched LP explanatory analysis, and physical time integration remain open acceptance gates.



### S12.8. Same-source-year LP linkage of county smoothing (exploratory eight-cell subset)

The authenticated R2 county smoothing source artifact was joined by exact **state, source-weather year and technology**, and its wind/PV paired descriptors were then widened into eight distinct 4-state × 2-year LP outcome records. LP comparisons were restricted to the independently reoptimized original **R=1.5, 50% AC wind** design, matching authentic main source `540_paired_siting_effects.csv` to the separate-technology energy-equalized `60_individual_technology_equal_pairs.csv`. All 60 original raw-value year pairs reconciled numerically (maximum discrepancy **1.56×10⁻⁹** model USD/(added kWh-year)), and all 8 pilot state-year rows matched both wind/PV smoothing records. No new LP solve was performed. Exact row values and original artifact links are reported in [the verified source-join ledger](PAPER_S_R2_COUNTY_SMOOTHING_EXACT_LP_JOIN_8_ROWS_VERIFIED_2026-12-10.md).

For the eight original siting-value outcomes, **5/8 were positive** despite **8/8 wind ΔS and 8/8 PV ΔS being negative**. Following separate wind/PV annual-energy matching, only **4/8** value contrasts were positive. Descriptive eight-row wind ΔS Pearson correlations with the original and separately energy-matched value contrasts are **+0.676** and **+0.792** respectively; concomitant wind mean-CF differences correlate **+0.880** and **+0.837**, so no independent smoothing effect is identified. Wind absolute 72–168 h band-variance differences correlated only **+0.332** and **+0.365**, respectively. Within-state 2023-minus-2012 correlations over **only four states** are especially unstable (wind ΔS versus equal-energy LP change Pearson **+0.624**, Spearman **+0.200**). Do not treat these post-hoc exploratory associations as a mediation test or publish p-values/parametric regressions from eight correlated observations. The technology energy-equal intervention also rescales effective technology capacity and is not a fixed-nameplate, uniquely shape-only causal intervention.

**Reviewer T7 classification:** direct county variance and spectrum **verified**, exact two-year matched LP linkage **verified**, generalizable causal 3–7-day storage mechanism **not established**. All instantaneous-source-hour, geography/vintage and external BA constraints from S12.7 remain in force.
