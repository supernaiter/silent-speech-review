# Enhancing Zero-Shot Intention Decoding by Focusing on the Speech Planning Phase
Ha-Na Jo, Eunyeong Ko and Jung-Sun Lee · arXiv, 2026 · [arXiv:2612.21563](https://arxiv.org/abs/2612.21563)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt and imagined sequences | – |  | ● Standard (Task condition.) |
| M02 Teacher signal | Target class | – |  | ● Standard (Task condition.) |
| M03 Train / calibrate | Per-person training | – |  | ● Standard (Task condition.) |
| M04 Use-time act | Maintain a sequence while saying “ne” | – |  | ● Standard (Task condition.) |
| M05 Sensing | Scalp EEG | – |  | ● Standard (Task condition.) |
| M06 Decoding | Early cue-aligned window | Convolutional family | 37 of 165 | ● Standard (The gain comes from changing the time window on existing decoders.) |
| M07 Runtime aids | not reported | – |  | – Not applicable (Outside the classification task.) |
| M08 Output | One of four classes | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside the classification task.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside the classification task.) |
| M11 Eval reference | Instructed target | – |  | ● Standard (Task condition.) |
| M12 Evaluation | Clean to concurrent speech | Cross-validation or repeats in a historical subset | 24 of 32 | ● Standard (Conventional held-out condition. Neither of two selected comparators tests this dissociation. Field priority remains open.) |
| M13 Hardware & limits | not reported | – |  | – Not applicable (Outside the classification task.) |

</details>

## Verdict

At publication and today, the strongest matched comparison is internal. Across 20 participants on the same four-way transfer task, CTNet rises from 30.74% with the full joint-training window to 34.67% with the early window [[1]](#ref-1). Earlier joint training on vowels used a different test, leaving the external ranking open [[2]](#ref-2). The advance is a way to test whether a decoder can recover one intended sequence while the speaker says something else. The result supports choosing an early interval for this task, while the timing of speech planning itself remains unresolved.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In this sample, convolutional models account for 37 of 165 classified designs in the imagined-speech EEG comparison. Jo and colleagues change the time interval supplied to established classifiers [[1]](#ref-1).
**State of the art:** No matched external ranking is available. For four Mandarin vowels, Table 2 of Li and colleagues (2025) gives 34.95% imagined accuracy with spoken-mode masking versus 32.69% without masking. Their discussion gives 34.92% for the masked score [[2]](#ref-2). We use the table value, which agrees with the abstract [[2]](#ref-2). Its proximity to the CTNet score is misleading. Li’s participants imagine the vowel in a separate stage [[2]](#ref-2), whereas the new experiment introduces competing articulation at test time [[1]](#ref-1).

The architecture is held fixed within each comparison. The useful control holds joint overt and imagined training fixed. EEGNet improves from 30.66% to 33.77% when training and inference both use the early crop [[1]](#ref-1). Yet its second class moves from 29.27% to 29.07% [[1]](#ref-1). A higher overall score offers little guidance about which command a user could rely on.

### M12 Evaluation

**Usual approach:** In a historical subset, 24 of 32 studies mention cross-validation or repeated runs. The more informative distinction here is what changes between training and testing [[1]](#ref-1).
**State of the art:** No matched external ranking is available. Diff-E reported 60.63% on a thirteen-class imagined-speech task in 2023 [[3]](#ref-3). Its score answers a different question from the 2026 test of an internal target during an unrelated utterance [[1]](#ref-1).

Neither of the two comparison tasks tests an imagined target during a fixed competing utterance [[2]](#ref-2), [[3]](#ref-3). This narrow comparison establishes a difference in protocol and leaves historical priority open. Every class requires repeating the same syllable, “ne” [[1]](#ref-1). Identifying that utterance gives a classifier no way to choose among targets. The transfer is within a person. Section II-F describes a separate model for each participant trained on that person’s clean trials, so zero-shot here concerns the concurrent-speech condition [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and imagined sequences | – | – | standard |
| M02 Training-only supervision | Target class | – | – | standard |
| M03 Training and adaptation | Per-person training | – | – | standard |
| M04 Use-time action | Maintain a sequence while saying “ne” | – | – | standard |
| M05 Sensors | Scalp EEG | – | – | standard |
| M06 Processing and decoding | Early cue-aligned window | Convolutional family (37) | No matched external ranking | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | One of four classes | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Instructed target | – | – | standard |
| M12 Evaluation | Clean to concurrent speech | Cross-validation or repeats in a historical subset (24) | No matched external ranking | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

The 0.1–0.5 s interval is anchored to cue onset. Performance falls toward 25% chance in later windows [[1]](#ref-1). That pattern also fits a transient response to a target-specific cue. A comparison against later activity tells us when the signal is useful, while leaving cue recognition and speech planning entangled.

Four of five models improve significantly over full-window joint training after Holm correction [[1]](#ref-1). The permutation tests against chance cover the two best models [[1]](#ref-1). They answer a separate question. Neither test determines what process generated the signal.

## What the field needs next

- M06. Assign two physically distinct cues to each sequence. Train on one cue set and test on the other, keeping the utterance fixed.
- M12. Jitter the interval between target presentation and a separate go signal. Compare cue-locked, go-locked and voice-onset windows on identical trials.

## Questions for the authors

How often did overt speech begin inside the early window? If participants simply recognized the same cues without preparing the target sequence, how much of the accuracy would remain?

## Appendix: literature search

### imagined-speech-eeg-word-classification

Inclusion rule: scalp EEG classification of closed-set imagined or inner speech units. Of 7,345 slot-filled studies, 167 were pattern matches. Among 165 classified model families, 37 were convolutional. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

### imagined-speech-eeg-split-repetition-and-selection

Inclusion rule: imagined-speech EEG studies classified by split, repetition and selection procedures. Of 6,960 slot-filled studies, 167 were pattern matches. The historical subset includes 32 studies. The 24 mentions of cross-validation or repetition describe reporting only. They do not count concurrent-speech tests. Full-text comparison: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jo, H., Ko, E., Lee, J. “Enhancing Zero-Shot Intention Decoding by Focusing on the Speech Planning Phase.” *arXiv*, 2026. arXiv:[2612.21563](https://arxiv.org/abs/2612.21563).
2. <a id="ref-2"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-speech-decoding-based-on-multi-mode-joint-modeling)
3. <a id="ref-3"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Interspeech*, 2023. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg)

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
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Barycentric Prototype Learning for Multilingual EEG Speech Decoding](../barycentric-prototype-learning-for-multilingual-eeg-speech-decoding/) (2026). The readout accepts new labels without target fitting. Adapted heads score higher, but BTS gives the largest gain over a random shortlist if all labels are eligible.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
