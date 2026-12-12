# DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module

Xinyu Wang, Haotian Jiang, Haolin Huang, Yu Fang, Mengjie Xu, Qian Wang. ICASSP 2025, 2025. [DOI:10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272) · [arXiv:2409.00481](https://arxiv.org/abs/2409.00481)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 and LRS3 voiced speech; LRW for visual front-end pre-training (818 h) | LRS2/LRS3 lineage |  | ● Standard |
| M02 Teacher signal | Text labels; Inter-CTC on adapter outputs of even DCIM layers | Final-output loss; Inter-CTC as in AVEC and MLCA-AVSR |  | ● Standard |
| M03 Train / calibrate | ASR and VSR pre-training, then audio-visual fine-tuning (20 epochs); no seeds | LRS lineage: LRW front-end only; MISP lineage: both branches from trained recognisers |  | ● Standard (Gain 0.06 points on LRS3 (Table I)) |
| M04 Use-time act | Overt speech; clean and white-noise audio at -5 to 20 dB | Overt speech, offline |  | ● Standard |
| M05 Sensing | 96x96 grayscale mouth crop; Mel-spectrogram audio | Mouth crop and filterbank audio |  | ● Standard |
| M06 Decoding | Five-layer visual Conformer exchanging with the audio branch through bottleneck adapters at self-attention and convolution positions; 53M parameters | One fusion stage | 168 of 174 | ● Standard (Layout as in CMFE; adapter operator new, its only swap changes operator and depth together) |
| M07 Runtime aids | GPT-small LM trained on LibriSpeech, fine-tuned on LRS2/LRS3 | External LM as in AVEC |  | ● Standard |
| M08 Output | Text, 256-token vocabulary | Text output |  | ● Standard |
| M09 Confirmation | Offline | Offline |  | – Not applicable |
| M10 Correction | Offline | Offline |  | – Not applicable |
| M11 Eval reference | LRS2/LRS3 test transcripts | Corpus references |  | ● Standard |
| M12 Evaluation | One WER per row, no seeds or intervals; white noise vs own audio-only model | One WER per system |  | ● Standard (Leads of 0.2-0.36 points with no repeated runs or paired test) |
| M13 Hardware & limits | Parameter counts only (22M, 29M, 53M) | Parameters or FLOPs |  | ● Standard (No FLOPs, latency or training time) |

</details>

## Verdict

On clean LRS3 with 818 public training hours, the paper's 1.62% (1.95% on LRS2) [[1]](#ref-1) is the lowest audio-visual WER reported at that scale, 0.18-0.20 points under AVEC's 1.8% and 0.36 under its 2.3% on LRS2<!--calc--> [[2]](#ref-2), from one run per row with no paired test; an audio-only model trained on the same 818 hours already had 1.5% on LRS3 [[3]](#ref-3), and the best clean LRS3 audio-visual figure is now 0.56% [[4]](#ref-4). No component earns credit for that lead. The fusion design is standard: at least 6 of 174 earlier AVSR decoders exchanged information at several encoder depths (Appendix), and CMFE [[5]](#ref-5) already had the audio-dominant layout with a shortened visual branch, yet is not cited. The one new element, a bottleneck adapter in place of cross-attention, is tested only against single-level cross-attention inside AVEC (the target's ref. 25), a swap that changes operator and depth together and gives 1.70% against 1.74% on LRS3 (Table I). The three-stage training is standard in the MISP line (CMFE; MLCA-AVSR [[6]](#ref-6)), and the efficiency claim rests on parameter count alone (53M against 61M), with the training-cost saving not measured.

## Against the field, component by component

### M06 Processing: multi-level adapter fusion with an audio-dominant layout

**Usual approach:** 168 of 174 earlier AVSR decoders fuse audio and video at one point (Appendix), as AVEC [[2]](#ref-2) and AV-HuBERT [[7]](#ref-7) do. At least six exchange information at several depths: bottleneck tokens in AVATAR [[8]](#ref-8), cross-attention in GILA [[9]](#ref-9), CMFE [[5]](#ref-5), Hourglass-AVSR [[10]](#ref-10) and MLCA-AVSR [[6]](#ref-6), stacked joint layers in [[11]](#ref-11). The paper adds adapters at two points of each of five visual Conformer layers (Sec. II-A), from a tracking adapter [[12]](#ref-12).

**State of the art:** [later] AVWhisper-LoRA (2025): 0.56% clean LRS3 WER with Whisper Large-V2 and an AV-HuBERT Large visual encoder (433 labelled hours), against 0.54% for its own audio-only model [[4]](#ref-4). At 818 hours without pretrained speech models, AVEC (2023) had 1.8% [[2]](#ref-2).

The "primary/auxiliary" layout presented as new (Sec. I) is CMFE's: it shortens the visual branch and fuses at several layers of the audio Conformer (Sec. II-C), testing cross-attention between the self-attention and convolution blocks as one of two insertion points; the paper adds adapters at both of those positions. Exchange through adapters is new: 0 of 174 earlier and 0 of 23 [concurrent] AVSR decoders use it (Appendix). The paper does not isolate it: its control inside AVEC is single-level cross-attention, so DCIM (2.15% / 1.70% on LRS2 / LRS3) and cross-attention (2.37% / 1.74%) differ in depth as well as operator (Table I); the one-way variants reach 1.70% and 1.73% on LRS3 (Table II). Verdict: standard.

### M03 Training: unimodal pre-training before audio-visual fine-tuning

**Usual approach:** LRS-trained systems pre-train only the visual front-end on LRW [[13]](#ref-13); the MISP line initialises both branches from trained recognisers: CMFE (Sec. II-A) [[5]](#ref-5) and MLCA-AVSR, "using well-trained ASR and VSR models" (Sec. 3.2) [[6]](#ref-6). The paper follows the MISP line (Sec. II-D).

**State of the art:** [later] AVWhisper-LoRA (2025) starts from pretrained Whisper [[4]](#ref-4).

Pre-training gains 0.06 points on LRS3 (Table I)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 and LRS3 voiced speech; LRW for visual front-end pre-training (818 h) | LRS2/LRS3 lineage | – | standard |
| M02 Training-only supervision | Text labels; Inter-CTC on adapter outputs of even DCIM layers | Final-output loss; Inter-CTC as in AVEC and MLCA-AVSR | – | standard |
| M03 Training and adaptation | ASR and VSR pre-training, then audio-visual fine-tuning (20 epochs); no seeds | LRS lineage: LRW front-end only; MISP lineage: both branches from trained recognisers | – | standard |
| M04 Use-time action | Overt speech; clean and white-noise audio at -5 to 20 dB | Overt speech, offline | – | standard |
| M05 Sensors | 96x96 grayscale mouth crop; Mel-spectrogram audio | Mouth crop and filterbank audio | – | standard |
| M06 Processing and decoding | Five-layer visual Conformer exchanging with the audio branch through bottleneck adapters at self-attention and convolution positions; 53M parameters | One fusion stage (168) | [[4]](#ref-4) (2025): LRS3 AV 0.56%, Whisper-based; at 818 h without pretrained speech models [[2]](#ref-2): 1.8% | standard |
| M07 Lexicon and LM | GPT-small LM trained on LibriSpeech, fine-tuned on LRS2/LRS3 | External LM as in AVEC | – | standard |
| M08 Output | Text, 256-token vocabulary | Text output | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test transcripts | Corpus references | – | standard |
| M12 Evaluation | One WER per row, no seeds or intervals; white noise vs own audio-only model | One WER per system | – | standard |
| M13 Device and cost | Parameter counts only (22M, 29M, 53M) | Parameters or FLOPs | – | standard |

## Where the claims outrun the evidence

- "a 13% relative reduction in Word Error Rate" (Sec. I) is 16% on LRS2 and 11% on LRS3 against AVEC<!--calc-->; v1 stated 11% WER and 13% parameters, v5 13% and 14% on unchanged tables, and 61M to 53M is 13%<!--calc-->. No row of Tables I-II has seeds, repeats or a paired test (§III-IV), so neither this lead nor the claim that cross-attention brings no significant improvement "compared to the DICM" (§IV-A) is shown.
- "comparable WER with only 53M parameters" to AV-HuBERT's 1.4% (§IV-A): 1.62% is 16% higher<!--calc-->, and AV-HuBERT used 433 labelled hours plus self-supervised pre-training [[7]](#ref-7), as the authors concede ("a slight gap in performance", §IV-A).
- "far fewer parameters and computational resources" (§IV-A): only parameters are given. "significantly reduces training costs" (§III-B) is not measured: the route sums 100 ASR epochs (22M), 30 VSR epochs (29M) and 20 audio-visual epochs (53M) against 80 direct epochs (53M), with no GPU-hours or wall-clock time.
- "great robustness" (§V) rests on white noise against the paper's own audio-only model (Fig. 3); AVEC is not tested under noise (§IV-B).

## What the field needs next

- M06: adapter exchange against multi-layer cross-attention in an audio-dominant encoder, at equal depth and parameters, with several seeds and paired tests.
- M13: FLOPs, real-time factor and total training GPU-hours including pre-training.
- M12: an audio-only baseline on the same 818 hours, and AVEC under the same noise.

## Questions for the authors

- How many runs stand behind each row of Tables I and II, and what is the spread across seeds?
- Why did the "+CA" values change between v1 and v5, and why was DCIM not compared with multi-layer cross-attention?
- How does DCIM-AVSR differ from CMFE [[5]](#ref-5)?
- What is the measured training compute of the pre-training route against direct training?

## Appendix: literature search

**M06 avsr-multi-level-fusion-with-cross-level-memory.** Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text); surveys, datasets without a decoder, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by real title; target excluded; two AVSR decoders the target cites (LP Conformer, RAVEn) added; dated against 2024-08 (arXiv v1, 31 Aug 2024): prior before 2024-02, [concurrent] 2024-02 to 2025-02, [later] after, year-only 2024 or 2025 date unresolved. Each study is labelled multi-level cross-modal fusion when the streams exchange information at two or more encoder depths, otherwise one fusion stage; decision or score fusion and related-work mentions do not count. Labels were checked at keyword passages and three were corrected on reading (AVATAR, GILA, Hourglass-AVSR), so the multi-level count is a lower bound. Counts: 7,345 slot-filled unique studies, 349 unique keyword matches naming AVSR; population 275 unique (prior 174, [concurrent] 23, [later] 66, date unresolved 12). Usual design: one fusion stage, 168 of 174 prior (pattern match). Multi-level fusion: prior 6 (arxiv-1810.03414, arxiv-2206.07684, arxiv-2305.09212, arxiv-2308.08488, arxiv-2312.08850, arxiv-2401.03424), [concurrent] 1 (arxiv-2406.10082), [later] 2. Shortened visual branch with fusion in the audio Conformer: prior 1 (CMFE). Adapter-based exchange: main-text keyword search over 5,944 source texts, 17 matches, 8 in the population; 0 prior and 0 [concurrent] exchange audio and visual features through adapters. Papers read: [[5]](#ref-5), [[6]](#ref-6), [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: 0.818 (9 of the 11 AVSR decoders the target cites; the 2 missed were added).

**M03 unimodal pre-training.** No tally was made; the deciding priors are CMFE, MLCA-AVSR and [[13]](#ref-13), read at their training sections.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272). arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). Target; arXiv v1 31 Aug 2024, v5 8 Jan 2025. [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
2. <a id="ref-2"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; the target's baseline, 2.3% LRS2 and 1.8% LRS3 at 818 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; audio-only 1.5% LRS3 at 818 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech 2025*, 2025, 4938-4942. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). AVWhisper-LoRA, 0.56% clean LRS3 audio-visual WER. [later] [wiki: isca-yang25e-visadaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e-visadaptive/article.md) [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
5. <a id="ref-5"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Wang, H., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; CMFE, audio-dominant fusion encoder; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-audio-visual-speech-recognition-by-lip-subword-correlation-based-visual-pre-training-and-c) [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
6. <a id="ref-6"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion Based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2024)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention at several encoder layers with Inter-CTC. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; 1.4% clean LRS3 audio-visual WER with 433 labelled hours and self-supervised pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md)
8. <a id="ref-8"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech 2022*, 2022, 2818-2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; bottleneck-token fusion over several encoder layers, full-frame video. [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md)
9. <a id="ref-9"></a>Hu, Y., Li, R., Chen, C., Zou, H., Zhu, Q., Chng, E. S. “Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition.” *Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI)*, 2023, 5076-5084. doi:[10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564). arXiv:[2305.09212](https://arxiv.org/abs/2305.09212). Prior; GILA, cross-attention in three stacked interaction layers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition) [wiki: arxiv-2305.09212](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.09212/article.md)
10. <a id="ref-10"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-Based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2024)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Prior; cross-attention after each visual encoder layer. [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
11. <a id="ref-11"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Prior; stacked joint layers across modality depths. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
12. <a id="ref-12"></a>Cao, B., Guo, J., Zhu, P., Hu, Q. “Bi-directional Adapter for Multimodal Tracking.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(2), 927-935. doi:[10.1609/aaai.v38i2.27852](https://doi.org/10.1609/aaai.v38i2.27852). Prior; RGB-thermal tracking adapter the target adapts (its ref. 27).
13. <a id="ref-13"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2021)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; random initialisation except the visual front-end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)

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
- [`components/M06/avsr-multi-level-fusion-with-cross-level-memory.csv`](../../components/M06/avsr-multi-level-fusion-with-cross-level-memory.csv): M06 topic "avsr-multi-level-fusion-with-cross-level-memory", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 228, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/) (2025). New best LRS2 lip reading without extra video (30.2% vs 33.6% WER), level with concurrent SyncVSR; its alignment loss repeats a 2021 design, and its 0.5-point edge over SyncVSR is within run spread.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
