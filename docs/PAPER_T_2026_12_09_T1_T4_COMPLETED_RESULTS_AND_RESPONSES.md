# Paper T — source-backed reviewer analyses T1–T4 completed (9 December 2026)

**Status:** All T1–T4 original-source verification workflows completed, but the complete journal manuscript remains privately held and has not been rewritten or submitted here.

**Evidence:**
- T1 run [#48361179681](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48361179681), successful; source-backed controlled EIA-930/Ruggles injected-lag artifact.
- T2–T4 run [#48365340707](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48365340707), **success** on source-pinned EFS2020 + ReEDS2022 original-source archive; artifact `paper-t-review-t3-t4-original-source-diagnostics`.

## T1: positive and negative controls

Three genuine BA reference series (IPCO, AZPS, BPAT), synthetic known transformations: 45/45 single known-shift recovery cases and 9/9 conditioned +2/+3 mixing-weight recovery cases, including 0/9 zero-shift false positives. The 54 cases are not independent release pairs, and the mixture component lags were **provided to the fitter**, not blind-discovered. Noise levels were 0%, 0.25%, 1% of average BA MW. Common support is 8736 source hours.

## T2: Idaho uncertainty — bootstrap, 200 replicates per year and block scale

**Orientation:** `ReEDS[h] = w × EFS[h-2] + (1-w) × EFS[h-3]` on common 8756 source ordinal positions `h=4..8759`. Do not substitute these inverse/reverse-source weights for the differently oriented EFS-to-ReEDS coefficients (e.g. the ~0.8344 published forward fit). The source paired indices are source ordinals, **not authenticated physical UTC**.

| Year | w point | Day (24h) 95% percentile CI | Week (168h) 95% percentile CI | Four-lag optimum [h−1,h−2,h−3,h−4] |
|---|---:|---|---|---|
| 2030 | 0.8321615314 | [0.8292835028, 0.8348900531] | [0.8267339231, 0.8385247181] | [0, 0.8321615314, 0.1678384686, 0] |
| 2040 | 0.8321735261 | [0.8294137986, 0.8350104393] | [0.8257318288, 0.8387077457] | [0, 0.8321735261, 0.1678264739, 0] |
| 2050 | 0.8321665058 | [0.8294285414, 0.8345160451] | [0.8263894353, 0.8382698650] | [0, 0.8321665058, 0.1678334942, 0] |

The four-component simplex bootstrap puts essentially zero weight on h−1/h−4 under this specific quadratic reconstruction, with the other two weights near the two-component estimates. **Interpretation boundary:** The bootstrap measures within-scenario sensitivity to resampling consecutive source-ordinal blocks. It is not a random-sampling CI over actual weather years, independent model releases, observed county load shares, or independent calendar/physical time interpretations. N=200 bootstrap resamples per stratum is constrained by the one-day analysis budget and gives only approximate percentile intervals; for an archival final analysis, 1,000–2,000 replicates are preferable if runtime allows.

Source log [#48365340707](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48365340707) prints all six block-wise result records, including four-lag CIs. See the downloadable workflow artifact for full precision.

**External county p14:** A modeled county-demand share around 18.98% is an external proxy, **not** an authoritative measured timezone-weight ground truth. The inverse model’s fitted minority fraction about 16.78% versus p14 18.98% should not be called a statistically proven geographic discrepancy. The p14 definition and numerator/denominator are not equivalent to a fitted sequence mixing coefficient.

## T3: rounding distribution limits

On non-Idaho 30 state-year cases, all 30 have **some** residuals beyond ±0.5 MW, even at the nominal globally fitted source lag. Thus the *strict* support condition for a simple rounding-only model is violated. The 30 conditional-core KS tests assess only residuals selected within ±0.5 MW; these are **not** a valid omnibus model identification test, because tails were removed and data are serially dependent. Do not write that hourly release values are *identical up to rounding* or that no other processing occurred. Write: “most values have a rounding-scale discrepancy, but the tails reject simple rounding as an exhaustive explanation.” Retain exact tail counts in SI.

## T4: month-stratified common-support test

In 30 state-year non-Idaho cases × 12 source-reference-calendar months, **360/360** monthly best offsets are the corresponding known global source-index optimal offset. Common interior is 8736 hours independent of candidate lag, so rank comparisons do not change support. This shows no *monthly detectable* shift change in the studied source ordinal convention. It does not exclude a short intra-month regime or establish physical DST/UTC semantics; month labels use the source-published fixed ReEDS reference calendar, not actual 2030/2040/2050 local civil dates.

## Ready-to-insert Results prose (carefully qualified)

“Controlled nonwrapping lag-injection experiments on three externally published EIA-930 balancing-authority demand series recovered all 45 single integer offsets (0, ±2 and ±3 hours across three perturbation noise levels) and all nine pre-specified two-offset mixture weights within a ±0.05 tolerance, without a false shifted-lag classification among nine zero-offset controls. These are tests on artificial transformations of observed series, not detection of naturally occurring offset errors.”

“Month-stratified comparisons on the original EFS2020–ReEDS2022 release pair preserved the annual best integer source-ordinal lag in all 360 eligible non-Idaho state-year-month cells. For Idaho, two-component inverse reconstruction on a fixed 8756-hour support yielded a first-component weight of 0.832162 (2030), 0.832174 (2040), and 0.832167 (2050); the respective week-block percentile 95% intervals were [0.8267, 0.8385], [0.8257, 0.8387], and [0.8264, 0.8383]. Under a four-lag simplex, weights for the additional first and fourth lags were effectively zero. The uncertainty intervals describe within-scenario resampling stability of a specified numerical reconstruction, not geographic time-zone shares.”

“The absolute-error distributions contain residuals larger than 0.5 MW in every non-Idaho state-year case, ruling out a strict one-step ±0.5 MW rounding-only identity. Thus the small typical best-lag residual remains compatible with a dominant rounding-scale component, but the observed tails require other unexplained effects.”

## Response-to-reviewers language

**R1/T1:** We agree the prior zero-shift transfer tests lacked known-nonzero detection power; we added a source-backed controlled positive/negative benchmark (54 cases), source hashes, matched time support, and qualified claims of generalization. No blind mixed-lag detection or independent physical-clock authentication is claimed.

**R2/T2:** We agree that the prior six-decimal weights overstated precision. We fit the inverse two-lag reconstruction on a fixed source-ordinal support, then block-resampled daily and weekly chunks for 200 replicates per scenario, including the constrained four-lag simplex. Full percentile bounds are supplied above, and the external county-share discussion is downgraded to non-equivalent contextual evidence.

**R2/T3:** We agree the residual density figure alone cannot establish a uniform rounding model. New state-year tail reports show support violations in every non-Idaho case. We retract rounding-only explanations and describe the conditional-core KS checks as exploratory diagnostics rather than conclusive iid goodness of fit.

**R2/T4:** We added monthly best-lag comparisons with candidate-independent common support; all 360 cells retain the global integer optimum. We now limit the conclusion to absence of a detectable *monthly* source-index lag break rather than excluding all DST-like physical behavior.

**R3/T9:** A JSON Schema with precisely six gate keys and synthetic all-declared-true READY example is public, plus unit tests. The READY result does not authenticate declarations or authorize a physical join; a real-world READY case remains future validation.

## Still needed before *journal* submission

- Apply wording, source tables, SI appendix, abstract and T7/T8 Idaho shortening in the private complete manuscript; the public repo does **not** contain the authoritative full English manuscript.
- Cross-verify source/version-specific ReEDS original reuse rights, software licence, deposition DOI/record and author declarations without inventing approval.
- Ensure PR HEAD CI passes, check T9 schema test and produce real, not synthetic-only, README/release assets.
- EFS physical UTC semantics and matched 2022 Idaho mechanism are **unverified**, intentionally withheld as causal/physical interpretations.

**Journal submission or manuscript acceptance has NOT occurred.**
