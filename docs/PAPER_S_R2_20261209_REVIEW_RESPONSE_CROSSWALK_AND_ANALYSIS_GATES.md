# Paper S — Applied Energy-style second-round mock review (2026-12-09): v4 reconciliation and corrective program

**Decision: MAJOR REVISION; not yet journal-upload authorized.** This assessment is taken from the user's uploaded *NatureReview_PaperS-AE-R2_20261209* (four reviewers, tasks T1–T17). It must NOT be treated as an actual decision from Elsevier or Nature; this is an external multi-perspective simulated review.

## Critical version reconciliation: R2 document ≠ frozen repository manuscript v4

The uploaded report identifies a manuscript titled **“Operating-fleet siting weights raise the value of longer battery storage”**, with **SI Note S14, Table 8, Shapley estimates, 43–77% uplift and a Fig. 3 with 15-year means**. Current GitHub [v4 main](PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md) has title **“Weather-Year, Renewable Mix and County-Weight Dependence of Modeled Four-to-Eight-Hour Battery Operating Value”** and [v4 SI](PAPER_S_SUPPLEMENTARY_INFORMATION_V4_2026-12-09.md) has sections **S1–S11**, not S14. The current Figure 3 is a **Colorado R=2 five-wind-share within-weather-year paired EFFECT with plotted medians**, not the alleged Shapley bar chart. The current Abstract does **not** claim a general benefit from operating-fleet weighting or 43–77% uplift.

**Rule:** reuse underlying scientific criticism, but do **not** transplant conflicting section, figure, numerical or design labels into frozen v4. Do **not** represent different manuscript generations as one paper. R2 references to an Idaho equal-energy normalized S14 are **hypotheses until source-code verified**; they are not automatically facts about the currently frozen Phase XI 120-pair shuffle.

## Three blocking reviewer consensuses

### Cc.1 Quantity (annual CF / renewable MWh) versus chronology (profile shape)

A county-weight change can alter both mean wind/PV CF and temporal covariance. Existing matched siting effect and SOC horizon correlations do **not** isolate which is responsible. Need state × technology × weight × year annual mean CF and valid-hour counts, annual-energy ratio and same-energy fleet counterfactual. Safest estimand: for each state/year/technology at fixed original R and AC wind share, rescale each Fleet *technology-level aggregate CF series* by constant `mean(Potential tech series)/mean(Fleet tech series)`; fix unchanged nameplate AC capacity, all hourly demand and LP parameters, then reoptimize same 4h and 8h battery LPs **with exact time/cost/efficiency convention**. Record original Fleet–Potential, equal-energy Fleet–Potential, and difference as a **sequential intervention decomposition** that depends on which series is normalized first. This is not automatic proof of causal effects of real geographic siting. Do not conflate equal-energy normalization with raw weighted county CF; show both.

**Primary target:** Idaho/Wyoming at R=1.5, wind50, 15 years, two weights × all originally necessary 4h/8h LPs. Confirm actual solver has 2h/4h/8h three-alternative structure before claiming a “180 LP” total. Do not use 120 Idaho shuffled permutations as independent weather replicates. Declare if any annual scaling exceeds physically realizable instantaneous CF bounds; then compare a feasible constrained energy-matching alternative.

### Cc.2 Interval estimates and external scope

[New deterministic 36-cell paired source-weather-year bootstrap](../scripts/paper_s_r2_paired_year_bootstrap.py) computes 20,000 percentile resamples per design cell from **authentic 540 year-paired records**, with fixed random seed. These are **descriptive source-year-composition intervals conditional on treating 15 historical years as exchangeable**; no IID future-climate or uncertainty coverage guarantee. Pairing is within year, not between 120 synthetic chronology rearrangements. Confidence intervals on Spearman/Pearson r require the actual **paired annual SOC horizon and LP effect records** (not inference from summary correlations), and EIA930 IPCO validation requires matching the observed generator fleet vintage and BA boundaries. No 2023-only operating-generator fleet has yet been re-admitted. Recompute 7-day block intervals only from raw aligned 2023 observed BA data and disclose BA–state mismatch; PACE/WACM is optional unless source and mapping permit.

### Cc.3 Idaho shuffle is NOT comparable mechanism intervention by default

Frozen Phase XI [120-pair alternative hour-assumption audit](PAPER_S_PHASE_XI_FULL_120_INTERVAL_SENSITIVITY_VERIFIED_2026-12-07.md) asks whether changing assumed point-to-hour integration flips sign, conditional on the same 120 shuffled source-block inputs. It does **not** compare the original *unshuffled* baseline with each shuffled intervention in an identical source-hour/technology mean CF, R, wind share, storage power and cost setting. Add matched unshuffled three-year baselines **only after** verifying actual original 120-pair parameter vectors and total-year renewable energy normalization. Report exact R/share and both fleet/potential CF and selected assumptions in the new SI note. A reduction of shuffled effect versus a different original-grid effect is not causally identified.

## Crosswalk across all 17 tasks

