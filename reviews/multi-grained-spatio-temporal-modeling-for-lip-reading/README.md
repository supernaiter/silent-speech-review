# Multi-Grained Spatio-temporal Modeling for Lip-reading

Chenhao Wang. British Machine Vision Conference (BMVC), 2019. [arXiv:1908.11618](https://arxiv.org/abs/1908.11618)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000 broadcast video | As in LRW |  | ● Standard (Benchmark lineage.) |
| M02 Teacher signal | Word-class labels only | As in LRW |  | ● Standard (Benchmark lineage.) |
| M03 Train / calibrate | Branches trained first, then end to end | Staged training, as in 3D+2D |  | ● Standard (Two-branch rows add end-to-end fine-tuning to converged branches (Sec. 4.2); no matched-schedule single-branch row.) |
| M04 Use-time act | Overt speech, audio unused | As in LRW |  | ● Standard (Benchmark lineage.) |
| M05 Sensing | 88x88 mouth crop | As in LRW |  | ● Standard (Benchmark lineage; LRW-1000 colour input unclear (Sec. 4.2).) |
| M06 Decoding | ResNet-34 + DenseNet-3D in parallel, mask fusion, Bi-ConvLSTM | 3D conv + ResNet 8/12, recurrent 12/12 prior LRW (mention count) |  | ● Standard (2D/3D trunk pairing in 0 of 179 and ConvLSTM in 0 of 179 prior decoders (Appendix); LRW gains of 0.17 to 1.28 points, no spread, no concatenation control.) |
| M07 Runtime aids | None (closed-set softmax) | As in LRW |  | ● Standard (Benchmark lineage.) |
| M08 Output | One word class per clip | As in LRW |  | ● Standard (Benchmark lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | LRW and LRW-1000 labels and splits | As in LRW |  | ● Standard (Benchmark lineage.) |
| M12 Evaluation | Top-1, no run count; mixed baselines | One value, no run count, 12/12 prior LRW |  | ● Standard (Protocol as in the field; the state-of-the-art claim fails against 84.33% on LRW and the 38.19% listed in Table 2(b); Table 1 mixes copied and reproduced baselines.) |
| M13 Hardware & limits | No parameter count or FLOPs | Not compared |  | ● Standard (A second front-end network is added without a cost figure.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the visual model (M06): ResNet-34 and DenseNet-3D trunks in parallel, mixed by a learned mask, then a Bi-ConvLSTM with forward input attention. Both are standard: no prior lip-reading decoder paired 2D and 3D trunks or used a ConvLSTM (Appendix), but each adds 0.17 to 1.28 points on LRW with no spread reported, on LRW-1000 the Bi-ConvLSTM loses 0.36 points and the fusion trails only a copied baseline (Table 1), and no row fuses the branches without the mask. The state-of-the-art claim (§5) fails on both benchmarks: [[2]](#ref-2) had published 84.33% on LRW without word boundaries or external data, 0.99 points above the target's 83.34%<!--calc-->, and on LRW-1000 the target's 36.91% is below the 38.19% its own Table 2 lists for the same group's 3D+2D model [[3]](#ref-3). Today [[4]](#ref-4) [later] reaches 93.2% on LRW and 58.2% on LRW-1000, trained with audio-token targets and without word boundaries.

## Against the field, component by component

### M06 Processing: parallel 2D/3D front end and Bi-ConvLSTM back end

**Usual approach:** One path, a shallow 3D convolution into a 2D ResNet, then a recurrent back end on pooled frame vectors: co-mentioned in 8 of 12 prior LRW / LRW-1000 decoders, recurrent units in 12 of 12 (mention counts; Appendix), as in [[5]](#ref-5) and the 3D+2D model of [[3]](#ref-3). The paper keeps that 3D stem, adds a DenseNet-3D trunk beside the ResNet-34, mixes them with a sigmoid mask (Eq. 1) and keeps spatial maps through the Bi-ConvLSTM.

**State of the art:** At the time 84.33% on LRW [[2]](#ref-2)<!--calc-->, one path, no word boundaries or external data; in the [concurrent] window [[6]](#ref-6) reached 85.3% on LRW and 41.4% on LRW-1000. In 2024 [[4]](#ref-4) [later] reaches 93.2% (three seeds) with audio-token targets.

None of the 12 prior LRW / LRW-1000 decoders runs parallel visual branches, and none of the 179 prior lip-reading decoders pairs 2D and 3D trunks, though raw and difference-image streams were fused before [[7]](#ref-7) (Appendix). The motivation (§2: two-stream action recognition) follows the same group's LRW-1000 paper, co-written by the author, which credited 2D layers with "extracting fine-grained features in the spatial domain" [[3]](#ref-3) (Sec. V-C). In the [concurrent] window two parallel 3D streams on frames and flow reached 84.07% with Kinetics pre-training [[8]](#ref-8). Fusion adds 1.28 points on LRW over either branch (81.70% to 82.98%, Table 1), a 7.0% relative error reduction<!--calc-->; on LRW-1000 it is 1.71 points below the 38.19% copied from [[3]](#ref-3) (112-pixel input, LRW pre-training) but 2.70 above the authors' own 33.78%, Table 2(b)<!--calc-->. The two-branch rows also start from converged branches (§4.2), add a network with no parameter count, and lack a concatenation control.

The "for the first time" ConvLSTM claim (§1) holds against prior work (0 of 179, Appendix); the 2017 study that [[2]](#ref-2) names as using one states that it did not use one [[9]](#ref-9) (Sec. 3.2). But four months earlier, in the [concurrent] window, a bidirectional ConvLSTM network reached 83.4% on LRW without external data [[10]](#ref-10), above the target's 83.15% for two-branch + Bi-ConvLSTM. The Bi-ConvLSTM adds 0.17 points on LRW and loses 0.36 on LRW-1000 against Bi-GRU, and forward input attention adds 0.19 and 0.79, Table 1<!--calc-->. On 25,000 LRW test clips 0.17 points is about 42 clips, with no test or spread<!--calc-->, yet §4.3 calls it a significant improvement, and it loses on LRW-1000. Verdict: standard; the 2D/3D pairing and the ConvLSTM were new in lip reading, but small LRW gains and one LRW-1000 loss, with no spread, are not repetition.

### M12 Evaluation: LRW and LRW-1000 comparison

**Usual approach:** One top-1 test accuracy per system, no run count or spread, in 12 of 12 prior LRW / LRW-1000 decoders (Appendix), as here.

**State of the art:** 93.2% on LRW and 58.2% on LRW-1000 (2024) [[4]](#ref-4) [later], 9.86 and 21.29 points above the target<!--calc-->, with audio-token targets and no word boundaries; without audio, 48.09% on LRW-1000 (2025) [[11]](#ref-11) [later].

Table 2 omits the prior [[2]](#ref-2) (15.67% error without word boundaries, its Table 6). The "1.6%" gain (§4.4) is over the authors' reproduction (81.70%) of [[12]](#ref-12), which published 82.0%; over the 83.0% of [[5]](#ref-5) the margin is 0.34 points<!--calc-->. The authors themselves call the LRW result "marginally better" (§4.3) and blame their weaker 3D+2D reproduction (33.78%) on omitted fully-connected layers and three-stage training (§4.4); §5 still claims state of the art on both. Table 1's DenseNet-3D LRW value (81.70%) is 3.7 points above the 78.0% in [[3]](#ref-3), unexplained<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 broadcast video | As in LRW | – | standard |
| M02 Training-only supervision | Word-class labels only | As in LRW | – | standard |
| M03 Training and adaptation | Branches trained first, then end to end | Staged training, as in 3D+2D | – | standard |
| M04 Use-time action | Overt speech, audio unused | As in LRW | – | standard |
| M05 Sensors | 88x88 mouth crop | As in LRW | – | standard |
| M06 Processing and decoding | ResNet-34 + DenseNet-3D in parallel, mask fusion, Bi-ConvLSTM | 3D conv + ResNet 8/12, recurrent 12/12 prior LRW (mention count) | [[4]](#ref-4) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | None (closed-set softmax) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW and LRW-1000 labels and splits | As in LRW | – | standard |
| M12 Evaluation | Top-1, no run count; mixed baselines | One value, no run count, 12/12 prior LRW | [[4]](#ref-4) (2024): 93.2% LRW, 58.2% LRW-1000, audio-token targets | standard |
| M13 Device and cost | No parameter count or FLOPs | Not compared | – | standard |

## Where the claims outrun the evidence

- State of the art on two datasets (§5): below [[2]](#ref-2) on LRW and below the 38.19% in its own Table 2(b).
- Mask over concatenation (§1): only the Fig. 3 visualisation.
- Forward input attention is credited to Table 2 (§4.3), which has no isolating row; §4.3 also calls the accuracies an error rate.

## What the field needs next

- M06: concatenation and capacity-matched two-branch controls, one schedule, several seeds, both benchmarks.
- M06: Bi-ConvLSTM against Bi-GRU and the network of [[10]](#ref-10) under one front end.
- M12: re-run every LRW-1000 baseline under one protocol, with seeds and spread.

## Questions for the authors

1. How many runs and seeds stand behind each Table 1 and Table 2 row?
2. Were LRW-1000 inputs RGB (§4.2) or grayscale, and how many test clips were scored?
3. Were word boundaries used, and which data chose the checkpoint?
4. What are the parameter counts and FLOPs of each Table 1 row?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or slot text; surveys, datasets, perception, neuroimaging, education, enhancement or separation without own recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; [[3]](#ref-3) kept because it runs three decoders; versions merged; target excluded. Dated by first public month against 2019-08: prior before 2019-02, [concurrent] 2019-02 to 2020-02, [later] after 2020-02. 610 unique studies: prior 179, [concurrent] 27, [later] 403, date unresolved 1. LRW / LRW-1000 subset: 100 unique studies (prior 12, [concurrent] 8, [later] 80). Design counts are term-search mention counts (reference lists removed, upper bounds) with their denominators; counts "on reading" come from the passages. All three topics use this subset; the ConvLSTM and parallel-branch absence checks also run on all 179 prior decoders because §1 states the ConvLSTM claim for lip reading in general. [[3]](#ref-3) is the only earlier paper of the author. Not in the collection and known from the target's Table 2(a): Chung and Zisserman (CVIU 2018), 71.50% on LRW, single path.
- M06, word-lipreading-visual-frontend (published table, reused). Inclusion rule: the prior and [concurrent] decoders of the subset, classified by term search for 3D convolution with a ResNet trunk, a named 3D DenseNet and parallel branches or streams, every parallel-branch hit read; audio and video streams and a mask inside one front end are not parallel visual branches. Counts: 7,345 unique studies slot-filled for M06, 156 in the published LRW term search. Prior of 12: 3D convolution and ResNet co-mentioned 8 (used 4 on reading: [[5]](#ref-5), [[12]](#ref-12), [[3]](#ref-3), [[2]](#ref-2); 4 unclassified beyond the term search); parallel-branch terms 4 (3 audio-visual streams, 1 mention; parallel visual branches 0); named 3D DenseNet 1 ([[3]](#ref-3)). All 179 prior decoders: parallel 2D/3D branch terms 3 (audio-visual or multi-view streams, used 0, unclassified 0); mask-fusion terms 1 (a mask inside one 3D pyramid front end); broader parallel-stream terms 69 (raw and difference-image streams [[7]](#ref-7) or multi-view streams, none 2D with 3D, per-frame towers excluded; the rest audio-visual or mentions). [Concurrent] 8: two parallel 3D streams on frames and flow 2 ([[8]](#ref-8) and its first author's earlier preprint), mention 1. Read in full: [[5]](#ref-5), [[3]](#ref-3), [[8]](#ref-8), [[4]](#ref-4); [[7]](#ref-7) read for its stream design. Known-item recall 1.0 (published).
- M06, word-lipreading-temporal-backend (published table, reused). Inclusion rule: the same decoders, classified by term search for a recurrent back end and a convolutional LSTM; every convolutional LSTM hit in the shared population and in the whole collection read; a CNN followed by an ordinary LSTM does not count. Counts: 7,345 slot-filled for M06, 156 in the published term search. Prior of 12: recurrent terms 12 (used 4 on reading, 8 unclassified beyond the term search); convolutional LSTM terms 1 ([[2]](#ref-2), mention), used 0; learned frame weighting 3 on reading (published table M06/word-lipreading-temporal-frame-weighting), none 9. All 179 prior decoders: convolutional LSTM terms 2, both read ([[2]](#ref-2) mention; [[9]](#ref-9) states it was not used), used 0. [Concurrent] 27: used 1 ([[10]](#ref-10)). Whole collection: 38 papers name a convolutional LSTM; before 2019-08 only [[2]](#ref-2), [[10]](#ref-10) and one 2019 EEG study (date unresolved, not lip reading); alternate terms (ConvGRU, convolutional recurrent) 56 papers, 3 before 2019-08, none a lip-reading decoder with a convolutional LSTM. Recall sample: the passages of all 7 papers before 2020 returned by the two searches were read. Read in full: [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4). Known-item recall 1.0 (published).
- M12, lrw-word-accuracy (published table, reused). Inclusion rule: visual-only top-1 accuracy on the LRW test set; for this review the subset's prior and [concurrent] decoders, classified by run count or dispersion (hits read) and by the best result without word boundaries, external training data or ensembles, with LRW-1000 listed separately. Counts: 6,960 unique studies slot-filled for M12, 155 in the published LRW term search. Prior of 12: run-variability terms 1, run statistic 0 on reading. Best prior LRW: 84.33% [[2]](#ref-2) (inference), 83.0% [[5]](#ref-5) (also listed for 3D+2D by [[3]](#ref-3)), 82.0% [[12]](#ref-12); LRW-1000 prior: 1 study, 38.19% [[3]](#ref-3) (112-pixel input, LRW pre-training; 33.78% in the target's reproduction). [Concurrent]: 83.4% (85.2% with LRS2 pre-training) [[10]](#ref-10), 84.07% with Kinetics pre-training [[8]](#ref-8), 85.3% and 41.4% [[6]](#ref-6). [Later]: 93.2% and 58.2% on LRW-1000 with audio-token targets [[4]](#ref-4), 48.09% on LRW-1000 without audio [[11]](#ref-11). Read in full: [[5]](#ref-5), [[12]](#ref-12), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[11]](#ref-11). Known-item recall 0.75 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Target. Read as arXiv:1908.11618v2 (2 Sep 2019). [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; 15.67% error on LRW without word boundaries; not cited by the target. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior, same group (the target's author is a co-author); D3D and 3D+2D front ends; cited by the target as [23]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW and LRW-1000 with audio-token targets in training, no word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; one 3D convolution layer before ResNet-34, Bi-LSTM; 83.0% on LRW; cited by the target as [18]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
6. <a id="ref-6"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). 85.3% on LRW and 41.4% on LRW-1000 with one ResNet-18 and a temporal convolutional back end. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
7. <a id="ref-7"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *Proc. IEEE ICASSP 2017*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Prior; two visual streams (raw and difference mouth images) fused by a BLSTM. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
8. <a id="ref-8"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Two 3D streams on frames and optical flow with Kinetics pre-training, 84.07% on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
9. <a id="ref-9"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 64-69. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Prior; states that a convolutional LSTM was considered and not used. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploring-roi-size-in-deep-learning-based-lipreading) [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
10. <a id="ref-10"></a>Courtney, L., Sreenivas, R. “Learning from Videos with Deep Convolutional LSTM Networks.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1904.04817](https://doi.org/10.48550/arXiv.1904.04817). arXiv:[1904.04817](https://arxiv.org/abs/1904.04817). Bidirectional convolutional LSTM network on LRW, 83.4% without and 85.2% with LRS2 pre-training. [concurrent] [wiki: arxiv-1904.04817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04817/article.md)
11. <a id="ref-11"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Best LRW-1000 result without word boundaries or audio: 48.09% (59.41% with word boundaries). [later] [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
12. <a id="ref-12"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; visual-only 82.0% on LRW; cited by the target as [12]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)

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
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/) (2019). 54.62% on AVLetters letters, about ten points below the best earlier same-split result without audio (65.13%); its model ranking is a test-set pick, its augmentation gain unsized.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
