# Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model
Ji-Hoon Heo, Jun-Young Kim, Seo-Hyun Lee, arXiv, 2026, https://arxiv.org/abs/2612.21595


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted and inner speech | – |  | ● Standard (The originating task supplies the conditions.) |
| M02 Teacher signal | Word and mode labels | – |  | ● Standard (The projection needs labelled calibration.) |
| M03 Train / calibrate | Condition means aligned across participants | Per-person model | 90 of 379 | ● Standard (Participant-specific transforms have a transfer precedent.) |
| M04 Use-time act | Cued word production or imagery | – |  | ● Standard (Analysis pools the five modes.) |
| M05 Sensing | Intracortical arrays | – |  | ● Standard (Existing recordings.) |
| M06 Decoding | Trial mean, projection, Gaussian naive Bayes | Windowed neural features |  | ● Standard (The baseline classifier follows the dataset paper.) |
| M07 Runtime aids | Seven fixed alternatives | – |  | ● Standard (Closed set.) |
| M08 Output | One word per trial | – |  | ● Standard (No sentence decoding.) |
| M09 Confirmation | No confirmation task | – |  | – Not applicable (No interactive interface.) |
| M10 Correction | No correction task | – |  | – Not applicable (No interactive interface.) |
| M11 Eval reference | Prompted word | – |  | ● Standard (The cue defines correctness.) |
| M12 Evaluation | Target folds nested within held-out participants | Held-out trial evaluation |  | ● Standard (Fold spread is not population uncertainty.) |
| M13 Hardware & limits | Offline analysis | – |  | ✕ Not reported (No deployment cost measured.) |

</details>

## Verdict

