# AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition

Rouditchenko, A., Collobert, R., Likhomanenko, T. · arXiv preprint · 2023 · [arXiv:2309.17395](https://arxiv.org/abs/2309.17395)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and English VoxCeleb2 | Voiced speech corpora |  | ● Standard (Public audio-visual corpora.) |
| M02 Teacher signal | Own EMA teacher regenerates CTC labels during training | One offline labelling round, of 538 prior | 7 of 538 | ▲ Ahead (No prior lip-reading study regenerates text pseudo-labels for unlabelled video during training (Appendix); no accuracy gain shown over one offline round.) |
| M03 Train / calibrate | One model for three inputs, no pre-training | Separate models per task; one in u-HuBERT |  | ● Standard (u-HuBERT's single model is lower on all three inputs.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Grayscale mouth crops, 16 kHz audio | Mouth video and microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | CTC Transformer encoder, additive fusion, 20 ms stride | Hybrid CTC/attention |  | ● Standard (CTC-only from audio SlimIPL; most compared rows decode with attention.) |
| M07 Runtime aids | 4-gram word LM, beam 1,500 | Beam search, optional LM |  | ● Standard (30 h results decoded with the 433 h-text LM.) |
| M08 Output | Characters | Subword text |  | ● Standard (Characters chosen for ASR and AVSR.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test | Corpus test sets |  | ● Standard (Validation set overlaps training text, as the authors report.) |
| M12 Evaluation | One WER per cell; no run spread | One WER per LRS3 cell |  | ● Standard (ASR and AVSR swapped between Tables 3 and H1.) |
| M13 Hardware & limits | 96M and 315M parameters, 8 A100 GPUs | Parameter count |  | ● Standard (Encoder only; no decoder parameters.) |

</details>

## Verdict

On LRS3 lip reading with 433 labelled hours and VoxCeleb2 unlabelled video, AV-CPL's best result, 45.3% WER with a language model (51.0% without; Table H1) [[1]](#ref-1), was well below the best prior result, 23.1% for RAVEn with self-training [[2]](#ref-2), and below u-HuBERT's 29.1% for one model serving all three inputs [[3]](#ref-3); today the [later] USR 2.0 reaches 21.5% with one model on the same data [[4]](#ref-4). Its changed component, text pseudo-labels for unlabelled video regenerated during training by the model's own EMA teacher (M02), is ahead by design: none of the 538 earlier lip-reading and audio-visual recognition studies does this, and the eight that use text pseudo-labels all label offline (Appendix); earlier tracking teachers regenerate feature targets [[5]](#ref-5) or teach on labelled data only [[6]](#ref-6). It shows no accuracy gain: without a language model it ties AV-HuBERT's single offline round at 433 hours (51.0% against 51.7%) and trails it at 30 hours (63.1% against 53.0%) [[7]](#ref-7), but that labeller was a HuBERT pre-trained on the unlabelled audio and the students differ, so the in-training design itself is not isolated. One model for all three inputs (M03) is standard: u-HuBERT's was lower on each (29.1/1.5/1.3% against 47.4/2.3/2.2%) [[3]](#ref-3).

## Against the field, component by component

### M02 Training-only supervision: pseudo-labels regenerated during training

**Usual approach:** Eight of 538 prior lip-reading and audio-visual recognition studies train on text pseudo-labels for unlabelled video, all offline: seven in one round by an external or separately fine-tuned audio recogniser, as in [[8]](#ref-8), [[7]](#ref-7) and [[2]](#ref-2), one by self-training a lip reader on an unseen speaker [[9]](#ref-9) (Appendix). AV-CPL regenerates CTC labels from audio-visual input during training with its own EMA teacher, a mechanism the authors credit to audio-only SlimIPL and EMA-PL (Sec. 3.2).

**State of the art:** The [later] USR 2.0 [[4]](#ref-4) (2026) keeps the in-training EMA teacher, adds attention targets and reaches 21.5/1.3/1.0% VSR/ASR/AVSR with one Large model on 433 labelled hours (Table 2).

The accuracy does not follow the design. AV-HuBERT's self-training-only rows train a sequence-to-sequence student from scratch on labels made once by a HuBERT recogniser pre-trained on the unlabelled audio and fine-tuned on the same labelled hours (Appendix B.4), and reach 51.7% at 433 hours and 53.0% at 30 hours without a language model (Table C.3) [[7]](#ref-7); AV-CPL Large, a greedy character CTC model, gives 51.0% (Table H1) and 63.1% (Table H2). The 30-hour gap mostly prices the self-supervised labeller, leaving in-training against offline labelling untested; the prior meets the "large amount of labeled data" objection only through the self-supervised stage the authors set out to avoid (Sec. 1). The [later] USR, also with an in-training EMA teacher, reaches 37.8% VSR on Base at 30 hours without pre-training (Table 17) [[10]](#ref-10), against 66.4% with a language model for AV-CPL Base (Table 4); USR credits attention targets, pre-training and filtering together (Appendix J), so the CTC-only choice (Sec. 3.1) is suspected, not isolated. Verdict: ahead, by design (Appendix), with no accuracy gain shown.

### M03 Training: one model for three inputs

**Usual approach:** Separate fine-tuning per task after self-supervised pre-training (Table 3); u-HuBERT fine-tuned one model for all three inputs [[3]](#ref-3), as the authors note (Sec. 2). AV-CPL uses audio-only training instead (Sec. 5.3).

**State of the art:** The [later] USR 2.0 [[4]](#ref-4) (2026), one model, figures as under M02.

u-HuBERT reports its 29.1/1.5/1.3% without an external language model (Table 2) [[3]](#ref-3), AV-CPL its 47.4/2.3/2.2% with one (Table 3). More video-only student input on unlabelled video helps VSR but hurts ASR and AVSR (Table 2d, Sec. 5.4), so no AV-CPL model is best on all three. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and English VoxCeleb2 | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Own EMA teacher regenerates CTC labels during training | One offline labelling round, of 538 prior (7) | [[4]](#ref-4) (2026): one model, 21.5/1.3/1.0% at 433 h | ahead |
| M03 Training and adaptation | One model for three inputs, no pre-training | Separate models per task; one in u-HuBERT | [[4]](#ref-4) (2026): one model, 21.5/1.3/1.0% at 433 h | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Grayscale mouth crops, 16 kHz audio | Mouth video and microphone | – | standard |
| M06 Processing and decoding | CTC Transformer encoder, additive fusion, 20 ms stride | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | 4-gram word LM, beam 1,500 | Beam search, optional LM | – | standard |
| M08 Output | Characters | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | LRS3 test | Corpus test sets | – | standard |
| M12 Evaluation | One WER per cell; no run spread | One WER per LRS3 cell | – | standard |
| M13 Device and cost | 96M and 315M parameters, 8 A100 GPUs | Parameter count | – | standard |

## Where the claims outrun the evidence

- Table 3 and Sec. 5.4 give the Large 0.1-dropout model 3.0% ASR and 3.4% AVSR; Table H1 gives 3.4% and 3.0% for the same row. Sec. 5.4 quotes the best VSR as 45.4%, Table 3 as 45.3%.
- "close to the SSL state-of-the-art (1.4% and 1.2%)" (Sec. 5.4): the references, 27.2/1.4/1.2%, are u-HuBERT* with 452 h of extra unlabelled audio (Table 3, note 2), decoded without an external language model (u-HuBERT, Sec. 4.3) [[3]](#ref-3); the self-training rows, closest to AV-CPL's design, are set aside, where RAVEn reaches 23.1%.
- The 30-hour results (Table 4) are the column decoded with the language model trained on 433 hours of transcripts, so text of the 403 hours treated as unlabelled enters decoding<!--calc-->; with the language model trained on the 30 labelled hours the headline is 57.5%, not 56.7% (Table H2).
- The 10.5-point gain credited to audio-visual pseudo-labels (Sec. 5.4, Table 1) also changes training inputs: the video-only model sees no audio.

## What the field needs next

- M02: in-training against one offline round with the same recogniser, hours and no language model, at 30 and 433 labelled hours.
- M02: CTC-only against attention targets inside the same loop on the Large model, to price the CTC choice.
- M02: in-training self-labelling for silent-speech signals with no audio labeller (EMG, ultrasound); video-only labelling worked from a 60.6% seed, not from above 95% (Sec. 5.4).

## Questions for the authors

- How many runs stand behind each cell?
- Why do the 30-hour results use the language model trained on 433 hours of transcripts?

## Appendix: literature search

- Population: lip-reading and audio-visual recognition studies whose index text or title names lip reading, VSR, AVSR or audio-visual speech recognition, 1,048 unique studies without the target, plus u-HuBERT [[3]](#ref-3), which the target cites; dated against 2023-09 (arXiv v1): prior (before 2023-03-29) 538, [concurrent] 62, [later] 293, date unresolved 156.
- M02, topic in-training-pseudo-label-targets (topic table, appended). Inclusion rule: studies that train on text pseudo-labels for unlabelled video, labelled by how and when the labels are made (during training by the model or a teacher that tracks it; one offline round by an audio or separately fine-tuned recogniser; offline self-training of a lip reader on an unseen speaker); cluster or feature-regression targets, forced-alignment annotation, language-identity and translation labels, and citations without the design are excluded; versions merged by title. Counts: slot-filled 31 unique studies with a training-label value; population 1,048. Keyword matches in the main text of the 538 prior studies: pseudo-label 10, self-training 6, automatic or ASR-generated transcripts 15, in-training teacher 1; 22 unique studies. Design labels, prior: during training 0; one offline round 7, among them [[8]](#ref-8), [[7]](#ref-7) and [[2]](#ref-2); offline lip-reader adaptation 1 [[9]](#ref-9); excluded 14, among them the feature-regression teacher of [[5]](#ref-5); also excluded, the cited adaptive audio-visual teacher on labelled data [[6]](#ref-6), the closest excluded design, and AV-data2vec's EMA feature teacher. [Concurrent]: 15 matched studies, 4 with offline automatic labels, 0 during training, 11 excluded. Date unresolved: 17 matched, 0 during training. Known-item recall 1.0 (AV-HuBERT, RAVEn, Afouras et al., VATLM). Read: [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), [[3]](#ref-3), [[10]](#ref-10), [[4]](#ref-4).
- M03, one model for three inputs: no count; deciding prior u-HuBERT [[3]](#ref-3), cited by the target (Sec. 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2309.17395](https://doi.org/10.48550/arXiv.2309.17395). arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Target. [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
2. <a id="ref-2"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; best earlier LRS3 VSR at 433 labelled hours, offline self-training (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; one model for audio, visual and audio-visual input (M03). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [Later]; in-training pseudo-labels with attention targets, one model (M02, M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). Prior; momentum teacher for feature targets, excluded from the in-training design (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/self-supervised-audio-visual-speech-representations-learning-by-multimodal-self-distillation) [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
6. <a id="ref-6"></a>Ren, S., Du, Y., Lv, J., Han, G., He, S. “Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021. doi:[10.1109/CVPR46437.2021.01312](https://doi.org/10.1109/CVPR46437.2021.01312). Prior; adaptive audio-visual teacher on labelled data, closest excluded design (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading) [wiki: cvf-ren21-master-kd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ren21-master-kd/article.md) [wiki: cvpr21-ren](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr21-ren/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; one offline self-training round, also without pre-training (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; offline external-ASR transcripts (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
9. <a id="ref-9"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision – ECCV 2022*, 2022. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Prior; offline self-training of a lip reader on an unseen speaker (M02). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). [Later]; in-training CTC and attention pseudo-labels; Table 16 compares with the target. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)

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
- [`components/M02/in-training-pseudo-label-targets.csv`](../../components/M02/in-training-pseudo-label-targets.csv): M02 topic "in-training-pseudo-label-targets", every candidate paper with its decision (31 slot-filled, 1048 pattern match, usual design in 2, 4 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
