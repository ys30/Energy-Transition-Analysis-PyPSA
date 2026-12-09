# Paper S v4 — pre-submission author-review release decision and sign-off ledger

Date: 2026-12-09. **Decision: AUTHOR-REVIEW CANDIDATE; journal upload remains BLOCKED.** This is a reproducible source-audited scientific sensitivity draft. It is **not** a claim of physically observed electricity production, transmission validation, economic investment profitability, publisher-ready figure embeddings, or full journal acceptance.

## Frozen files for review

- [English main manuscript v4](PAPER_S_PRE_SUBMISSION_ENGLISH_MANUSCRIPT_V4_2026-12-09.md)
- [Supplementary Information v4](PAPER_S_SUPPLEMENTARY_INFORMATION_V4_2026-12-09.md)
- [74 historical bibliography corrected source audit](PAPER_S_ALL_74_BIBLIOGRAPHY_AUDIT_AND_CORRECTED_REGISTER_2026-12-09.md)
- [Figure/table source-file and label allocation](PAPER_S_V3_EXHIBIT_PROVENANCE_AND_CROSS_REFERENCE_PLAN_2026-12-07.md)
- [v4 fail-closed manuscript/SI/references check](../scripts/check_paper_s_v4_presubmission.py)
- [Pre-submission Word main/SI/reference packet workflow](../.github/workflows/paper-s-v4-presubmission-package.yml)
- [Frozen 15-year 3×3 main and four-year subset figure workflow](../.github/workflows/paper-s-v4-frozen-figures.yml)

## Numerical and population integrity (original audit, no new LPs)

| Requirement | Admitted source | Status |
|---|---|---|
| Full four-state 3×3 design: 15 authentic ReEDS historical source-weather years; 4 states, 3 renewable penetration ratios, 3 wind shares, 2 county weights, 1,080 4→8h marginal operating-value scenarios | [Frozen 2,880 new LPs / 1,080 cases](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44209543001) | Previous source/audit PASS; unchanged |
| Colorado R=2 wind 25/40/50/60/75% source LP data and conditional nonmonotone siting interaction | [Original 40/60 follow-up LP run](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44449229739) | Previous source/audit PASS; unchanged |
| ATB 2025 v2 modeled 2030 threshold screen; 213 of 1,080 exceed lowest 16.049 *ATB 2023 USD/(added kWh-year)* hurdle | [Original 19,440-case screening](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/44463644688) | Original screening PASS, **economic currency harmonization NOT admitted** |
| Idaho separate three-resource-weather-year / two shuffle modes ×20 seeds, 120 matched pairs and 480 frozen original LP records + 480 new conditional LP variants; 114/120 same signs, six flips | [Full recomputed signed audit](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897) | Original numerical/sign QC PASS; no claim of 120 independent weather years |
| Four original 2011 Idaho LP hours vs forward-only greedy, 1,100–1,236 discharge-hour and 2,489–2,933 SOC differences | [Existing original-source trace protocol](PAPER_S_PHASE_VIII_2011_FOUR_CASE_HOURLY_DISPATCH_VERIFIED_2026-12-06.md) | Original internal-LP reconstruction PASS; not external operations |

## Editorial test matrix — distinguish checks from final release

| Gate | Submission candidate status | Evidence / action |
|---|---|---|
| Main manuscript v4 and SI v4 exist and are cross-linked | **STAGED** | Source paths above |
| Original bibliography 74 records individually inspected, corrected provenance for legacy [4], [41], [48], [49], [66], [74] | **EDITORIAL TRIAGE DONE, final journal style/publisher-by-publisher full-text audit NOT CERTIFIED** | Corrected register; only relevant curated sources cited |
| Main/SI 38 scholarly/report + 6 source/agency references and six-stratum matched counts | **AUTOMATED CHECK IN WORKFLOW; completion must be read from Actions** | Dedicated v4 gate |
| Three review Word files (main, SI, reference register), source SHA-256 and fail-closed manifest | **WORKFLOW STAGED; Word visual layout not approved** | [Package Actions](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/workflows/paper-s-v4-presubmission-package.yml) |
| Full 15-year, 36-design-cell plotting from original immutable 2,880 LP archive, four-year subset kept distinct | **WORKFLOW STAGED; original image/machine checks then visual review required** | [Figure Actions](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/workflows/paper-s-v4-frozen-figures.yml) |
| Original ReEDS v1 source wind/PV and load version citations, clock and hashes | **PUBLISHER RECORD VERIFIED** | [Pinned source dataset record](PAPER_S_V3_ORIGINAL_PUBLISHER_DATASET_CITATIONS_LICENSE_AUDIT_2026-12-08.md) |
| **Physical hour-integrated wind/PV renewable generation matching hour-ending demand** | **BLOCKED** | Original publisher inputs are instantaneous CF; endpoint-hold and synthetic within-block point averaging are assumptions, neither a publisher-certified hourly MWh integral |
| 2025 EIA fleet weights as actual projected 2030 installed fleet, network transmission/adequacy, investment return | **OUTSIDE CLAIM; NOT VALIDATED** | Hypothetical county-weight and copperplate LP only |
| Model illustrative currency basis versus ATB 2023 real-dollar costs | **BLOCKED FOR NPV/PROFITABILITY CLAIMS** | Only illustrative screening counts allowed |
| Journal-specific final figure/table/numbering, full Word/PDF visual inspection, final bibliography | **OPEN** | Requires target journal and artifact inspection |
| Author names/affiliations, contributions, funding, conflict, AI disclosure, corresponding author signoff | **OPEN — no invented details** | Author approval required |
| DOI/deposit, third-party data/figure archive license and source credit | **OPEN — no invented DOI or blanket license** | Submit when dataset scopes are checked |

