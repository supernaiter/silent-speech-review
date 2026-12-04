# Deformation Flow Based Two-Stream Network for Lip Reading

Jingyun Xiao, Shuang Yang, Yuanhang Zhang, Shiguang Shan, Xilin Chen. IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020), 2020. [doi:10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132) [arXiv:2003.05709](https://arxiv.org/abs/2003.05709)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000 video | As in LRW |  | ● Standard (LRW and LRW-1000 lineage.) |
| M02 Teacher signal | Two-way distillation between streams; warping-trained, label-tuned flow encoder | No distillation term, prior n=193 | 193 of 193 | ● Standard (No prior distillation between visual streams; +1.10 LRW and +0.47 LRW-1000 points, one-way variants below no distillation, no spread reported.) |
| M03 Train / calibrate | Three-stage schedule, Adam | As in [@stafylakis2017combining] |  | ● Standard (Schedule of Stafylakis and Tzimiropoulos (2017); LRW training only, no external pre-training.) |
| M04 Use-time act | Overt speech video, audio unused | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | Grayscale 88x88 lip crop | As in LRW |  | ● Standard (LRW lineage; no normalization stated.) |
| M06 Decoding | Grayscale + learned deformation-flow branches, product fusion | Frames only, prior LRW n=17 | 14 of 17 | ● Standard (Learned motion field new (0 of 193 prior); self-supervised flow ties PWC-Net flow in a comparable pipeline (77.24% against 77.23%); two-stream LRW gain 1.12 against 1.28 for a same-input pair.) |
| M07 Runtime aids | None (closed word classes) | As in LRW |  | ● Standard (No language model.) |
| M08 Output | One word class per clip | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW and LRW-1000 labels and splits | As in LRW |  | ● Standard (Speaker overlap not stated.) |
| M12 Evaluation | One top-1 value per benchmark, no run count | One top-1 value, no run count, prior LRW n=17 | 17 of 17 | ● Standard (LRW margin 0.06 points over the listed best; the prior 84.33% and 83.34% LRW results are not listed.) |
| M13 Hardware & limits | GFLOPs and parameters, no latency | No FLOPs, prior n=193 | 190 of 193 | ● Standard (Real-time wording covers DFN FLOPs only; no input size, unit or latency.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes visual processing (M06), adding a learned deformation-flow stream to grayscale frames, and training-only supervision (M02), adding two-way distillation between the streams; both are standard. No prior lip-reading decoder learns a motion field or distills between two visual streams (Appendix), but neither effect has a reported spread. The self-supervised flow ties a published PWC-Net stream in a comparable non-pretrained pipeline (77.24% against 77.23% [[2]](#ref-2)); the authors' own optical-flow baseline sits 9.42 points lower (inference). Without distillation the model scores 83.03% on LRW, below the prior 84.07% two-stream model [[2]](#ref-2) and the prior 84.33% single stream (inference) [[3]](#ref-3), which Table V omits; the 0.06-point LRW margin is about 15 of 25,000 test clips (inference), and the 3.74-point LRW-1000 gain over [[4]](#ref-4) is the firmer result. Today [[5]](#ref-5) [later] reaches 93.2% on LRW without word boundaries, with audio-token targets in training.

## Against the field, component by component

### M06 Processing: learned deformation-flow stream

**Usual approach:** frames only in 14 of 17 prior LRW / LRW-1000 decoders (pattern match, read; Appendix), as in [[6]](#ref-6); 3 test fixed-estimator flow, 1 drops it for lack of gain [[3]](#ref-3), 2 keep it as a second stream [[2]](#ref-2). The paper learns it by warping (§III-A).

**State of the art:** At the time 84.07% with flow and pre-trained I3D streams (2019) [[2]](#ref-2); today 93.2% (2024, three seeds, no word boundaries, audio-token targets) [[5]](#ref-5) [later], 9.07 points above the target (inference).

No deformation field appears in 193 prior or 33 [concurrent] decoders (pattern match, Appendix). Its edge over optical flow is small: in a shallow-3D + ResNet pipeline without pre-training PWC-Net flow scored 77.23% [[2]](#ref-2), level with the self-supervised flow and 2.20 points (inference) below the label-tuned flow (79.43%, Table I). The two-stream gain is 1.12 points on LRW and 2.90 on LRW-1000 (inference; Table III), against 1.57 for flow in that pipeline (inference) [[2]](#ref-2). A same-input pair of branches from the same institute gained 1.28 on LRW (inference) [[7]](#ref-7), so on LRW the gain does not separate input from ensembling. Verdict: standard.

### M02 Training-only supervision: bidirectional distillation

**Usual approach:** no distillation term in 193 of 193 prior decoders (1 mention, 0 used on reading), 0 mutual (pattern match; Appendix). The paper adds a temperature-20 loss in both directions (§III-C), citing no mutual-learning precedent.

**State of the art:** In the [concurrent] window 3 of 33 decoders distill from an ASR or same-architecture teacher, none between streams (Appendix); today (2024) [[5]](#ref-5) [later] supervises the encoder with audio tokens instead.

The loss adds 1.10 points on LRW and 0.47 on LRW-1000 (inference; Table III), but both one-way variants fall below no distillation, by 0.89 and 0.11 points (inference) in Table IV; no spread is reported (§IV). The text discloses label tuning of the flow encoder (§IV-C), yet §I and §V call the flow self-supervised. Verdict: standard.

### M12 Evaluation: LRW and LRW-1000 claims

**Usual approach:** one top-1 value, no run count, in 17 of 17 prior LRW / LRW-1000 decoders (Appendix), as here.

**State of the art:** LRW 93.2% (2024) [[5]](#ref-5) [later]; LRW-1000 48.09% without and 59.41% with word boundaries (2025) [[8]](#ref-8) [later], 6.16 points above the target like for like (inference).

Table V omits [[3]](#ref-3) (84.33%) and the 83.34% LRW of [[7]](#ref-7), which Table VI cites. In the [concurrent] window [[9]](#ref-9) reached 85.3% on LRW. Over the authors' grayscale branch the LRW-1000 gain is 3.37 (inference). Verdict: standard.

### M13 Device and cost: flow-network complexity

**Usual approach:** no FLOPs in 190 of 193 prior decoders; latency or real-time wording in 89 (mention count), with no measured per-clip time on a named device (Appendix).

**State of the art:** [[10]](#ref-10) [later] (2025): 2.0 GFLOPs for a full LRW model at 88.1%, for a stated 29-frame 88×88 input.

The flow network needs 14.5 GFLOPs against 635 for PWC-Net (Table II); with two branches the pipeline totals about 51.3 GFLOPs if units match (inference), with no input size. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 video | As in LRW | – | standard |
| M02 Training-only supervision | Two-way distillation between streams; warping-trained, label-tuned flow encoder | No distillation term, prior n=193 (pattern match 193) | [[5]](#ref-5) (2024): 93.2% LRW, audio-token targets | standard |
| M03 Training and adaptation | Three-stage schedule, Adam | As in [[6]](#ref-6) | – | standard |
| M04 Use-time action | Overt speech video, audio unused | As in LRW | – | standard |
| M05 Sensors | Grayscale 88x88 lip crop | As in LRW | – | standard |
| M06 Processing and decoding | Grayscale + learned deformation-flow branches, product fusion | Frames only, prior LRW n=17 (pattern match 14) | [[5]](#ref-5) (2024): 93.2% LRW, no word boundaries, audio-token targets | standard |
| M07 Lexicon and LM | None (closed word classes) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW and LRW-1000 labels and splits | As in LRW | – | standard |
| M12 Evaluation | One top-1 value per benchmark, no run count | One top-1 value, no run count, prior LRW n=17 (pattern match 17) | [[5]](#ref-5) (2024): 93.2% LRW; [[8]](#ref-8) (2025): 48.09% LRW-1000 without word boundaries | standard |
| M13 Device and cost | GFLOPs and parameters, no latency | No FLOPs, prior n=193 (pattern match 190) | [[10]](#ref-10) (2025): 2.0 GFLOPs, 88.1% LRW | standard |

## Where the claims outrun the evidence

- State of the art on LRW (§IV-E): 0.06 points, no spread, a higher prior unlisted [[3]](#ref-3).
- "Obvious improvement" of two-way distillation (§IV-D): one-way variants fall below none (Table IV).
- Flow "more effective" than optical flow (§IV-C): the gap to PWC-Net in a comparable pipeline is 0 to 2.20 points (inference) [[2]](#ref-2).
- Fusion: §I says averaging, §IV-D multiplication; §IV-D says [[2]](#ref-2) sums features, which it concatenates.
- "Possible to use DFN in real-time applications" (§IV-C): FLOPs of DFN only, no latency.

## What the field needs next

- M06: two grayscale branches with the same fusion and distillation, with seeds.
- M06: deformation against PWC-Net flow on an equally pre-trained front end.
- M13: per-clip latency of flow network plus both branches on a named device.

## Questions for the authors

1. How many runs and seeds stand behind Tables I and III-VI?
2. Is 14.5 GFLOPs per frame pair or per clip, at what input size?
3. Was the flow network retrained on LRW-1000, and which LRW test crop was used?
4. Why does Table V omit Stafylakis et al. (2018) and Wang (2019)?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, education, enhancement or separation without recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; decoder studies with dataset titles added on reading [[4]](#ref-4); versions merged; target excluded. Dated by first public month against 2020-03: prior before 2019-09, [concurrent] 2019-09 to 2020-09, [later] after 2020-09. 610 unique studies: prior 193, [concurrent] 33, [later] 383, date unresolved 1. LRW / LRW-1000 subset: 99 unique (prior 17, [concurrent] 12, [later] 70; a TCD-TIMIT decoder naming LRW only in a corpus table removed on reading). Counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators; counts "on reading" were classified from the passages. Same-group priors: [[4]](#ref-4) and [[7]](#ref-7), both cited by the target and both frames only ([[7]](#ref-7) with two same-input branches); same-group [concurrent]: [[11]](#ref-11), Zhao et al. (84.41% LRW) and Luo et al. (83.5% LRW), all 2020-03.
- M06, visual-speech-optical-flow-input (published table reused). Inclusion rule: decoders of the shared population and its LRW subset classified by optical flow, deformation field or flow, warping reconstruction, and two-stream designs; prior and [concurrent] flow hits read. Ledger: 7345 unique studies slot-filled for M06, 1178 pattern match (published). Prior 193: optical flow 29 (used 11 on reading: 8 HMM or feature-based systems from 2003 to 2012 and 3 LRW decoders, [[3]](#ref-3), [[2]](#ref-2) and an earlier study by its first author; mention only 18; unclassified 0); deformation field 0; warping reconstruction 0. LRW subset prior 17: optical flow 7 hits, tested 3 (dropped 1, second stream 2), two-stream with motion 2; same-input two branches 1 [[7]](#ref-7). [Concurrent] 33: optical flow 8, all mention only; deformation field 0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5). Known-item recall 0.67 (published).
- M02, knowledge-distillation-in-speech-decoding (published table reused). Inclusion rule: the shared population classified by knowledge distillation or teacher-student training and by mutual, bidirectional or online distillation; hits read. Ledger: 31 unique studies slot-filled for M02, 22 pattern match (published). Prior 193: distillation 1 hit (mention only), mutual 0. Distillation precedents from action recognition and audio-visual recognition fall outside this decoder population. [Concurrent] 33: distillation 5 hits (used 3 with an ASR or same-architecture video teacher, mention 2), mutual 0. Read in full: [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0 (published).
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the LRW subset classified by run count or dispersion (hits read) and by the best visual-only accuracy without word boundaries. Ledger: 6960 unique studies slot-filled for M12, 155 pattern match (published). Prior 17: run variability 1 hit, 0 on reading. Best prior: LRW 84.33% [[3]](#ref-3), 84.07% [[2]](#ref-2), 83.34% [[7]](#ref-7), 83.0% [[6]](#ref-6); LRW-1000 38.19% [[4]](#ref-4). [Concurrent] 12: run variability 0 on reading; [[9]](#ref-9) 85.3% and 41.4%; [[11]](#ref-11) 83.30% and 38.64% (mouth crop). Later LRW-1000: [[8]](#ref-8) 48.09% without and 59.41% with word boundaries; [[5]](#ref-5) 58.2% with audio-token targets, boundaries not stated. Read in full: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[9]](#ref-9), [[11]](#ref-11), [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8). Known-item recall 0.75 (published).
- M13, lipreading-compute-cost-reporting (published table reused). Inclusion rule: the shared population and its LRW subset classified by FLOPs, parameter counts and latency or real-time wording; prior FLOPs hits read. Ledger: 6075 unique studies slot-filled for M13, 238 pattern match (published). Prior 193: FLOPs 3 (all report model FLOPs on reading); LRW subset 1 of 17; latency or real-time wording 89 (mention count); measured per-clip latency of a neural lip reader on a named device 0 (closest: MobiVSR states CPU timing over 5000 runs and tabulates energy per inference). [Concurrent] 33: FLOPs 3. Read in full: [[10]](#ref-10). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Target. arXiv:2003.05709v2 (13 Mar 2020); FG 2020, pp. 364-370. [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
2. <a id="ref-2"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; grayscale and PWC-Net optical-flow I3D streams with ImageNet and Kinetics pre-training, 84.07% on LRW; cited by the target as [14]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
3. <a id="ref-3"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; optical flow tested on LRW with no gain; 15.67% error without word boundaries; not cited by the target. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
4. <a id="ref-4"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior, same group; LRW-1000 benchmark with a 3D+2D baseline at 38.19%; cited by the target as [17]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW and LRW-1000; frames only at test, audio-token supervision in training, three seeds. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; frames-only 3D convolution, ResNet and LSTM, 83.0% on LRW; the target’s training schedule; cited as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
7. <a id="ref-7"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior, same institute; two same-input branches (DenseNet-3D, ResNet-34), 82.98% against 81.70% each on LRW; full model 83.34% LRW, 36.91% LRW-1000; cited by the target as [13]. [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
8. <a id="ref-8"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). State of the art on LRW-1000: 48.09% without and 59.41% with word boundaries. [later] [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
9. <a id="ref-9"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). One ResNet-18 stream with a multi-scale TCN, 85.3% on LRW and 41.4% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
10. <a id="ref-10"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2508.17894](https://doi.org/10.48550/arXiv.2508.17894). arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Lightweight LRW models with full-model FLOPs and parameters for a stated input. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
11. <a id="ref-11"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Same group; mouth-crop single stream 83.30% on LRW and 38.64% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)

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
- [`components/M06/visual-speech-optical-flow-input.csv`](../../components/M06/visual-speech-optical-flow-input.csv): M06 topic "visual-speech-optical-flow-input", every candidate paper with its decision (7345 slot-filled, 1178 pattern match, usual design in 163, 7 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)
- [`components/M13/lipreading-compute-cost-reporting.csv`](../../components/M13/lipreading-compute-cost-reporting.csv): M13 topic "lipreading-compute-cost-reporting", every candidate paper with its decision (6075 slot-filled, 238 pattern match, usual design in 3, 5 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels (M02) replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech (M06) is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout (M03) is ahead but untested on mouth crops; the face RoI (M05) is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/) (2020). Recognizer-to-lip-reader distillation (M02) is ahead of the prior record and repeats over two datasets and three teachers; the audio rationale is untested and the LRS2 state-of-the-art claim fails.
- [Learn an Effective Lip Reading Model without Pains](../learn-an-effective-lip-reading-model-without-pains/) (2020). Training tricks (M03), alignment and LRW-1000 window (M05), SE front end (M06): all standard; 85.0% LRW without word boundaries trails a prior 85.3%; most headline gain is word boundaries.
- [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/) (2020). Lip2Wav's per-speaker natural corpus (M03) is ahead; its attention decoder (M06) is standard, since LipSound had one in 2019; two Table 2 baseline WERs match another recognizer's values.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
