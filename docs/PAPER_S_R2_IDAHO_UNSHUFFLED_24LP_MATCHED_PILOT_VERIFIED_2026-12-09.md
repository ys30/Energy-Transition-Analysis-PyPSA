# Paper S R2 Cc.3 — verified exact Idaho unshuffled-year control vs six permuted pilot cases

**Reverified, no new LPs:** [current exact-year baseline join CI #48383885203](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383885203) **SUCCESS**, [artifact 16325306455](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/48383885203/artifacts/16325306455). Sources: the original [120-LP separately wind/PV-equal energy control](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47494974271) and a **24-LP** Idaho permutation *pilot* [run 47571115886](https://github.com/ys30/Energy-Transition-Analysis-PyPSA/actions/runs/47571115886). The exact sample is **3 weather years (2010–2012) × 2 permutation modes, one original deterministic pilot permutation per stratum = 6 matched weather-year/mode comparisons**. These are not 120 independent observations and should not be conflated with later 120-pair alternative-hour convention study.

The [source-audited year-join script](../src/energy_transition/paper_s_idaho_chronology_baseline_join.py) verifies separate technology energy equalization and source year labels, 4h/8h matching, original Fleet and Potential source effects, exact year-matched additive decomposition and a canonical 2010–12 source-year cohort.

| Mode | n matched real source years | Unpermuted shape-effect median | Permuted pilot shape-effect median | Median of within-year permuted-minus-unpermuted contrasts | Direction of paired changes |
|---|---:|---:|---:|---:|---|
| Month-stratified day blocks | 3 | +0.519792 | +0.298914 | **−0.153281** | 2 negative, 1 positive |
| Week blocks | 3 | +0.519792 | +0.078740 | **−0.627463** | 3 negative |

All quantities are **illustrative model USD/(additional storage kWh-year)**. The two *median* first columns do not by themselves imply a median intervention delta; the rightmost median uses each weather-year matched **pair difference**.

**Yearwise source check** (permuted minus exact-year unpermuted): 2010 day −0.303622, week −0.748622; 2011 day −0.153281, week −0.627463; 2012 day +0.015213, week −0.204961. Note: the pilot's source 24-hour blocks may start at the published model's first source-clock hour, not a real midnight, and its week blocks are not guaranteed to preserve seasonal registration to fixed 2030 load.

**Reviewer response:** This resolves the absence of an *exact same-weather-year unshuffled comparator* **for the six prespecified original 24-LP pilot cases**. It does **not** resolve comparability for all later **120-pair, 20-seed-per-stratum** data, is not multiple independent climates, and does **not** identify a unique multiday persistence causal pathway. The larger full-120 shuffle-versus-unshuffled matched comparison is still required for a stronger Cc.3 response and must verify that its clock convention, wind share, R, independent wind/PV annual energy matching, and LP parameters are exactly identical to the baseline.

Provenance details: [prior pilot source](../src/energy_transition/paper_s_idaho_chronology_intervention_pilot.py), [pilot CI original](../.github/workflows/paper-s-idaho-chonology-intervention-24lp.yml), [verified baseline join workflow](../.github/workflows/paper-s-idaho-pilot-exact-year-baseline-join.yml). Not publisher-certified physical hour-integrated generation, EIA-observed actual grid outcome, or a statistical causal treatment experiment.