## Concrete author decisions required for release (only items not inferable from existing source code)

1. Confirm chosen journal and article category/format. The current manuscript is journal-neutral.
2. Approve authorship, affiliations, correspondence, funding/COI statements, and whether any AI-assistance disclosure is needed under the intended journal.
3. Choose whether to seek independently verified physical hourly renewable-energy integrals or submit explicitly as **a model-input-convention sensitivity study**, contingent on journal acceptance of that framing.
4. Approve final figure selection, visual inspection and references/DOI/licenses before any upload.

No extra optimization runs are needed simply to regenerate the currently source-verified 3×3 figures. Do **not** merge PR #2 to main or switch Draft to Ready solely because numerical CI passes.

## December 9 engineering verification — latest evidence

- [Full 15-year design-grid and four-year subset plotting workflow #48369447640](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369447640): **SUCCESS**. Original 2,880-LP source archive yielded **540 paired siting effects**, **36 design cells each with 15 weather years**, and four image files; completed PNG schema and readability checks after the 2100×1125-pixel original four-year heatmap was correctly admitted. Official [figure artifact 16317022438](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369447640/artifacts/16317022438). **Artifact byte/source and image structural QA PASS, final editorial visual/placement approval still OPEN**.
- [Complete project CI #48369641038](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369641038): **SUCCESS** on its then-current commit. New Word builder changes require a separate current-commit CI result.
- Word generator [#48369641081](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369641081) previously **FAILED** due to literal `\\n` in a script continuation, corrected at commit `bfc6840938e5f0ccd51751876afdeb56508e1b9f`. Latest [Word package #48372857808](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48372857808) has been triggered; **do not assume success** until completed and actual three-DOCX SHA manifest inspected.
- Original scientific conclusion, frozen numerical LP inputs/outputs and full v3→v4 Results/SI source paragraph identity remain intact. Figure plotting and Word creation are **non-solver postprocessing only**.

## December 9 final artifact-build QA confirmation

**Pass, verified from GitHub Actions job results (not inferred from a queued status):**

1. [Word package run #48372857808](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48372857808) **SUCCESS** with all steps. Python compile + 74-entry structural audit + unchanged v3/v4 Results/SI + main/SI citation checks + Word output SHA verification passed. Three actual Word documents exist in official artifact [16318416209](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48372857808/artifacts/16318416209): main manuscript, SI, and 74-item audited reference register, with machine-readable `PRE_SUBMISSION_V4_MANIFEST.json`. This is **author-review DOCX, not a journal-upload final manuscript**.
2. [Original 15-year and four-year subset figures run #48369447640](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369447640) **SUCCESS**. Frozen 2,880 original LP results were reused (not rerun); 540 matched effects/36 design cells/15 historical weather years passed source input and image checks. Four PNGs and four PDF counterparts plus table and SHA manifests in official figure artifact [16317022438](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48369447640/artifacts/16317022438). The 2010–2013 96-LP source figures are labeled as a **four-year subset**, not as full 15-year evidence.
3. **Human visual approval of figures, page breaks/overflows, journal-specific caption placement and Word/PDF final layout remain OPEN**, because CI examined document structure, image dimensions and hashes but not actual rendered journal pages.
4. **Physical source-hour energy, model USD vs ATB 2023 USD reconciliation, authorship and journal fields, licensed source-package archive and submitted DOI remain OPEN**. A successful CI does not solve these.

## December 9 directly inspected illustrated Word review package — latest success

- Latest [illustrated pre-submission v4 Word workflow #48374023494](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48374023494): **SUCCESS**. [Official artifact 16317768497](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48374023494/artifacts/16317768497) contains three DOCX files and source/SHA-256 manifest. Main DOCX embeds **two** source-verified figures: 2010–13 four-year-only comparison and full 15-year 36-cell median map. The remaining figure captions remain explicitly unillustrated until their specific source artwork is produced.
- The author-review Word builder was improved for legibility: 9–10-column scientific tables become labeled two-column record sets, and 74 reference-record audit rows become individual readable labeled tables rather than an extremely compressed four-column matrix. Original source numeric and citation strings are preserved, not recomputed.
- **Direct human visual spot-check was performed after downloading both GitHub ZIP artifacts and rendering the actual DOCXs locally** (main 18 pages; corrected bibliography 19 pages; initial supplement 6 landscape pages). Main first/middle/last pages and bibliography beginning/middle/end were inspected at page-preview scale. No missing figure embeds or catastrophic page overflow was found in those sampled pages; full line-by-line proof/layout approval across all pages and final chosen-journal format remain **OPEN**.
- The actual figures were inspected together (two complete 15-year 3×3 plots and two historical four-year subset plots). The 15-year and four-year plots clearly distinguish sample scopes; captions/units still require final journal placement check.
- This constitutes **production of a visually inspected AUTHOR-REVIEW PACKAGE**, not certification of publisher-exact hourly energy input, investment economics, author signoff, final manuscript DOI, or journal upload readiness. The separate final project CI may finish on a later commit; check the specific run before saying it succeeded.

## December 9 cross-reference correction and exact embedded-image authentication

- Cross-reference review detected **duplicate/incompatible Table 1 and Table 2 allocations** in the v4 end-of-manuscript candidate exhibit ledger. The real Results §3.3 **Table 1** is the R=1.5 50%-wind siting/SOC horizon comparison. The real Results §3.4 **Table 2** is the ATB 2025-v2 conditional hurdle-screen table. Their numerics, row cells and original Results text have **not been modified**. The end-ledger is now a cross-reference to existing Tables 1/2, not a competing set of captions; model-controls table remains an **unnumbered proposed SI table**. No fictitious main Table 3.
- [Current v4 fail-closed editorial QA](../scripts/check_paper_s_v4_presubmission.py) explicitly requires one Results heading for Table 1 and Table 2, no Results Table 3, and disclosure that Figures 1 and 3 are only caption placeholders.
- [Latest exact-image audited illustrated Word build #48375419245](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48375419245) **SUCCESS**; [artifact 16319077578](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48375419245/artifacts/16319077578). In addition to manuscript/SI freeze, 74-row bibliographic QA, and three Word SHA manifests, the workflow now opens the DOCX package internally and asserts **exact byte-level SHA-256 equality** of its two embedded image streams against the previously source-admitted original PNGs recovered from full-15-year source workflow #48369447640.
- This establishes **technical file provenance and no accidental figure substitution**. It does **not** establish final image legibility in the target journal's print size, inclusion of currently absent Figure 1/3, actual hour-integrated renewable energy, 2023-USD harmonized NPV or consent to submit.

## December 9 complete four-figure v4 author-review admission

- [Figure 1 and Figure 3 exact archived-source run #48376355761](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48376355761) **SUCCESS**. [Figure 1/3 artifact 16321771034](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48376355761/artifacts/16321771034) was created without an LP rerun. Figure 1 is a *new explanatory method schematic*; Figure 3 combines independently solved R=2 Colorado 25%, 40%, 50%, 60%, 75% wind-share matched-effects records (15 real source-weather years each, 75 unique CO pairs). The **12/15** 50%-local valley, **15/15** below 60% and all 15 negative 40/60 midpoint curvatures passed source-audited frozen anchors. These are descriptive model-input effects, **not** publisher-certified observed hourly physical MWh or proof of a causal hour-by-hour storage mechanism.
- Latest [four-figure Word author-review build #48376711382](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48376711382) **SUCCESS**, official [four-figure embedded Word artifact 16323470674](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48376711382/artifacts/16323470674). Its SHA-256 gate inspected the main DOCX media streams to prove **Figure 1, 2, 3, 4 embedded PNG bytes equal their exact source-audited archived files**. All three Word files, citation/74-reference audit, v3/v4 original numeric Results and SI paragraph freeze passed.
- Manuscript Figure 1 and 3 source status and Figure 4 evidence-bound text are now synchronized. Figure 1 remains an original *diagram*, not historical data; Figure 3 remains a plotted sensitivity of actual solved LPs; Figures 2/4 are source-frozen historical subset/full-cohort results. **Human publisher-scale placement/caption QA, target journal format, physical source-hour energy, license and author declaration remain OPEN.**

## December 9 four-figure page-break correction and actual Word render QA

- [Four-figure Word workflow #48377248784](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48377248784) **SUCCESS**; latest author-review ZIP [artifact 16322271440](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48377248784/artifacts/16322271440). Source-v3 Results and SI data, 74-entry register, four exact embedded-figure PNG hashes and Word package manifest all passed; **no LP reruns**.
- Downloaded the actual current ZIP and rendered the complete 20-page main DOCX with the Word renderer (not merely checking raw DOCX media). Confirmed four embedded figures and reviewed pages 16–19 at full image scale. An identified caption-orphan issue was **fixed** by placing each illustration before its caption and setting keep-with-next on the image paragraph. Current Figures 1–4 and respective captions remain adjacent and legible on separate consecutive pages.
- The four images are **source-audited author-review figures**, and the source-scope cautions remain in figure captions. This constitutes a limited but real visual inspection of the four figure/caption pages. It does **not** certify target-journal typography, entire 20-page line-by-line editorial proof, original source-hour physical integration, authorship/funding/COI, source redistribution, archival DOI or submission authorization.
