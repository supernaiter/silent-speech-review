# Lip Reading with Hahn Convolutional Neural Networks

A. Mesbah, H. Hammouchi, A. Berrahou, H. Berbia, H. Qjidaa, M. Daoudi. Image and Vision Computing 88, 76-83, 2019 (HAL preprint hal-02109397, April 2019). [doi:10.1016/j.imavis.2019.04.010](https://doi.org/10.1016/j.imavis.2019.04.010)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | AVLetters, OuluVS2, LRW (voiced) | Voiced-speech corpora |  | ● Standard (Corpora used as released.) |
| M02 Teacher signal | Class labels only | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | From scratch; rotation or flip augmentation | From-scratch supervised training |  | ● Standard (105 epochs on LRW; no pre-training.) |
| M04 Use-time act | Voiced speech, video only at test | Video of voiced speech |  | ● Standard (Laryngectomy is the stated use; no patient data (Sec. 5 defers it).) |
| M05 Sensing | Mouth-region video crops | Mouth-region video crops |  | ● Standard (Frontal OuluVS2 view only.) |
| M06 Decoding | Fixed Hahn moments of a frame mosaic, then a three-layer CNN | Earlier LRW decoders: learned convolutional front end | 5 of 5 | ▼ Behind (5 of 5 earlier LRW decoders exceed 58.02%; MKPLS higher on AVLetters.) |
| M07 Runtime aids | Closed sets; LRW clips cut to the word | Closed-set classification |  | ● Standard (Boundary use matches [@stafylakis2018dwe], the comparator to judge against.) |
| M08 Output | Letter, digit-sequence or word class | Closed-set class |  | ● Standard (26, 10 or 500 classes.) |
| M09 Confirmation | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus labels | Corpus labels |  | ● Standard (As released.) |
| M12 Evaluation | Order chosen on the test set; one run each | Earlier LRW decoders: validation set named | 5 of 5 | ▼ Behind (Margins of one AVLetters clip and 0.92 OuluVS2 points; rotated test copies.) |
| M13 Hardware & limits | Lower cost claimed, no figure | Not reported |  | ✕ Not reported (No time, parameter or FLOP count.) |

</details>

## Verdict

On LRW, HCNN's 58.02% top-1 [[1]](#ref-1) was 30 points below the best earlier result that also used word boundaries at test, 88.08% [[2]](#ref-2), and is 37 points below today's [later] 95.0% [[3]](#ref-3)<!--calc-->; on AVLetters its 59.23% was below the 65.13% of MKPLS on the same repetition split [[4]](#ref-4), and its 93.72% on OuluVS2 digits passed SyncNet's 92.8% [[5]](#ref-5) only with the moment order picked on the test set. The changed component, fixed Hahn moments of a concatenated frame image feeding a three-layer CNN, is behind: all 5 earlier LRW decoders learn their front end and score higher (Appendix). Its ablation compares the Hahn layer only with the same small network fed a full-resolution image, so it cannot separate Hahn polynomials from input size (Tables 4-5). Evaluation is behind: the moment order is selected on test data, and both "outperforms" conclusions rest on margins of one test clip or under one point.

## Against the field, component by component

### M06 Processing: fixed Hahn moments before a shallow CNN

**Usual approach:** all 5 earlier LRW decoders learn a convolutional front end and model time with 3D convolution, recurrent or attention layers, e.g. [[6]](#ref-6), [[7]](#ref-7) (Appendix). For the novelty bound only: of 24 earlier AVLetters, AVLetters2 or CUAVE recognizers, 2 pass DCT coefficients to a learned network [[8]](#ref-8), [[9]](#ref-9), none to a convolutional one (Appendix). HCNN fixes the first layer as Hahn moments (α = β = 5, Sec. 3) and models time only by tiling frames into one image (Sec. 4.2.2).

**State of the art:** on LRW, 95.0% with word boundaries and 93.2% without, mean of three seeds, LRW video only (2024) [[3]](#ref-3); at publication 88.08% with boundaries (2017) [[2]](#ref-2). On the AVLetters repetition split, 65.13% video only (2016) [[4]](#ref-4), itself the best cell of a test table; 81.85% with audio in training (2017) [[10]](#ref-10); the 88.83% the target cites for am-LSTM (Sec. 1) states no split.

The novelty claim (Sec. 1) holds (Appendix) but is narrow: DCT front ends already supply low-order orthogonal coefficients [[8]](#ref-8); the new part is the CNN on top. Removing the Hahn layer drops AVLetters from 59.23% to 39.23% and OuluVS2 from 93.72% to 42.27% (Tables 4-5), same data and split, but the no-Hahn network receives the full 150 × 320 or 225 × 225 image (Sec. 4.3) and scores 47 points below the CFI-based GoogLeNet the paper itself lists at 89.4% (Table 5)<!--calc-->. An equal-size resized or DCT input is the missing control. The authors concede the LRW gap, citing a shallow model and flip-only augmentation (Sec. 4.4). Verdict: behind by design and result: HCNN fixes the front end and models time only by tiling, where 5 of 5 earlier LRW decoders learn both and exceed 58.02%; the best, which uses word boundaries at test as HCNN does by cutting clips to the word (Sec. 4.2.2), reaches 88.08% [[2]](#ref-2); on AVLetters MKPLS, cited in Sec. 1 but absent from Table 4, is 5.9 points higher<!--calc-->.

### M12 Evaluation: order selected on the test set

**Usual approach:** 5 of 5 earlier LRW decoders name a validation set for stopping training or choosing designs, e.g. [[7]](#ref-7) and [[11]](#ref-11) (Appendix); on OuluVS2, Petridis et al. hold out 5 of the 40 training subjects for validation [[12]](#ref-12). HCNN has none: "The choice of moments order is based on the performance obtained on the test set." (Sec. 4.3).

**State of the art:** means over three seeds on LRW (2024) [[3]](#ref-3); on the AVLetters split, a [concurrent] mean of 66.3% with s.d. 2.0 over ten runs (2019) [[13]](#ref-13).

This undoes both conclusions of Sec. 4.4. "Our method clearly perform better than the methods compared to" rests on 59.23% against 58.85%, one test clip in 260<!--calc-->, while the order alone moves AVLetters accuracy from 49.61% to 59.23% (Table 2). "Our shallow HCNN model outperforms the two related works" rests on 93.72% against SyncNet's 92.8% on the same 12 test speakers, with ConvNet features learned on external BBC video and scored on unrotated recordings [[5]](#ref-5); order 60 gives 92.66% (Table 3). Rotation augmentation precedes the split, and the 1800 OuluVS2 test images are five times the 360 test recordings, which indicates that rotated copies of test videos were scored as test items<!--calc-->. Verdict: behind, against the best comparable work [[7]](#ref-7).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | AVLetters, OuluVS2, LRW (voiced) | Voiced-speech corpora | – | standard |
| M02 Training-only supervision | Class labels only | Utterance class labels | – | standard |
| M03 Training and adaptation | From scratch; rotation or flip augmentation | From-scratch supervised training | – | standard |
| M04 Use-time action | Voiced speech, video only at test | Video of voiced speech | – | standard |
| M05 Sensors | Mouth-region video crops | Mouth-region video crops | – | standard |
| M06 Processing and decoding | Fixed Hahn moments of a frame mosaic, then a three-layer CNN | Earlier LRW decoders: learned convolutional front end (5) | LRW 95.0% [[3]](#ref-3) | behind |
| M07 Lexicon and LM | Closed sets; LRW clips cut to the word | Closed-set classification | – | standard |
| M08 Output | Letter, digit-sequence or word class | Closed-set class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Corpus labels | Corpus labels | – | standard |
| M12 Evaluation | Order chosen on the test set; one run each | Earlier LRW decoders: validation set named (5) | Mean of three seeds [[3]](#ref-3) | behind |
| M13 Device and cost | Lower cost claimed, no figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- LRW numbers disagree: the text gives "56.44% top@1% accuracy with data augmentation, with an improvement of about 9%" (Sec. 4.4); Table 6 gives 58.02% and 55.86% without augmentation, a 2.16-point gap<!--calc-->.
- Lower computational cost (Sec. 1; Sec. 4.4): no time, parameter or FLOP figure is given.
- The target application is laryngectomized speakers (Abstract), but all three corpora are voiced speech; the authors list experiments on real patients as future work (Sec. 5).
- Table 4 omits MKPLS [[4]](#ref-4), cited in Sec. 1, whose 65.13% on the same split is higher.

## What the field needs next

- M06: on LRW, the same CNN fed Hahn moments, a resized image and truncated DCT coefficients of equal size, beside a learned 3D front end.
- M12: order chosen on a validation set, unrotated test videos, and mean and spread over runs.
- M13: parameters, FLOPs and latency against a ResNet front end, to support the cost claim.
- M04: recordings from laryngectomized speakers.

## Questions for the authors

- Were rotated copies of the OuluVS2 test recordings counted among the 1800 test images?
- Which LRW result is final, 56.44% (Sec. 4.4) or 58.02% (Table 6)?
- Why is MKPLS, cited in Sec. 1, absent from Table 4?
- Was the CNN without Hahn tuned for its larger input?

## Appendix: literature search

Dated against 2019-04 (HAL preprint, 24 April 2019): prior before 2018-10, [concurrent] 2018-10 to 2019-10, [later] after.

- M06, avletters-cuave-learned-visual-features (topic table extended). Inclusion rule: speech recognizers reporting results on AVLetters, AVLetters2 or CUAVE, merged by real title, with the table's decisions kept; each prior recognizer labelled by its visual front end as its text states it. Keyword matches 91 unique studies (avletters or cuave); slot-filled 7,345. Prior: 24 included; hand-engineered features 18; learned network 6; fixed transform coefficients into a learned network 2 [[8]](#ref-8), [[9]](#ref-9); into a convolutional network 0. [Concurrent]: 3. Known-item recall 1.0 (6 of 6 AVLetters, AVLetters2 or CUAVE decoders cited by the target and present in the collection). Read: [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[13]](#ref-13).
- M12, lrw-word-accuracy (topic table extended). Inclusion rule: visual-only word recognizers on the 500-word LRW test set, top-1 accuracy, versions merged; every candidate first public before the cutoff decided (22 records: 9 included as 5 prior studies, 2 [concurrent] studies [[14]](#ref-14), [[15]](#ref-15), 11 excluded as keyword spotting, synchronisation, enhancement, generation, dataset-only, subset or pre-training-only work). Keyword matches 155 unique studies; slot-filled 6,960. Labels, prior (5): learned convolutional front end 5; top-1 above 58.02% 5; word boundaries at test 1 [[2]](#ref-2); validation set named for stopping or design choice 5. [Concurrent] (2): top-1 above 58.02% 2. Known-item recall 1.0 (4 of 4 LRW decoders cited by the target: [[6]](#ref-6), [[16]](#ref-16), [[7]](#ref-7), [[2]](#ref-2)); 0.75 on the topic's broader seed list. Read: [[6]](#ref-6), [[16]](#ref-16), [[7]](#ref-7), [[2]](#ref-2), [[11]](#ref-11), [[14]](#ref-14), [[15]](#ref-15), [[3]](#ref-3).
- OuluVS2 fixed digits, frontal, 12 specified test subjects: the earlier result is [[5]](#ref-5), read in its published version.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mesbah, A., Hammouchi, H., Berrahou, A., Berbia, H., Qjidaa, H., Daoudi, M. “Lip Reading with Hahn Convolutional Neural Networks.” *Image and Vision Computing*, 2019, 88, 76-83. doi:[10.1016/j.imavis.2019.04.010](https://doi.org/10.1016/j.imavis.2019.04.010). Target. [wiki: w3082193865-hahncnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w3082193865-hahncnn/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 4974-4978. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). LRW 88.08% top-1 with word boundaries (11.92% error), 84.33% without (Table 3); cited by the target as [27]. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). LRW 95.0% with word boundaries, 93.2% without, mean of three seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
4. <a id="ref-4"></a>Bakry, A., Elgammal, A. “Manifold-Kernels Comparison in MKPLS for Visual Speech Recognition.” *arXiv preprint*, 2016. arXiv:[1601.05861](https://arxiv.org/abs/1601.05861). AVLetters, one repetition tested and the rest trained: 65.13% (Table 4); method first published at CVPR 2013 (doi:10.1109/CVPR.2013.94); cited by the target as [9]. [wiki: arxiv-1601.05861](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.05861/article.md)
5. <a id="ref-5"></a>Chung, J. S., Zisserman, A. “Out of Time: Automated Lip Sync in the Wild.” *Computer Vision - ACCV 2016 Workshops, LNCS 10117*, 2017, 251-263. doi:[10.1007/978-3-319-54427-4_19](https://doi.org/10.1007/978-3-319-54427-4_19). SyncNet + LSTM 92.8% on OuluVS2 fixed digits, frontal, 12 test subjects (Table 4); cited by the target as [22].
6. <a id="ref-6"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Computer Vision - ACCV 2016, LNCS 10112*, 2017, 87-103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). LRW benchmark; 61.1% top-1 (Table 3); cited by the target as [25]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
7. <a id="ref-7"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). LRW 83.0% without word boundaries; training stopped on validation results; cited by the target as [28]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
8. <a id="ref-8"></a>Petridis, S., Pantic, M. “Deep complementary bottleneck features for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). DCT features combined with deep bottleneck features before an LSTM; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
9. <a id="ref-9"></a>Vakhshiteh, F., Almasganj, F., Nickabadi, A. “Lip-Reading via Deep Neural Networks Using Hybrid Visual Features.” *Image Analysis and Stereology*, 2018, 37, 159-171. doi:[10.5566/ias.1859](https://doi.org/10.5566/ias.1859). DCT and other hand-crafted features into a DBN recognizer on CUAVE. [wiki: w2812118123-iasiss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2812118123-iasiss/article.md)
10. <a id="ref-10"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 5066-5074. doi:[10.1109/CVPR.2017.538](https://doi.org/10.1109/CVPR.2017.538). arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). AVLetters 81.85% video at test after audio-visual training (Table 5); cited by the target as [16]. [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
11. <a id="ref-11"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). LRW video only 82.0% (Table 1); stopping on the validation set. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
12. <a id="ref-12"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *British Machine Vision Conference (BMVC)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). OuluVS2: 35 training and 5 validation subjects, 12 test subjects. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
13. <a id="ref-13"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). AVLetters, first two repetitions train: 66.3% mean (s.d. 2.0) over ten runs (Table 3). [concurrent] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
14. <a id="ref-14"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Reimplemented ResNet-BLSTM baseline 77.8% on LRW. [concurrent] [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
15. <a id="ref-15"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). LRW results 66.0%, 78.0% and 83.0% (Table III). [concurrent] [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
16. <a id="ref-16"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). LRW word error 23.8%; cited by the target as [26]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/avletters-cuave-learned-visual-features.csv`](../../components/M06/avletters-cuave-learned-visual-features.csv): M06 topic "avletters-cuave-learned-visual-features", every candidate paper with its decision (7345 slot-filled, 91 pattern match, usual design in 11, 6 read in full)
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
