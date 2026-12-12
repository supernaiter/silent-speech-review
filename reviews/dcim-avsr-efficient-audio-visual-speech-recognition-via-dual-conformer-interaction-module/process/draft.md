# DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module

Xinyu Wang, Haotian Jiang, Haolin Huang, Yu Fang, Mengjie Xu, Qian Wang. ICASSP 2025, 2025. [DOI:10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272) · [arXiv:2409.00481](https://arxiv.org/abs/2409.00481)

## Verdict

On clean LRS3 audio-visual recognition with 818 public training hours, the paper's 1.62% WER (1.95% on LRS2) [[1]](#ref-1) is level with the best earlier result at that scale, AVEC's 1.8% (2.3%) [[2]](#ref-2): the 0.18-0.20-point gap<!--calc--> is half the ±0.4-point 95% interval reported for a 2.1% LRS3 audio-visual WER [[3]](#ref-3), and with a pretrained Whisper model the figure is now 0.56% [[4]](#ref-4). The changed fusion design is standard: 5 of 174 earlier AVSR decoders already exchanged information at several encoder depths (Appendix), and the closest, CMFE [[5]](#ref-5), had the audio-dominant layout with a shortened visual branch and fusion inside the audio Conformer, yet is not cited. The one new element, a bottleneck adapter in place of cross-attention, shows no separable effect in the paper's own matched swap (1.70% against 1.74% on LRS3, Table I). The three-stage training is standard (CMFE; MLCA-AVSR [[6]](#ref-6)). The efficiency claim rests on parameter count alone (53M against 61M), and the pre-training route runs 150 epochs against 80 for direct training<!--calc-->, the opposite of the stated saving.

## Against the field, component by component

### M06 Processing: multi-level adapter fusion with an audio-dominant layout

**Usual approach:** 169 of 174 earlier AVSR decoders fuse audio and video at one point (Appendix), as AVEC [[2]](#ref-2) and AV-HuBERT [[7]](#ref-7) do. Five exchange information at several depths: bottleneck tokens in AVATAR [[8]](#ref-8), cross-attention in CMFE [[5]](#ref-5), Hourglass-AVSR [[9]](#ref-9) and MLCA-AVSR [[6]](#ref-6), stacked joint layers in [[10]](#ref-10). The paper exchanges features through adapters at two points of each of five visual Conformer layers (Sec. II-A), adapted from a tracking adapter [[11]](#ref-11).

**State of the art:** [later] AVWhisper-LoRA (2025): 0.56% clean LRS3 WER with Whisper Large-V2 and 433 labelled hours [[4]](#ref-4). Without pretrained speech models at 818 hours, AVEC (2023) had 1.8% [[2]](#ref-2); the paper's 1.62% is inside the interval of it.

The "primary/auxiliary" layout presented as new (Sec. I) is CMFE's: it shortens the visual branch, spends the parameters on fusion at several layers, and inserts it between the self-attention and convolution blocks of the audio Conformer (Sec. II-C), where the paper places its adapters. Hourglass-AVSR, which the paper cites, adds cross-attention after each visual encoder layer (Sec. 2.4). Exchange through adapters is new: 0 of 174 earlier and 0 of 23 [concurrent] AVSR decoders use it (Appendix). The paper's controls do not show that it matters: inside AVEC, DCIM gives 2.15% / 1.70% and cross-attention 2.37% / 1.74% on LRS2 / LRS3 (Table I); one-way variants reach 1.70% and 1.73% on LRS3 against 1.62% (Table II); every LRS3 difference among these rows is below 0.4 points<!--calc-->. Verdict: standard.

### M03 Training: unimodal pre-training before audio-visual fine-tuning

**Usual approach:** CMFE fine-tunes the fusion model after pre-training audio-only and video-only branches (Sec. II-A) [[5]](#ref-5); MLCA-AVSR initialises both encoders "using well-trained ASR and VSR models" (Sec. 3.2) [[6]](#ref-6). The paper does the same (Sec. II-D).

**State of the art:** [later] AVWhisper-LoRA (2025) starts from Whisper, pretrained on far more audio than any LRS corpus [[4]](#ref-4).

Pre-training gains 0.06 points on LRS3 (1.68% to 1.62%, Table I)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 and LRS3 voiced speech; LRW for visual front-end pre-training (818 h) | LRS2/LRS3 lineage | – | standard |
| M02 Training-only supervision | Text labels; Inter-CTC on adapter outputs of even DCIM layers | Final-output loss; Inter-CTC as in AVEC and MLCA-AVSR | – | standard |
| M03 Training and adaptation | ASR and VSR pre-training, then audio-visual fine-tuning (20 epochs); no seeds | Fused model initialised from trained unimodal recognisers, as in CMFE and MLCA-AVSR | – | standard |
| M04 Use-time action | Overt speech; clean and white-noise audio at -5 to 20 dB | Overt speech, offline | – | standard |
| M05 Sensors | 96x96 grayscale mouth crop; Mel-spectrogram audio | Mouth crop and filterbank audio | – | standard |
| M06 Processing and decoding | Five-layer visual Conformer exchanging with the audio branch through bottleneck adapters at self-attention and convolution positions; 53M parameters | One fusion stage, prior n=174 (169) (169) | [[4]](#ref-4) (2025): LRS3 AV 0.56%, Whisper-based; at 818 h without pretrained speech models [[2]](#ref-2): 1.8% | standard |
| M07 Lexicon and LM | GPT-small LM trained on LibriSpeech, fine-tuned on LRS2/LRS3 | External LM as in AVEC | – | standard |
| M08 Output | Text, 256-token vocabulary | Text output | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test transcripts | Corpus references | – | standard |
| M12 Evaluation | One WER per row, no seeds or intervals; white noise vs own audio-only model | One WER per system | – | standard |
| M13 Device and cost | Parameter counts only (22M, 29M, 53M) | Parameters or FLOPs | – | standard |

## Where the claims outrun the evidence

- "a 13% relative reduction in Word Error Rate" (Sec. I) is 16% on LRS2 and 11% on LRS3 against AVEC<!--calc-->, but no row of Tables I-II has seeds, repeats or an interval (Secs. III-IV); against a ±0.4-point interval [[3]](#ref-3), neither this lead nor the claim that cross-attention brings no significant improvement "compared to the DICM" (Sec. IV-A) is shown. The comparison row changed between versions: "+SLCA" at 2.35% / 1.78% in v1, "+CA" at 2.37% / 1.74% later, unexplained.
- "comparable WER with only 53M parameters" to AV-HuBERT's 1.4% (Sec. IV-A): 1.62% is 16% higher<!--calc-->, and AV-HuBERT used 433 labelled hours plus self-supervised pre-training [[7]](#ref-7), as the authors concede ("a slight gap in performance", Sec. IV-A).
- "far fewer parameters and computational resources" (§IV-A): only parameters are given; computation and time are not measured. "significantly reduces training costs" (§III-B) contradicts the schedules: 100 ASR, 30 VSR and 20 audio-visual epochs against 80 direct.
- "great robustness" (Sec. V) rests on white noise against the paper's own audio-only model (Fig. 3); AVEC is not tested under noise (Sec. IV-B).

## What the field needs next

- M06: adapter exchange against CMFE-style cross-attention in an audio-dominant encoder, at equal parameters, with several seeds and bootstrap intervals.
- M13: FLOPs, real-time factor and total training GPU-hours including pre-training.
- M12: noisy-condition results for AVEC under the same protocol.

## Questions for the authors

- How many runs stand behind each row of Tables I and II, and what is the spread across seeds?
- Why does the comparison row change from "+SLCA" (2.35% / 1.78%) in v1 to "+CA" (2.37% / 1.74%)?
- How does DCIM-AVSR differ from CMFE [[5]](#ref-5)?
- What are the FLOPs and total training compute of the pre-training route against direct training?

## Appendix: literature search

**M06 avsr-multi-level-fusion-with-cross-level-memory.** Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text); surveys, datasets without a decoder, perception studies, enhancement or separation without recognition, synthesis and keyword spotting removed; versions merged by real title; target excluded; two AVSR decoders the target cites (LP Conformer, RAVEn) added; dated against 2024-08 (arXiv v1, 31 Aug 2024): prior before 2024-02, [concurrent] 2024-02 to 2025-02, [later] after, year-only 2024 or 2025 date unresolved. Each study is labelled multi-level cross-modal fusion when the streams exchange information at two or more encoder depths, otherwise one fusion stage; decision or score fusion and related-work mentions do not count. Counts: 7,345 slot-filled unique studies, 349 unique keyword matches naming AVSR; population 275 unique (prior 174, [concurrent] 23, [later] 66, date unresolved 12). Usual design: one fusion stage, 169 of 174 prior (pattern match, labels read at the matching passage). Multi-level fusion: prior 5 (arxiv-1810.03414, arxiv-2206.07684, arxiv-2308.08488, arxiv-2312.08850, arxiv-2401.03424), [concurrent] 1 (arxiv-2406.10082), [later] 2. Shortened visual branch with fusion inside the audio Conformer: prior 1 (CMFE). Adapter-based exchange: main-text keyword search over 5,944 source texts, 17 matches, 8 in the population; 0 prior and 0 [concurrent] exchange audio and visual features through adapters. Papers read: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall: 0.75 (6 of the 8 AVSR decoders the target cites; the 2 missed were added).

**M03 unimodal pre-training.** No separate tally; the deciding priors are the two multi-level fusion systems above, read at their training sections.

## References

Numbered by first citation. BibTeX in the same order and keys: [dcim-avsr-efficient-audio-visual-speech-recognition-via-dual-conformer-interaction-module.bib](dcim-avsr-efficient-audio-visual-speech-recognition-via-dual-conformer-interaction-module.bib).

1. <a id="ref-1"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272). arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). Target; arXiv v1 31 Aug 2024, v5 8 Jan 2025. [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
2. <a id="ref-2"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2258-2267. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; the target's baseline, 2.3% LRS2 and 1.8% LRS3 at 818 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md)
3. <a id="ref-3"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). [concurrent]; 95% bootstrap confidence intervals on LRS3 audio-visual WER at 818 h. [concurrent] [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
4. <a id="ref-4"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech 2025*, 2025, 4938-4942. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). [later]; AVWhisper-LoRA, 0.56% clean LRS3 audio-visual WER. [later] [wiki: isca-yang25e-visadaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e-visadaptive/article.md) [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
5. <a id="ref-5"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Wang, H., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Prior; CMFE, audio-dominant fusion encoder; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-audio-visual-speech-recognition-by-lip-subword-correlation-based-visual-pre-training-and-c) [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
6. <a id="ref-6"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion Based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2024)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention at several encoder layers with Inter-CTC. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior; 1.4% clean LRS3 audio-visual WER with 433 labelled hours and self-supervised pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md)
8. <a id="ref-8"></a>Gabeur, V., Seo, P. H., Nagrani, A., Sun, C., Alahari, K., Schmid, C. “AVATAR: Unconstrained Audiovisual Speech Recognition.” *Interspeech 2022*, 2022, 2818-2822. doi:[10.21437/Interspeech.2022-776](https://doi.org/10.21437/Interspeech.2022-776). arXiv:[2206.07684](https://arxiv.org/abs/2206.07684). Prior; bottleneck-token fusion over several encoder layers, full-frame video. [wiki: arxiv-2206.07684](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2206.07684/article.md)
9. <a id="ref-9"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-Based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2024)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Prior; cross-attention after each visual encoder layer. [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
10. <a id="ref-10"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Prior; stacked joint layers across modality depths. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
11. <a id="ref-11"></a>Cao, B., Guo, J., Zhu, P., Hu, Q. “Bi-directional Adapter for Multimodal Tracking.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2024, 38(2), 927-935. doi:[10.1609/aaai.v38i2.27852](https://doi.org/10.1609/aaai.v38i2.27852). Prior; RGB-thermal tracking adapter the target adapts (its ref. 27).
