# Towards Practical Lipreading with Distilled and Efficient Models

Pingchuan Ma, Brais Martinez, Stavros Petridis, Maja Pantic. ICASSP 2021. [doi:10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063) · [arXiv:2007.06504](https://arxiv.org/abs/2007.06504)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000 video | Inherited LRW lineage |  | ● Standard (Inherited.) |
| M02 Teacher signal | Self-distillation; KD for small students | No distillation, prior n=156 | 154 of 156 | ▲ Ahead (0 prior; 2 datasets, no seeds.) |
| M03 Train / calibrate | MS-TCN recipe, AdamW, mixup | Inherited [@martinez2020tcn] |  | ● Standard (Inherited.) |
| M04 Use-time act | Overt speech, audio unused | Inherited LRW lineage |  | ● Standard (Inherited.) |
| M05 Sensing | Grayscale 88x88 mouth crop | Inherited LRW lineage |  | ● Standard (Inherited.) |
| M06 Decoding | ShuffleNet v2 + separable TCN | Full-size front end, prior n=156 | 154 of 156 | ● Standard (2 prior mobile designs.) |
| M07 Runtime aids | None (closed softmax) | Inherited LRW lineage |  | ● Standard (No language model.) |
| M08 Output | One word class | Inherited LRW lineage |  | ● Standard (Inherited.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW, LRW-1000 labels | Inherited LRW lineage |  | ● Standard (Splits as distributed.) |
| M12 Evaluation | Top-1, single runs | Single LRW value, prior n=29 | 29 of 29 | ● Standard (No seeds or spread.) |
| M13 Hardware & limits | FLOPs and parameters; no latency | No FLOPs, prior n=156; parameters in 25 (mentions) | 153 of 156 | ● Standard (No device timing.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training targets (M02), network (M06) and cost budget (M13). Self-distillation is ahead: none of the 156 prior lip-reading decoders uses it (Appendix), and all students beat the original teacher on LRW and LRW-1000 (Tables 1-2), in single runs and, on LRW-1000, by about the gap between two teacher runs. The efficient network is standard: depthwise-separable lip readers predate it [[2]](#ref-2), [[3]](#ref-3), and its separable head is tested differently on each dataset. The cost budget is standard: FLOPs and parameters, no device timing. That intermediate teachers beat the best model (§1, §4) has no reported number. Today it trails work without word boundaries or outside data by 2.5 points on LRW [[4]](#ref-4) (inference).

## Against the field, component by component

### M02 Training targets: self-distillation in generations

**Usual approach:** no distillation in 154 of 156 prior lip readers; the two that distil use a speech-recognizer teacher [[5]](#ref-5), [[6]](#ref-6) (pattern match, Appendix), as does an audio-visual student outside the ledger [[7]](#ref-7).

**State of the art:** in 2020, the paper's 87.9% on LRW (Table 1) and 45.3% on LRW-1000 (Table 2); [concurrent] DC-TCN reached 88.4% on LRW without distillation [[8]](#ref-8). Today, [later] (2022) self-distillation with word boundaries reaches 92.8% single and 93.4% ensemble from a 92.1% teacher [[4]](#ref-4).

It comes from image classification [[9]](#ref-9) and two works the authors credit (§1, §2). In lip reading it has no prior or [concurrent] use, 0 of 156 and 0 of 22, and no hit in 3,897 wiki studies of any signal before 2020-01 (Appendix); the nearest [concurrent] design distils between video branches [[10]](#ref-10). The direction repeats on two datasets: +2.6 points on LRW (85.3 to 87.9, 18% fewer errors) and +2.1 on LRW-1000 against the retrained teacher (43.2 to 45.3), about the 1.8-point gap between that teacher and the cited run of the same network (inference). That [later] gain of 0.6 to 0.7 points [[4]](#ref-4), attributed "probably" to a much better teacher, suggests smaller gains on stronger baselines. Verdict: ahead.

### M06 Network: lightweight front end and depthwise-separable TCN

**Usual approach:** a full-size 3D-conv + ResNet front end; a depthwise-separable or mobile backbone in 2 of 156 prior decoders [[2]](#ref-2), [[3]](#ref-3), cited by the authors (§1), a separable temporal back end in 0 (pattern match, Appendix).

**State of the art:** in 2019, MobiVSR-1 gave 70.1% on LRW at 10.75 GFLOPs [[2]](#ref-2) (72.2% in the target's Table 3), against 85.3% at 1.26 here. Today, [later] (2025) MobileNetV4 with a Star-V TCN reaches 88.1% at 14.0 M parameters against 85.3% at 9.3 M [[11]](#ref-11); its FLOPs use another count (ResNet-18 baseline 31.2 G against 10.31 G here).

Channel shuffling was in MobiVSR, spatio-temporal depthwise convolution in MobiLipNet's front end, separable 1D convolution in acoustic recognition [[12]](#ref-12), and a separable temporal head in a [concurrent] lip reader [[13]](#ref-13). On LRW the three-branch separable head cuts FLOPs by 43% at equal accuracy without distillation and 0.2 points lower with it (Table 3); on LRW-1000 only a single-branch head was tested, saving 3% for 1.6 points (1.0 with distillation, Table 4) (inference). The lead over MobiVSR comes mostly from the MS-TCN lineage [[14]](#ref-14), cheaper than MobiVSR-1 as the authors note (§4) (inference). Verdict: standard.

### M13 Cost: FLOPs and parameters without device timing

**Usual approach:** FLOPs in 3 of 156 prior decoders, parameters in 25 (mentions), a lip reader timed on a device in 0 (pattern match, Appendix).

**State of the art:** in 2019, FLOPs and size [[2]](#ref-2). Today, a [later] (2025) visual speech model runs at over 40 FPS and under 500 MB on a Jetson Xavier NX [[15]](#ref-15).

No hardware timing is added (§1-§5). Verdict: standard.

### M12 Evaluation: single runs on LRW

**Usual approach:** 0 of 29 prior LRW decoders report a run spread (pattern match, Appendix).

**State of the art:** [later] (2024) SyncVSR averages three seeds, 93.2 ± 0.1% [[16]](#ref-16), with outside-pretrained audio targets. Without word boundaries or outside data, [later] work gives 90.4% single and 91.6% ensemble [[4]](#ref-4); with LRW audio in training only, 91.7% on LRW and 54.3% on LRW-1000 [[17]](#ref-17).

Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 video | Inherited LRW lineage | – | standard |
| M02 Training-only supervision | Self-distillation; KD for small students | No distillation, prior n=156 (pattern match 154) | [[4]](#ref-4) (2022): 92.8% LRW (WB) | ahead |
| M03 Training and adaptation | MS-TCN recipe, AdamW, mixup | Inherited [[14]](#ref-14) | – | standard |
| M04 Use-time action | Overt speech, audio unused | Inherited LRW lineage | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crop | Inherited LRW lineage | – | standard |
| M06 Processing and decoding | ShuffleNet v2 + separable TCN | Full-size front end, prior n=156 (pattern match 154) | [[11]](#ref-11) (2025): 88.1% LRW, 14.0 M params | standard |
| M07 Lexicon and LM | None (closed softmax) | Inherited LRW lineage | – | standard |
| M08 Output | One word class | Inherited LRW lineage | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW, LRW-1000 labels | Inherited LRW lineage | – | standard |
| M12 Evaluation | Top-1, single runs | Single LRW value, prior n=29 (pattern match 29) | [[16]](#ref-16) (2024): mean ± SD over 3 seeds | standard |
| M13 Device and cost | FLOPs and parameters; no latency | No FLOPs, prior n=156; parameters in 25 (mentions) (pattern match 153) | [[15]](#ref-15) (2025): >40 FPS on Jetson Xavier NX | standard |

## Where the claims outrun the evidence

- The LRW-1000 gains of 3.9 and 5.2 points (§4) are against the cited 41.4% [[14]](#ref-14), but the retrained teacher scores 43.2% (Table 2): 1.8 of the 3.9 points come from retraining the teacher (§3), not distillation (inference).
- The split that stops generations and picks ensembles is not stated, though reported accuracy falls after the best student (§2, Tables 1-2).
- No epoch-matched teacher separates distillation from longer training (§3).
- The sequential-teacher claim (§1, §4) has no row against a best-model teacher; Table 3-4 teachers are not listed.
- The text claims a 50% FLOPs cut for the separable head and a 1.9-point drop at half width (§4); Table 3 gives 43% and 2.9 (inference).

## What the field needs next

- M02: self-distillation against an epoch-matched teacher, over three or more seeds, stopping on validation data.
- M13: latency and memory on a named phone or board next to FLOPs.
- M06: the separable head against a narrower standard TCN at equal FLOPs on both datasets.

## Questions for the authors

- Which split chose the stopping generation and the ensemble members in Tables 1-2?
- Which teacher trained each Table 3-4 student, and what did the best model give as teacher?

## Appendix: literature search

Shared population: one filtered lip-reading decoder population of 520 unique studies (video at test, model named, surveys, datasets, perception and synthesis titles removed, versions merged), dated against 2020-07: prior (before 2020-01) 156, [concurrent] 22, [later] 332, date unresolved 10. Pattern counts exclude reference lists.

- M02, knowledge-distillation-in-speech-decoding; inclusion rule: distillation used by a lip-reading decoder; same-architecture self-distillation and intermediate teachers classified separately. Ledger: slot-filled 31, pattern match 22 unique studies. Distillation used: 2 of 156 prior (both speech-recognizer teachers), 1 of 22 [concurrent]; one audio-visual student outside the ledger, named by [[6]](#ref-6) [[7]](#ref-7); self-distillation 0 of 156 prior, 0 of 22 [concurrent], 18 [later] (pattern match, mentions included); whole wiki, any signal, before 2020-01: 0 of 3,897. Read: [[5]](#ref-5), [[6]](#ref-6), [[10]](#ref-10), [[3]](#ref-3), [[4]](#ref-4); also read for this table: [[18]](#ref-18), [[19]](#ref-19), [[20]](#ref-20). Known-item recall 1.0.
- M06, lightweight-lipreading-network; inclusion rule: depthwise-separable convolution or a mobile image backbone in the recogniser; depthwise-separable temporal back end counted separately. Ledger: slot-filled 7,345, pattern match 52 unique studies. Prior 2 of 156, temporal back end 0; [concurrent] 2 of 22 (temporal 1); [later] mobile backbone 32, depthwise-separable 9. Read: [[2]](#ref-2), [[3]](#ref-3), [[13]](#ref-13), [[11]](#ref-11). Known-item recall 0.5.
- M13, lipreading-compute-cost-reporting; inclusion rule: FLOPs, parameters, latency, timing on a named device. Ledger: slot-filled 6,075, pattern match 238 unique studies. FLOPs 3 of 156 prior, device timing of a neural lip reader 0; [concurrent] FLOPs 2 of 22, GPU latency 1; [later] FLOPs 25, device timing 16 (pattern match), of which 3 time a lip reader and 1 on a named device. Read: [[2]](#ref-2), [[3]](#ref-3), [[11]](#ref-11), [[15]](#ref-15). Known-item recall 1.0.
- M12, lrw-word-accuracy; inclusion rule: visual-only LRW top-1. Ledger: pattern match 155 unique studies. Prior LRW decoders 29, run spread 0; [concurrent] 11, spread 0. Read: [[4]](#ref-4), [[16]](#ref-16), [[17]](#ref-17). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Target. [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
2. <a id="ref-2"></a>Shrivastava, N., Saxena, A., Kumar, Y., Shah, R. R., Stent, A., Mahata, D., et al. “MobiVSR: Efficient and Light-Weight Neural Network for Visual Speech Recognition on Mobile Devices.” *Interspeech 2019*, 2019, 2753-2757. doi:[10.21437/Interspeech.2019-3273](https://doi.org/10.21437/Interspeech.2019-3273). arXiv:[1905.03968](https://arxiv.org/abs/1905.03968). Depthwise-separable 3D convolution with channel shuffling; LRW. [wiki: arxiv-1905.03968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.03968/article.md) [wiki: isca-shrivastava19-mobivsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19-mobivsr/article.md) [wiki: isca-shrivastava19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19_interspeech/article.md)
3. <a id="ref-3"></a>Koumparoulis, A., Potamianos, G. “MobiLipNet: Resource-Efficient Deep Learning Based Lipreading.” *Interspeech 2019*, 2019, 2763-2767. doi:[10.21437/Interspeech.2019-2618](https://doi.org/10.21437/Interspeech.2019-2618). MobileNet extended to 3D; TCD-TIMIT. [wiki: isca-koumparoulis19-mobilipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19-mobilipnet/article.md) [wiki: isca-koumparoulis19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19_interspeech/article.md)
4. <a id="ref-4"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Same group; self-distillation on a DC-TCN teacher. [later] [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
5. <a id="ref-5"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). Speech-recognizer teacher distilled into a lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). ASR teacher distilled into a lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
7. <a id="ref-7"></a>Li, W., Wang, S., Lei, M., Siniscalchi, S. M., Lee, C. “Improving Audio-visual Speech Recognition Performance with Cross-modal Student-teacher Training.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 6560-6564. doi:[10.1109/ICASSP.2019.8682868](https://doi.org/10.1109/ICASSP.2019.8682868). Audio teacher, audio-visual student.
8. <a id="ref-8"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *IEEE Winter Conference on Applications of Computer Vision (WACV)*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). DC-TCN back end. [concurrent] [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
9. <a id="ref-9"></a>Furlanello, T., Lipton, Z. C., Tschannen, M., Itti, L., Anandkumar, A. “Born-Again Neural Networks.” *International Conference on Machine Learning (ICML)*, 2018, 1602-1611. arXiv:[1805.04770](https://arxiv.org/abs/1805.04770). Image classification; source of the self-distillation scheme.
10. <a id="ref-10"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Bidirectional distillation between two jointly trained video branches. [concurrent] [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
11. <a id="ref-11"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Lightweight LRW models with FLOPs and parameter counts. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
12. <a id="ref-12"></a>Kriman, S., Beliaev, S., Ginsburg, B., Huang, J., Kuchaiev, O., Lavrukhin, V., et al. “QuartzNet: Deep Automatic Speech Recognition with 1D Time-Channel Separable Convolutions.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6124-6128. doi:[10.1109/ICASSP40776.2020.9053889](https://doi.org/10.1109/ICASSP40776.2020.9053889). arXiv:[1910.10261](https://arxiv.org/abs/1910.10261). Acoustic speech recognition with time-channel separable 1D convolutions.
13. <a id="ref-13"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-modality Speech Recognition.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Depthwise-separable 1D temporal convolution blocks. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md)
14. <a id="ref-14"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Baseline lineage (ResNet-18 + MS-TCN). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
15. <a id="ref-15"></a>Talaat, F. M., Hassan, B. M. “A multistream attention based neural network for visual speech recognition and sign language understanding.” *Scientific Reports*, 2025, 15. doi:[10.1038/s41598-025-26303-7](https://doi.org/10.1038/s41598-025-26303-7). Run time and memory measured on a Jetson Xavier NX. [later] [wiki: doi-10.1038-s41598-025-26303-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-26303-7/article.md)
16. <a id="ref-16"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets from a vq-wav2vec model pretrained on outside audio. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
17. <a id="ref-17"></a>Yeo, J. H., Kim, M., Ro, Y. M. “Multi-Temporal Lip-Audio Memory for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094693](https://doi.org/10.1109/ICASSP49357.2023.10094693). arXiv:[2305.04542](https://arxiv.org/abs/2305.04542). Audio memory trained with LRW audio; video only at test. [later] [wiki: arxiv-2305.04542](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.04542/article.md)
18. <a id="ref-18"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech 2018*, 2018, 3524-3528. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Audio forced alignments as frame targets for a visual front end. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
19. <a id="ref-19"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Audio forced alignment labels video and ultrasound frames. [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
20. <a id="ref-20"></a>Suzuki, T., Ogata, J., Tsunakawa, T., Nishida, M., Nishimura, M. “Knowledge Distillation for Throat Microphone Speech Recognition.” *Interspeech 2019*, 2019, 461-465. doi:[10.21437/Interspeech.2019-1597](https://doi.org/10.21437/Interspeech.2019-1597). Close-talk teacher distilled into a throat-microphone student. [wiki: isca-suzuki19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-suzuki19_interspeech/article.md)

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
- [`components/M02/knowledge-distillation-in-speech-decoding.csv`](../../components/M02/knowledge-distillation-in-speech-decoding.csv): M02 topic "knowledge-distillation-in-speech-decoding", every candidate paper with its decision (31 slot-filled, 22 pattern match, usual design in 46, 1 read in full)
- [`components/M06/lightweight-lipreading-network.csv`](../../components/M06/lightweight-lipreading-network.csv): M06 topic "lightweight-lipreading-network", every candidate paper with its decision (7345 slot-filled, 52 pattern match, usual design in 2, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)
- [`components/M13/lipreading-compute-cost-reporting.csv`](../../components/M13/lipreading-compute-cost-reporting.csv): M13 topic "lipreading-compute-cost-reporting", every candidate paper with its decision (6075 slot-filled, 238 pattern match, usual design in 3, 5 read in full)


## More reviews in Other sensors

- [End-to-End Audio-Visual Speech Recognition with Conformers](../end-to-end-audio-visual-speech-recognition-with-conformers/) (2021). Conformer back-end on raw inputs (M06) and Transformer LM (M07) are standard: raw-input AVSR predates it, and the Conformer gain is one unrepeated step confounded with a decoder swap.
- [Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading](../learning-from-the-master-distilling-cross-modal-advanced-knowledge-for-lip-reading/) (2021). Look-ahead audio-visual master (M02) is new for lip reading but shown on one LRS2 run; confidence curriculum (M03) adds 0.1-1.1 WER points; SOTA claim fails on LRW and LRS3.
- [LiRA: Learning Visual Speech Representations from Audio through Self-supervision](../lira-learning-visual-speech-representations-from-audio-through-self-supervision/) (2021). LiRA's audio-feature pre-training (M02, M03) is standard: it helps at 1% of labels but adds 0.7 points on LRW and 0.3 on LRS2 with all labels; its lead over other self-supervised work is the backbone.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling (M04), closed-lexicon beam search (M07) and a hand-squeeze stop (M09) are standard; one participant, and >9,000 words only offline.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
