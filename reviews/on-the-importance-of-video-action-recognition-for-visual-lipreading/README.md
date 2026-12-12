# On the Importance of Video Action Recognition for Visual Lipreading

Xinshuo Weng. arXiv preprint (cs.CV), 2019. [arXiv:1903.09616](https://arxiv.org/abs/1903.09616)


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
| M03 Train / calibrate | ImageNet inflation, then Kinetics pre-training | No external visual pre-training, prior n=163 | 162 of 163 | ● Standard (New in lipreading; lift measured against a weak from-scratch reference, one dataset.) |
| M04 Use-time act | Overt speech, audio unused | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | Fixed 96x96 RGB mouth crop | As in LRW |  | ● Standard (LRW lineage; flow computed from the same frames.) |
| M06 Decoding | Two-stream 22-layer I3D (RGB + flow) + Bi-GRU | No optical flow input, prior n=163 | 155 of 163 | ● Standard (Deep 3D and flow each had priors; only the pairing was new.) |
| M07 Runtime aids | None (500-class softmax) | As in LRW |  | ● Standard (LRW lineage.) |
| M08 Output | One word class per clip | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels and splits | As in LRW |  | ● Standard (LRW lineage.) |
| M12 Evaluation | LRW top-1 against own re-implementation only | Published results listed, prior n=4 | 4 of 4 | ▼ Behind (Omits the published 83.0% of its own baseline source.) |
| M13 Hardware & limits | No parameter count or FLOPs for two I3Ds | Not compared |  | ● Standard (Cost of the doubled front end not given.) |

</details>

## Verdict

At first release the headline of [[1]](#ref-1), 82.07% top-1 on the LRW test set, stood 2.26 points below the 84.33% (100 minus 15.67% error) that [[2]](#ref-2) had published under the same condition (visual only, no word boundaries), and today it sits 11.13 points below the 93.2% of [[3]](#ref-3) [later]<!--calc-->. Both changed components, the two-stream RGB and flow I3D front end (M06) and ImageNet-then-Kinetics pre-training (M03), are standard. The paper's state-of-the-art claim (Abstract, §8) does not hold: Table 1 compares only with a re-implementation of [[4]](#ref-4) at 74.77%, 8.23 points under its published figure<!--calc-->, so the evaluation (M12) is behind. The claim of the first deep 3D network beyond three layers for lipreading (§1) fails on two earlier five-layer fully 3D front ends [[5]](#ref-5), [[6]](#ref-6), and optical flow had been the visual input of 8 earlier recognisers (Appendix). Kinetics pre-training had no prior in lipreading (Appendix), but its lift is measured from a from-scratch I3D at 57.45%, below the 78.0% a fully 3D DenseNet reached on LRW alone [[7]](#ref-7) [concurrent].

## Against the field, component by component

### M06 Processing: deep 3D front end with a flow stream

**Usual approach:** 155 of 163 earlier lip-reading decoders do not use optical flow as input; the 8 that do are HMM or feature-based systems from 2003 to 2012 [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) (Appendix). On LRW the reference is one 3D layer before a ResNet-34 [[4]](#ref-4); the paper sums two 22-layer I3D streams, RGB and flow (§3.2.3).

**State of the art:** 84.33% (2017) [[2]](#ref-2) before the paper, a frames-only result repeated in [[12]](#ref-12) [concurrent]<!--calc-->, and 93.2% (2024) [[3]](#ref-3) [later] with frames only, no flow and no external visual pre-training (mean of three seeds; audio-token targets in training).

The paper's own reference 17 [[5]](#ref-5) trained EF-3, a VGG-M whose filters "operate and move along all three dimensions", 13 to 17 points behind its 2D variants (43.9% against 57.0% and 61.1%, Table 4 there)<!--calc-->; V2P made a five-layer VGG volumetric and states that optical-flow inputs are "commonplace in lipreading" [[6]](#ref-6). Both works (Appendix) also refute §2's claim that end-to-end lip readers used only 2D features. What was new is pairing a deep 3D front end with a flow stream, absent from all 163 earlier decoders (Appendix). Two streams beat RGB alone by 4.55 points (82.07% against 77.52%, Table 1d)<!--calc-->, but no row pairs two RGB I3Ds, so modality is not separated from capacity; the author calls the complementarity a hypothesis (§7.4). Verdict: standard; the pairing is new but shown once, below the best prior result.

### M03 Training: two-round external pre-training

**Usual approach:** 162 of 163 earlier lip-reading decoders train the front end without external image or video data; none names Kinetics, and the one ImageNet start is a pre-trained VGG-16 feature extractor [[13]](#ref-13) (Appendix). The paper inflates ImageNet Inception-v1 weights to 3D, then pre-trains on Kinetics (§4).

**State of the art:** 93.2% (2024) [[3]](#ref-3) [later], with no external visual pre-training but audio-token targets.

As the author states (§7.3), the I3D trained from scratch overfits: 57.45% against 77.52% after both rounds (Table 1c), a 20.07-point rise<!--calc-->. The reference is weak: D3D, trained on LRW alone, reached 78.0% [[7]](#ref-7) [concurrent], above the pre-trained RGB I3D, so the claim that deep 3D front ends need this pre-training to avoid overfitting (§1, §8) is not established. No row uses ImageNet alone and the baseline gets no external data (Table 1). Verdict: standard; new in lipreading (Appendix), but one dataset, one run per row and a weak reference do not carry ahead.

### M12 Evaluation: comparison with published LRW results

**Usual approach:** 4 of 4 earlier decoders reporting the full LRW test after an earlier result existed list the published results they compete with [[14]](#ref-14), [[4]](#ref-4), [[2]](#ref-2), [[15]](#ref-15) (Appendix); Table 1 lists none.

**State of the art:** 93.2% (2024) [[3]](#ref-3) [later], mean of three seeds.

The paper names [[4]](#ref-4) "the baseline model to be compared" (§3.2.1) and reports it at 74.77%, without saying how it departs from the original three-step schedule that reached 83.0%. The best comparable earlier work [[2]](#ref-2) reached 84.33% and lists the published results it competes with; [[15]](#ref-15) lists the 83.0% above its own 82.0%, and a [concurrent] re-implementation of the same design also reached 83.0% [[7]](#ref-7)<!--calc-->. Against these 82.07% is no new best, and the 7.30-point margin over the re-implementation<!--calc--> measures the re-implementation as much as the I3D. This undoes the conclusion of the Abstract and §8. Verdict: behind, against the best comparable work; all 4 earlier studies meeting the condition were read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast speech video | As in LRW | – | standard |
| M02 Training-only supervision | Word-class labels only | As in LRW | – | standard |
| M03 Training and adaptation | ImageNet inflation, then Kinetics pre-training | No external visual pre-training, prior n=163 (162) | [[3]](#ref-3) (2024): 93.2% LRW | standard |
| M04 Use-time action | Overt speech, audio unused | As in LRW | – | standard |
| M05 Sensors | Fixed 96x96 RGB mouth crop | As in LRW | – | standard |
| M06 Processing and decoding | Two-stream 22-layer I3D (RGB + flow) + Bi-GRU | No optical flow input, prior n=163 (155) | [[3]](#ref-3) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | None (500-class softmax) | As in LRW | – | standard |
| M08 Output | One word class per clip | As in LRW | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | LRW labels and splits | As in LRW | – | standard |
| M12 Evaluation | LRW top-1 against own re-implementation only | Published results listed, prior n=4 (4) | [[3]](#ref-3) (2024): 93.2% LRW, mean of three seeds | behind |
| M13 Device and cost | No parameter count or FLOPs for two I3Ds | Not compared | – | standard |

## Where the claims outrun the evidence

- State of the art (Abstract, §8): level with the 82.0% of the paper's own reference 27 [[15]](#ref-15).
- Two-stream gain (§7.4): no parameter count or FLOPs for the doubled front end (§3.2.3).

## What the field needs next

- M03: train the I3D from scratch as D3D was trained, and with ImageNet inflation only; give the baseline the same external data.
- M06: compare two streams with a parameter-matched pair of RGB I3Ds.
- M12: list published results beside re-implementations, with run spread.

## Questions for the authors

1. Why does Table 1 omit the published 84.33%, 83.0% and 82.0% LRW results, and how does the re-implementation differ from reference 41?
2. How many runs stand behind each Table 1 row, with which seeds and spread?
3. Which optimiser, learning rate, epochs and checkpoint rule were used, and was the checkpoint chosen on the validation set?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or slot text; surveys, datasets, perception, neuroimaging, education, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed by title and on reading; versions merged; target excluded. Dated by first public month against 2019-03: prior before 2018-09, [concurrent] 2018-09 to 2019-09, [later] after 2019-09. 610 unique studies: prior 163, [concurrent] 35, [later] 412. LRW / LRW-1000 subset: 100 unique studies (prior 8, [concurrent] 9, [later] 83). [[16]](#ref-16) is a separate same-group study (different title, authors, input, back end and results). Decoders the target cites: 14 with source text, all in the population; 6 without source text (Almajai 2016, Estellers 2012, Potamianos 2001 and 2003, Shao 2008, Xiaopeng 2006) decided on the target's account (DCT, PCA or bottleneck features with HMM or DNN classifiers): none uses flow, a fully 3D front end or external visual pre-training. Keyword counts cover the main text with reference lists removed and are upper bounds; counts "on reading" were classified at the matching passage.
- M06, visual-speech-optical-flow-input. Inclusion rule: decoders of the shared population classified by optical flow named in the main text (used as the visual input or mention only) and by a fully 3D front end deeper than three layers (I3D, inflated 3D, D3D, 3D DenseNet, 3D ResNet, C3D, EF-3 / MT-3, volumetric); a shallow 3D layer before a 2D trunk does not count; LipNet's three-layer stack sits at the claim's own boundary. Slot-filled: 7,345 unique studies for M06; 1,178 pattern match for the topic. Prior counts of 163: optical flow named 22, used as the visual input 8 on reading ([[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) and four feature-based systems from 2004 to 2011), mention only 14, none on LRW or with a deep network; flow not used 155 (no flow named 141). Fully 3D front end deeper than three layers: 2 keyword matches, both confirmed ([[5]](#ref-5), [[6]](#ref-6)). Deep 3D paired with flow: 0. [Concurrent] 35: flow named 6, used 2 ([[12]](#ref-12), [[16]](#ref-16)); fully 3D 6 keyword matches, 3 confirmed deep ([[7]](#ref-7), [[16]](#ref-16), one two-branch network). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7), [[16]](#ref-16), [[3]](#ref-3); read at the matching passage: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12). Known-item recall of the topic's keyword candidate list 0.67 (6 seeds; [[9]](#ref-9) and [[8]](#ref-8) missed there, both in this population).
- M03, visual-front-end-external-pretraining. Inclusion rule: decoders of the shared population classified by Kinetics or other video pre-training, or ImageNet initialisation, of the visual front end (used or mentioned); pre-training on another lip-reading corpus or on audio does not count. Slot-filled: 1,526 unique studies for M03; 1,178 pattern match for the topic. Prior counts of 163: Kinetics 0; ImageNet-initialised front end 1 on reading ([[13]](#ref-13), not matched by the ImageNet keyword); no external visual pre-training 162; LRW subset 0 of 8. [Concurrent] 35: Kinetics used 1 ([[16]](#ref-16)), mentioned 1; ImageNet start 3 keyword matches. Read in full: [[4]](#ref-4), [[7]](#ref-7), [[16]](#ref-16), [[3]](#ref-3); read at the matching passage: [[13]](#ref-13). Known-item recall of the topic's keyword candidate list 1.0 (3 seeds).
- M12, lrw-word-accuracy. Inclusion rule: prior visual-only decoders reporting top-1 on the full 500-word LRW test set, classified by whether they list published results of earlier systems; the LRW paper has no earlier result to list; word subsets and pre-training-only uses are excluded. Slot-filled: 6,960 unique studies for M12; 155 pattern match for the topic. Prior LRW subset 8: LRW paper (first result) 1; full test after an earlier result 4, all 4 listing published results ([[14]](#ref-14), [[4]](#ref-4), [[2]](#ref-2), [[15]](#ref-15)); word subsets 1; pre-training only 1; not an LRW decoder 1. Best prior without word boundaries: 84.33% [[2]](#ref-2) (repeated in [[12]](#ref-12) [concurrent]); 83.0% [[4]](#ref-4), the baseline source; [later]: 93.2% [[3]](#ref-3). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[15]](#ref-15), [[3]](#ref-3); read at the matching passage: [[14]](#ref-14), [[12]](#ref-12). Known-item recall of the topic's keyword candidate list 0.75 (4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Weng, X. “On the Importance of Video Action Recognition for Visual Lipreading.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1903.09616](https://doi.org/10.48550/arXiv.1903.09616). arXiv:[1903.09616](https://arxiv.org/abs/1903.09616). Target. [wiki: arxiv-1903.09616](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.09616/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Best LRW result before the target without word boundaries, 84.33% (15.67% error); lists published LRW results beside its own. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-word-embeddings-for-visual-speech-recognition) [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Best LRW result without word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
4. <a id="ref-4"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Reference [41] of the target and its named baseline; 83.0% on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
5. <a id="ref-5"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV 2016), LNCS 10112*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Reference [17] of the target; EF-3 fully 3D VGG-M on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
6. <a id="ref-6"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Proc. Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). V2P: five-layer volumetric VGG front end; calls optical-flow inputs commonplace in lipreading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md)
7. <a id="ref-7"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Fully 3D DenseNet (D3D) trained on LRW alone, 78.0%. [concurrent] [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
8. <a id="ref-8"></a>Yoshinaga, T., Tamura, S., Iwano, K., Furui, S. “Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images.” *Proc. Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/yoshinaga03_avsp.html> Optical-flow visual features in an HMM recogniser. [wiki: isca-yoshinaga03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshinaga03_avsp/article.md)
9. <a id="ref-9"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of Real-time Audio-Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> Optical-flow visual features in a real-time audio-visual recogniser. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
10. <a id="ref-10"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proc. International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Optical flow as a visual feature for HMM visual speech recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
11. <a id="ref-11"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Optical flow of mouth motion as the visual feature. [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
12. <a id="ref-12"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Repeats the 15.67% error without word boundaries; optical flow tested on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms) [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
13. <a id="ref-13"></a>Tian, C., Ji, W. “Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading.” *arXiv preprint*, 2017. doi:[10.48550/arXiv.1701.04224](https://doi.org/10.48550/arXiv.1701.04224). arXiv:[1701.04224](https://arxiv.org/abs/1701.04224). Mouth crops passed through a pre-trained VGG-16 as the visual feature extractor. [wiki: arxiv-1701.04224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.04224/article.md)
14. <a id="ref-14"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Lists the published LRW result of the LRW paper beside its own. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
15. <a id="ref-15"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Reference [27] of the target; 82.0% visual-only on LRW, lists the published 83.0%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
16. <a id="ref-16"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Same first author: grayscale two-stream I3D with Bi-LSTM, 84.07% on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)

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
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
