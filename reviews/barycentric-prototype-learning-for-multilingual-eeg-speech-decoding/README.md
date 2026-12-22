# Barycentric Prototype Learning for Multilingual EEG Speech Decoding
Jung-Sun Lee, Ha-Na Jo and Eunyeong Ko · arXiv, 2026 · [arXiv:2612.33839](https://arxiv.org/abs/2612.33839)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Source speech tasks | – |  | ● Standard (Context for the readout comparison.) |
| M02 Teacher signal | Linguistic attributes and correspondence matrices | – |  | ● Standard (Context for the readout comparison.) |
| M03 Train / calibrate | Frozen BIOT; shared projection and graph trained | – |  | ● Standard (Context for the readout comparison.) |
| M04 Use-time act | EEG trial classification | – |  | ● Standard (Context for the readout comparison.) |
| M05 Sensing | EEG | – |  | ● Standard (Context for the readout comparison.) |
| M06 Decoding | Relational canonical graph and metadata-generated normalized prototypes | Per-task head before February 2026 | 7 of 9 | ▲ Ahead (Ahead of the earlier LEAF speech trial protocol by design. External accuracy rank open.) |
| M07 Runtime aids | Fixed candidate inventory | – |  | ● Standard (Context for the readout comparison.) |
| M08 Output | Closed-set speech unit or command label | – |  | ● Standard (Context for the readout comparison.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Context for the readout comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Context for the readout comparison.) |
| M11 Eval reference | Dataset class labels | – |  | ● Standard (Context for the readout comparison.) |
| M12 Evaluation | Within-dataset accuracy and leave-one-dataset-out top-5 | – |  | ● Standard (Context for the readout comparison.) |
| M13 Hardware & limits | Frozen backbone; no deployment test reported | – |  | – Not applicable (Context for the readout comparison.) |

</details>

## Verdict

At publication and today, no matched external rank follows from the available speech comparisons. LEAF tested new trials from a familiar speech inventory, while Lee and colleagues generate classifiers for a held-out dataset from linguistic metadata [[1]](#ref-1), [[2]](#ref-2). On the 20-word Brain-to-Speech (BTS) inventory this yields 33.6% top-five accuracy without fitting the target head, against 38.1% with adaptation [[1]](#ref-1). The adapted head leads in all three tests, but Table III does not specify its target supervision budget, so the gap says little about how much calibration is needed [[1]](#ref-1). The practical question is how much each shortlist narrows the search once we account for the number of candidates.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Seven of nine neural foundation decoders in the historical sample published before February 2026 used a per-task head. That historical sample illustrates what must be replaced when labels change. LEAF linked EEG to text prototypes, but its speech split held out trials from the same vocabulary [[2]](#ref-2). The new design fixes the source graph before adding the target labels [[1]](#ref-1).
**State of the art:** In 2026 EEG-PRIME reported zero-shot transfer on motor imagery and used a cross-trial split for speech [[3]](#ref-3). The concurrent Chisco study tested text prototypes within subjects [[4]](#ref-4). Those particular tests change either the task or the split relative to the speech inventory test.

The design advance over LEAF is specific to the readout. An experimenter can supply a new label inventory after training, with no target EEG used to fit its classifier [[1]](#ref-1). The recipe still requires a correspondence for each candidate. A label with no support requires abstention, and labels that collapse to the same prototype remain indistinguishable [[1]](#ref-1). Reporting the fraction of labels that receive distinct prototypes would show how much of the promised inventory the system can actually distinguish.

A uniform draw of five distinct labels hits the answer with probability five divided by the inventory size. For the 16 FEIS phonemes, that is 31.25% against 34.7% observed [[1]](#ref-1)<!--calc-->. For the 11 Pressel2016 classes, it is about 45.5% against 50.2% [[1]](#ref-1)<!--calc-->. For BTS it is 25% against 33.6% [[1]](#ref-1)<!--calc-->. The largest raw score belongs to Pressel2016, but BTS gives the largest gain over a random shortlist. This reference assumes the full inventory is eligible on each trial.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Source speech tasks | – | – | standard |
| M02 Training-only supervision | Linguistic attributes and correspondence matrices | – | – | standard |
| M03 Training and adaptation | Frozen BIOT; shared projection and graph trained | – | – | standard |
| M04 Use-time action | EEG trial classification | – | – | standard |
| M05 Sensors | EEG | – | – | standard |
| M06 Processing and decoding | Relational canonical graph and metadata-generated normalized prototypes | Per-task head before February 2026 (7) | External rank open. Adapted head leads internally [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | Fixed candidate inventory | – | – | standard |
| M08 Output | Closed-set speech unit or command label | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Dataset class labels | – | – | standard |
| M12 Evaluation | Within-dataset accuracy and leave-one-dataset-out top-5 | – | – | standard |
| M13 Device and cost | Frozen backbone; no deployment test reported | – | – | not applicable |

## Where the claims outrun the evidence

On FEIS the complete system has a small numerical lead over DGCNN within the dataset, 43.9% to 43.5% in Table II [[1]](#ref-1). Under transfer, the prototype head trails the adapted head, 34.7% to 39.8% in Table III [[1]](#ref-1). Both results can hold because the training data and the comparator change together. Neither comparison isolates what the graph adds, as the authors acknowledge in Section III-C [[1]](#ref-1).

A held-out dataset also leaves its language represented in training. FEIS and BTS are both English, while InnerSpeech and Pressel2016 are Spanish [[1]](#ref-1). Holding out one corpus at a time tests a new inventory with a language partner still available. A claim about an entirely unseen language needs a different split.

## What the field needs next

- M06. Use identical correspondences and a frozen EEG representation. Compare direct weighted aggregation with graph propagation, then shuffle the edges while preserving degree.
- M12. Hold out both datasets in one language together. Report top-one accuracy, top-five accuracy where meaningful, and the fraction of labels with distinct supported prototypes.

## Questions for the authors

Which target labels share a prototype? Were abstentions counted as errors, and did every trial use the full candidate list? What target supervision did the adapted head receive?

## Appendix: literature search

### language-conditioned-neural-foundation-decoder

Inclusion rule: speech or language decoders starting from a checkpoint pretrained on neural recordings. Exclude audio-only and video-only pretraining. Of 7,345 slot-filled studies, 62 were pattern matches. The historical subset covers studies first public before February 2026. It has nine classified designs, seven using a per-task head, and one additional unclassified study. Full texts: LEAF [[2]](#ref-2), the target [[1]](#ref-1), and concurrent comparisons EEG-PRIME [[3]](#ref-3) and Chisco [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Jo, H., Ko, E. “Barycentric Prototype Learning for Multilingual EEG Speech Decoding.” *arXiv*, 2026. arXiv:[2612.33839](https://arxiv.org/abs/2612.33839).
2. <a id="ref-2"></a>Jiang, M., Zhang, S., Yang, Z., Wu, M., Jiang, W., Guo, Z., et al. “LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces.” *arXiv*, 2025. arXiv:[2509.24302](https://arxiv.org/abs/2509.24302). Version 2, 23 March 2026. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leaf-language-eeg-aligned-foundation-model-for-brain-computer-interfaces)
3. <a id="ref-3"></a>Zhang, S., Jiang, M., Zhang, W., Chen, J., Guo, Z., Li, Y., et al. “EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding.” *arXiv*, 2026. arXiv:[2608.13072](https://arxiv.org/abs/2608.13072). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-prime-prototype-aligned-representation-learning-with-multi-level-conditioning-for-eeg-decoding)
4. <a id="ref-4"></a>Namdari, S. G., Iacomi, F., Barbieri, R., Mainardi, L. “Semantic Alignment of EEG and Text: A Contrastive Learning Framework for Decoding Imagined Speech.” *arXiv*, 2026. arXiv:[2610.20766](https://arxiv.org/abs/2610.20766). [concurrent]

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
- [`components/M06/language-conditioned-neural-foundation-decoder.csv`](../../components/M06/language-conditioned-neural-foundation-decoder.csv): M06 topic "language-conditioned-neural-foundation-decoder", every candidate paper with its decision (7345 slot-filled, 62 pattern match, usual design in 7, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
