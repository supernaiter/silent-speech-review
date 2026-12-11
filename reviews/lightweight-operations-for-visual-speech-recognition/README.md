# Lightweight Operations for Visual Speech Recognition

Iason Ioannis Panagos, Giorgos Sfikas, Christophoros Nikou. arXiv preprint, 2025. [arXiv:2502.04834](https://arxiv.org/abs/2502.04834)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW video, overt speech | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M02 Teacher signal | Word labels only; no distillation | Word labels |  | ● Standard (Unchanged from the LRW lineage.) |
| M03 Train / calibrate | SGD, cosine, 80 epochs, mixup, from scratch | MS-TCN lineage [@martinez2020tcn] |  | ● Standard (Unchanged from the LRW lineage.) |
| M04 Use-time act | Overt speech; audio unused | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M05 Sensing | Grayscale 96x96 mouth crop | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M06 Decoding | Ghost modules in ResNet and TCN; channel-split temporal block | Full-size front end, prior n=341 | 331 of 341 | ● Standard (Ghost front ends predate it (2 priors); temporal blocks not run against a separable TCN.) |
| M07 Runtime aids | None (closed 500-word softmax) | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M08 Output | One word class | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels | LRW lineage |  | ● Standard (Unchanged from the LRW lineage.) |
| M12 Evaluation | LRW top-1; one value per model; baseline quoted, not retrained | One LRW value per system |  | ● Standard (Baseline recipe mismatch discussed under claims.) |
| M13 Hardware & limits | FLOPs and parameters; no timing | No timing on named hardware, prior n=338 | 334 of 338 | ▼ Behind (4 earlier recognisers timed on named hardware, MobiVSR among them; [concurrent] SwinLip timed on a GPU.) |

</details>

## Verdict

On LRW with video only in training and test and no word boundaries, the best model's 89.1% [[1]](#ref-1) sat 1.3 points below the earlier 90.4% of a recipe study [[2]](#ref-2) at publication; with LRW audio used in training only, MTLAM had 91.7% [[3]](#ref-3), and the [concurrent] SwinLip now gives 90.67% at 3.40 GFLOPs [[4]](#ref-4)<!--calc-->. Under 5 GFLOPs, its 88.62% at 4.49 GFLOPs leads the earlier Ghost-based HSKDLR (87.3% at 2.564 GFLOPs, self-distilled, counting convention unstated) [[5]](#ref-5) by 1.3 points at about 1.75 times the compute; SwinLip beats it on both axes<!--calc-->. The one changed component, the network, is standard: Ghost-module lip readers [[6]](#ref-6), [[5]](#ref-5) and cheap temporal back ends [[7]](#ref-7) predate it, and its new temporal blocks are not compared with a depthwise-separable TCN (Tables II-III). Cost reporting is behind the best comparable work: FLOPs and parameters only, while MobiVSR, listed in the paper's Table II, timed inference on a named CPU [[8]](#ref-8). The gains claimed over ResNet-18 + MS-TCN set runs trained with mixup against a cited 85.3% trained without it [[9]](#ref-9), and the claim of fewer FLOPs than other lightweight models is contradicted by the paper's own Table II.

## Against the field, component by component

### M06 Network: Ghost modules and a channel-split temporal block

**Usual approach:** a full-size 3D-conv + ResNet front end with a temporal-convolution or recurrent back end; efficient operations appear in 10 of 341 earlier lip-reading studies (7 of 338 in the population plus 3 known outside it), Ghost modules in 2 [[6]](#ref-6), [[5]](#ref-5), cheap temporal back ends in 2 [[7]](#ref-7), [[10]](#ref-10) (Appendix). The paper puts Ghost modules in both parts and adds a channel-split temporal block.

**State of the art:** before publication, an EfficientNetV2 lip reader gave 89.5% (2022) [[11]](#ref-11), [[12]](#ref-12), ShuffleNet v2 with a depthwise-separable MS-TCN 84.4% at 1.26 GFLOPs without distillation (2020) [[7]](#ref-7), and HSKDLR 87.3% at 2.564 GFLOPs (2023) [[5]](#ref-5). In [concurrent] work, SwinLip (2025) gives 90.67% at 3.40 GFLOPs [[4]](#ref-4) and the authors' MobileNetV4 model 88.1% at 2.0 GFLOPs [[13]](#ref-13), against 88.62% at 4.49 GFLOPs here (Table II).

The paper cites neither Ghost-based lip reader: GhostNet before a GRU on homemade digits [[6]](#ref-6), and Ghost bottlenecks on LRW [[5]](#ref-5). New is the temporal side: 0 of 338 earlier and 0 of 54 [concurrent] lip-reading decoders use Ghost or channel-split temporal blocks (Appendix). The smallest model, 81.93% at 3.05 GFLOPs and 5.50 M parameters (Table III), is 0.9 points above a ShuffleNet v2 + TCN at 1.12 GFLOPs and 3.8 M without distillation [[7]](#ref-7); with its 0.88-GFLOPs stem (implied by Table II), the paper's own counts give 10.29 GFLOPs for the ResNet-18 + MS-TCN that source counts at 10.31 (Table VI)<!--calc-->. Behind a full ResNet, the FasterNet partial TCN (0.18 GFLOPs) loses 0.84 points to the Ghost MS-TCN (0.59 GFLOPs) (Tables II, III, VI)<!--calc-->. The authors concede the Ghost module's accuracy drop (§IV-C) and that DFC attention helps only in some settings (§IV-G). Verdict: standard.

### M13 Cost: FLOPs and parameters without timing

**Usual approach:** no inference timing on named hardware in 334 of 338 earlier lip-reading decoders, but timing in 1 of the 7 earlier efficient-design ones (Appendix); FLOPs and parameters from a software counter (§IV-C), as here.

**State of the art:** before publication, MobiVSR timed inference on an Intel i3 CPU with energy per inference (2019) [[8]](#ref-8); an audio-visual recogniser ran a 1.2-s clip in 0.7 s on an Intel i7 mobile device (2023) [[14]](#ref-14); a lip-reading aid ran frame extraction at 15.4 fps and recognition in under 1 s on a laptop (2011) [[15]](#ref-15). [concurrent] SwinLip times its encoder on a named GPU [[4]](#ref-4).

The paper targets "IoT and edge devices" (§V) but measures no latency, memory or energy (§IV-C, §IV-F). Four earlier recognisers time inference on named hardware, the three above and [[16]](#ref-16) (Appendix); the yardstick is the best comparable work, MobiVSR, in the paper's own Table II. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW video, overt speech | LRW lineage | – | standard |
| M02 Training-only supervision | Word labels only; no distillation | Word labels | – | standard |
| M03 Training and adaptation | SGD, cosine, 80 epochs, mixup, from scratch | MS-TCN lineage [[9]](#ref-9) | – | standard |
| M04 Use-time action | Overt speech; audio unused | LRW lineage | – | standard |
| M05 Sensors | Grayscale 96x96 mouth crop | LRW lineage | – | standard |
| M06 Processing and decoding | Ghost modules in ResNet and TCN; channel-split temporal block | Full-size front end, prior n=341 (331) | [[4]](#ref-4) (2025): 90.67% LRW at 3.40 GFLOPs | standard |
| M07 Lexicon and LM | None (closed 500-word softmax) | LRW lineage | – | standard |
| M08 Output | One word class | LRW lineage | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW labels | LRW lineage | – | standard |
| M12 Evaluation | LRW top-1; one value per model; baseline quoted, not retrained | One LRW value per system | – | standard |
| M13 Device and cost | FLOPs and parameters; no timing | No timing on named hardware, prior n=338 (334) | [[8]](#ref-8) (2019): inference timed on an Intel i3 CPU | behind |

## Where the claims outrun the evidence

- Ghost models "outperform the ResNet-18 and MS-TCN architecture ... by 1.3% and 2.1% accuracy at 74.3% and 47.7% fewer FLOPS" (§IV-C). The 85.3% baseline is quoted from [[9]](#ref-9), not retrained; the new models use mixup (§IV-B), worth 1.1 points in the recipe study's word-boundary DC-TCN setting [[2]](#ref-2). The Ghost MS-TCN behind a full ResNet-18 scores 87.87%, 2.57 points above the cited baseline with fewer parameters, so the margin is more plausibly the recipe than the module<!--calc-->.
- In §IV-C, 74.3% is the FLOPs cut of the ResNet-18 feature extractor alone (Table VI); the whole 86.67% model uses 3.60 against 10.31 GFLOPs, 65.1% fewer (Table II)<!--calc-->.
- §V says the models "outperform other lightweight architectures while demanding fewer computational resources measured in FLOPs"; Table II's ShuffleNet v2 + MS-TCN needs 2.23 GFLOPs, below every model in the paper, the lowest being 3.05 (Table III)<!--calc-->. Table II omits the 1.26-GFLOPs model of the same source [[7]](#ref-7) and HSKDLR [[5]](#ref-5).

## What the field needs next

- M06: Ghost and channel-split temporal blocks against a depthwise-separable TCN under one recipe and front end.
- M13: latency, memory and energy on a named phone or board, as MobiVSR did on a CPU [[8]](#ref-8).
- M12: unmodified baselines retrained with the paper's recipe, over three or more seeds.

## Questions for the authors

- How many runs back each value in Tables II-V, and what is their spread?
- What do unmodified ResNet-18 + MS-TCN and DC-TCN score under your recipe?

## Appendix: literature search

Shared population: one filtered lip-reading decoder population of 521 unique studies (video at test, model named, surveys, datasets, perception and synthesis titles removed, versions merged), dated against 2025-02: prior (before 2024-08) 338, [concurrent] 54, [later] 68, date unresolved 61. Keyword counts are over the main text (reference lists cut); design labels are per study.

- M06, lightweight-lipreading-network; inclusion rule: an efficient-operation design in the recogniser (depthwise-separable convolution, mobile backbone, Ghost modules, channel-split block); cheap temporal back ends and Ghost or channel-split temporal blocks labelled separately; related-work mentions, Conformer convolutions and compression alone excluded. Topic table: pattern match 52 unique studies, slot-filled 7,345. Labels, prior: efficient-operation recogniser 7 of 338 (none 331), Ghost modules 1, cheap temporal back end 2, Ghost or channel-split temporal block 0; [concurrent] 3 of 54, Ghost 0; date unresolved 1 of 61. All 51 keyword passages of prior, [concurrent] and unresolved hits read; a channel-split keyword search gave no temporal block. Known studies outside the population, counted as prior: [[5]](#ref-5) (Ghost bottlenecks, abstract), [[17]](#ref-17) (EfficientNet-b0, cited by the target), [[11]](#ref-11) (EfficientNetV2), giving 10 of 341 and Ghost modules 2. Same-author priors [[18]](#ref-18), [[19]](#ref-19) compress with hypercomplex layers and fall outside the rule. [concurrent] SwinLip [[4]](#ref-4) is a low-FLOP Swin encoder outside the listed operations. Read: [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[13]](#ref-13); also counted: [[8]](#ref-8), [[20]](#ref-20), [[21]](#ref-21). Known-item recall 0.8 (4 of 5; 0.5 at the topic's 2020 cut).
- M13, lipreading-compute-cost-reporting; inclusion rule: inference timed on a named processor, phone or board, labelled per study; FLOPs and parameter mentions are keyword counts only. Topic table: pattern match 238 unique studies, slot-filled 6,075. Labels, prior: timed on named hardware 4 of 338, among the 7 efficient-design ones 1; [concurrent] 1 of 54 (SwinLip, GPU); date unresolved 3 of 61. FLOPs keyword matches: prior 14, [concurrent] 6 (mentions). Read: [[8]](#ref-8), [[14]](#ref-14), [[15]](#ref-15). Known-item recall 0.5 (1 of 2; 1.0 at the topic's 2020 cut).
- Standing: LRW top-1, video only in training and test, no word boundaries, no outside data, single model; audio-in-training results reported separately; read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Lightweight Operations for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2502.04834](https://arxiv.org/abs/2502.04834). Target. [wiki: arxiv-2502.04834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04834/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). LRW recipe study; 90.4% without word boundaries or outside data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Kim, M., Ro, Y. M. “Multi-Temporal Lip-Audio Memory for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094693](https://doi.org/10.1109/ICASSP49357.2023.10094693). arXiv:[2305.04542](https://arxiv.org/abs/2305.04542). Audio memory trained with LRW audio; video only at test. [wiki: arxiv-2305.04542](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.04542/article.md)
4. <a id="ref-4"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *arXiv preprint*, 2025. arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Low-FLOP Swin encoder with DC-TCN; inference timed on a named GPU. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
5. <a id="ref-5"></a>Ma, J., Liu, Y., Ma, Z., Gong, Y., Zhu, Y. “HSKDLR: Lightweight Lip Reading Method Based on Homogeneous Self-Knowledge Distillation.” *Journal of Frontiers of Computer Science and Technology*, 2023, 17(11), 2689-2702. doi:[10.3778/j.issn.1673-9418.2208032](https://doi.org/10.3778/j.issn.1673-9418.2208032). i-Ghost Bottleneck lip reader with self-distillation; LRW (abstract).
6. <a id="ref-6"></a>Zhang, G., Lu, Y. “Research on a Lip Reading Algorithm Based on Efficient-GhostNet.” *Electronics*, 2023, 12(5), 1151. doi:[10.3390/electronics12051151](https://doi.org/10.3390/electronics12051151). GhostNet front end with a GRU back end; homemade digit set. [wiki: doi-10.3390-electronics12051151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics12051151/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). ShuffleNet v2 front end and depthwise-separable TCN on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Shrivastava, N., Saxena, A., Kumar, Y., Shah, R. R., Stent, A., Mahata, D., et al. “MobiVSR: Efficient and Light-Weight Neural Network for Visual Speech Recognition on Mobile Devices.” *Interspeech 2019*, 2019, 2753-2757. doi:[10.21437/Interspeech.2019-3273](https://doi.org/10.21437/Interspeech.2019-3273). arXiv:[1905.03968](https://arxiv.org/abs/1905.03968). Depthwise-separable 3D convolution; inference timed on an Intel i3 CPU. [wiki: arxiv-1905.03968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.03968/article.md) [wiki: isca-shrivastava19-mobivsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19-mobivsr/article.md) [wiki: isca-shrivastava19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19_interspeech/article.md)
9. <a id="ref-9"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Source of the 85.3% ResNet-18 + MS-TCN baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
10. <a id="ref-10"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-modality Speech Recognition.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Depthwise-separable 1D temporal blocks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md)
11. <a id="ref-11"></a>Koumparoulis, A., Potamianos, G. “Accurate and Resource-Efficient Lipreading with EfficientNetV2 and Transformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8467-8471. doi:[10.1109/ICASSP43922.2022.9747729](https://doi.org/10.1109/ICASSP43922.2022.9747729). EfficientNetV2 front end; 89.5% on LRW as tabulated by SyncVSR.
12. <a id="ref-12"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets from a model pretrained on outside audio; mean of three seeds. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
13. <a id="ref-13"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Same authors; MobileNetV4 front end with Star-V temporal blocks on LRW. [concurrent] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
14. <a id="ref-14"></a>Ryumin, D., Ivanko, D., Ryumina, E. “Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices.” *Sensors*, 2023, 23(4), 2284. doi:[10.3390/s23042284](https://doi.org/10.3390/s23042284). Audio-visual recogniser timed on a mobile device with an Intel i7 processor. [wiki: doi-10.3390-s23042284](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042284/article.md)
15. <a id="ref-15"></a>Saitoh, T. “Development of communication support system using lip reading.” *Auditory-Visual Speech Processing (AVSP)*, 2011, 117-122. <https://www.isca-archive.org/avsp_2011/saitoh11_avsp.html> Lip-reading system frame rate on a named laptop CPU. [wiki: isca-saitoh11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh11_avsp/article.md)
16. <a id="ref-16"></a>Kolossa, D., Chong, J., Zeiler, S., Keutzer, K. “Efficient Manycore CHMM Speech Recognition for Audiovisual and Multistream Data.” *Interspeech 2010*, 2010, 2698-2701. doi:[10.21437/Interspeech.2010-715](https://doi.org/10.21437/Interspeech.2010-715). Audio-visual recogniser timed on CPU and GPU. [wiki: isca-kolossa10-manychmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kolossa10-manychmm/article.md)
17. <a id="ref-17"></a>Arakane, T., Saitoh, T. “Efficient DNN Model for Word Lip-Reading.” *Algorithms*, 2023, 16(6), 269. doi:[10.3390/a16060269](https://doi.org/10.3390/a16060269). EfficientNet-b0 among benchmarked LRW front ends; cited by the target.
18. <a id="ref-18"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Compressing Audio Visual Speech Recognition Models With Parameterized Hypercomplex Layers.” *Proceedings of the 12th Hellenic Conference on Artificial Intelligence (SETN)*, 2022, 1-7. doi:[10.1145/3549737.3549785](https://doi.org/10.1145/3549737.3549785). Same authors; hypercomplex-layer compression.
19. <a id="ref-19"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Visual speech recognition using compact hypercomplex neural networks.” *Pattern Recognition Letters*, 2024, 186, 1-7. doi:[10.1016/j.patrec.2024.09.002](https://doi.org/10.1016/j.patrec.2024.09.002). Same authors; hypercomplex-layer compression.
20. <a id="ref-20"></a>Koumparoulis, A., Potamianos, G. “MobiLipNet: Resource-Efficient Deep Learning Based Lipreading.” *Interspeech 2019*, 2019, 2763-2767. doi:[10.21437/Interspeech.2019-2618](https://doi.org/10.21437/Interspeech.2019-2618). MobileNet extended to 3D. [wiki: isca-koumparoulis19-mobilipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19-mobilipnet/article.md) [wiki: isca-koumparoulis19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis19_interspeech/article.md)
21. <a id="ref-21"></a>Li, Z., Liang, C., Lohrenz, T., Sach, M., Möller, B., Fingscheidt, T. “An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition.” *Interspeech 2023*, 2023, 1583-1587. doi:[10.21437/Interspeech.2023-793](https://doi.org/10.21437/Interspeech.2023-793). ShuffleNetv2-based visual front end. [wiki: isca-li23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k_interspeech/article.md)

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
- [`components/M06/lightweight-lipreading-network.csv`](../../components/M06/lightweight-lipreading-network.csv): M06 topic "lightweight-lipreading-network", every candidate paper with its decision (7345 slot-filled, 52 pattern match, usual design in 2, 6 read in full)
- [`components/M13/lipreading-compute-cost-reporting.csv`](../../components/M13/lipreading-compute-cost-reporting.csv): M13 topic "lipreading-compute-cost-reporting", every candidate paper with its decision (6075 slot-filled, 238 pattern match, usual design in 3, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
