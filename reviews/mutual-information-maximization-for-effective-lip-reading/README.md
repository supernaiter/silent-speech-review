# Mutual Information Maximization for Effective Lip Reading

Xing Zhao, Shuang Yang, Shiguang Shan, Xilin Chen. IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020), 2020. [doi:10.1109/FG47880.2020.00133](https://doi.org/10.1109/FG47880.2020.00133) [arXiv:2003.06439](https://arxiv.org/abs/2003.06439)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000 video | As in LRW |  | ● Standard (LRW and LRW-1000 lineage.) |
| M02 Teacher signal | Label-conditioned MI discriminators on front-end patches (LMIM) and pooled sequence (GMIM) | Word-label cross-entropy only, no MI term, prior LRW n=17 | 17 of 17 | ● Standard (No prior decoder trains a neural MI estimator against the word label (0 of 193; whole wiki 0 of 31 hits); label MI used in 5 prior decoders; LMIM is the Deep InfoMax local objective with the label; +1.19 LRW and +0.34 LRW-1000 points, no spread reported.) |
| M03 Train / calibrate | End-to-end Adam; GMIM stage with front end fixed, then joint | As in [@petridis2018endtoend] |  | ● Standard (Global average pooling removes separate front-end and back-end stages.) |
| M04 Use-time act | Pre-segmented word clips, no boundary input | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | 88x88 mouth crop (LRW) or resized mouth region (LRW-1000) | As in LRW |  | ● Standard (LRW lineage; colour handling and normalization not stated.) |
| M06 Decoding | ResNet-18 + 3-layer Bi-GRU; LSTM frame weights kept at test | No learned frame weighting, prior LRW n=17 | 13 of 17 | ● Standard (Learned frame weights already used on LRW (Wang 2019; Chung et al. 2017); GMIM +1.08 LRW and +0.10 LRW-1000 points, confounded with the added LSTM and extra stage.) |
| M07 Runtime aids | None (closed word classes) | As in LRW |  | ● Standard (No language model.) |
| M08 Output | One word class per clip | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW and LRW-1000 labels and splits | As in LRW |  | ● Standard (Speaker overlap not stated.) |
| M12 Evaluation | One top-1 value per benchmark, no run count | One top-1 value, no run count, prior LRW n=17 | 17 of 17 | ● Standard (LRW margin 0.08 points over a cited but untabulated prior 84.33%; baseline 82.14% (ResNet-18) below the prior 83.0% (ResNet-34).) |
| M13 Hardware & limits | No cost or latency; weighting LSTM added at test | As in LRW |  | ● Standard (Cost of the added LSTM not reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02), adding label-conditioned mutual-information discriminators on front-end patches and the pooled sequence, and visual processing (M06), adding learned frame weights; both are standard. No prior lip-reading decoder trains a neural MI estimator against the word label (0 of 193, Appendix), but LMIM is the local objective of [[2]](#ref-2) with the label in place of the global feature, label MI was already a lip-reading criterion [[3]](#ref-3), and learned frame weights were already used on LRW [[4]](#ref-4). The gains are 2.27 points on LRW and 0.44 on LRW-1000 (inference), no spread reported, from a baseline 2.19 points below the best prior single stream (inference) [[5]](#ref-5). The LRW state-of-the-art claim rests on 0.08 points over that untabulated 84.33% (inference), about 20 of 25,000 test clips (inference). Today [[6]](#ref-6) [later] reaches 93.2% on LRW without word boundaries, with audio-token targets in training (three seeds).

## Against the field, component by component

### M02 Training-only supervision: label mutual-information discriminators

**Usual approach:** word-label cross-entropy only; MI named in 0 of 17 prior LRW / LRW-1000 decoders (pattern match, Appendix), as in [[7]](#ref-7), which applies the label at every time step. The paper adds discriminators scoring features with true or shuffled labels (§III-B).

**State of the art:** [[6]](#ref-6) [later] (2024) uses a training-only audio-token target and reaches 93.2% on LRW (three seeds), 8.79 points above the target (inference).

Of 193 prior decoders, 5 use label MI (Appendix): for feature selection [[8]](#ref-8) and as the MMI criterion of a visual DNN [[3]](#ref-3); neither is cited. The target takes its estimator from [[2]](#ref-2) and f-GAN (§III-B) and presents per-patch MI as a departure from "most existing work" (§III-B), yet [[2]](#ref-2) already maximizes MI between a representation and every patch with a concatenate-and-1x1-convolve discriminator; the new step is the word label. No auxiliary per-frame cross-entropy control is run (Tables I-IV). LMIM adds 1.19 points on LRW (6.7% relative error reduction) and 0.34 on LRW-1000 (inference). Verdict: standard, because label MI is a prior criterion (5 of 193), the local form comes from the cited source, and the two-dataset gains have no spread.

### M06 Processing: learned frame weighting with GMIM

**Usual approach:** no learned frame weighting in 13 of 17 prior LRW / LRW-1000 decoders (pattern match, read; Appendix); the target's baseline averages Bi-GRU outputs (§III-C). The paper adds an LSTM weighting each frame, kept at test (Fig. 4).

**State of the art:** [[6]](#ref-6) [later] (2024): 93.2% on LRW without and 95.0% with word boundaries, so supplied boundaries still add 1.8 points (inference).

The authors credit attention that selects key frames to [[9]](#ref-9) (§II-A), but not the frame weights that "select important frames" in [[4]](#ref-4), cited only for its 2D and 3D features. GMIM adds 1.08 points on LRW and 0.10 on LRW-1000 (inference); the authors explain the small LRW-1000 gain by fewer useless frames (§IV-F) and fix the front end "for the sake of fairness" (§IV-E), yet the comparison adds an LSTM and a training stage, with no row training the weighting without GMIM. Verdict: standard.

### M12 Evaluation: LRW and LRW-1000 claims

**Usual approach:** one top-1 value per system, no run count, in 17 of 17 prior LRW / LRW-1000 decoders (Appendix), as here.

**State of the art:** LRW 93.2% (2024) [[6]](#ref-6) [later]; LRW-1000 48.09% without and 59.41% with word boundaries [[10]](#ref-10) [later], 58.2% with audio-token targets, boundaries not stated [[6]](#ref-6).

The claim is limited to no extra data or pre-trained models (§I), which excludes [[11]](#ref-11), but not the 84.33% of [[5]](#ref-5), which §II-A describes only by its word-boundary variant. The no-MI baseline (82.14%, ResNet-18, 88x88) sits below the 83.0% of [[7]](#ref-7) (ResNet-34, 112x112); the authors concede it "is not the best" (§IV-F). On LRW-1000 the baseline alone beats the prior 38.19% [[12]](#ref-12) by 0.16 points (inference). [Concurrent]: [[13]](#ref-13) 85.3% and 41.4%; same-group mouth-crop [[14]](#ref-14) 83.30% and 38.64%, [[15]](#ref-15) 84.13% and 41.93%, [[16]](#ref-16) 83.5% and 38.7%. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 video | As in LRW | – | standard |
| M02 Training-only supervision | Label-conditioned MI discriminators on front-end patches (LMIM) and pooled sequence (GMIM) | Word-label cross-entropy only, no MI term, prior LRW n=17 (pattern match 17) | [[6]](#ref-6) (2024): 93.2% LRW, audio-token training targets | standard |
| M03 Training and adaptation | End-to-end Adam; GMIM stage with front end fixed, then joint | As in [[17]](#ref-17) | – | standard |
| M04 Use-time action | Pre-segmented word clips, no boundary input | As in LRW | – | standard |
| M05 Sensors | 88x88 mouth crop (LRW) or resized mouth region (LRW-1000) | As in LRW | – | standard |
| M06 Processing and decoding | ResNet-18 + 3-layer Bi-GRU; LSTM frame weights kept at test | No learned frame weighting, prior LRW n=17 (pattern match 13) | [[6]](#ref-6) (2024): 93.2% LRW without, 95.0% with word boundaries | standard |
| M07 Lexicon and LM | None (closed word classes) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW and LRW-1000 labels and splits | As in LRW | – | standard |
| M12 Evaluation | One top-1 value per benchmark, no run count | One top-1 value, no run count, prior LRW n=17 (pattern match 17) | [[6]](#ref-6) (2024): 93.2% LRW; [[10]](#ref-10) (2025): 48.09% LRW-1000 without, 59.41% with word boundaries | standard |
| M13 Device and cost | No cost or latency; weighting LSTM added at test | As in LRW | – | standard |

## Where the claims outrun the evidence

- "New state-of-the-art" on LRW (§IV-F): 0.08 points over a cited, untabulated prior [[5]](#ref-5), no spread (inference).
- "Unsupervised way, because we never need any extra data" (§III-B): the same section feeds the one-hot label to the discriminator.
- Fine-grained features (§IV-D): Table II shows 10 chosen classes; at 50 test clips per class [[7]](#ref-7), each 4-12 point gain is 2-6 clips (inference). The text pairs POLITICAL with POLITICIANS, the table with POLITICS.
- "About 1.21%" LMIM gain (§IV-F) against 1.19 points in Table III.

## What the field needs next

- M02: LMIM against an equally weighted per-frame cross-entropy, with seeds.
- M06: the weighting LSTM without GMIM, same extra stage.
- M12: both terms on a baseline at 84% or more on LRW, such as [[13]](#ref-13).

## Questions for the authors

1. How many runs and seeds stand behind Tables I-IV?
2. Which split do Tables I-IV report, and how were checkpoints selected?
3. What did GMIM reach with a fixed front end (§IV-E)?
4. Why is the 84.33% of [[5]](#ref-5) absent from Table III, and are frames grayscale?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; decoder studies with dataset titles added on reading [[12]](#ref-12); versions merged; target excluded. Dated by first public month against 2020-03: prior before 2019-09, [concurrent] 2019-09 to 2020-09, [later] after 2020-09. 610 unique studies: prior 193, [concurrent] 33, [later] 383, date unresolved 1. LRW / LRW-1000 subset: 99 unique (prior 17, [concurrent] 12, [later] 70). Counts are full-text mention counts (pattern match, reference lists removed, upper bounds); counts "on reading" were classified from the passages. Same-group or same-institute priors: [[12]](#ref-12) (no MI, no frame weighting), [[4]](#ref-4) (frame attention), [[18]](#ref-18) (attention mask on front-end features); none uses MI. Same-group [concurrent]: [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), all 2020-03.
- M02, word-lipreading-mutual-information-training-objectives. Inclusion rule: the shared population and its LRW subset classified by whether the text names mutual information and, on reading, whether label MI is used in training or feature selection; plus a full-text step over the whole wiki (all signal types). Ledger: 31 unique studies slot-filled for M02, 156 pattern match. Prior LRW 17: MI 0. Prior 193: MI 18; label MI used 5 (feature selection 4, MMI sequence training 1 [[3]](#ref-3)), other MI use 5, mention only 8, unclassified 0; neural MI estimator against the label 0. [Concurrent] 33: MMI used 1, mention 1. Whole wiki, 7,388 unique studies, MI-objective pattern: 31 prior or date-unresolved hits, all read (MMI training or mention 11, label-MI feature selection 4, MI between modalities 5, analysis or other 8, false hits 3); neural MI estimator trained against a class label 0. Named by citation in the target: [[2]](#ref-2) (local objective, Sec. 3.2), [[19]](#ref-19) (estimator form), [[20]](#ref-20) (word MI in talking-face generation). Read in full: [[8]](#ref-8), [[3]](#ref-3), [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6).
- M06, word-lipreading-temporal-frame-weighting. Inclusion rule: the LRW subset classified by temporal attention, attention pooling, frame weighting, key frames or self-attention. Ledger: 7345 unique studies slot-filled for M06, 156 pattern match. Prior 17: 7 hits, used 3 ([[4]](#ref-4), [[18]](#ref-18), a Transformer encoder), mention only 4; attention decoder added on reading [[9]](#ref-9); used 4, none 13. [Concurrent] 12: 7 hits, used 4. [Later] 70: 39 (mention count). Read in full: [[4]](#ref-4), [[9]](#ref-9), [[6]](#ref-6).
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the LRW subset classified by run count or dispersion and by the best visual-only accuracy without word boundaries. Ledger: 6960 unique studies slot-filled for M12, 155 pattern match (published). Prior 17: run variability 0 on reading. Best prior: LRW 84.33% [[5]](#ref-5), 84.07% with pre-training [[11]](#ref-11), 83.34% [[4]](#ref-4), 83.0% [[7]](#ref-7); LRW-1000 38.19% [[12]](#ref-12). Base architecture: [[17]](#ref-17). Read in full: [[5]](#ref-5), [[11]](#ref-11), [[4]](#ref-4), [[7]](#ref-7), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[6]](#ref-6), [[10]](#ref-10). Known-item recall 0.75 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhao, X., Yang, S., Shan, S., Chen, X. “Mutual Information Maximization for Effective Lip Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 420-427. doi:[10.1109/FG47880.2020.00133](https://doi.org/10.1109/FG47880.2020.00133). arXiv:[2003.06439](https://arxiv.org/abs/2003.06439). Target. arXiv:2003.06439v1 (13 Mar 2020); FG 2020, pp. 420-427. [wiki: arxiv-2003.06439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.06439/article.md)
2. <a id="ref-2"></a>Hjelm, R. D., Fedorov, A., Lavoie-Marchildon, S., Grewal, K., Bachman, P., Trischler, A., et al. “Learning Deep Representations by Mutual Information Estimation and Maximization.” *International Conference on Learning Representations (ICLR)*, 2019. doi:[10.48550/arXiv.1808.06670](https://doi.org/10.48550/arXiv.1808.06670). arXiv:[1808.06670](https://arxiv.org/abs/1808.06670). Prior, named by citation (the target's ref. [9]); Deep InfoMax: local objective maximizing MI between a representation and every feature-map patch, Jensen-Shannon estimator after f-GAN.
3. <a id="ref-3"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech*, 2017, 3657-3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Prior; visual DNN lip reader trained with the MMI sequence criterion (mutual information between observations and word sequences); not cited by the target. [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
4. <a id="ref-4"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior, same institute; temporal attention weighting each frame in a Bi-ConvLSTM; 83.34% LRW, 36.91% LRW-1000; cited by the target as [23]. [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; ResNet and Bi-LSTM without word boundaries, 15.67% error (84.33%) on LRW; cited by the target as [19] but not in its tables. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW; audio-token targets in training, frames only at test, three seeds. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
7. <a id="ref-7"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; ResNet-34 and Bi-LSTM on 112x112 crops, word label at every time step, 83.0% on LRW; cited by the target as [20]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
8. <a id="ref-8"></a>Scanlon, P., Potamianos, G., Libal, V., Chu, S. M. “Mutual Information Based Visual Feature Selection for Lipreading.” *Proc. Interspeech 2004 (ICSLP)*, 2004, 2037-2040. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423). Prior; visual features selected by their mutual information with the speech classes, HMM recognizer; not cited by the target. [wiki: isca-scanlon04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04-interspeech/article.md) [wiki: isca-scanlon04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04_interspeech/article.md)
9. <a id="ref-9"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; attention vectors select the relevant period of the visual sequence, evaluated on LRW; cited by the target as [5]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
10. <a id="ref-10"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). State of the art on LRW-1000 without word boundaries (48.09%). [later] [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
11. <a id="ref-11"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; two-stream I3D with optical flow and ImageNet and Kinetics pre-training, 84.07% on LRW; outside the target's no-pre-training comparison condition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
12. <a id="ref-12"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior, same group; LRW-1000 benchmark with a 3D+2D baseline at 38.19%; cited by the target as [25]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
13. <a id="ref-13"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Single ResNet-18 stream with a multi-scale TCN, 85.3% on LRW and 41.4% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
14. <a id="ref-14"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Same group; mouth crop 88x88 83.30% on LRW and 38.64% on LRW-1000 (face with Cutout 85.02% and 45.24%). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
15. <a id="ref-15"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Same group; deformation-flow two-stream model, 84.13% on LRW and 41.93% on LRW-1000. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deformation-flow-based-two-stream-network-for-lip-reading) [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
16. <a id="ref-16"></a>Luo, M., Yang, S., Shan, S., Chen, X. “Pseudo-Convolutional Policy Gradient for Sequence-to-Sequence Lip-Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020. arXiv:[2003.03983](https://arxiv.org/abs/2003.03983). Same group; 83.5% on LRW and 38.7% on LRW-1000. [concurrent] [wiki: arxiv-2003.03983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03983/article.md)
17. <a id="ref-17"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; visual-only 82.0% on LRW; the target's base architecture [16]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
18. <a id="ref-18"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1810.06178](https://doi.org/10.48550/arXiv.1810.06178). arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior, same institute; soft attention mask on front-end features, LRW. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
19. <a id="ref-19"></a>Nowozin, S., Cseke, B., Tomioka, R. “f-GAN: Training Generative Neural Samplers using Variational Divergence Minimization.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2016, 271-279. doi:[10.48550/arXiv.1606.00709](https://doi.org/10.48550/arXiv.1606.00709). arXiv:[1606.00709](https://arxiv.org/abs/1606.00709). Prior, named by citation (the target's ref. [14]); source of the Jensen-Shannon divergence estimator form.
20. <a id="ref-20"></a>Zhu, H., Zheng, A., Huang, H., He, R. “High-Resolution Talking Face Generation via Mutual Information Approximation.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1812.06589](https://doi.org/10.48550/arXiv.1812.06589). arXiv:[1812.06589](https://arxiv.org/abs/1812.06589). Prior, named by citation (the target's ref. [27]); maximizes MI between word and face or audio distributions in talking-face generation.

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
- [`components/M02/word-lipreading-mutual-information-training-objectives.csv`](../../components/M02/word-lipreading-mutual-information-training-objectives.csv): M02 topic "word-lipreading-mutual-information-training-objectives", every candidate paper with its decision (31 slot-filled, 156 pattern match, usual design in 17, 4 read in full)
- [`components/M06/word-lipreading-temporal-frame-weighting.csv`](../../components/M06/word-lipreading-temporal-frame-weighting.csv): M06 topic "word-lipreading-temporal-frame-weighting", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 13, 5 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels (M02) replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech (M06) is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout (M03) is ahead but untested on mouth crops; the face RoI (M05) is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream (M06) and two-way distillation (M02): standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/) (2020). Recognizer-to-lip-reader distillation (M02) is ahead of the prior record and repeats over two datasets and three teachers; the audio rationale is untested and the LRS2 state-of-the-art claim fails.
- [Learn an Effective Lip Reading Model without Pains](../learn-an-effective-lip-reading-model-without-pains/) (2020). Training tricks (M03), alignment and LRW-1000 window (M05), SE front end (M06): all standard; 85.0% LRW without word boundaries trails a prior 85.3%; most headline gain is word boundaries.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
