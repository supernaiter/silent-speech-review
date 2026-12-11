# DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss

Anany Verma, Ashmit Bhatia, Harsh Parmar, Gaurav Kumar Singh, Shyam. International Journal for Research in Applied Science & Engineering Technology 14(2), 730-740, 2026. [doi:10.22214/ijraset.2026.77475](https://doi.org/10.22214/ijraset.2026.77475)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000, LRS2, LRS3 broadcast video; GRID named | Broadcast word and sentence corpora |  | ● Standard |
| M02 Teacher signal | Corpus word labels and transcripts | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised; LRW pre-training for sentence level | Supervised training on the benchmark's training set |  | ● Standard (Recipe matches SwinLip Sec. 4.3 apart from learning rates.) |
| M04 Use-time act | Voiced speech video | Voiced speech video |  | ● Standard |
| M05 Sensing | 96x96 grayscale mouth crop, 88x88 random crop | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Swin encoder with 1D convolutional attention; DC-TCN, Bi-GRU, Conformer back ends | 3D convolution + ResNet trunk, of 73 earlier LRW / LRW-1000 decoders | 48 of 73 | ● Standard (SwinLip's design; title's CNN-RNN-LSTM with CTC is not the trained system; no result.) |
| M07 Runtime aids | External language model at sentence level; search not stated | Beam search, often with a language model |  | ● Standard |
| M08 Output | Word classes; characters at sentence level | Words or characters |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Corpus labels as reference | Corpus labels |  | ● Standard |
| M12 Evaluation | No result reported for any dataset | Top-1 on LRW / LRW-1000 test sets beside a named baseline |  | ✕ Not reported (Abstract claims state-of-the-art performance; no value, table or run count.) |
| M13 Hardware & limits | Efficiency and latency claimed without values | FLOPs, parameters and latency reported |  | ✕ Not reported (Sec. VI claims fewer FLOPs and less lag; no figures.) |

</details>

## Verdict

DeepLip reports no accuracy, error rate, FLOPs or latency value for any dataset, so its claim to outperform the state of the art on LRW and LRW-1000 [[1]](#ref-1) has no number behind it, at publication or today, while the best earlier LRW-1000 result, 60.72% with word boundaries [[2]](#ref-2), still stands, as does 92.8% on LRW [[3]](#ref-3), and the encoder the paper describes had already been reported at 90.67% on LRW without and 59.41% on LRW-1000 with word boundaries [[4]](#ref-4). The recognition network (M06) is standard: its Swin Transformer encoder with a 1D convolutional attention module and its DC-TCN, Bi-GRU and Conformer back ends are SwinLip's design, one of 2 Swin-type front ends among 73 earlier LRW and LRW-1000 decoders (Appendix); the training recipe repeats SwinLip's except three learning rates, the ablations follow SwinLip's with every accuracy, FLOPs and latency value removed (§V-VI), and SwinLip is not cited. The title's CNN-RNN-LSTM trained with CTC is not the system the paper trains: no back end is an LSTM, word-level models use cross-entropy, CTC appears only as a statement in §IV with no sentence-level loss given, and the System Architecture figure shows a Multi-SVM classifier (p. 734). Evaluation (M12) and cost (M13) are not reported, so the main claim of the Abstract is unsupported.

## Against the field, component by component

### M06 Processing and decoding: visual encoder and back end

**Usual approach:** of 73 earlier word-level visual or audio-visual decoders evaluated on LRW or LRW-1000, 48 use a 3D convolution stem with a ResNet trunk (Appendix), typically followed by a TCN or DC-TCN back end [[5]](#ref-5) [[3]](#ref-3). The title promises CNN, RNN and LSTM layers with CTC; Sec. IV describes a Swin Transformer whose fourth stage becomes a 1D Convolutional Attention Module.

**State of the art:** on LRW-1000, InfoSyncNet's 60.72% top-1 with word boundaries, visual input only (2025, prior) [[2]](#ref-2), unsurpassed in the Appendix population; on LRW with word boundaries, 92.8% for a self-distilled single model trained on video only (2022) [[3]](#ref-3) and 95.0% when audio tokens supervise training (2024) [[6]](#ref-6).

Swin-type front ends occur in 2 of the 73 earlier decoders, SwinLip (December 2024) [[4]](#ref-4) and ST3D (April 2025) [[7]](#ref-7) (Appendix). Each element of the Swin encoder in Sec. IV and each ablation of Sec. VI is SwinLip's: the (3, 5, 5) stride-one kernel, the attention-module tests, the streaming model without MHSA, layer against batch normalisation and the six comparison backbones [[4]](#ref-4). DeepLip even reverses one result: it says relocating the attention module hurt more than removing it (p. 738), where SwinLip measured 89.94% relocated against 89.38% removed (Table 6) [[4]](#ref-4). Verdict: standard; the encoder is a prior design with no measured gain attributed to it.

### M12 Evaluation: a performance claim without a reported result

**Usual approach:** word-level lip readers report test-set top-1 on LRW and LRW-1000 beside a named baseline, as SwinLip does against ResNet-18 (59.41% against 55.16% on LRW-1000) [[4]](#ref-4).

**State of the art:** as for M06 (2025, 2022) [[2]](#ref-2) [[3]](#ref-3).

The Abstract says DeepLip "outperforms the current state-of-the-art", but the paper has no results table, test-set value, baseline value or run count. GRID is listed among five datasets (Sec. V.A) with no training setting or result anywhere. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000, LRS2, LRS3 broadcast video; GRID named | Broadcast word and sentence corpora | – | standard |
| M02 Training-only supervision | Corpus word labels and transcripts | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised; LRW pre-training for sentence level | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech video | – | standard |
| M05 Sensors | 96x96 grayscale mouth crop, 88x88 random crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Swin encoder with 1D convolutional attention; DC-TCN, Bi-GRU, Conformer back ends | 3D convolution + ResNet trunk, of 73 earlier LRW / LRW-1000 decoders (48) | 60.72% LRW-1000; 92.8% LRW single model; both word boundaries, video-only (2025; 2022) [[2]](#ref-2) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | External language model at sentence level; search not stated | Beam search, often with a language model | – | standard |
| M08 Output | Word classes; characters at sentence level | Words or characters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus labels as reference | Corpus labels | – | standard |
| M12 Evaluation | No result reported for any dataset | Top-1 on LRW / LRW-1000 test sets beside a named baseline | 60.72% LRW-1000; 92.8% LRW single model; both word boundaries, video-only (2025; 2022) [[2]](#ref-2) [[3]](#ref-3) | not reported |
| M13 Device and cost | Efficiency and latency claimed without values | FLOPs, parameters and latency reported | – | not reported |

## Where the claims outrun the evidence

- **Efficiency without numbers.** Fewer FLOPs and "a lot more lag" come with no value or device (p. 738).
- **Visual-only and audio-visual at once.** Sec. VI states the experiments excluded "any configurations that included additional auditory inputs", then reports that "in the audio-visual mode, it got even better" (p. 738); the first sentence misrenders SwinLip's exclusion of comparison studies that used audio (SwinLip Sec. 5) [[4]](#ref-4).
- **Title against method.** RNNs extract spatial features in Sec. I (p. 730); word-level models use cross-entropy, not CTC (p. 737); the System Architecture figure classifies lip shape features with a Multi-SVM into WATER, GAMES and FOOD (p. 734).
- **Uncredited source.** Sec. IV-VI track SwinLip [[4]](#ref-4), absent from the 32 references; the overview figure (p. 735) reproduces SwinLip's encoder diagram, and the "Table 1" of p. 733 is missing. The recipe keeps SwinLip's epochs, batch sizes and schedules and changes three learning rates: 3e-7 for 2e-7, a word-level peak of 4e-4 for 3e-4, and a sentence-level peak of 1e-4 for 1e-3 (p. 737).

## What the field needs next

- M12: test-set top-1 on LRW and LRW-1000 with the word-boundary condition stated, beside SwinLip's 59.41% and InfoSyncNet's 60.72%.
- M06: if the network of the title exists, a matched comparison with the Swin encoder on the same back end.
- M13: FLOPs, parameters and latency on a stated device.

## Questions for the authors

- Which model produced the claimed results: the network of the title, the Swin encoder, or the Multi-SVM pipeline?
- What did each configuration score on LRW, LRW-1000, LRS2, LRS3 and GRID, on which test sets and over how many runs?
- Was SwinLip's code or checkpoint used, and why is SwinLip not cited?

## Appendix: literature search

- **M06 word-lipreading-window-attention-visual-encoder.** Inclusion rule: word-level lip-reading decoders reporting top-1 accuracy on English LRW or Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; sentence-level systems that use LRW only for pre-training, keyword spotting, synthesis, enhancement, other-language corpora, datasets without a decoder and surveys are excluded; dated against the target's first public date (DOI registered 2026-02-17): prior before 2025-08-17, [concurrent] to 2026-08-17. Keyword matches: 249 unique studies (slot-filled 7,345), plus one prior decoder without a record, every one decided. Population: 73 prior decoders (64 with source text); front end, per-study labels: 3D convolution and a ResNet trunk 48 (keyword matches on the named front end), other CNN or other front ends 14, CNN front end described by the citing paper 7, transformer front end without windowed attention 2, windowed (Swin-type) attention 2 (SwinLip, ST3D). Search over the source text of every record for "swin" or "shifted window": 71 records; Swin-type lip-reading decoders before the cutoff are only SwinLip and ST3D; a Swin lip-to-speech synthesiser (February 2024) is excluded; Dual-Stream Former, CMTD, NestLipGNN and JMSC are [concurrent]. Target references: 32, of which 4 are LRW word-level decoders, all prior and included; none is a Swin Transformer lip reader. Read at the matching passage: [[4]](#ref-4), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Known-item recall: 1.0 (4 of 4 LRW decoders cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Verma, A., Bhatia, A., Parmar, H., Singh, G. K., Shyam “DeepLip: A Hybrid CNN-RNN-LSTM Framework for End-to-End Visual Speech Recognition using CTC Loss.” *International Journal for Research in Applied Science & Engineering Technology (IJRASET)*, 2026, 14(2), 730-740. doi:[10.22214/ijraset.2026.77475](https://doi.org/10.22214/ijraset.2026.77475). Target. Volume 14 Issue II, February 2026. [wiki: ijraset-77475-deeplip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijraset-77475-deeplip/article.md)
2. <a id="ref-2"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Prior; best LRW-1000 result with word boundaries before the target and today. [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; ResNet-18 front end with DC-TCN back end; best earlier LRW single model with video-only training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
4. <a id="ref-4"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Prior; SSRN preprint 14 December 2024 (doi:10.2139/ssrn.5055344), arXiv v1 7 May 2025. The encoder, back ends, training recipe and ablations that the target describes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
5. <a id="ref-5"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Prior; 3D convolution and ResNet-18 front end with a temporal convolutional back end; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best LRW result with word boundaries when audio tokens supervise training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
7. <a id="ref-7"></a>Zhang, X., Hu, Y., Liu, X., Gu, Y., Li, T., Yin, J., et al. “A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model.” *Sensors*, 2025, 25(8), 2366. doi:[10.3390/s25082366](https://doi.org/10.3390/s25082366). Prior; Swin Transformer with 3D convolution for word-level lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model) [wiki: doi-10.3390-s25082366](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082366/article.md) [wiki: mdpi-s25082366_ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-s25082366_ptm/article.md) [wiki: pmc-12031098-ptmst3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-ptmst3d/article.md) [wiki: pmc-12031098-st3d-ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-st3d-ptm/article.md)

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
- [`components/M06/word-lipreading-window-attention-visual-encoder.csv`](../../components/M06/word-lipreading-window-attention-visual-encoder.csv): M06 topic "word-lipreading-window-attention-visual-encoder", every candidate paper with its decision (7345 slot-filled, 249 pattern match, usual design in 41, 6 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
