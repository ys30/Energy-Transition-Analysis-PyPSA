# Paper S v3 — independent pre-submission editorial and evidence-gap audit

Date: 2026-12-07. **Editorial audit performed against the actual main v3 and SI v3 repository texts; not a journal acceptance, external peer review or source-data physical validation.**

## Files audited

- [Integrated main manuscript v3](PAPER_S_INTEGRATED_ENGLISH_MANUSCRIPT_V3_2026-12-07.md)
- [Supplement v3](PAPER_S_SUPPLEMENTARY_INFORMATION_V3_2026-12-07.md)
- [Verified separate Idaho 120-pair audit](PAPER_S_PHASE_XI_FULL_120_INTERVAL_SENSITIVITY_VERIFIED_2026-12-07.md), [accepted 120-pair archive](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47904861122/artifacts/16097561897)
- Historical [publisher source-hour admission](PAPER_S_PUBLISHER_SOURCE_HOUR_INTERVAL_ADMISSION_2026-12-07.md)

## Decision

**HOLD for journal submission.** Engineering numerical reproducibility of the conditional Idaho sensitivity branch is green. Manuscript v3 is now a consolidated **author-review draft**, not a final-ready journal submission. The main four-state 15-year analysis must remain the lead scientific contribution; the Idaho chronology shuffles must remain a separate falsification/robustness cohort.

## Reviewer-level findings and prioritized responses

| Priority | Editorial / scientific issue | Current evidence | Required action / safe manuscript treatment |
|---|---|---|---|
| Critical — source physics | ReEDS on-the-hour instantaneous wind/PV CF is used against EFS **hour-ending** demand MWh/h; neither original point-held CF nor hypothetical linear point averaging is independently established as the correct hour-integrated generation | Source publication timestamps, admitted checksum, Phase XI 114/120 sign persistence but 6 sign reversals | Acquire authenticated interval-mean data or subhourly source sufficient to construct it, otherwise explicitly frame results as conditional timing approximations and retain physical-data admission BLOCKED |
| Critical — title / identity | Main study concerns four-state, 15-weather-year, **SciPy/HiGHS state copperplate LP**, not fully validated PyPSA network operation or measured grid economics | Main v3 Methods 2.2 correctly identifies custom LP | Keep model class explicit in title/abstract, avoid “PyPSA power-flow validation” and measured/causal grid claims |
| Major — mixed vintages | Resource weather 2007–2013/2016–2023, fixed projected 2030 demand and EIA 2025 fleet county weights are noncontemporaneous | Methods 2.1–2.4, Source/SI definitions | State in abstract Methods and limitations; no calibrated 2030 installed fleet or observed synchronous generation claim |
| Major — literature & references | Main v3 lists a publisher bibliography-QA source but does **not** contain a manuscript-ready linked/cited scholarly reference section | End of main v3 explicitly says bibliography requires independent rebuilding; 74-source QA is a staging tool, not automatically 74 authenticated academic citations | Rebuild in-text citations and exact journal references, verify DOI, authors, year, title, edition and applicability; add prior art on storage duration value, spatial wind/PV aggregation, weather-year sensitivity and LP storage SOC |
| Major — primary narrative | Results contains a 1,080-case grid, CO design nonlinearity, ATB screen, SOC falsification, external BA shape diagnostic and a separate Idaho chronology ensemble; dilution risk | Main Results 3.1–3.7, SI S1 and S10 | Lead with geography × wind share × penetration × weather interaction, reserve Idaho source-hour falsification for terminal Results/SI and give it a visibly distinct cohort heading |
| Major — figures / tables | Main v3 has Markdown tables but no fully reconstructed, final numbered, captioned and cross-referenced set of journal-ready figures; SI includes S10 numeric table but no final figure/appendix ID manifest | Main v3 headings/table content and historical plot artifacts | Build figure/caption map from *existing validated source-figure artifacts*; don't invent plots. Check 1,080 cohort denominator, all state/ratio/wind-share units and location of SI S10 |
| Major — historical source sample | Original ReEDS weather-year list is noncontinuous, leap-year missing Dec31; calendar mapping includes constructed Feb29 for some scenarios | Methods source statements and publisher clock QA | Report 2007–2013 and 2016–2023 exactly; identify synthetic time insertions and source coverage constraints; avoid claims of independent climate forecasts |
| Major — cost interpretation | LP firm 90 model USD/MWh vs ATB 2023 USD threshold 16.049 not deflated/reconciled; 213/1080 threshold exceedances | Main v3 Methods 2.5 / Results 3.4 | Keep “illustrative screen,” avoid profitability and investability conclusions, and document full cost-year and loss/accounting definitions |
| Major — statistical interpretation | Idaho 120 seed shuffles reuse only 3 years; 114/120 direction persistence but six reversals, concentrated 2012 weekly-block (4/20) | Official Phase XI all-120 matched values; main v3 Methods 2.7 Results 3.7 and SI S10 | Never call seed permutations independent weather-year samples, define zero/near-zero sign threshold and report full stratum heterogeneity; 95% is descriptive robustness for exactly one hypothetical rule |
| Major — dispatch interpretation | Greedy and LP annual energy can match while 1,100–1,236 hourly discharges and 2,489–2,933 SOC values disagree; fixed-price LP optima can be degenerate | Phase VIII source-reconstructed four cases | Use as schedule **non-equivalence**, not demonstrated economic suboptimality, causal mechanism, price arbitrage or observed operation |
| Major — external geography | Idaho *state* modeled input and IPCO balancing-authority EIA-930 reported data are not spatially identical and potential/fleet county weights are not plant generation profiles | Main 3.6, SI S8 | Present IPCO Pearson comparisons only as shape diagnostics; no empirical accuracy performance or normalized hour-integral validation |
| Major — manuscript release | Author affiliation, funding declaration, contributions, code/data license, figure provenance, final journal format and deposited DOI are incomplete | Main v3 end “Author and editorial release fields (to complete)” | Fill verified declarations; use no invented DOI or permissions; complete DOCX/PDF render and figure/reference cross-check before release |

