# Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction

Bowen Shi, Wei-Ning Hsu, Kushal Lakhotia, Abdelrahman Mohamed. ICLR 2022. [arXiv:2201.02184](https://arxiv.org/abs/2201.02184)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED/YouTube speech | Voiced speech recorded for training | 4,015 of 8,995 | ● Standard (Taken from the LRS3 / VoxCeleb2 pipeline.) |
| M02 Teacher signal | Audio as training-only target and input Video-only test | Paired audio as training-only supervision | 258 of 8,995 | ● Standard (Audio-as-teacher is common) |
| M03 Train / calibrate | Masked prediction of refined audio-visual clusters | Transcribed-video training; self-supervised in 6 of 141 LRS3 papers | 6 of 8,995 | ● Standard (Large single-dataset gain over scratch and over the read priors, but one test set and no repeated runs) |
| M04 Use-time act | Voiced speech video at test | Voiced speech at use time | 6,538 of 8,995 | ● Standard (Unchanged) |
| M05 Sensing | Mouth ROI 96x96, 25 Hz; filterbank audio | Camera mouth ROI plus microphone | 8,898 of 8,995 | ● Standard (Unchanged LRS3 preprocessing.) |
| M06 Decoding | ResNet-18 + Transformer; CTC or S2S | CNN front end + sequence model | 8,925 of 8,995 | ● Standard (Unchanged front end) |
| M07 Runtime aids | 4-gram LM (CTC); none (S2S) | LM in decoding (sparse slot) | 120 of 8,995 | ● Standard (Decoder trained on LRS3 transcripts still learns in-domain text.) |
| M08 Output | Text | Text output | 3,760 of 8,995 | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent | 82 of 8,995 | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | Mostly absent | 82 of 8,995 | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 open-speaker test | Public benchmark split | 239 of 8,995 | ● Standard (Unchanged LRS3 split) |
| M12 Evaluation | LRS3 test WER, no repeated runs | LRS3 visual-only WER | 258 of 8,995 | ● Standard (Usual metric, but the headline SOTA claim compares across label regimes and Sec. C.2 cites an open-speaker value absent from Table 1.) |
| M13 Hardware & limits | 32-64 V100 GPUs | Offline GPU training | 6,721 of 8,995 | ● Standard (Inference cost not reported) |

</details>

## Verdict

When it appeared, AV-HuBERT [[1]](#ref-1) set the LRS3 lip-reading record: 26.9% WER with 433 h of labels, and 32.5% with 30 h, against a prior best of 33.6% from 31,000 transcribed hours (Table 1). The gain comes from the pre-training objective (M03), with audio used only in training (M02); the objective is ahead, beating the re-implemented audio-regression objective at matched backbone and data (51.8% against 71.9% at 30 h, 34.8% against 49.6% at 433 h, Table 1), and M02 is standard. The gain over the paper's own scratch baseline (62.3% to 28.6% at 433 h) overstates it: a supervised conformer with the same 433 h of sentence labels reaches 46.9% (Table 1), 18.3 points above 28.6%<!--calc-->, and the margin over distillation [[2]](#ref-2) survives removing VoxCeleb2 (41.6% against 59.8%, Table 1); model and decoder still differ. Later work beats the design at matched budgets: 23.7% against 32.5% at 30 h, and 21.5% against 26.9% at 433 h even after this paper's self-training [[3]](#ref-3) [later]. The 1/1000-of-the-labels headline rests on a 1.1-point gap (32.5% against 33.6% [[4]](#ref-4), no variance); the firmer result is the self-trained 26.9% at 433 h, 6.7 points lower<!--calc-->.

## Against the field, component by component

### M03 Training: self-supervised pre-training objective

**Usual approach:** Before 2022, LRS3 lip readers were trained on transcripts; of the 141 LRS3 studies that record their training, 6 use self-supervision (Appendix); in the 75 studies of the pre-training topic that record it, self-supervision leads with 31 (Appendix). The prior unlabelled-video route was distillation from an audio recogniser [[2]](#ref-2); audio-feature regression [[5]](#ref-5) is [concurrent]. This paper makes the targets audio-visual and refines them from its own encoder.

**State of the art:** In 2026, with the same model size and unlabelled data, a pseudo-labelling model reaches 23.7% against 32.5% here at 30 h, 27% relative lower<!--calc-->, and 21.5% against 28.6% at 433 h [[3]](#ref-3) [later]. Against the fairer comparator, this paper's self-trained 26.9%, the gap is still 5.4 points, 20% relative<!--calc-->.

Distillation reached 59.8% [[2]](#ref-2) from 334 h of ASR-transcribed VoxCeleb2 with a CNN-CTC model and 157 h of word-level plus 433 h of sentence-level labels (Table 1), against 1,759 h, 30 h and a Transformer-LARGE S2S here. Audio-feature regression gained only 39.1% to 38.8% on LRS2 [[5]](#ref-5), another dataset. Ahead, by result at matched backbone and data (Table 1); one test set and no repeated runs leave the margin without a spread. The NMI gain over audio-only clusters (44.2% against 39.7%, Table E.1) is a proxy, not a recognition result.

### M02 Training-only supervision: audio as target, video at test

**Usual approach:** Audio used only in training is common: 258 of the 941 studies that record their supervision train from paired audio (Appendix), as features [[5]](#ref-5) or ASR transcripts [[2]](#ref-2). Here audio is masked input and part of the cluster targets.

**State of the art:** Later work (2026) keeps audio in training via an audio-visual teacher and is lower in all five groups of its Table 2: 36.2/51.8, 26.4/46.1 and 23.7/32.5 at 30 h; 24.8/34.8 and 21.5/28.6 at 433 h [[3]](#ref-3) [later].

The ASR result (1.3% against 2.3% WER, Table 4) is reached without the language model the prior system uses; the matched gain from audio-visual targets is 1.5% to 1.3%, and the text quotes 1.4% where Table 4 gives 1.3%. Standard.

### M12 Evaluation: LRS3 visual-only WER

**Usual approach:** Unseen-speaker LRS3 test WER is the field benchmark for sentence lip reading [[6]](#ref-6); 258 unique studies mention LRS3 (Appendix). The paper follows it.

**State of the art:** 17.6% in 2026 (semi-supervised; 656 h labelled, 2,649 h unlabelled) [[3]](#ref-3) [later]; the supervised LP Conformer it lists reaches 12.8% with 100,000 h transcribed [[3]](#ref-3). In 2019: 33.6% from 31,000 h [[4]](#ref-4).

The 1.1-point margin over 33.6% is 3.3% relative, with no repeated runs<!--calc-->. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED/YouTube speech | Voiced speech recorded for training (4,015) | – | standard |
| M02 Training-only supervision | Audio as training-only target and input; Video-only test | Paired audio as training-only supervision (258) | [[3]](#ref-3) unified pseudo-labels | standard |
| M03 Training and adaptation | Masked prediction of refined audio-visual clusters | Supervised on transcripts; self-supervised 6 (of 141) | [[3]](#ref-3) 23.7% at 30 h | ahead |
| M04 Use-time action | Voiced speech video at test | Voiced speech at use time (6,538) | – | standard |
| M05 Sensors | Mouth ROI 96x96, 25 Hz; filterbank audio | Camera mouth ROI plus microphone (8,898) | – | standard |
| M06 Processing and decoding | ResNet-18 + Transformer; CTC or S2S | CNN front end + sequence model (8,925) | – | standard |
| M07 Lexicon and LM | 4-gram LM (CTC); none (S2S) | LM in decoding (sparse slot) (120) | – | standard |
| M08 Output | Text | Text output (3,760) | – | standard |
| M09 Confirmation | None (offline) | Mostly absent (82) | – | not applicable |
| M10 Correction | None (offline) | Mostly absent (82) | – | not applicable |
| M11 Reference construction | LRS3 open-speaker test | Public benchmark split (239) | – | standard |
| M12 Evaluation | LRS3 test WER, no repeated runs | LRS3 visual-only WER (258) | [[3]](#ref-3) 17.6%; 12.8% supervised | standard |
| M13 Device and cost | 32-64 V100 GPUs | Offline GPU training (6,721) | – | standard |

## Where the claims outrun the evidence

- "1/1000 of the labeled data" counts only transcribed hours; the 30 h model also uses 1,759 h of unlabelled audio-visual data (Sec. 4.2, Table 1).
- Sec. C.2 contrasts 18.0% for seen speakers with 30.5% for unseen speakers, but no Table 1 row gives 30.5%, and the seen-speaker groups come from trainval, which is also in the 433 h LRS3 pre-training pool (Sec. 4.2).
- As the authors state (Table 1 note), the 17.5-point advantage over LiRA (Sec. 4.2) is against their re-implementation of its objective, not the published system [[5]](#ref-5).
- Self-training alone exceeds 50% WER (Appendix C.3), yet its rounds, filtering and pseudo-label quality are not given.

## What the field needs next

- M03: matched-budget comparisons (30 h and 433 h labels, fixed unlabelled data) over at least three seeds and a second test set such as LRS2.
- M04: test whether audio-visual pre-training transfers to silent articulation, where lip motion differs from voiced speech.
- M11: report overlap between pre-training videos and LRS3 test talks, and a seen-speaker split excluded from pre-training.

## Questions for the authors

- Which labelled budget produced the 30.5% unseen-speaker WER in Sec. C.2?
- Were the Sec. C.2 seen-speaker groups excluded from fine-tuning and pre-training?
- How many runs underlie each Table 1 entry, and what is the spread? Only Sec. C.2 gives one (18.0 ± 0.5%).
- Which text normalisation and scoring tool produced the WERs, and do they match those of the comparators?

## Appendix: literature search

- M03, self-supervised-pretraining. Inclusion rule: self-supervised or teacher-generated pre-training on unlabelled non-audio-only input before supervised fine-tuning for speech or text decoding; audio-only self-supervised ASR and checkpoint reuse excluded. Ledger counts: 1,526 unique studies slot-filled for M03; 123 unique studies pattern match. Usual design in the population: supervision_kind=self_supervised, 31 studies (slot-filled, of 75 with M03 recorded). Read in full: [[2]](#ref-2) (prior), [[5]](#ref-5) ([concurrent]), [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: visual-only WER on the LRS3 test set, any training regime; audio-only and audio-visual rows excluded. Ledger counts: 6,960 unique studies slot-filled for M12; 258 unique studies pattern match. Training design among the 141 with M03 recorded: text_prompt 18, paired_audio 17, self_supervised 6 (slot-filled). Read in full: [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
5. <a id="ref-5"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). [concurrent] [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “LRS3-TED: a large-scale dataset for visual speech recognition.” *arXiv*, 2018. arXiv:[1809.00496](https://arxiv.org/abs/1809.00496). [wiki: arxiv-1809.00496](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00496/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`components/M03/self-supervised-pretraining.csv`](../../components/M03/self-supervised-pretraining.csv): M03 topic "self-supervised-pretraining", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
