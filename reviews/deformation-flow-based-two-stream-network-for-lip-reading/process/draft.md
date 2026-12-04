# Deformation Flow Based Two-Stream Network for Lip Reading

Jingyun Xiao, Shuang Yang, Yuanhang Zhang, Shiguang Shan, Xilin Chen. IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020), 2020. [doi:10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132) [arXiv:2003.05709](https://arxiv.org/abs/2003.05709)

## Verdict

The paper [[1]](#ref-1) changes visual processing (M06), adding a learned deformation-flow stream to grayscale frames, and training-only supervision (M02), adding two-way distillation between the streams; both are standard. Neither a learned motion field nor mutual distillation appears among 193 prior lip-reading decoders (Appendix), but no spread is reported for either, and the learned flow beats only the authors' own optical-flow stream (77.24% against 67.81% on LRW, Table I), while a prior optical-flow stream reached 82.93% [[2]](#ref-2). Without distillation the model scores 83.03% on LRW, below the prior 84.07% two-stream model [[2]](#ref-2) and the prior 84.33% single stream (inference) [[3]](#ref-3), which Table V omits. The LRW state-of-the-art claim rests on a 0.06-point margin, about 15 of 25,000 test clips (inference); the 3.74-point LRW-1000 gain over [[4]](#ref-4) is the firmer result. Today [[5]](#ref-5) [later] reaches 93.2% on LRW with no motion stream.

## Against the field, component by component

### M06 Processing: learned deformation-flow stream

**Usual approach:** frames only in 15 of 18 prior LRW / LRW-1000 decoders (pattern match, read; Appendix), as in [[6]](#ref-6); the other 3 add optical flow from a fixed estimator, 2 as a second stream [[2]](#ref-2). The paper learns the field by warping reconstruction (§III-A).

**State of the art:** At the time 84.07% with PWC-Net flow and pre-trained I3D streams (2019) [[2]](#ref-2); today 93.2% (2024, three seeds) [[5]](#ref-5) [later] with no motion stream, 9.07 points above the target's 84.13% (inference).

A deformation field is new: 0 of 193 prior and 0 of 33 [concurrent] decoders (pattern match, Appendix); that it beats optical flow is not shown. Table I is LRW only, in a ResNet-18 branch; optical flow had already failed to beat frames in such a pipeline (best 30.28% error) [[3]](#ref-3), while a PWC-Net stream on a pre-trained I3D reached 82.93% [[2]](#ref-2), 3.50 points (inference) above the paper's label-tuned deformation branch (79.43%). The two-stream gain over grayscale is 1.12 points on LRW and 2.90 on LRW-1000 (inference; Table III), against 2.55 for flow in [[2]](#ref-2) (inference); no same-input pair separates input from ensembling (Tables III-IV). Verdict: standard.

### M02 Training-only supervision: bidirectional distillation

**Usual approach:** word-label cross-entropy only: 0 of 193 prior decoders use distillation on reading, 0 mutual (pattern match; Appendix). The paper adds a temperature-20 loss in both directions (§III-C) and tunes the warping-trained flow encoder with word labels (§IV-C).

**State of the art:** In the [concurrent] window 3 of 33 decoders distill from an ASR or same-architecture teacher, none between streams (Appendix); today (2024) [[5]](#ref-5) [later] supervises the encoder with audio tokens at 93.2% on LRW.

The loss adds 1.10 points on LRW and 0.47 on LRW-1000 (inference; Table III) and beats both one-way variants on LRW, 84.13% against 82.14% and 82.92% (Table IV). Both datasets agree in sign, with no spread reported (§IV); §III-C frames it as two-stream fusion. "Completely self-supervised" (§I) covers pre-training only: the deployed flow comes from a label-tuned encoder (Table I). Verdict: standard.

### M12 Evaluation: LRW and LRW-1000 claims

**Usual approach:** one top-1 value, no run count, in 18 of 18 prior LRW / LRW-1000 decoders (Appendix), as here.

**State of the art:** [[5]](#ref-5) [later] (2024): 93.2% LRW, 58.2% LRW-1000 (word boundaries not stated), three seeds.

Over [[2]](#ref-2) the margin is 0.06 points, and [[3]](#ref-3) (84.33%, no word boundaries) is missing from Table V. In the [concurrent] window one ResNet-18 stream reached 85.3% on LRW and 41.4% on LRW-1000 [[7]](#ref-7). Over [[4]](#ref-4) (38.19%) the LRW-1000 gain is 3.74 points, over the authors' grayscale branch 3.37 (inference). Verdict: standard.

### M13 Device and cost: flow-network complexity

**Usual approach:** no FLOPs: 3 of 193 prior decoders report them, none a measured latency on a named device (Appendix). The paper reports GFLOPs (Table II).

**State of the art:** [[8]](#ref-8) [later] (2025): 2.0 GFLOPs for a full LRW model at 88.1%, for a stated 29-frame 88×88 input.

The flow network needs 14.5 GFLOPs against 635 for PWC-Net but adds 79% (inference) to the 18.4 GFLOPs of the lip reader, with no input size (Table II). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 video | As in LRW | – | standard |
| M02 Training-only supervision | Two-way distillation between streams; warping-trained, label-tuned flow encoder | Word labels only, prior n=193 (pattern match 193) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M03 Training and adaptation | Three-stage schedule, Adam | As in [[6]](#ref-6) | – | standard |
| M04 Use-time action | Overt speech video, audio unused | As in LRW | – | standard |
| M05 Sensors | Grayscale 88x88 lip crop | As in LRW | – | standard |
| M06 Processing and decoding | Grayscale + learned deformation-flow branches, product fusion | Frames only, prior LRW n=18 (pattern match 15) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | None (closed word classes) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW and LRW-1000 labels and splits | As in LRW | – | standard |
| M12 Evaluation | One top-1 value per benchmark, no run count | One top-1 value, no run count, prior LRW n=18 (pattern match 18) | [[5]](#ref-5) (2024): 93.2% LRW, 58.2% LRW-1000 | standard |
| M13 Device and cost | GFLOPs and parameters, no latency | No FLOPs, prior n=193 (pattern match 190) | [[8]](#ref-8) (2025): 2.0 GFLOPs, 88.1% LRW | standard |

## Where the claims outrun the evidence

- State of the art on LRW (§IV-E): 0.06 points, no spread, a higher prior unlisted [[3]](#ref-3).
- Flow "more effective" than optical flow (§IV-C): one dataset and front end; PWC-Net reached 82.93% in [[2]](#ref-2).
- "Substantial improvement" (Abstract): 1.12 LRW points (inference) in §IV-D, no capacity-matched control.
- Fusion: §I says averaging, Table IV multiplication; §IV-D says [[2]](#ref-2) sums features, which it concatenates (§3.1 there).
- Real time (§IV-C): FLOPs only, no latency.

## What the field needs next

- M06: two grayscale branches with the same fusion and distillation, with seeds, on both benchmarks.
- M06: deformation against PWC-Net flow on an equally pre-trained front end.
- M13: per-clip latency of flow network plus both branches on a named device.

## Questions for the authors

1. How many runs and seeds stand behind Tables I and III-VI?
2. Is 14.5 GFLOPs per frame pair or per clip, at what input size?
3. Was the flow network retrained on LRW-1000, and which LRW test crop was used?
4. Which fusion produced the results, averaging (§I) or multiplication (Table IV)?
5. Why does Table V omit Stafylakis et al. (2018)?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, education, enhancement or separation without recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; decoder studies with dataset titles added on reading [[4]](#ref-4); versions merged; target excluded. Dated by first public month against 2020-03: prior before 2019-09, [concurrent] 2019-09 to 2020-09, [later] after 2020-09. 610 unique studies: prior 193, [concurrent] 33, [later] 383, date unresolved 1. LRW / LRW-1000 subset: 100 unique (prior 18, [concurrent] 12, [later] 70). Counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators; counts "on reading" were classified from the passages. Same-group priors: [[4]](#ref-4) and Wang (2019), both cited by the target and both frames only; [[9]](#ref-9) is [concurrent].
- M06, visual-speech-optical-flow-input (published table reused). Inclusion rule: decoders of the shared population and its LRW subset classified by optical flow, deformation field or flow, warping reconstruction, and two-stream designs; prior and [concurrent] flow hits read. Ledger: 7345 unique studies slot-filled for M06, 1178 pattern match (published). Prior 193: optical flow 29 (used 11 on reading: 8 HMM or feature-based systems from 2003 to 2012 and 3 LRW decoders, [[3]](#ref-3), [[2]](#ref-2) and an earlier study by its first author; mention only 18; unclassified 0); deformation field 0; warping reconstruction 0. LRW subset prior 18: optical flow 7 hits, used 3, two-stream with motion 2. [Concurrent] 33: optical flow 8, all mention only; deformation field 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 0.67 (published).
- M02, knowledge-distillation-in-speech-decoding (published table reused). Inclusion rule: the shared population classified by knowledge distillation or teacher-student training and by mutual, bidirectional or online distillation; hits read. Ledger: 31 unique studies slot-filled for M02, 22 pattern match (published). Prior 193: distillation 1 hit (mention only), mutual 0. [Concurrent] 33: distillation 5 hits (used 3 with an ASR or same-architecture video teacher, mention 2), mutual 0. Read in full: [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0 (published).
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the LRW subset classified by run count or dispersion (hits read) and by the best visual-only accuracy without word boundaries. Ledger: 6960 unique studies slot-filled for M12, 155 pattern match (published). Prior 18: run variability 1 hit, 0 on reading. Best prior: LRW 84.33% [[3]](#ref-3), 84.07% [[2]](#ref-2), 83.0% [[6]](#ref-6); LRW-1000 38.19% [[4]](#ref-4). [Concurrent] 12: run variability 0 on reading; [[7]](#ref-7) 85.3% and 41.4%; [[9]](#ref-9) 83.30% and 38.64% (mouth crop). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 0.75 (published).
- M13, lipreading-compute-cost-reporting (published table reused). Inclusion rule: the shared population and its LRW subset classified by FLOPs, parameter counts and latency or real-time wording; prior FLOPs hits read. Ledger: 6075 unique studies slot-filled for M13, 238 pattern match (published). Prior 193: FLOPs 3 (all report model FLOPs on reading); LRW subset 1 of 18; measured latency of a neural lip reader on a named device 0. [Concurrent] 33: FLOPs 3. Read in full: [[8]](#ref-8). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [deformation-flow-based-two-stream-network-for-lip-reading.bib](deformation-flow-based-two-stream-network-for-lip-reading.bib).

1. <a id="ref-1"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Target. Read as arXiv:2003.05709v2 (13 Mar 2020); venue, pages and DOI checked against Crossref. [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
2. <a id="ref-2"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; grayscale and PWC-Net optical-flow I3D streams with ImageNet and Kinetics pre-training, 84.07% on LRW; cited by the target as [14]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
3. <a id="ref-3"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; optical flow tested on LRW with no gain; 15.67% error without word boundaries; not cited by the target. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
4. <a id="ref-4"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior, same group; LRW-1000 benchmark with a 3D+2D baseline at 38.19%; cited by the target as [17]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW and LRW-1000; frames only at test, audio-token supervision in training, three seeds. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; frames-only 3D convolution, ResNet and LSTM, 83.0% on LRW; the target’s training schedule; cited as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
7. <a id="ref-7"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). One ResNet-18 stream with a multi-scale TCN, 85.3% on LRW and 41.4% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
8. <a id="ref-8"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2508.17894](https://doi.org/10.48550/arXiv.2508.17894). arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Lightweight LRW models with full-model FLOPs and parameters for a stated input. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
9. <a id="ref-9"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Same group; mouth-crop single stream 83.30% on LRW and 38.64% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
