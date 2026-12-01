# Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading

Xinshuo Weng, Kris Kitani. British Machine Vision Conference (BMVC), 2019. [arXiv:1905.02540](https://arxiv.org/abs/1905.02540)

## Verdict

The paper [[1]](#ref-1) changes the visual front end (M06: two-stream 22-layer I3D on grayscale and optical flow) and the training recipe (M03: ImageNet inflation, then Kinetics pre-training). M03 carries the result: fully 3D front ends trained on lip data alone had already fallen short [[2]](#ref-2), [[3]](#ref-3), and the target's I3D rises from 59.45% to 81.52% only with pre-training (Table 2 e, f). Both components are standard: the "first deep 3D" and "first optical flow" claims fail against the prior record (Appendix), and the Kinetics recipe is shown on one dataset with no run count. The 5.3-point headline gain is over the authors' re-implementation (78.77%); over the 83.0% that [[4]](#ref-4) published it is 1.07 points (inference). Today the result sits 9.13 points (inference) below [[5]](#ref-5) [later], which uses neither flow nor external video pre-training.

## Against the field, component by component

### M06 Processing: deep 3D front end and flow stream

**Usual approach:** 6 of 10 prior LRW / LRW-1000 decoders name 3D convolution with a ResNet trunk (mention count, pattern match; Appendix), typified by one 3D layer of 64 kernels before ResNet-34 [[4]](#ref-4); pixel frames are the only input in 162 of 173 prior lip-reading decoders (complement of 11 optical-flow mentions). The paper uses a 22-layer I3D per stream, one on PWC-Net flow (§3.1).

**State of the art:** At the time the best published visual-only LRW accuracy without word boundaries was 83.0% (2017) [[4]](#ref-4), and a frames-only ResNet-18 reached 84.33% (100 minus 15.67% error, inference) [[6]](#ref-6) [concurrent]. In 2024 [[5]](#ref-5) [later] reaches 93.2% from frames alone (no word boundaries, mean of three seeds).

The claim that earlier work used at most three 3D layers (§1) fails on 2 of 10 prior LRW decoders (Appendix): the LRW paper, which the target cites, found fully 3D VGG-M variants about 14 points behind 2D ones [[2]](#ref-2), and a fully 3D DenseNet reached 78.0% on LRW against 83.0% for 3D+2D [[3]](#ref-3); both trained on lip data only. The claim that "no prior work has explored the use of optical flow" (§1) fails on 5 of the 173 prior decoders, which used flow as the visual feature (on reading; Appendix), among them [[7]](#ref-7), [[8]](#ref-8) and [[9]](#ref-9). In the [concurrent] window flow gave no gain on LRW in early fusion [[6]](#ref-6), and the first author's preprint reported the same design at 82.07% [[10]](#ref-10). Late fusion helps, 84.07% against 81.52% (grayscale I3D) and 82.93% (flow I3D) in Table 2 j, f, h, but two streams run two I3Ds and no row pairs two grayscale I3Ds, so the 2.55-point gain (inference) is not separated from capacity. Verdict: standard.

### M03 Training: two-round external pre-training

**Usual approach:** None of the 173 prior lip-reading decoders, and none of the 10 prior LRW decoders, names Kinetics pre-training or ImageNet initialisation (pattern match; Appendix); one prior study outside that population fine-tunes an ImageNet-initialised lip CNN [[11]](#ref-11). The paper adds ImageNet inflation and Kinetics (§4).

**State of the art:** [[5]](#ref-5) [later] (2024) reaches 93.2% training on 157 h of LRW video with audio-token targets and no external video pre-training.

Pre-training is what makes depth work, a 22.07-point rise from scratch to two rounds (inference), while ImageNet initialisation leaves a 2D ResNet-34 unchanged (74.98% against 75.23%, Table 2 d, c). The authors credit the deep front end "with the two-round pre-training" (§7.2), but no row separates the two rounds and the shallow baseline never gets external data, so depth and data stay confounded. The only earlier Kinetics use in lipreading is the first author's preprint [[10]](#ref-10) [concurrent] (Appendix). Verdict: standard; one dataset, no run count.

### M12 Evaluation: LRW comparison

**Usual approach:** One top-1 LRW test accuracy per system, no run count, in 10 of 10 prior LRW decoders (Appendix), as here.

**State of the art:** 93.2% (2024) [[5]](#ref-5) [later], mean of three seeds.

Table 1 lists [[4]](#ref-4) at 78.77%, the authors' re-implementation; footnote 2 concedes the published 83.0% and the skipped three-step training. The re-implementation also has three 3D layers with 64, 64 and 96 kernels (§3.1.2) where the original has one layer of 64. Table 1 also omits the cited 82.0% of [[12]](#ref-12). Verdict: standard for the protocol; the claimed state-of-the-art margin shrinks from 5.3 to 1.07 points (inference).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast speech video | As in LRW | – | standard |
| M02 Training-only supervision | Word-class labels only | As in LRW | – | standard |
| M03 Training and adaptation | ImageNet inflation, then Kinetics pre-training | No Kinetics or ImageNet start, prior n=173 (pattern match 173) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M04 Use-time action | Overt speech, audio unused | As in LRW | – | standard |
| M05 Sensors | Fixed 112x112 grayscale mouth crop | As in LRW | – | standard |
| M06 Processing and decoding | Two-stream 22-layer I3D (grayscale + PWC-Net flow) + Bi-LSTM | 3D conv + ResNet, prior LRW n=10 (pattern match 6) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | None (500-class softmax) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW labels and splits | As in LRW | – | standard |
| M12 Evaluation | LRW top-1, one run; baseline re-implemented | One top-1 value, no run count, prior LRW n=10 (pattern match 10) | [[5]](#ref-5) (2024): 93.2% LRW | standard |
| M13 Device and cost | No parameter count or FLOPs | Not compared | – | standard |

## Where the claims outrun the evidence

- "First" claims (§1, §8): both fail on prior designs [[2]](#ref-2), [[7]](#ref-7) (Appendix).
- Baseline (Abstract, §7.1): the gain is over a re-implementation with a different 3D depth; footnote 2 discloses 83.0%, so the text is honest and the abstract overstates.
- Two-stream gain (Table 2 i, j): doubled front end; no parameter count, FLOPs or capacity-matched control (§3–7).
- Flow versus grayscale (§7.2): called "comparable", yet flow-only I3D leads by 1.41 points on test and 0.44 on validation (Table 2 h, f) (inference); the checkpoint rule is not stated.

## What the field needs next

- M03: give the shallow 3D + ResNet front end the same pre-training, and run I3D with ImageNet only.
- M06: compare two streams with a parameter-matched pair of grayscale I3Ds.
- M12: report runs and spread, and repeat on LRW-1000 [[3]](#ref-3).
- M13: report parameters, FLOPs and flow-computation cost.

## Questions for the authors

1. How many runs, with which seeds and spread, stand behind each Table 2 row?
2. Which optimiser, learning rate, batch size, epochs and checkpoint rule were used?
3. How were grayscale frames mapped to RGB I3D weights, and was the flow I3D pre-trained on the same kind of flow as PWC-Net?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, education, enhancement or separation without own recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; one dataset paper that runs three decoders added on reading [[3]](#ref-3); versions merged; target excluded. Dated by first public month against 2019-05: prior before 2018-11, [concurrent] 2018-11 to 2019-11, [later] after 2019-11. 609 unique studies: prior 173, [concurrent] 29, [later] 407. LRW / LRW-1000 subset: 100 unique studies (prior 10, [concurrent] 9, [later] 81). Design counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators; counts "on reading" were classified from the passages.
- M06, word-lipreading-visual-frontend (published table, reused). Inclusion rule: LRW and LRW-1000 word-level decoders of the shared population, classified by 3D convolution, ResNet, both, VGG and a named deep 3D network (I3D, D3D or 3D DenseNet, 3D ResNet, C3D, EF-3 / MT-3), deep-3D hits read; a front end counts as deep 3D when all its convolutions are 3D and it has more than three 3D layers. Ledger: 7,345 unique studies slot-filled for M06, 156 pattern match (published). Prior counts of 10: 3D convolution 7, ResNet 6, both 6 (2 read, 4 unclassified), VGG 5, named deep-3D 3 (used as the front end on reading 2, [[2]](#ref-2) and [[3]](#ref-3); unclassified beyond the pattern 0). [Concurrent] 9: both 9, named deep-3D 3 (used 2, [[10]](#ref-10) and [[13]](#ref-13)). The same deep-3D pattern over the full text of every wiki paper first public before 2019-06 finds no further lip-reading decoder. Read in full: [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2), [[10]](#ref-10), [[13]](#ref-13), [[5]](#ref-5). Known-item recall 1.0 (published).
- M06, visual-speech-optical-flow-input (new). Inclusion rule: decoders of the shared population classified by whether their full text names optical flow; prior and [concurrent] hits read and classified as flow used as visual input or mention only. The population is not restricted to LRW because the claim tested is stated for visual lipreading in general (§1). Ledger: 7,345 unique studies slot-filled for M06, 1,178 pattern match. Prior counts of 173: optical flow 11 (used 5 on reading: [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7), and two further feature-based systems from 2003 and 2008; mention only 6; unclassified 0); LRW subset 0 of 10. [Concurrent] 29: 2, both used ([[6]](#ref-6), [[10]](#ref-10)). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6). Known-item recall 0.67 (6 seeds).
- M03, visual-front-end-external-pretraining (new). Inclusion rule: decoders of the shared population and its LRW subset classified by Kinetics pre-training or ImageNet initialisation of the visual front end; hits read; pre-training on another lip-reading corpus or on audio does not count. Ledger: 1,526 unique studies slot-filled for M03, 1,178 pattern match. Prior counts of 173: Kinetics 0, ImageNet initialisation 0; LRW subset 0 and 0 of 10. The same patterns over the full text of every wiki paper first public before 2019-06 find one prior ImageNet-initialised lip model outside the population [[11]](#ref-11) and no prior Kinetics use. [Concurrent] 29: Kinetics 2 (used 1, [[10]](#ref-10)), ImageNet initialisation 2 (used 2). Read in full: [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5). Known-item recall 1.0 (3 seeds).
- M12, lrw-word-accuracy (published table, reused). Inclusion rule: the same LRW subset, classified by run count or dispersion (hits read) and by the best published visual-only LRW accuracy without word boundaries. Ledger: 6,960 unique studies slot-filled for M12, 155 pattern match (published). Prior counts of 10: run variability 1 hit, 0 on reading. Best prior values: 83.0% [[4]](#ref-4), 83.0% for 3D+2D [[3]](#ref-3), 82.0% [[12]](#ref-12); [concurrent]: 84.33% [[6]](#ref-6), 83.34% [[13]](#ref-13); [later]: 85.3% [[14]](#ref-14), 93.2% [[5]](#ref-5). Read in full: [[4]](#ref-4), [[12]](#ref-12), [[6]](#ref-6), [[14]](#ref-14), [[5]](#ref-5). Known-item recall 0.75 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Target. Read as arXiv:1905.02540v2 (19 Jul 2019). [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
2. <a id="ref-2"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV 2016), LNCS 10112*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; fully 3D VGG-M variants on LRW; cited by the target as [19]. [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; D3D fully 3D DenseNet front end, 78.0% on LRW. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; reference [45] of the target, 83.0% on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art on LRW. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Optical flow tested on LRW; 15.67% error without word boundaries. [concurrent] [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
7. <a id="ref-7"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proc. International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; optical flow as a visual feature for HMM visual speech recognition. [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
8. <a id="ref-8"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of Real-time Audio-Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> Prior; optical-flow visual features in a real-time AVSR system. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
9. <a id="ref-9"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior; optical flow of mouth motion as the visual feature. [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
10. <a id="ref-10"></a>Weng, X. “On the Importance of Video Action Recognition for Visual Lipreading.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1903.09616](https://doi.org/10.48550/arXiv.1903.09616). arXiv:[1903.09616](https://arxiv.org/abs/1903.09616). Same first author, earlier report of a pre-trained two-stream 3D Inception lip reader. [concurrent] [wiki: arxiv-1903.09616](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.09616/article.md)
11. <a id="ref-11"></a>Burton, J., Frank, D., Saleh, M., Navab, N., Bear, H. L. “The speaker-independent lipreading play-off; a survey of lipreading machines.” *IEEE International Conference on Image Processing, Applications and Systems (IPAS 2018)*, 2018. doi:[10.1109/IPAS.2018.8708874](https://doi.org/10.1109/IPAS.2018.8708874). arXiv:[1810.10597](https://arxiv.org/abs/1810.10597). Prior; ImageNet-initialised CNN fine-tuned on TCD-TIMIT lip images. [wiki: arxiv-1810.10597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.10597/article.md)
12. <a id="ref-12"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; visual-only 82.0% on LRW; cited by the target as [31]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
13. <a id="ref-13"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). DenseNet-3D and ResNet-34 branches, 83.34% on LRW. [concurrent] [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
14. <a id="ref-14"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). 85.3% on LRW with one ResNet-18, no Kinetics pre-training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