The 42.51% seven-word accuracy across five speech modes [[1]](#ref-1) has no matched ranking among the three studies compared here, either at publication or today (Appendix). Training and adaptation are **standard** at the design level because earlier work already adapted a pooled intracortical decoder with participant-specific labels [[2]](#ref-2). The strongest evidence for adding source trials to the classifier is a 1.46 percentage point mean gain over the calibration-only classifier under the same shared response model (SRM) alignment protocol<!--calc-->. The effect reverses for T17. The evidence establishes neither a saving in calibration trials nor a benefit specific to inner speech.

## Against the field, component by component

### M03 Training and adaptation

**Usual approach:** Participant-specific fitting is a common starting point, with 90 of 379 candidate studies mentioning a per-subject model. Heo et al. share a representation across participants while retaining a supervised projection for each new user.
**State of the art:** The 2026 transfer study [[2]](#ref-2) reports phoneme errors. The matched benchmark here is internal, the 41.05% calibration-only accuracy in Table I [[1]](#ref-1).

Kunz et al. [[3]](#ref-3) collected the original data. They optimized 500 ms windows separately by array and behavior under nested validation. Their behavior-specific accuracies do not establish how well participant-specific fitting would do on the pooled task with a fixed post-cue window.

Boccato et al. [[2]](#ref-2) compared input adaptation, fine-tuning and training from scratch on Kunz participants. That comparison addresses how much of a pooled decoder to retain for a new user, but phoneme error rates give no ranking on seven-way word accuracy. Heo et al. [concurrent] [[4]](#ref-4) tested SRM against PCA plus hyperalignment during podcast listening. Their held-out pairwise accuracy of 0.656 on listening ECoG (Table II) answers a different question from word identification during speech production.

Table I supplies the decisive control. Holding the SRM alignment procedure and test set fixed, adding source trials to classifier training raises accuracy from 41.05% to 42.51%, a gain of 1.46 points<!--calc-->. The 6.91-point gap between SRM and PCA plus hyperalignment at 35.60% compares two methods that both train the classifier on source and calibration trials<!--calc-->. It measures their relative performance under pooling.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted and inner speech | – | – | standard |
| M02 Training-only supervision | Word and mode labels | – | – | standard |
| M03 Training and adaptation | Condition means aligned across participants | Per-person model (90) | – | standard |
| M04 Use-time action | Cued word production or imagery | – | – | standard |
| M05 Sensors | Intracortical arrays | – | – | standard |
| M06 Processing and decoding | Trial mean, projection, Gaussian naive Bayes | Windowed neural features | – | standard |
| M07 Lexicon and LM | Seven fixed alternatives | – | – | standard |
| M08 Output | One word per trial | – | – | standard |
| M09 Confirmation | No confirmation task | – | – | not applicable |
| M10 Correction | No correction task | – | – | not applicable |
| M11 Reference construction | Prompted word | – | – | standard |
| M12 Evaluation | Target folds nested within held-out participants | Held-out trial evaluation | – | standard |
| M13 Device and cost | Offline analysis | – | – | not reported |

## Where the claims outrun the evidence

For T17, adding source trials lowers accuracy from 34.57% to 33.29% (Table I). The reported standard deviation across folds of participant averages does not quantify how often a new user would lose accuracy. The authors rightly call the gain preliminary (Sec. 4B).

Even the calibration-only classifier uses a projection fitted with target labels against a source-defined representation (Sec. 2A). Both conditions used 140 labeled target trials. Neither establishes how many trials a user could forgo at a fixed accuracy. Pooling attempted vocalized, mimed and three inner modes also leaves the direction of the effect in each inner mode unresolved (Sec. 3A).

## What the field needs next

- **M03** — Vary labeled trials per word and mode, refit each projection at every budget, and compare pooled SRM with target-only training on identical test trials. Report trials needed to reach a common accuracy.
- **M03** — Repeat the paired classifier comparison separately for each speech mode and participant. Report how often the effect reverses across new users, with uncertainty estimated across participants.

## Questions for the authors

Was above-chance array eligibility (Sec. 3A) determined independently of every test fold? Which modes account for T17’s decline?

## Appendix: literature search

**Topic** — cross-subject-pooled-training

**Inclusion rule** — Neural and biosignal speech or language decoder studies identified by searches for pooling or transfer across participants. Study versions were deduplicated.

**Field tally** — 1,526 slot-filled unique studies, 370 pattern matches, 379 distinct candidates including full-text searches.

**Overlapping design markers** — Among 379 candidates, 90 mentioned a per-subject model, 75 leave-one-subject-out evaluation and 34 a subject-specific layer. These counts describe the broad search population. They do not estimate the prevalence of designs in matched implant experiments.

**Papers compared**

- Target — Heo, Kim and Lee, *Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model* [[1]](#ref-1).
- Prior — Kunz et al., intracortical inner speech and behavior-specific word decoding [[3]](#ref-3).
- Prior — Boccato et al., pooled speech decoding and adaptation to Kunz participants [[2]](#ref-2).
- [concurrent] — Heo et al., cross-subject SRM decoding during podcast listening [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heo, J., Kim, J., Lee, S. “Few-Shot Cross-Subject Intracortical Speech Decoding Using the Shared Response Model.” *arXiv*, 2026. arXiv:[2612.21595](https://arxiv.org/abs/2612.21595).
2. <a id="ref-2"></a>Boccato, T., Olak, M., Ferrante, M. “Cross-subject decoding of human neural data for speech Brain Computer Interfaces.” *bioRxiv, version 1*, 2026. doi:[10.64898/2026.02.27.708564](https://doi.org/10.64898/2026.02.27.708564).
3. <a id="ref-3"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses)
4. <a id="ref-4"></a>Heo, J., Wisniewska, A., Lee, S., Lee, S. “Cross-Subject Semantic Decoding with Shared-Space Alignment for Generalized Neural Representation Learning.” *arXiv*, 2026. arXiv:[2607.19394](https://arxiv.org/abs/2607.19394). [concurrent]

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/cross-subject-pooled-training.csv`](../../components/M03/cross-subject-pooled-training.csv): M03 topic "cross-subject-pooled-training", every candidate paper with its decision (1526 slot-filled, 370 pattern match, usual design in 90, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
