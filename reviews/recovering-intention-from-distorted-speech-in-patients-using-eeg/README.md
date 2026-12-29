# Recovering Intention from Distorted Speech in Patients Using EEG
Ha-Na Jo, Jung-Sun Lee, Eunyeong Ko and Seong-Whan Lee · arXiv, 2026 · [arXiv](https://arxiv.org/abs/2612.21568)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Korean sequence task | Imagined words in Alharbi and Alotaibi |  | ● Standard (Korean sequence task.) |
| M02 Teacher signal | Target and articulation labels | Word labels in Alharbi and Alotaibi |  | ● Standard (Target and articulation labels.) |
| M03 Train / calibrate | Trials within each session | Within-person split in Alharbi and Alotaibi |  | ● Standard (Trials within each session.) |
| M04 Use-time act | Attempt a familiar sequence | Imagine a word in Alharbi and Alotaibi |  | ● Standard (Attempt a familiar sequence.) |
| M05 Sensing | Scalp EEG power spectra | Scalp EEG in Alharbi and Alotaibi |  | ● Standard (Scalp EEG power spectra.) |
| M06 Decoding | Dual attention and distribution alignment | Spatial and temporal features |  | ● Standard (Dual attention and distribution alignment.) |
| M07 Runtime aids | Three target classes | Fixed word pairs in Alharbi and Alotaibi |  | ● Standard (Three target classes.) |
| M08 Output | Class prediction | Word class in Alharbi and Alotaibi |  | ● Standard (Class prediction.) |
| M09 Confirmation | No live confirmation | – |  | – Not applicable (No live confirmation.) |
| M10 Correction | No correction task | – |  | – Not applicable (No correction task.) |
| M11 Eval reference | Sequence target | Assigned word in Alharbi and Alotaibi |  | ● Standard (Sequence target.) |
| M12 Evaluation | Within-session folds | Subject-dependent trials |  | ● Standard (Within-session folds.) |
| M13 Hardware & limits | Deployment cost unspecified | – |  | ✕ Not reported (Offline trial analysis.) |

</details>

## Verdict

At publication and today, the 52.00% accuracy on three speech targets has no matched ranking against imagined word pairs or speech states [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3). Can EEG still distinguish the target when speech fails? In two patients, aligning features raised accuracy from 49.13% to 52.00% and narrowed the macro-F1 gap from 7.19 to 1.99 percentage points against attention alone [[1]](#ref-1). The advance is in how the authors test robustness within sessions. Predicting an assigned target leaves open how to identify a freely chosen message.

## Against the field, component by component

### M06 What changes when the decoder learns about failed attempts?

**Usual approach:** Alharbi and Alotaibi trained and tested on each person’s own EEG while participants imagined five words [[2]](#ref-2). That design asks which word someone rehearsed. Jo and colleagues can also ask how closely the sound matched the target. Three raters judged the responses to familiar Korean sequences. They grouped silence with other failures [[1]](#ref-1).
**State of the art:** The 2024 imagined speech study reported 77.8% on Hello versus Stop [[2]](#ref-2). That binary decision leaves open whether a classifier can tolerate a failed attempt to speak.

Here, standard indicates a shared design choice such as scalp EEG or fixed targets. The comparisons establish no field ranking for alignment. Jo’s model uses EEG power spectra and predicts one of three targets and also learns to distinguish correct from misarticulated trials [[1]](#ref-1). Dual attention alone raised accuracy over simple multitask learning, from 45.83% to 49.13%. The absolute gap grew from 7.05 to 7.19 points and switched direction. Macro-F1 on failures fell from 44.40% to 39.04% while correct attempts rose from 37.35% to 46.23% [[1]](#ref-1). The added loss uses maximum mean discrepancy to pull the feature distributions of the two conditions closer together.

Table I shows why the order of these comparisons matters. With alignment, correct attempts reached 47.54% and failures reached 45.54% [[1]](#ref-1). The displayed scores differ by 2.00 points after rounding <!--calc-->. I use the authors’ reported gap. A smaller gap by itself could also have come from worse decoding of clear speech.

### M12 What crosses the test boundary?

**Usual approach:** Like the imagined word study, this test allows the same person on both sides of the split [[2]](#ref-2), [[1]](#ref-1). Jo and colleagues collected 900 trials across six days and used three folds within each session [[1]](#ref-1).
**State of the art:** In 2023 DAIS held out speakers and achieved 70.6% mean accuracy on three states, rest, covert speech and articulated speech [[3]](#ref-3). A system could solve that task without identifying a single syllable. Jo’s three labels specify targets, but training still includes examples from the test day [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Korean sequence task | Imagined words in Alharbi and Alotaibi | – | standard |
| M02 Training-only supervision | Target and articulation labels | Word labels in Alharbi and Alotaibi | – | standard |
| M03 Training and adaptation | Trials within each session | Within-person split in Alharbi and Alotaibi | – | standard |
| M04 Use-time action | Attempt a familiar sequence | Imagine a word in Alharbi and Alotaibi | – | standard |
| M05 Sensors | Scalp EEG power spectra | Scalp EEG in Alharbi and Alotaibi | – | standard |
| M06 Processing and decoding | Dual attention and distribution alignment | Spatial and temporal features | Imagined word classification | standard |
| M07 Lexicon and LM | Three target classes | Fixed word pairs in Alharbi and Alotaibi | – | standard |
| M08 Output | Class prediction | Word class in Alharbi and Alotaibi | – | standard |
| M09 Confirmation | No live confirmation | – | – | not applicable |
| M10 Correction | No correction task | – | – | not applicable |
| M11 Reference construction | Sequence target | Assigned word in Alharbi and Alotaibi | – | standard |
| M12 Evaluation | Within-session folds | Subject-dependent trials | Held-out speakers for speech state | standard |
| M13 Device and cost | Deployment cost unspecified | – | – | not reported |

## Where the claims outrun the evidence

Table III gives a striking example. On a silent trial the target was /ma/ and the EEG classifier returned /ma/ [[1]](#ref-1). How often would that work for someone who produced no sound? The pooled score leaves that question open. The authors flag dependence between sessions for each patient. The gap compares means across sessions, so it also leaves open whether each patient benefited [[1]](#ref-1). The authors call for further study of residual muscle activity [[1]](#ref-1). One possibility is that the classifier uses muscle signals during audible attempts.

## What the field needs next

1. **M06** Compare attention with and without alignment on identical trials. Report silence separately and give per-patient scores for each target.
2. **M12** Reserve a whole day, then repeat with unseen patients. Record facial muscle activity and include trials where patients see the instruction but make no attempt.
3. **M11** Let patients choose a target privately and confirm it by a separate response before revealing the prediction.

## Questions for the authors

- How many silent trials contributed to each patient’s score for each class?
- Would the same alignment weight win if selected on earlier days alone?

## Appendix: literature search

### M06 articulation-alignment

Inclusion rule: look for EEG speech classification with evidence on how the model handles variation in articulation. Retain imagined words as a comparison for class identity.

The search scanned 8,995 folders covering 7,388 unique studies. Of these, 7,345 had model fields and a broad pattern match returned 10 unique candidates. Three matches shared a generic model category. It gives no count of confirmed alignment methods. The comparison uses the imagined word study [[2]](#ref-2) and the patient experiment [[1]](#ref-1).

### M12 within-session-evaluation

Inclusion rule: inspect EEG speech tasks that specify whether the same person or session appears in training and testing. Keep state labels distinct from word labels.

Across the same 8,995 folders and 7,388 unique studies, 6,960 had evaluation fields and a broad pattern match returned 27 unique candidates. Eight matches carried an executed evaluation label. These counts identify candidates. The comparison draws on the patient study [[1]](#ref-1), imagined words [[2]](#ref-2) and DAIS [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jo, H., Lee, J., Ko, E., Lee, S. “Recovering Intention from Distorted Speech in Patients Using EEG.” *arXiv*, 2026. arXiv:[2612.21568](https://arxiv.org/abs/2612.21568).
2. <a id="ref-2"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach)
3. <a id="ref-3"></a>Dekker, B., Schouten, A. C., Scharenborg, O. “DAIS: The Delft Database of EEG Recordings of Dutch Articulated and Imagined Speech.” *ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096145](https://doi.org/10.1109/ICASSP49357.2023.10096145).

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
- [`components/M06/articulation-alignment.csv`](../../components/M06/articulation-alignment.csv): M06 topic "articulation-alignment", every candidate paper with its decision (7345 slot-filled, 10 pattern match, usual design in 3, 3 read in full)
- [`components/M12/within-session-evaluation.csv`](../../components/M12/within-session-evaluation.csv): M12 topic "within-session-evaluation", every candidate paper with its decision (6960 slot-filled, 27 pattern match, usual design in 8, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Adapting Pretrained ASR Models for Brain-to-Text Decoding](../adapting-pretrained-asr-models-for-brain-to-text-decoding/) (2026). Reusing the neural signal to rank sentences reduces word error even with an ensemble. A shuffled-trial control would show how much of that gain requires the correct recording.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
