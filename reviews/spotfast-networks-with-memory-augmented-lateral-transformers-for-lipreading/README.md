# SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading

Peratham Wiriyathammabhum. arXiv:2005.10903v1, May 2020 (the version reviewed here); a revised version appeared in ICONIP 2020, CCIS, pp. 554-561. [doi:10.1007/978-3-030-63820-7_63](https://doi.org/10.1007/978-3-030-63820-7_63) · [arXiv:2005.10903](https://arxiv.org/abs/2005.10903)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | BBC TV speech (LRW) | Benchmark broadcast speech |  | ● Standard (From LRW.) |
| M02 Teacher signal | Word labels, label-smoothed cross-entropy | Word-class labels |  | ● Standard (As in earlier LRW work.) |
| M03 Train / calibrate | Kinetics-400 SlowFast initialisation; three training phases | Training on LRW alone; Kinetics pretraining in earlier two-stream I3D work |  | ● Standard (Same recipe as two-stream I3D [@weng2019twostream].) |
| M04 Use-time act | Pre-cut LRW word clips | Pre-cut word clips |  | ● Standard (From LRW.) |
| M05 Sensing | RGB mouth crops, 112 x 112 | Mouth crops |  | ● Standard (RGB to match the pretrained model.) |
| M06 Decoding | Two-pathway SlowFast front end (centre window + all frames); Transformers with product-key memory and lateral links | Recurrent back end, no memory layer (of 16 earlier LRW decoders) | 12 of 16 | ▲ Ahead (New design (arXiv v1); its gain is not isolated.) |
| M07 Runtime aids | No boundary input; fixed centre window sized from training-set word durations | No word-boundary input at test |  | ● Standard (arXiv v1 uses LRW clip centring only.) |
| M08 Output | 500-word class | Closed-set word class |  | ● Standard (LRW task.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels | Corpus labels |  | ● Standard (From LRW.) |
| M12 Evaluation | Top-1 accuracy, one run per configuration | Top-1 accuracy on the LRW test set |  | ● Standard (No spread for a 0.3-point lead.) |
| M13 Hardware & limits | 4 GPUs for training; no size or speed figures | Not addressed |  | – Not applicable (Offline benchmark study.) |

</details>

## Verdict

At first public (2020-05) SpotFast's 84.4% top-1 accuracy on LRW without word boundaries [[1]](#ref-1) was level with the best earlier result without extra labelled speech data, 84.33% from Stafylakis and Tzimiropoulos (2017) [[2]](#ref-2), and below the 85.2% that Courtney and Sreenivas reached after LRS2 pretraining [[3]](#ref-3); today SyncVSR reaches 93.2% with no boundary input at test and audio-token targets in training [[4]](#ref-4), 8.8 points higher<!--calc-->. The paper changes one component, the decoder (M06), and it is ahead by design, on absence rather than result: of the 16 earlier LRW decoders with source text, 0 hold a memory layer and 0 restrict a front-end pathway to a fixed temporal window (Appendix). In arXiv v1 the worth of that design is not shown: the abstract's 3.7-point gain for the memory-augmented lateral Transformers sets SpotFast with a temporal-convolution back end after 10 epochs against the full system after 35 more epochs, and no run removes the memory or the lateral links (Sec. 3.4, Table 2)<!--calc-->. The claimed new state of the art holds only because Table 1 omits the stronger 85.2% [[3]](#ref-3) and lists 84.1% instead of the closer 84.33% [[2]](#ref-2), and its 0.3-point lead over two-stream I3D is no larger than the differences between its own window settings (80.4 to 80.7%, Table 2), with no repeated runs<!--calc-->. Kinetics pretraining (M03) follows two-stream I3D [[5]](#ref-5) and the centre window adds no boundary input at test (M07); both are standard.

## Against the field, component by component

### M06 Processing: SpotFast front end and memory-augmented lateral Transformers

**Usual approach:** 12 of the 16 earlier LRW decoders with source text put a recurrent back end with no memory layer after the front end (Appendix): 9 on a single pathway, as in ResNet with a BiLSTM or BiGRU [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8), and 3 on two pathways, all over every frame: image plus optical-flow I3D streams [[5]](#ref-5) or 2D plus 3D branches [[9]](#ref-9). Of the other 4, one used local self-attention [[10]](#ref-10), one temporal convolution and two no sequence model. SpotFast replaces the SlowFast slow pathway with a fixed window centred on the clip, best at 23 frames (Sec. 3.1, Table 2), and adds two Transformers with product-key memory and lateral links from the all-frame pathway (Sec. 3.3).

**State of the art:** SyncVSR ([later], 2024) reaches 93.2% without boundaries, mean of three seeds with a 0.1-point spread and audio-token targets in training [[4]](#ref-4), 8.8 points above SpotFast<!--calc-->. At publication, [concurrent] MS-TCN already reached 85.3% with a ResNet-18 and multi-scale temporal convolution [[11]](#ref-11), 0.9 points above it<!--calc-->.

Memory layers entered lip reading later, and there they were isolated: Kim et al. report 86.1% for a baseline and 86.9% once a visual-audio memory, trained with audio, is added [[12]](#ref-12) ([later]), the comparison SpotFast never runs. The author motivates the lateral links by separate Transformers training badly: "The loss does not going down in a reasonable rate or even diverged" (Sec. 3.3).

The paper credits the front end with 6.1 points over ResNet with temporal convolution (80.7% against 74.6%, Sec. 4.3), a row without Kinetics pretraining. A Kinetics-pretrained grayscale I3D reached 81.52% with a BiLSTM, and temporal convolution scored 70.85% against 78.77% for a BiLSTM on one front end [[5]](#ref-5); the 6.1 points mix initialisation and architecture<!--calc-->.

Verdict: ahead by design (Appendix); the basis is the absence of both parts from the 16 earlier decoders and from every earlier lip-reading text matching memory-layer terms, not a result, and arXiv v1 does not show that either part carries its result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | BBC TV speech (LRW) | Benchmark broadcast speech | – | standard |
| M02 Training-only supervision | Word labels, label-smoothed cross-entropy | Word-class labels | – | standard |
| M03 Training and adaptation | Kinetics-400 SlowFast initialisation; three training phases | Training on LRW alone; Kinetics pretraining in earlier two-stream I3D work | – | standard |
| M04 Use-time action | Pre-cut LRW word clips | Pre-cut word clips | – | standard |
| M05 Sensors | RGB mouth crops, 112 x 112 | Mouth crops | – | standard |
| M06 Processing and decoding | Two-pathway SlowFast front end (centre window + all frames); Transformers with product-key memory and lateral links | Recurrent back end, no memory layer (of 16 earlier LRW decoders) (12) | 93.2% without boundaries, audio-token targets [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | No boundary input; fixed centre window sized from training-set word durations | No word-boundary input at test | – | standard |
| M08 Output | 500-word class | Closed-set word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels | Corpus labels | – | standard |
| M12 Evaluation | Top-1 accuracy, one run per configuration | Top-1 accuracy on the LRW test set | – | standard |
| M13 Device and cost | 4 GPUs for training; no size or speed figures | Not addressed | – | not applicable |

## Where the claims outrun the evidence

- Sec. 1 claims a new state of the art "for word-level lipreading using only RGB/grayscale" input. Against the omitted 84.33% [[2]](#ref-2) the margin is 0.07 points, and the omitted 85.2% with LRS2 pretraining [[3]](#ref-3), also visual-only, is higher<!--calc-->.
- The 3.7-point gain (Abstract) compares SpotFast-23 with its temporal-convolution back end at 80.7% after the first phase (10 epochs) with the full system at 84.4% after a frozen-front-end phase (5 epochs) and end-to-end fine-tuning (30 epochs) (Sec. 3.4). Training length and the back-end swap are not separated from the added memory and lateral links.
- The 0.3-point lead over two-stream I3D (Sec. 4.2) rests on one run each and also changes the input: grayscale plus optical flow against RGB [[5]](#ref-5).
- The three-sigma rule for the window (Sec. 4.3) picks among sizes whose test accuracies differ by at most 0.3 points, with one run each; window size is not shown to matter in arXiv v1.

## What the field needs next

- M06: the memory and the lateral links removed one at a time under the full three-phase schedule, with repeated runs.
- M03: Kinetics-pretrained and scratch-trained front ends under one back end, to separate initialisation from architecture.

## Questions for the authors

- What does the full system score without the product-key memory, and without the lateral links, under the same schedule?
- How large is the run-to-run spread of the 84.4% system?
- Why are the 84.33% and 85.2% results absent from Table 1?
- Were the code and pretrained models released, as Sec. 3.4 announces?
- Does the ICONIP 2020 version give the spot pathway the word boundaries of each test clip, and if so, which earlier LRW results does it compare against?

## Appendix: literature search

- M06 word-lipreading-temporal-backend. Inclusion rule: English LRW 500-word word-recognition decoders, visual-only or audio-visual, merged by real title, plus every decoder the target cites, re-dated to this target (prior before 2019-11; [concurrent] 2019-11 to 2020-11); each earlier study classified by back end, memory layer (product-key, key-value or memory-network module; LSTM cells excluded), number of front-end pathways and whether one is restricted to a fixed temporal window, and pretraining on action-recognition video. Topic table counts: 7,345 unique studies slot-filled, 156 unique studies keyword matches (main text), recurrent back end named in 115 (pattern match, upper bound). This review: 18 prior decoders, 16 with source text (confirmed): recurrent back end 12 (9 on one pathway, 3 on two), self-attention 1, temporal convolution 1, no sequence model 2; memory layer 0 of 16; two front-end pathways 3 of 16, all over every frame; a pathway restricted to a fixed window 0 of 16; Kinetics pretraining 2 of 16, both from one group; 10 [concurrent] decoders. Memory-layer terms (product key, memory-augmented, key-value memory, memory network, visual-audio memory, memory bank) in the main texts of camera-modality lip-reading studies: 34 matches, all [later] than the target. Read in full: the target, [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4). Earlier reads of this topic table: [[13]](#ref-13), [[14]](#ref-14), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18) and [[19]](#ref-19) (lip-reading studies), [[20]](#ref-20) ([concurrent]), and [[21]](#ref-21) (an ECoG decoder outside this population, read for the table's dense-network design). Known-item recall 1.0 (6 of 6 LRW decoders the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wiriyathammabhum, P. “SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading.” *Neural Information Processing (ICONIP 2020), Communications in Computer and Information Science*, 2020, 554-561. doi:[10.1007/978-3-030-63820-7_63](https://doi.org/10.1007/978-3-030-63820-7_63). arXiv:[2005.10903](https://arxiv.org/abs/2005.10903). Target; reviewed version arXiv v1 (2020-05); revised version in ICONIP 2020. [wiki: arxiv-2005.10903](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.10903/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior; best earlier LRW result without word boundaries and without extra data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-word-embeddings-for-visual-speech-recognition) [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Courtney, L., Sreenivas, R. “Learning from Videos with Deep Convolutional LSTM Networks.” *arXiv preprint*, 2019. doi:[10.48550/arXiv.1904.04817](https://doi.org/10.48550/arXiv.1904.04817). arXiv:[1904.04817](https://arxiv.org/abs/1904.04817). Prior; best earlier LRW result overall, with LRS2 pretraining. [wiki: arxiv-1904.04817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04817/article.md)
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art for visual-only LRW. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
5. <a id="ref-5"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; Kinetics-pretrained two-stream I3D, cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; ResNet-BiLSTM, cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)
7. <a id="ref-7"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
8. <a id="ref-8"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; journal extension of the ResNet-BiLSTM line. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms) [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
9. <a id="ref-9"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior; two-branch front end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-modeling-for-lip-reading) [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
10. <a id="ref-10"></a>Zhang, X., Cheng, F., Wang, S. “Spatio-Temporal Fusion Based Convolutional Sequence Learning for Lip Reading.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2019, 713-722. doi:[10.1109/ICCV.2019.00080](https://doi.org/10.1109/ICCV.2019.00080). Prior; local self-attention back end, cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading) [wiki: cvf-zhang19-stfcsl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang19-stfcsl/article.md)
11. <a id="ref-11"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6319–6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Concurrent; multi-scale TCN. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
12. <a id="ref-12"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(1), 1174-1182. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). Later; visual-audio memory with ablation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
13. <a id="ref-13"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; LRW benchmark. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
14. <a id="ref-14"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; LRW decoder (WAS). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
15. <a id="ref-15"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; GRID lip-reading decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
16. <a id="ref-16"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; GRID sentence lip-reading decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
17. <a id="ref-17"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). Prior; sentence-level lip-reading decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)
18. <a id="ref-18"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; LRW-1000 benchmark. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
19. <a id="ref-19"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Prior; lip-reading decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploring-roi-size-in-deep-learning-based-lipreading) [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
20. <a id="ref-20"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Concurrent; densely connected TCN back end. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-densely-connected-temporal-convolutional-networks) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
21. <a id="ref-21"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior; ECoG speech decoder, outside the LRW population. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)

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


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
