# Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding
Aleksandra Wisniewska, Jun-Young Kim, Seo-Hyun Lee and Seong-Whan Lee · arXiv, 2026 · [arXiv:2612.23091](https://arxiv.org/abs/2612.23091)

## Verdict

At publication and today, the delayed decoder beats its own T12 control in phoneme error rate (0.3129 versus 0.3749), but the earlier BIT-All validation result of 14.39% uses a different split and cannot establish a head-to-head rank [[1]](#ref-1), [[2]](#ref-2). The advance is being able to ask separately what survives of the neural past and when the current phoneme becomes readable. Fixed delays are an established design in this comparison, already linked to lower uncertainty around phoneme transitions in the concurrent conference report [[3]](#ref-3). The paired probes make a stronger case for retained information than for faster communication, because each decoder supplies its own time reference [[1]](#ref-1).

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** All four studies in the historical T12 comparison used gated recurrent units over overlapping windows, exemplified by Feng and colleagues [[4]](#ref-4). Fixed delays give spikes a path across time alongside the memory of the neurons themselves [[1]](#ref-1).
**State of the art:** The pretrained Transformer BIT-All reported validation phoneme error rates of 14.39% on T12 and 7.12% on T15 in the 2026 conference paper [[2]](#ref-2). The spiking networks split trials within each session and average test errors over folds [[1]](#ref-1). Converting the units would leave that difference intact.

The encoder earns a standard verdict for reusing the fixed connections described by the same group [[3]](#ref-3). The useful comparison is inside each participant. T17 improves from 0.7290 to 0.6570 with delays, yet still has much higher error than T15 at 0.1235 [[1]](#ref-1). All three benefit, but a gain on T17 still leaves substantial error.

The revealing control is the probe that sees the two most recent neural frames. Adding the frozen network state lets a linear reader recover more of the past with delays than without them across all three participants [[1]](#ref-1). This asks what information the state contributes beyond recent input. Lower local uncertainty around a transition [[3]](#ref-3) alone cannot answer that question.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech | – | – | standard |
| M02 Training-only supervision | Phoneme transcripts | – | – | standard |
| M03 Training and adaptation | Session-specific affine maps | – | – | standard |
| M04 Use-time action | Offline attempted speech | – | – | standard |
| M05 Sensors | Intracortical threshold crossings and spike-band power | – | – | standard |
| M06 Processing and decoding | Residual spiking blocks with fixed delays | Windowed GRU in the historical T12 subset (4) | BIT-All, validation split [[2]](#ref-2) | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | Phoneme sequence | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Transcript-conditioned emission centers | – | – | standard |
| M12 Evaluation | Within-session error rates and separate linear probes | – | – | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

A phoneme can become easier to read before a decoder emits it even if the reader gains no time on a common clock. For example, holding the instant of successful readout fixed and moving the emission later would increase the apparent lead. Figure 3B aligns each phone to a center derived from that model and the transcript [[1]](#ref-1). Its pre-emission advantage is real on those coordinates. It supplies no estimate of time saved for a user.

Separate tuning also matters. Table I allows patch duration and the membrane time constant to differ across the two systems [[1]](#ref-1). Both affect the history available to a probe. A win for the tuned system therefore leaves open how much of the gain comes from the delayed connections alone.

## What the field needs next

- M06. Freeze patch duration, stride and membrane dynamics across paired runs. Vary the delay range and test whether better recovery of past inputs predicts lower phoneme error on the same held-out trials.
- M12. Align both probes to one independent reference and report when each reaches a fixed accuracy. Separately time the first stable output in streaming replay without a reference transcript.

## Questions for the authors

How far apart are the two emission centers for the same phoneme token? Does the advantage survive if each decoder is scored on the other decoder's centers?

## Appendix: literature search

### intracortical-attempted-speech-phoneme-encoder

Inclusion rule: decoders trained and scored on T12 attempted speech, merging versions by title. The ledger contains 7,345 slot-filled studies and 29 pattern matches. The historical subset before December 2024 contains four confirmed studies, all using windowed recurrent encoders. Full texts for the design and validation comparisons: [[4]](#ref-4), [[2]](#ref-2). Target: [[1]](#ref-1).

### spiking-neural-network-decoder

Inclusion rule: a spiking classifier or encoder for speech, language or neural or articulatory signals, excluding Siamese networks and sensing alone. Of 7,345 slot-filled studies, 29 were pattern matches. Three studies used spiking decoders for visual or audiovisual speech. This broader count does not estimate prevalence in T12. Full text: [[1]](#ref-1). Concurrent conference abstract on fixed delays: [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [temporal-processing-with-delays-in-spiking-neural-networks-for-intracortical-phoneme-decoding.bib](temporal-processing-with-delays-in-spiking-neural-networks-for-intracortical-phoneme-decoding.bib).

1. <a id="ref-1"></a>Wisniewska, A., Kim, J., Lee, S., Lee, S. “Temporal Processing with Delays in Spiking Neural Networks for Intracortical Phoneme Decoding.” *arXiv*, 2026. arXiv:[2612.23091](https://arxiv.org/abs/2612.23091).
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “Across-Species Neural Foundation Model for End-to-End Speech Decoding.” *ICLR*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding)
3. <a id="ref-3"></a>Wisniewska, A., Lee, S., Lee, S. “Efficient Brain-to-Speech Decoding with Fixed-Delay Spiking Neural Networks.” *NeurIPS*, 2026. <https://neurips.cc/virtual/2026/poster/151470> Conference abstract. [concurrent]
4. <a id="ref-4"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an End-to-End Framework for Invasive Brain Signal Decoding with Large Language Models.” *arXiv*, 2024. arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-an-end-to-end-framework-for-invasive-brain-signal-decoding-with-large-language-models)
