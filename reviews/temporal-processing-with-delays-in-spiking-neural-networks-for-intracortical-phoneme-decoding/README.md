# Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding
Aleksandra Wisniewska, Jun-Young Kim, Seo-Hyun Lee and Seong-Whan Lee · arXiv, 2026 · [arXiv:2612.23091](https://arxiv.org/abs/2612.23091)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted speech | – |  | ● Standard (Context for the encoder comparison.) |
| M02 Teacher signal | Phoneme transcripts | – |  | ● Standard (Context for the encoder comparison.) |
| M03 Train / calibrate | Session-specific affine maps | – |  | ● Standard (Context for the encoder comparison.) |
| M04 Use-time act | Offline attempted speech | – |  | ● Standard (Context for the encoder comparison.) |
| M05 Sensing | Intracortical threshold crossings and spike-band power | – |  | ● Standard (Context for the encoder comparison.) |
| M06 Decoding | Residual spiking blocks with fixed delays | GRU in historical T12 subset | 4 of 4 | ● Standard (Fixed delays inherited. Stronger evidence for retained history, no matched external rank.) |
| M07 Runtime aids | not reported | – |  | – Not applicable (Outside this offline phoneme comparison.) |
| M08 Output | Phoneme sequence | – |  | ● Standard (Context for the encoder comparison.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this offline phoneme comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this offline phoneme comparison.) |
| M11 Eval reference | Transcript-conditioned emission centers | – |  | ● Standard (Context for the encoder comparison.) |
| M12 Evaluation | Within-session error rates and separate linear probes | – |  | ● Standard (Context for the encoder comparison.) |
| M13 Hardware & limits | not reported | – |  | – Not applicable (Outside this offline phoneme comparison.) |

</details>

## Verdict

At publication and today, the external rank remains unresolved because the protocols differ. T12 phoneme error rate falls from 0.3749 to 0.3129 against the internal control, while BIT-All’s 14.39% comes from a different validation protocol [[1]](#ref-1), [[2]](#ref-2). The advance is being able to ask separately what survives of the neural past and when the current phoneme becomes readable. The authors explicitly adopt an earlier architecture, and their concurrent conference report links fixed delays to lower uncertainty around phoneme transitions [[1]](#ref-1), [[3]](#ref-3). The paired probes make a stronger case for retained information than for faster communication, because each decoder supplies its own time reference [[1]](#ref-1).

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** All four studies in the T12 subset predating December 2024 used gated recurrent units, exemplified by Feng and colleagues [[4]](#ref-4). Fixed delays give spikes a path across time alongside the memory of the neurons themselves [[1]](#ref-1).
**State of the art:** External rank remains open. A strong reference point is the pretrained Transformer BIT-All, with validation phoneme error rates of 14.39% on T12 and 7.12% on T15 in the 2026 conference paper [[2]](#ref-2). The spiking networks split trials within each session and report mean test errors across folds [[1]](#ref-1). Converting the units would leave that difference intact.

The standard verdict concerns the inherited encoder. The methods section explicitly credits the architecture to the conference study and reuses its T15 settings [[1]](#ref-1), [[3]](#ref-3). The useful comparison is inside each participant. T17 improves from 0.7290 to 0.6570 with delays, yet still has much higher error than T15 at 0.1235 [[1]](#ref-1). All three benefit, but a gain on T17 still leaves substantial error.

The revealing control is the probe that sees the two most recent neural frames. Adding the frozen network state lets a linear reader recover more of the past with delays than without them across all three participants [[1]](#ref-1). This asks what information the state contributes beyond recent input. Lower local uncertainty around a transition [[3]](#ref-3) alone cannot answer that question.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Phoneme transcripts | – | – | standard |
| M03 Training and adaptation | Session-specific affine maps | – | – | standard |
| M04 Use-time action | Offline attempted speech | – | – | standard |
| M05 Sensors | Intracortical threshold crossings and spike-band power | – | – | standard |
| M06 Processing and decoding | Residual spiking blocks with fixed delays | GRU in historical T12 subset (4) | Rank open. BIT-All validation [[2]](#ref-2) | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | Phoneme sequence | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Transcript-conditioned emission centers | – | – | standard |
| M12 Evaluation | Within-session error rates and separate linear probes | – | – | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

A phoneme can become easier to read before a decoder emits it even if the reader gains no time on a common clock. For example, holding the instant of successful readout fixed and moving the emission later would increase the apparent lead. Figure 3B aligns each phone to a center derived from that model and the transcript [[1]](#ref-1). Its pre-emission advantage is real on those coordinates. It supplies no estimate of time saved for a user.

Separate tuning also matters. The authors disclose this choice in the methods. On T12, Table I shows a patch of 200 ms without delays and 80 ms with delays, alongside different membrane time constants [[1]](#ref-1). Both affect the history available to a probe. A win for the tuned system therefore leaves open how much of the gain comes from the delayed connections alone.

## What the field needs next

- M06. Freeze patch duration, stride and membrane dynamics across paired runs. Vary the delay range and test whether better recovery of past inputs predicts lower phoneme error on the same held-out trials.
- M12. Align both probes to one independent reference and report when each reaches a fixed accuracy. Separately time the first stable output in streaming replay without a reference transcript.

## Questions for the authors

How far apart are the two emission centers for the same phoneme token? Does the advantage survive if each decoder is scored on the other decoder's centers?

## Appendix: literature search

### intracortical-attempted-speech-phoneme-encoder

Inclusion rule: decoders trained and scored on T12 attempted speech, merging versions by title. The ledger contains 7,345 slot-filled studies and 29 pattern matches. The historical subset before December 2024 contains four confirmed studies, all using gated recurrent units. Full texts for the design and validation comparisons: [[4]](#ref-4), [[2]](#ref-2). Target: [[1]](#ref-1).

### spiking-neural-network-decoder

Inclusion rule: a spiking classifier or encoder for speech, language or neural or articulatory signals, excluding Siamese networks and sensing alone. Of 7,345 slot-filled studies, 29 were pattern matches. Three studies used spiking decoders for visual or audiovisual speech. This broader count does not estimate prevalence in T12. Full text: [[1]](#ref-1). Concurrent conference abstract on fixed delays: [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wisniewska, A., Kim, J., Lee, S., Lee, S. “Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding.” *arXiv*, 2026. arXiv:[2612.23091](https://arxiv.org/abs/2612.23091).
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “Across-Species Neural Foundation Model for End-to-End Speech Decoding.” *ICLR*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding)
3. <a id="ref-3"></a>Wisniewska, A., Lee, S., Lee, S. “Efficient Brain-to-Speech Decoding with Fixed-Delay Spiking Neural Networks.” *NeurIPS*, 2026. <https://neurips.cc/virtual/2026/poster/151470> Conference abstract. [concurrent]
4. <a id="ref-4"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models.” *arXiv*, 2024. arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-an-end-to-end-framework-for-invasive-brain-signal-decoding-with-large-language-models)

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
- [`components/M06/intracortical-attempted-speech-phoneme-encoder.csv`](../../components/M06/intracortical-attempted-speech-phoneme-encoder.csv): M06 topic "intracortical-attempted-speech-phoneme-encoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 4, 6 read in full)
- [`components/M06/spiking-neural-network-decoder.csv`](../../components/M06/spiking-neural-network-decoder.csv): M06 topic "spiking-neural-network-decoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 3, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
