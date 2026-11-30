# Towards Practical Lipreading with Distilled and Efficient Models

Pingchuan Ma, Brais Martinez, Stavros Petridis, Maja Pantic. ICASSP 2021. [doi:10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063) · [arXiv:2007.06504](https://arxiv.org/abs/2007.06504)

## Verdict

The paper [[1]](#ref-1) changes training targets (M02), network (M06) and cost budget (M13). Same-architecture self-distillation is ahead for lip reading: none of the 156 prior lip-reading decoders uses it (Appendix), and every student beats the original teacher on both LRW and LRW-1000 (Tables 1-2), without seeds or an epoch-matched teacher. The efficient network is standard: depthwise-separable lip readers predate it [[2]](#ref-2), [[3]](#ref-3), and the separable head saves 43% of FLOPs at no cost on LRW but 3% at a 1.6-point loss on LRW-1000 (Tables 3-4, inference). The cost budget is standard: FLOPs and parameters, no device timing. That intermediate teachers beat the best model as teacher (§1, §4) has no reported number. Today the distilled LRW model trails like-for-like work by 2.5 points [[4]](#ref-4) (inference).

## Against the field, component by component

### M02 Training targets: self-distillation in generations

**Usual approach:** no distillation in 154 of 156 prior lip-reading decoders; the two that distil use a speech-recognizer teacher [[5]](#ref-5), [[6]](#ref-6) (pattern match, Appendix).

**State of the art:** at the time (2020), the paper's 87.9% on LRW (Table 1) and 45.3% on LRW-1000 (Table 2). Today, a [later] (2022) DC-TCN recipe with word boundaries gains 0.6 to 0.7 points from self-distillation on a 92.1% teacher, reaching 92.8% single and 93.4% ensemble [[4]](#ref-4).

It comes from image classification [[7]](#ref-7), as the authors state (§1). In lip reading it has no prior and no [concurrent] use, 0 of 156 and 0 of 22, and no hit in 3,897 wiki studies of any signal before 2020-01 (Appendix); the nearest [concurrent] design distils between two video branches [[8]](#ref-8). The effect repeats across two datasets: +2.6 points on LRW (85.3 to 87.9, 18% fewer errors) and +2.1 points on LRW-1000 against the retrained teacher (43.2 to 45.3) (inference). The [later] 0.6 to 0.7 points [[4]](#ref-4), which its authors attribute to a stronger teacher, show the effect shrinks on stronger baselines. Verdict: ahead.

### M06 Network: lightweight front end and depthwise-separable TCN

**Usual approach:** a full-size 3D-conv + ResNet front end; a depthwise-separable or mobile backbone in 2 of 156 prior decoders [[2]](#ref-2), [[3]](#ref-3), a depthwise-separable temporal back end in 0 (pattern match, Appendix). The authors cite both priors (§1).

**State of the art:** at the time (2019), MobiVSR-1 gave 72.2% on LRW at 10.75 GFLOPs against the paper's 85.3% at 1.26 (Table 3). Today, [later] (2025) MobileNetV4 with a Star-V TCN reaches 88.1% at 2.0 GFLOPs and 14.0 M parameters [[9]](#ref-9), 2.8 points higher at 1.6 times the FLOPs (inference).

Channel shuffling with depthwise-separable 3D convolution was already in MobiVSR [[2]](#ref-2), temporal depthwise convolution in MobiLipNet [[3]](#ref-3), and the separable temporal head has a [concurrent] counterpart [[10]](#ref-10). Its value is uneven: LRW keeps 84.4% as FLOPs fall from 2.23 to 1.26 G (Table 3); on LRW-1000 it saves 0.05 GFLOPs for a 1.6-point loss (40.7 to 39.1, Table 4) (inference). The lead over MobiVSR comes mostly from the MS-TCN lineage [[11]](#ref-11), which the authors note costs less than MobiVSR-1 (§4) (inference). Verdict: standard.

### M13 Cost: FLOPs and parameters without device timing

**Usual approach:** no inference cost; FLOPs in 3 of 156 prior decoders and a measured device latency of a neural lip reader in 0 (pattern match, Appendix).

**State of the art:** FLOPs and size or parameters without device latency, in 2019 [[2]](#ref-2), [[3]](#ref-3) and in [later] 2025 work [[9]](#ref-9).

No hardware timing is added (§1-§5). Verdict: standard.

### M12 Evaluation: single runs on LRW

**Usual approach:** one value per system; 0 of 29 prior LRW decoders report a run spread (pattern match, Appendix).

**State of the art:** today (2022), without word boundaries and on LRW alone, 90.4% single and 91.6% ensemble [[4]](#ref-4), 2.5 and 3.1 points above 87.9% and 88.5% (inference); [later] SyncVSR's 93.2% [[12]](#ref-12) uses targets from an audio model pretrained on outside data.

Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 broadcast video | Inherited LRW lineage | – | standard |
| M02 Training-only supervision | Self-distillation in generations; KD for small students | No distillation, prior n=156 (pattern match 154) | [[4]](#ref-4) (2022): 92.8% LRW (WB) | ahead |
| M03 Training and adaptation | MS-TCN recipe, AdamW, mixup | Inherited [[11]](#ref-11) | – | standard |
| M04 Use-time action | Overt speech, audio unused | Inherited LRW lineage | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crop | Inherited LRW lineage | – | standard |
| M06 Processing and decoding | ShuffleNet v2 + depthwise-separable TCN | Full-size front end, prior n=156 (pattern match 154) | [[9]](#ref-9) (2025): 88.1% LRW, 2.0 GFLOPs | standard |
| M07 Lexicon and LM | None (closed softmax) | Inherited LRW lineage | – | standard |
| M08 Output | One word class | Inherited LRW lineage | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW, LRW-1000 labels | Inherited LRW lineage | – | standard |
| M12 Evaluation | LRW, LRW-1000 top-1; single runs | Single LRW value, prior n=29 (pattern match 29) | [[4]](#ref-4) (2022): 91.6% LRW (no WB) | standard |
| M13 Device and cost | FLOPs and parameters; no latency | No cost reported, prior n=156 (pattern match 153) | [[9]](#ref-9) (2025): FLOPs and parameters | standard |

## Where the claims outrun the evidence

- The LRW-1000 gains of 3.9 and 5.2 points (§4) are against the cited 41.4% [[11]](#ref-11), but the retrained teacher scores 43.2% (Table 2): 1.8 of the 3.9 points come from the new recipe (§3), not distillation (inference).
- Generations stop when accuracy stops improving (§2), and reported accuracy falls after the best student (Tables 1-2), but the split deciding stopping and ensembles is not stated.
- No epoch-matched teacher separates distillation from longer training (§2, §3).
- The sequential-teacher claim (§1, §4) has no row against a best-model teacher, and the teacher of each Table 3-4 student is not listed.
- The text claims a 50% FLOPs cut for the separable head and a 1.9-point drop at half width (§4); Table 3 gives 43% and 2.9 points (inference).

## What the field needs next

- M02: self-distillation against an epoch-matched teacher, over three or more seeds, stopping on validation data.
- M13: latency and memory measured on a named phone or embedded board next to FLOPs, testing the practical claim of the title.
- M06: the separable head against a narrower standard TCN at equal FLOPs on both datasets.

## Questions for the authors

- Which split chose the stopping generation and the ensemble members in Tables 1-2?
- Which teacher trained each student in Tables 3-4, and what did the best-model teacher give?
- How many seeds lie behind each value, and what is their spread?

## Appendix: literature search

Shared population: one filtered lip-reading decoder population of 520 unique studies (video at test, model named, surveys, datasets, perception and synthesis titles removed, versions merged), dated against 2020-07: prior (before 2020-01) 156, [concurrent] 22, [later] 332, date unresolved 10. Pattern counts exclude reference lists.

- M02, knowledge-distillation-in-speech-decoding (published table, appended); inclusion rule: distillation used by a lip-reading decoder; same-architecture self-distillation and intermediate teachers classified separately. Ledger: slot-filled 31, pattern match 22 unique studies. Distillation used: 2 of 156 prior (both speech-recognizer teachers), 1 of 22 [concurrent]; self-distillation 0 of 156 prior, 0 of 22 [concurrent], 18 [later]; whole wiki, any signal, before 2020-01: 0 of 3,897. Read: [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4); also read for this table: [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15). Known-item recall 1.0.
- M06, lightweight-lipreading-network; inclusion rule: depthwise-separable convolution or a mobile image backbone in the recogniser; depthwise-separable temporal back end counted separately. Ledger: slot-filled 7,345, pattern match 52 unique studies. Prior 2 of 156, temporal back end 0; [concurrent] 2 of 22 (temporal 1); [later] mobile backbone 32, depthwise-separable 9. Read: [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10), [[9]](#ref-9). Known-item recall 0.5.
- M13, lipreading-compute-cost-reporting; inclusion rule: FLOPs, parameters, latency, timing on a named device. Ledger: slot-filled 6,075, pattern match 238 unique studies. FLOPs 3 of 156 prior, device timing of a neural lip reader 0; [concurrent] FLOPs 2 of 22, GPU latency 1; [later] FLOPs 25, device timing 16. Read: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9). Known-item recall 1.0.
- M12, lrw-word-accuracy (published table, appended); inclusion rule: visual-only LRW top-1. Ledger: pattern match 155 unique studies. Prior LRW decoders 29, run spread 0; [concurrent] 11, spread 0. Read: [[4]](#ref-4). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-practical-lipreading-with-distilled-and-efficient-models.bib](towards-practical-lipreading-with-distilled-and-efficient-models.bib).

1. <a id="ref-1"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Target. [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
2. <a id="ref-2"></a>Shrivastava, N., Saxena, A., Kumar, Y., Shah, R. R., Stent, A., Mahata, D., et al. “MobiVSR: Efficient and Light-Weight Neural Network for Visual Speech Recognition on Mobile Devices.” *Interspeech 2019*, 2019, 2753-2757. doi:[10.21437/Interspeech.2019-3273](https://doi.org/10.21437/Interspeech.2019-3273). arXiv:[1905.03968](https://arxiv.org/abs/1905.03968). Depthwise-separable 3D convolution with channel shuffling; LRW. [wiki: arxiv-1905.03968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.03968/article.md) [wiki: isca-shrivastava19-mobivsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19-mobivsr/article.md) [wiki: isca-shrivastava19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19_interspeech/article.md)
3. <a id="ref-3"></a>Koumparoulis, A., Potamianos, G. “MobiLipNet: Resource-Efficient Deep Learning Based Lipreading.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-2618](https://doi.org/10.21437/Interspeech.2019-2618). MobileNet extended to 3D; TCD-TIMIT. [wiki: isca-koumparoulis19-mobilipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19-mobilipnet/article.md) [wiki: isca-koumparoulis19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19_interspeech/article.md)
4. <a id="ref-4"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Same group; self-distillation on a DC-TCN teacher. [later] [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
5. <a id="ref-5"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). Speech-recognizer teacher distilled into a lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). ASR teacher distilled into a lip reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
7. <a id="ref-7"></a>Furlanello, T., Lipton, Z. C., Tschannen, M., Itti, L., Anandkumar, A. “Born-Again Neural Networks.” *International Conference on Machine Learning (ICML)*, 2018, 1602-1611. arXiv:[1805.04770](https://arxiv.org/abs/1805.04770). Image classification; source of the self-distillation scheme.
8. <a id="ref-8"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Bidirectional distillation between two jointly trained video branches. [concurrent] [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
9. <a id="ref-9"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Lightweight LRW models with FLOPs and parameter counts. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
10. <a id="ref-10"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-modality Speech Recognition.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Depthwise-separable 1D temporal convolution blocks. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md)
11. <a id="ref-11"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Baseline lineage (ResNet-18 + MS-TCN). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
12. <a id="ref-12"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets from a vq-wav2vec model pretrained on outside audio. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
13. <a id="ref-13"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech 2018*, 2018, 3524-3528. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Audio forced alignments as frame targets for a visual front end. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
14. <a id="ref-14"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Audio forced alignment labels video and ultrasound frames. [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
15. <a id="ref-15"></a>Suzuki, T., Ogata, J., Tsunakawa, T., Nishida, M., Nishimura, M. “Knowledge Distillation for Throat Microphone Speech Recognition.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1597](https://doi.org/10.21437/Interspeech.2019-1597). Close-talk teacher distilled into a throat-microphone student. [wiki: isca-suzuki19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-suzuki19_interspeech/article.md)