## Suggested manuscript hierarchy — minimal-edit route

1. Abstract/Introduction: lead with how spatial renewable weighting, wind share, penetration and source weather alter incremental modeled 4h→8h storage value.
2. Methods: four-state 3×3 cohort; source/weather; LP; cost screen; SOC mechanism; clearly separated Idaho randomization source-hour audit.
3. Results: model heterogeneity and CO R2 valley; common-R control; threshold screen; source-only SOC falsification; bounded external BA shape; **separate** Idaho 120-pair sensitivity.
4. Discussion/Limitations: physical source hour integration, contemporary geography, capacity denominators, mixed-vintage demand, simplified variable-cost unit, three-versus-120 weather replication, network omissions and near-degenerate LP hour schedules.
5. Main/SI exhibits: keep validated four-state primary figures as the lead exhibits; place the six-stratum Idaho table and 120-pair audit in SI, with one short main-results summary.

## Evidence-qualified abstract sentence recommended

> In a separate three-source-year Idaho chronology-shuffle sensitivity experiment, an alternative within-block interpolation assumption preserved the sign of 114 of 120 matched marginal-duration-value contrasts, but six reversed, including four within the 2012 weekly-block stratum; the intervention did not independently verify physically integrated hourly renewable production.

This is not a replacement for the main four-state abstract's result, only a concise addendum.

## Release acceptance checklist

- [x] Source-backed main four-state results remain distinct from Idaho chronology cohort.
- [x] Verified Phase XI all-120 sensitivity and six-stratum table integrated in v3 + SI v3.
- [x] Draft PR retains fail-closed status.
- [ ] Current v3 main/SI editorial QA green (must inspect actual latest run).
- [ ] Full journal bibliographic references and in-text citations independently checked.
- [ ] Complete main/SI numbered figures, tables, legends and manuscript cross-references.
- [ ] Publisher wind/PV hour-integrated source physical admission or qualified unresolved limitation accepted by intended journal.
- [ ] Journal-targeted DOCX/PDF visual QA, file permissions, source licenses and archival DOI.
- [ ] Author-approved contribution, affiliations, funding, declarations and correspondence.

**No statement above claims that these unresolved steps were completed.**