| ID | Reviewer concern | Frozen v4 relevance | Action/acceptance gate | Current status |
|---|---|---|---|---|
| T1 | Quantity–chronology confounding | **Critical** | Annual CF by technology/state/year + energy-matched 15-year ID/WY counterfactual + new LP audit | OPEN_ANALYSIS |
| T2 | Power fraction and adequacy | Relevant, but **not a network appraisal** | P=0.5 peak and net-load-100h proxy only if claims maintained; otherwise retract procurement and capacity claims | OPEN_ANALYSIS_OR_SCOPE |
| T3 | Small fleet geographic representativeness | Relevant | Generator counts/operable status, county PV capacity, continuous 50/50 potential–fleet spatial-weight sensitivity | OPEN_ANALYSIS |
| T4 | EFS projected demand, absent years and parameters | Relevant | Explicit EFS source; only state publisher-provided weather-year gap (no invented cause), parameters attributable to source vs analyst assumptions | OPEN_SOURCE_ATTRIBUTION |
| T5 | IRP quantified example | Conditionally relevant | E.g., $2.337690/kWh-year × **4 GWh increment** = $9.35076 million/year illustrative model-value; note 1 GW/4GWh 4→8h extension adds **4 GWh**, and not observed revenue. Avoid market inference | EDITORIAL_OPTIONAL |
| T6 | Unshuffled Idaho control | **Critical** | Verify exact original 120-case parameters and same-hour same-energy counterfactual; run matched three-year baseline | OPEN_ANALYSIS |
| T7 | Spatial smoothing indicators | Relevant | Weighted county inter-correlation with clear county weighting, time alignment, 3–7-day low-frequency variance | OPEN_ANALYSIS |
| T8 | CO center valley mechanism | Relevant with bounded interpretation | Link original SOC/full-power charging and firm-displacement to 40/50/60, distinguish inference from causal mechanism | EXISTING_DIAGNOSTICS_REQUIRE_SYNTHESIS |
| T9 | ‘raise’ headline/generalization | **Already resolved in v4** | Keep title “Dependence…”, mixed positive/negative state effects, noncausal claims | RESOLVED_CURRENT_V4 |
| T10 | Paired effect interval estimates | **Critical** | New 36-cell original-year bootstrap workflow and descriptive source-year disclaimers; correlations require separate source joint data | IN_PROGRESS_AUTOMATED |
| T11 | 2023 external observed vintage | Relevant | 2023 in-service fleet and 7-day block correlation, avoid comparing 2025 operational fleet to 2023 observations | OPEN_DATA |
| T12 | Threshold count ‘weight independence’ | Already excluded in current v4 | 213/1080 comparisons are conditional thresholds; source/LP USD-year mismatch, no claim of economic/statistical independence | RESOLVED_CURRENT_V4 |
| T13 | 43–77%, delta-r, S14, 2023 USD | **Version mismatch** | Current v4 no 43–77% general uplift or S14, preserve real SI S10. Year basis remains open | PARTIALLY_INAPPLICABLE |
| T14 | DOI, run IDs, CSV | Relevant | Link original runs in v4 main and SI S9/S10, archive hashes and Zenodo only after author authorization; never fabricate DOI | PARTIAL_PROVENANCE_DONE_DOI_OPEN |
| T15 | Fig.3 Shapley bar mean vs median | **Not current Figure 3** | v4 Figure 3 already CO 5-share paired year median; verify actual figure before invoking the unrelated mean-chart criticism | INAPPLICABLE_CURRENT_V4 |
| T16 | Yellow placeholders, nine vs eleven, hour wording, Table 8 | **Mostly version mismatch** | Current 3×3 **nine main cells plus CO40/60 two auxiliary shares only at R2**, not 11 symmetric main cells; no current main Table 8. Run current-source placeholder/terminology audit | PARTIAL_EDITORIAL |
| T17 | County map GA / image resolution | Relevant but not mandatory without chosen journal | Provenance-authentic published county geometry or mark illustrative; final resolution/GA acceptance journal-dependent | OPEN_JOURNAL_LAYOUT |

**Important:** Reviewer’s “108 vs 105 thresholds” and “+43–77%” are not currently admitted v4 results. Don’t present as if tested on current 1,080-case model. Similarly source report references “§3.4 Idaho S14” while actual SI has the separate S10 audit; never silently rename.

## Release order and non-negotiable controls

1. Complete basic 36-cell paired-year uncertainty CI; inspect CI artifacts and, only then, insert true computed numbers and caveats into a **new R2 amendment**, without retroactively modifying numerical Results 3.1–3.7 in frozen v4.
2. Check original matching design of Idaho audit, write a machine-checked unshuffled control script and restrict conclusions to exact comparable treatments.
3. Add per-technology/state/year CF and a matched equal-energy counterfactual for ID/WY; report impact on 4→8h modeled energy value.
4. Address external validation vintage and geographic mismatch if observed source data allow.
5. Produce an R2 main/SI editorial amendment and author response matrix. After scientific gates, update v4 to a new verified **v5**, not silently overwrite frozen published-intent v4.
6. Keep PR #2 Draft. Source-hour physical hourly MWh interpretation, journal-style figures, financial currency conversion, author declarations, third-party licenses and unique deposit DOI remain independent blocking gates.

No result asserted by this plan as newly computed except CI results expressly confirmed by their successful run.
