# Paper T — concise Methods Paper restructuring and prior-art comparison

**Editorial use:** Insert these paragraphs/short tables in the private *Annual Agreement, Hourly Disagreement* manuscript and move the detailed Idaho reconstruction to SI. This is **an editorial staging document**; no claim that the full private paper was altered.

## Abstract replacement (qualified, 166 words)

Annual energy agreement between published electricity-demand releases does not guarantee that their hourly positions describe comparable observations. We evaluate original EFS 2020 and ReEDS 2022 demand releases over 11 Western US states and three planning scenarios, combining nonwrapping source-ordinal lag screening with provenance-aware abstention rules. In 30 non-Idaho state-year cases, numerical alignment occurs at integer offsets of 2 or 3 positions and yields rounding-scale typical errors; Idaho exhibits a mixed-offset numerical structure that cannot be interpreted as an observed geographic time-zone share. A controlled independent-data test using three EIA-930 balancing-authority demand curves recovered 45 of 45 injected single shifts and nine of nine pre-specified mixture weights, with no false nonzero shift across nine zero-offset controls. Month-stratified scans retained the global numerical optimum across all 360 non-Idaho state-year-month comparisons. Residual support violations in all 30 state-year cases prevent a strict rounding-only interpretation. We present a six-gate evidence passport that blocks physical-hour joining when authoritative calendar and crosswalk documentation is absent. **Numerical alignment alone does not certify physical time.**

*(Verify exact original 11-state and 30-case descriptions against private manuscript before adoption; 30 excludes Idaho.)*

## Methods contribution: distinguish estimators from the admissibility decision

| Existing method or standard | Solves | Not sufficient on its own for |
|---|---|---|
| Nonwrapping MAE lag search / cross-correlation | Candidate fixed relative lag | Evidence that the source ordinal is a physical UTC timestamp |
| Dynamic time warping (DTW) | Nonlinear sequence alignment under a chosen distance/warping constraint | Independent authentication of source clocks and calendar semantics |
| File/version diff, checksums and table schema checks | Byte identity, element changes, metadata completeness | Demonstrating that different numerical records correspond to the same physical hour |
| CF time-coordinate conventions | Expressing calendar and time coordinates | Certifying undocumented original EFS `LocalHourID` semantics |
| W3C PROV | Representing provenance entities, activities and derivations | Automatically authorizing a state- and scenario-specific weather–load join |
| Paper T combined evidence passport | Declared cross-release numerical diagnostics plus physical-hour evidence gates and explicit abstention | Independent validation of self-attested evidence; external review still needed |

Novelty claim: **“an applied release-provenance audit with explicit fail-closed admission decisions”**, not an invention of lag optimization, time coordinate formats or provenance ontologies. Avoid claims of unique invention or superior alignment estimation without direct benchmark.

## Results restructuring

- **3. Methods**, at most six logical groups: original source lineage/data, nonwrapping common-support lag screen, residual and seasonal diagnostics, controlled external positive/negative injection, exception/mixed-lag constrained fitting with block resampling, six-gate evidence passport. Move detailed Idaho four-sector and 14-subsector designs to SI, retain the bare necessary equations and common support in Methods.
- **4. Results**, order: annual-vs-hourly contrast across states; external T1 controlled recovery; 360 monthly checks plus rounding counterexamples; a short illustrative Idaho case with week-block CI; six-gate fail-closed outputs. Separate downstream **proxy** sensitivity from external validation because they use different datasets and answer different questions.
- **5. Discussion**, state methods scope, prior-art differences and remaining unproved calendar/geography/causal mechanism. Never use current ReEDS main branch as if it were archived 2022 generation code.
- **6. Limitations**, publisher EFS2020 physical clock unresolved, 200-replicate block-bootstrap finite precision, T1 synthetic interventions not naturally occurring lag data, inverse numerical weights not observed geographic shares, all state years modeled from related lineages, no verified actual wind/PV hour joins.

## Idaho compression and source-version gate

**Suggested main-text paragraph:** “Idaho remains the sole observed exception to the single fixed source-index shift seen in the other states. A constrained mixture of adjacent ordinal shifts reduces the mismatch, with inverse-model first-component weights near 0.832 across three scenarios; in 2030 the weekly block-resampling 95% interval is [0.827, 0.839]. This pattern motivates hypotheses about heterogeneous source processing, but the current 2025-linked ReEDS source-code and county/BA mapping files are not authenticated as the exact 2022 scenario-generation version. Consequently, neither the mixture coefficients nor present-day civil time boundaries identify the original processing mechanism. Details of the sector and subsector falsification, candidate mappings and four-component fits appear in the Supplement.”

**Terminology:** consistently “source ordinal position” for array order, “publisher hour label” for an external time coordinate, and “physical UTC instant” only for independently documented common instants. Define `k=-2` as `EFS[h]` compared with `ReEDS[h+2]` for the original forward screen; the inverse fitting equation uses its own positive reindexing and must not be confused with the first.

## Figures and tables

- Main: single summary state/year lag and MAE panel, recovery-rate plot (T1), monthly/rounding diagnostic combined panel, one compact Idaho weight estimate panel (CI), six-gate flow schematic. Put deeply technical Idaho marginal/sector figures in SI.
- Distinguish Figure 5 external transfer versus hypothetical net-load proxy; label panels as different studies if retained together.
- Replace long Table 8 prose with conditional/yes/no matrix above and retain reference-supported explanation in text.
- Abstract should not include dozens of magnitudes; emphasize the method's coverage and principal validation quantities.
- The 2026 Jones *Scientific Data* article can be cited only as an example of documented future-demand calendar provenance. Preprints remain described as preprints.

## Publication gate

These editorial inserts are **not** evidence that the private manuscript, figures, code/data rights, deposit DOI, or actual journal submission are complete. Reconcile figure/table numbering and journal limits against that authoritative file when available.
