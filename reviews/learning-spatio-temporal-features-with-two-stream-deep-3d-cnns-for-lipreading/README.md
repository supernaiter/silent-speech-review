# Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading

Xinshuo Weng, Kris Kitani. British Machine Vision Conference (BMVC), 2019. [arXiv:1905.02540](https://arxiv.org/abs/1905.02540)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW broadcast speech video | As in LRW |  | ● Standard (LRW lineage.) |
| M02 Teacher signal | Word-class labels only | As in LRW |  | ● Standard (LRW lineage.) |
| M03 Train / calibrate | ImageNet inflation, then Kinetics pre-training | No Kinetics start, prior n=174 | 174 of 174 | ● Standard (Kinetics pre-training is new in lipreading (ImageNet start in 2 of 174 priors on reading), but one dataset and no run count are not the repetition ahead needs.) |
| M04 Use-time act | Overt speech, audio unused | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | Fixed 112x112 grayscale mouth crop | As in LRW |  | ● Standard (Unchanged; flow is computed from the same frames.) |
| M06 Decoding | Two-stream 22-layer I3D (grayscale + PWC-Net flow) + Bi-LSTM | 3D conv + ResNet, prior LRW n=10 | 6 of 10 | ● Standard (Deep 3D and flow each had priors and only their pairing was new; two-stream gain confounded with doubled capacity.) |
| M07 Runtime aids | None (500-class softmax) | As in LRW |  | ● Standard (LRW lineage.) |
| M08 Output | One word class per clip | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW labels and splits | As in LRW |  | ● Standard (LRW lineage.) |
| M12 Evaluation | LRW top-1, no run count; baseline re-implemented | One top-1 value, no run count, prior LRW n=10 | 10 of 10 | ● Standard (Protocol matches the field; the 5.3-point margin is over a re-implementation, 1.07 over the published 83.0%.) |
| M13 Hardware & limits | No parameter count or FLOPs | Not compared |  | ● Standard (Not reported, as in most LRW work of the time.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the visual front end (M06, two-stream I3D with flow) and the training recipe (M03, ImageNet then Kinetics pre-training). As the authors state, M03 carries the result: fully 3D front ends trained on lip data alone had fallen short [[2]](#ref-2), [[3]](#ref-3), and the target's I3D rises from 59.45% to 81.52% only with pre-training (Table 2 e, f). Both components are standard: pairing deep 3D with flow was new, but the separate "first deep 3D" and "no prior optical flow" claims fail (Appendix), and the Kinetics recipe is shown on one dataset with no run count. The 5.3-point headline gain is over the authors' re-implementation (78.77%); over the 83.0% that [[4]](#ref-4) published it is 1.07 points<!--calc-->. Today the result, with no run count, sits 9.13 points<!--calc--> below the three-seed mean of [[5]](#ref-5) [later], which uses no flow or external video pre-training but trains on audio tokens.

## Against the field, component by component

### M06 Processing: deep 3D front end and flow stream

**Usual approach:** 6 of 10 prior LRW / LRW-1000 decoders name 3D convolution with a ResNet trunk (mention count, Appendix), typified by one 3D layer of 64 kernels before ResNet-34 [[4]](#ref-4); 163 of 174 prior lip-reading decoders name no optical flow (complement of 11 mentions; 6 used flow on reading). The paper uses a 22-layer I3D per stream, one on PWC-Net flow (§3.1).

**State of the art:** At the time the best published visual-only LRW accuracy without word boundaries was 83.0% (2017) [[4]](#ref-4), and a frames-only ResNet-18 reached 84.33% (100 minus 15.67% error)<!--calc--> [[6]](#ref-6) [concurrent]. In 2024 [[5]](#ref-5) [later] reaches 93.2% (no word boundaries, mean of three seeds), with visual input at test but audio-token supervision in training.

Contribution (1), the first deep 3D CNN beyond three layers for word-level lipreading (§1), fails on 2 of 10 prior LRW decoders (Appendix): the LRW paper, which the target cites, found 3D VGG-M variants (EF-3 fully 3D) about 14 points behind 2D ones [[2]](#ref-2), and a fully 3D DenseNet reached 78.0% on LRW against 83.0% for 3D+2D [[3]](#ref-3). The claim that "no prior work has explored the use of optical flow" (§1) fails on 6 of the 174 prior decoders, which used flow as the visual feature (on reading; Appendix), among them [[7]](#ref-7), [[8]](#ref-8) and [[9]](#ref-9). Pairing the two in one word-level pipeline (§1, §8) had no prior (Appendix). In the [concurrent] window flow gave no gain on LRW in early fusion [[6]](#ref-6), and the first author's earlier study ran the same two-stream I3D and two-round recipe with RGB input and a Bi-GRU, at 82.07% [[10]](#ref-10). Feature-level fusion helps, 84.07% against 81.52% (grayscale I3D) and 82.93% (flow I3D) in Table 2 j, f, h, but two streams run two I3Ds and no row pairs two grayscale I3Ds, so the 1.14 to 2.55-point gain over single streams<!--calc--> is not separated from capacity. Verdict: standard.

### M03 Training: two-round external pre-training

**Usual approach:** None of the 174 prior lip-reading decoders, and none of the 10 prior LRW decoders, names Kinetics pre-training (Appendix); 2 of the 174 start from ImageNet-trained CNNs (on reading) [[11]](#ref-11), [[12]](#ref-12). The paper adds ImageNet inflation and Kinetics (§4).

**State of the art:** [[5]](#ref-5) [later] (2024) reaches 93.2% training on 157 h of LRW video, with targets from a pre-trained audio quantiser (vq-wav2vec) and no external image or video pre-training.

As the authors state (§1, §7.2), pre-training is what makes depth work, a 22.07-point rise from scratch to two rounds<!--calc-->, while ImageNet initialisation leaves a 2D ResNet-34 unchanged (74.98% against 75.23%, Table 2 d, c). But no row separates the two rounds, and the shallow baseline gets no external data (Table 2), so depth and data stay confounded. Verdict: standard; Kinetics pre-training is new in lipreading (Appendix), but one dataset and no run count are not the repetition ahead needs.

### M12 Evaluation: LRW comparison

**Usual approach:** One top-1 LRW test accuracy per system, no run count, in 10 of 10 prior LRW decoders (Appendix), as here.

**State of the art:** 93.2% (2024) [[5]](#ref-5) [later], mean of three seeds.

Table 1 lists [[4]](#ref-4) at 78.77%, the authors' re-implementation; footnote 2 concedes the published 83.0% and the skipped three-step training. The re-implementation also has three 3D layers with 64, 64 and 96 kernels (§3.1.2) where the original has one layer of 64. Verdict: standard for the protocol; the claimed state-of-the-art margin shrinks from 5.3 to 1.07 points<!--calc-->, and in the [concurrent] window [[6]](#ref-6) already reached 84.33%<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast speech video | As in LRW | – | standard |
| M02 Training-only supervision | Word-class labels only | As in LRW | – | standard |
| M03 Training and adaptation | ImageNet inflation, then Kinetics pre-training | No Kinetics start, prior n=174 (174) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M04 Use-time action | Overt speech, audio unused | As in LRW | – | standard |
| M05 Sensors | Fixed 112x112 grayscale mouth crop | As in LRW | – | standard |
| M06 Processing and decoding | Two-stream 22-layer I3D (grayscale + PWC-Net flow) + Bi-LSTM | 3D conv + ResNet, prior LRW n=10 (6) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | None (500-class softmax) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW labels and splits | As in LRW | – | standard |
| M12 Evaluation | LRW top-1, no run count; baseline re-implemented | One top-1 value, no run count, prior LRW n=10 (10) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M13 Device and cost | No parameter count or FLOPs | Not compared | – | standard |

## Where the claims outrun the evidence

- "First" claims (§1): deep 3D and flow each had prior use [[2]](#ref-2), [[7]](#ref-7); only their pairing was new (M06).
- Baseline (Abstract, Table 1): the 5.3-point gain is over a re-implementation; footnote 2 discloses 83.0%.
- Two-stream gain (Table 2 i, j): doubled front end; no parameter count, FLOPs or capacity-matched control (§3–7).

## What the field needs next

- M03: give the shallow 3D + ResNet front end the same pre-training, and run I3D with ImageNet only.
- M06: compare two streams with a parameter-matched pair of grayscale I3Ds.
- M12: report runs and spread, and repeat on LRW-1000 [[3]](#ref-3).

## Questions for the authors

1. How many runs, with which seeds and spread, stand behind each Table 2 row?
2. Which optimiser, learning rate, batch size, epochs and checkpoint rule were used?
3. How were grayscale frames mapped to RGB I3D weights, and was the flow I3D pre-trained on the same kind of flow as PWC-Net?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, education, enhancement or separation without own recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; studies whose titles name a dataset or survey but which run decoders added on reading [[3]](#ref-3), [[12]](#ref-12); versions merged; target excluded. Dated by first public month against 2019-05: prior before 2018-11, [concurrent] 2018-11 to 2019-11, [later] after 2019-11; [[6]](#ref-6) is dated 2018-11 (Crossref 2018-11-01, arXiv 2018-11-03). [[10]](#ref-10) is a separate same-group study, not a version of the target (different title, authors, input, back end and results). 610 unique studies: prior 174, [concurrent] 29, [later] 407. LRW / LRW-1000 subset: 100 unique studies (prior 10, [concurrent] 9, [later] 81). Design counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators; counts "on reading" were classified from the passages.
- M06, word-lipreading-visual-frontend (published table, reused). Inclusion rule: LRW and LRW-1000 word-level decoders of the shared population, classified by 3D convolution, ResNet, both, VGG and a named deep 3D network (I3D, D3D or 3D DenseNet, 3D ResNet, C3D, EF-3 / MT-3), deep-3D hits read; a front end counts as deep 3D when all its convolutions are 3D and it has more than three 3D layers. Ledger: 7,345 unique studies slot-filled for M06, 156 pattern match (published). Prior counts of 10: 3D convolution 7, ResNet 6, both 6 (2 read, 4 unclassified), VGG 5, named deep-3D 3 (used as the front end on reading 2, [[2]](#ref-2) and [[3]](#ref-3); unclassified beyond the pattern 0). [Concurrent] 9: both 9, named deep-3D 3 (used 2, [[10]](#ref-10) and [[13]](#ref-13)). The same deep-3D pattern over the full text of every wiki paper first public before 2019-06 finds no further lip-reading decoder. Read in full: [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2), [[10]](#ref-10), [[13]](#ref-13), [[5]](#ref-5). Known-item recall 1.0 (published).
- M06, visual-speech-optical-flow-input (new). Inclusion rule: decoders of the shared population classified by whether their full text names optical flow; prior and [concurrent] hits read and classified as flow used as visual input or mention only. The population is not restricted to LRW because the claim tested is stated for visual lipreading in general (§1). Ledger: 7,345 unique studies slot-filled for M06, 1,178 pattern match. Prior counts of 174: optical flow 11 (used 6 on reading: [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7), and feature-based systems from 2003, 2008 and 2011; mention only 5; unclassified 0); LRW subset 0 of 10. No prior decoder pairs flow with a deep 3D front end. [Concurrent] 29: 2, both used ([[6]](#ref-6), [[10]](#ref-10)). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6). Known-item recall 0.67 (6 seeds).
- M03, visual-front-end-external-pretraining (new). Inclusion rule: decoders of the shared population and its LRW subset classified by Kinetics pre-training or ImageNet initialisation of the visual front end; hits read; pre-training on another lip-reading corpus or on audio does not count. Ledger: 1,526 unique studies slot-filled for M03, 1,178 pattern match. Prior counts of 174: Kinetics 0; ImageNet-trained front end 2 on reading ([[12]](#ref-12), a pattern hit, and [[11]](#ref-11), a pre-trained VGG-16 that the pattern missed because ImageNet is not named); LRW subset 0 and 0 of 10. The Kinetics pattern over the full text of every wiki paper first public before 2019-06 finds no prior lip-reading use. [Concurrent] 29: Kinetics 2 (used 1, [[10]](#ref-10)), ImageNet-trained front end 4 on reading (pattern hits 2). Read in full: [[12]](#ref-12), [[10]](#ref-10), [[5]](#ref-5); [[11]](#ref-11) read for this passage. Known-item recall 1.0 (3 seeds).
- M12, lrw-word-accuracy (published table, reused). Inclusion rule: the same LRW subset, classified by run count or dispersion (hits read) and by the best published visual-only LRW accuracy without word boundaries. Ledger: 6,960 unique studies slot-filled for M12, 155 pattern match (published). Prior counts of 10: run variability 1 hit, 0 on reading. Best prior values: 83.0% [[4]](#ref-4), 83.0% for 3D+2D [[3]](#ref-3), 82.0% [[14]](#ref-14); [concurrent]: 84.33% [[6]](#ref-6), 83.34% [[13]](#ref-13); [later]: 85.3% [[15]](#ref-15), 93.2% [[5]](#ref-5). Read in full: [[4]](#ref-4), [[14]](#ref-14), [[6]](#ref-6), [[15]](#ref-15), [[5]](#ref-5). Known-item recall 0.75 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Target. Read as arXiv:1905.02540v2 (19 Jul 2019). [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
2. <a id="ref-2"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV 2016), LNCS 10112*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; 3D VGG-M variants on LRW (EF-3 fully 3D); cited by the target as [19]. [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; D3D fully 3D DenseNet front end, 78.0% on LRW. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; reference [45] of the target, 83.0% on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Optical flow tested on LRW; 15.67% error without word boundaries. [concurrent] [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
7. <a id="ref-7"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proc. International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; optical flow as a visual feature for HMM visual speech recognition. [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
8. <a id="ref-8"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of Real-time Audio-Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> Prior; optical-flow visual features in a real-time AVSR system. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
9. <a id="ref-9"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior; optical flow of mouth motion as the visual feature. [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
10. <a id="ref-10"></a>Weng, X. “On the Importance of Video Action Recognition for Visual Lipreading.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1903.09616](https://doi.org/10.48550/arXiv.1903.09616). arXiv:[1903.09616](https://arxiv.org/abs/1903.09616). Same first author, separate study: the same two-stream I3D and two-round pre-training, with RGB input and a Bi-GRU back end. [concurrent] [wiki: arxiv-1903.09616](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.09616/article.md)
11. <a id="ref-11"></a>Tian, C., Ji, W. “Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading.” *arXiv preprint*, 2017. doi:[10.48550/arXiv.1701.04224](https://doi.org/10.48550/arXiv.1701.04224). arXiv:[1701.04224](https://arxiv.org/abs/1701.04224). Prior; mouth crops passed through a pre-trained VGG-16 as the visual feature extractor. [wiki: arxiv-1701.04224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.04224/article.md)
12. <a id="ref-12"></a>Burton, J., Frank, D., Saleh, M., Navab, N., Bear, H. L. “The speaker-independent lipreading play-off; a survey of lipreading machines.” *IEEE International Conference on Image Processing, Applications and Systems (IPAS 2018)*, 2018. doi:[10.1109/IPAS.2018.8708874](https://doi.org/10.1109/IPAS.2018.8708874). arXiv:[1810.10597](https://arxiv.org/abs/1810.10597). Prior; ImageNet-initialised CNN fine-tuned on TCD-TIMIT lip images. [wiki: arxiv-1810.10597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.10597/article.md)
13. <a id="ref-13"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). DenseNet-3D and ResNet-34 branches, 83.34% on LRW. [concurrent] [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
14. <a id="ref-14"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; visual-only 82.0% on LRW; cited by the target as [31]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
15. <a id="ref-15"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). 85.3% on LRW with one ResNet-18, no Kinetics pre-training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)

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
- [`components/M03/visual-front-end-external-pretraining.csv`](../../components/M03/visual-front-end-external-pretraining.csv): M03 topic "visual-front-end-external-pretraining", every candidate paper with its decision (1526 slot-filled, 1178 pattern match, usual design in 174, 7 read in full)
- [`components/M06/visual-speech-optical-flow-input.csv`](../../components/M06/visual-speech-optical-flow-input.csv): M06 topic "visual-speech-optical-flow-input", every candidate paper with its decision (7345 slot-filled, 1178 pattern match, usual design in 163, 7 read in full)
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images](../lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/) (2019). Not above the best earlier result: 90.9% on the OuluVS2 phrases against 91.8% for an uncited 2017 model; its landmark-patch gain rests on choices tuned on reported test accuracies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
