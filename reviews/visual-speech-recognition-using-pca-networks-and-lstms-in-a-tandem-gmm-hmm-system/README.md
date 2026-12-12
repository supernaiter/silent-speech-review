# Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System

Zimmermann, Mehdipour Ghazi, Ekenel, Thiran. Computer Vision – ACCV 2016 Workshops (LNCS 10117), 2017. [doi:10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20) · [arXiv:1710.07161](https://arxiv.org/abs/1710.07161)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced reading of ten OuluVS2 phrases, three repetitions, 52 speakers | Corpus recordings of prompted phrases [@anina2015ouluvs2] |  | ● Standard (Authors concede a small vocabulary (Sec. 5).) |
| M02 Teacher signal | Phoneme frame labels from audio forced alignment (MFCC GMM-HMM) | Audio-aligned phoneme targets for a visual network [@noda2014lipreading] |  | ● Standard (Audio used in training only.) |
| M03 Train / calibrate | PCA filters learned without labels; LSTM trained 10,000 iterations, no pretraining | Supervised training on the corpus |  | ● Standard (No repeated runs.) |
| M04 Use-time act | Video of voiced phrases at test | Video of voiced speech |  | ● Standard (Same speech mode as training.) |
| M05 Sensing | Challenge mouth crops; five views singly and frontal pairs | One frontal view; multi-view is the corpus task |  | ● Standard (Best pair picked on reported results (Table 3).) |
| M06 Decoding | PCA network, LSTM phoneme posteriors, tandem GMM-HMM | Hand-crafted features (DCT) with an HMM, as in the challenge baseline |  | ▲ Ahead (No PCA network in the 137 earlier decoders; ahead on design only.) |
| M07 Runtime aids | Word HMMs, 4 states each; grammar not stated | Closed set of ten phrases |  | ✕ Not reported (Closed set or word loop not said.) |
| M08 Output | Word sequence; sentence and word correctness | Ten-way phrase class per utterance |  | ● Standard (Equals phrase accuracy only under a closed grammar.) |
| M09 Confirmation | Offline | Offline recognition |  | – Not applicable (No live use.) |
| M10 Correction | Offline | Offline recognition |  | – Not applicable (No correction step.) |
| M11 Eval reference | Phrase transcripts of the corpus | Corpus labels |  | ● Standard (Labels follow the prompt list.) |
| M12 Evaluation | Leave-one-out on all 52 speakers and the 40/12 split; no repeated runs | Challenge 40/12 split or leave-one-subject-out |  | ● Standard (No test-set baseline; tuning speakers inside the folds (Sec. 4.2).) |
| M13 Hardware & limits | No runtime, model size or hardware stated | Not reported |  | ✕ Not reported (Cost of 32,768-dimensional frame features not given.) |

</details>

## Verdict

At publication its 79% of frontal-view phrases correct, in leave-one-out cross-validation over all 52 speakers, beat the better of the two challenge baselines (74.8% DCT and HMM; 73.0% latent variable models) by about 4 points [[1]](#ref-1) [[2]](#ref-2) <!--calc-->; on the 12 held-out test speakers it reached 73.1%, against 93.6% today as a mean of ten runs [[3]](#ref-3) and 98.31% as a best reported value [[4]](#ref-4). Each other ACCV 2016 challenge entry listed in Table 1 of [[3]](#ref-3) scored higher on those test speakers, from 81.1% to 94.1% [concurrent], as did a [concurrent] end-to-end network at 84.5% [[2]](#ref-2). The one changed component is the visual front end, a PCA network feeding an LSTM whose phoneme posteriors become GMM-HMM observations; no earlier lip-reading decoder used a PCA network (Appendix), and we rate it ahead on that design ground alone. The tandem idea itself is earlier [[5]](#ref-5), and no experiment in the paper isolates what the PCA network adds (Secs. 4-5). The margin over the baseline is cross-validated only, across different measures, with the tuning speakers inside the folds; the design was not taken up outside the authors' own follow-up [[6]](#ref-6).

## Against the field, component by component

### M06 Visual front end: PCA network, LSTM posteriors and tandem HMM

**Usual approach:** in 2016 the default front end was hand-crafted image features with an HMM, and the OuluVS2 baseline itself is DCT with an HMM [[7]](#ref-7) [[2]](#ref-2); learned front ends trained a network on labels [[5]](#ref-5) [[8]](#ref-8). The paper replaces the hand-crafted features with a two-stage PCA network [[9]](#ref-9) and puts an LSTM between it and the HMM.

**State of the art:** 98.31% on the frontal phrases with the same 12 test speakers, one reported value with data augmentation and CTC decoding, labelled "Top 10 Accuracy" (2022) [[4]](#ref-4) [later]; with repeated runs, 93.6% (s.d. 1.0 over ten runs) from an end-to-end encoder with a BLSTM (arXiv 2019; journal 2020) [[3]](#ref-3) [later]. The paper's 73.1% on those 12 speakers (Table 1) is 20 to 25 points lower <!--calc-->; its sentence correctness equals phrase accuracy only if the decoder is limited to the ten phrases, which the paper does not say (Secs. 3, 4.2).

None of the 137 earlier or 20 [concurrent] decoders uses a PCA network (Appendix). The other parts are earlier: Noda et al. trained a network on audio-aligned phoneme labels and used its outputs as GMM-HMM observations, speaker dependent [[5]](#ref-5); Wand et al. reached 79.6% word accuracy with an LSTM lipreader on GRID, speaker dependent [[8]](#ref-8).

We rate it ahead on the design ground alone: the PCA network is absent from all 137 earlier decoders, and the deciding priors [[5]](#ref-5) [[8]](#ref-8) train networks on labels. The margin over the baseline adds no result ground (next section). The authors themselves state that the 45, 60 and 90 degree views do not beat the baseline (Sec. 4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced reading of ten OuluVS2 phrases, three repetitions, 52 speakers | Corpus recordings of prompted phrases [[7]](#ref-7) | – | standard |
| M02 Training-only supervision | Phoneme frame labels from audio forced alignment (MFCC GMM-HMM) | Audio-aligned phoneme targets for a visual network [[5]](#ref-5) | – | standard |
| M03 Training and adaptation | PCA filters learned without labels; LSTM trained 10,000 iterations, no pretraining | Supervised training on the corpus | – | standard |
| M04 Use-time action | Video of voiced phrases at test | Video of voiced speech | – | standard |
| M05 Sensors | Challenge mouth crops; five views singly and frontal pairs | One frontal view; multi-view is the corpus task | 96.8% three views, 95.6% two views, ten phrases, speaker independent [[10]](#ref-10) | standard |
| M06 Processing and decoding | PCA network, LSTM phoneme posteriors, tandem GMM-HMM | Hand-crafted features (DCT) with an HMM, as in the challenge baseline | 98.31% frontal, 12 test speakers, one reported value [[4]](#ref-4); 93.6% mean of ten runs [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Word HMMs, 4 states each; grammar not stated | Closed set of ten phrases | – | not reported |
| M08 Output | Word sequence; sentence and word correctness | Ten-way phrase class per utterance | – | standard |
| M09 Confirmation | Offline | Offline recognition | – | not applicable |
| M10 Correction | Offline | Offline recognition | – | not applicable |
| M11 Reference construction | Phrase transcripts of the corpus | Corpus labels | – | standard |
| M12 Evaluation | Leave-one-out on all 52 speakers and the 40/12 split; no repeated runs | Challenge 40/12 split or leave-one-subject-out | Ten runs, s.d. 1.0 [[3]](#ref-3) | standard |
| M13 Device and cost | No runtime, model size or hardware stated | Not reported | – | not reported |

## Where the claims outrun the evidence

- **The gain is not attributed.** Sec. 2 credits the PCA network for working "without needing any prior knowledge", but no experiment swaps it for DCT inside the same LSTM and HMM. The LSTM labels 17.2% of frontal test frames correctly over 28 phoneme classes and 30.8% over 12 visemes (Table 2). We read this as the word HMMs and the ten-phrase task doing most of the work.
- **Cross-validation carries the comparison.** "Outperformed the baseline technique with a large margin" (Sec. 5) compares leave-one-out runs over all 52 speakers, the 12 test speakers included, and the parameters were first tuned by leave-one-out on the 40 training speakers, who then supply 40 of the 52 folds (Sec. 4.2). The two sides use different measures: HTK sentence correctness against the baseline's phrase classification accuracy. With a 12.9-point speaker spread (Table 1), the 4.2-point margin is about two standard errors of a 52-speaker mean <!--calc-->. On the test speakers there is no baseline number.
- **View pairs chosen on reported results.** Frontal plus 30 degrees reaches 79.2% on the test set and all five views 65.0% (Table 3); the pair is the best of five both in cross-validation (Sec. 4.2) and on the test set, and neither choice is independent of the 12 test speakers.

## What the field needs next

- M06: DCT and PCA-network features through the same LSTM and HMM.
- M12: the baseline scored on the 12 test speakers, with repeated runs.
- M07: closed-set phrase decoding compared with a free word loop.
- M05: view pairs selected on validation speakers only.

## Questions for the authors

- Was the HMM decoder restricted to the ten phrases, or did it run a word loop?
- Were the PCA filters, the LSTM and the alignment models retrained inside each cross-validation fold?
- What does the challenge baseline score on the 12 test speakers alone?
- Were the parameters tuned on the 40 training speakers held fixed when those speakers served as folds, and what is the cross-validated score over the 12 test speakers' folds alone?

## Appendix: literature search

Dates: first public 2016-11 (ACCV 2016 workshops); prior before 2016-05, [concurrent] 2016-05 to 2017-05, [later] after.

- M06, deep-bottleneck-visual-features-lipreading (topic table, appended); inclusion rule: lip-reading, VSR and AVSR decoders of one filtered population, versions merged by real title, non-decoders removed, labelled by the visual front end their main text names (PCA network; learned deep features; hand-crafted DCT, eigenlips, AAM, LBP, HOG; recurrent network; tandem posteriors into a GMM-HMM); plain PCA of the mouth image counts as hand-crafted. Population: 137 prior, 20 [concurrent], 702 [later], 10 date unresolved (all 2017). Usual front end: hand-crafted features with an HMM, from the read works; no design count is given. Slot-filled 7,345. Whole-collection check for a PCA network: 11 records, each read at the matching passage: the target, the [later] multi-view follow-up [[6]](#ref-6), seven [later] lip-reading papers citing the target, two EEG/fNIRS papers outside speech; 0 prior. Known-item recall 1.0 (4 of 4 cited learned or tandem front ends). Read for this review: [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3). Also read, none with a PCA network: [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [concurrent] [[16]](#ref-16).
- M06, ten-phrase-lipreading-temporal-model-and-test-split (topic table, appended); inclusion rule: recognizers reporting a visual-only accuracy of their own for the ten OuluVS2 phrases. Dated against 2016-11: prior 0 in the collection, plus the challenge baseline outside it [[7]](#ref-7) (DCT and HMM, leave-one-subject-out, 74.8%); [concurrent] 2 [[17]](#ref-17) [[2]](#ref-2); [later] 11, one with a PCA network [[6]](#ref-6), including the frontal phrase result of [[4]](#ref-4), which the topic table had listed as a sentence study. Keyword matches 90 unique studies (main text), slot-filled 7,345. Known-item recall 1.0 (1 of 1). Read for this review: [[17]](#ref-17), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10), [[4]](#ref-4); also read, [later]: [[18]](#ref-18), [[19]](#ref-19).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision – ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 264-276. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Target. [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
2. <a id="ref-2"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). 84.5% on the frontal OuluVS2 phrases, 12 test subjects; reports the DCT and HMM challenge baseline at 74.8% (leave-one-subject-out), Sec. 5 and Table 1. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). 93.6% mean of ten runs (s.d. 1.0, max 95.6%) on the ten OuluVS2 phrases, frontal view, 12 held-out test subjects; Table 1 also lists the ACCV 2016 challenge entries and the target at 74.1. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Jeon, S., Kim, M. S. “End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC.” *Sensors*, 2022, 22(9), 3597. doi:[10.3390/s22093597](https://doi.org/10.3390/s22093597). 98.31% on the frontal OuluVS2 phrases with the 12 standard test speakers, reported as Top 10 Accuracy, with data augmentation and CTC decoding, one reported value, Table 2. [later] [wiki: pmc-9099765-mvlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9099765-mvlip/article.md) [wiki: doi-10.3390-s22093597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22093597/article.md)
5. <a id="ref-5"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading Using Convolutional Neural Network.” *Interspeech*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). CNN trained on audio-aligned phoneme labels; its posteriors are GMM-HMM observations for isolated words; one CNN per speaker. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)
6. <a id="ref-6"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017, 47-52. doi:[10.21437/AVSP.2017-10](https://doi.org/10.21437/AVSP.2017-10). arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Same group; PCA network and LSTM features combined across OuluVS2 views. [later] [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md) [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md)
7. <a id="ref-7"></a>Anina, I., Zhou, Z., Zhao, G., Pietikainen, M. “OuluVS2: A multi-view audiovisual database for non-rigid mouth motion analysis.” *IEEE International Conference and Workshops on Automatic Face and Gesture Recognition (FG)*, 2015, 1-5. doi:[10.1109/FG.2015.7163155](https://doi.org/10.1109/FG.2015.7163155). OuluVS2 corpus and challenge baseline.
8. <a id="ref-8"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; LSTM lipreader on GRID, 51 words, 79.6% word accuracy, speaker dependent. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
9. <a id="ref-9"></a>Chan, T., Jia, K., Gao, S., Lu, J., Zeng, Z., Ma, Y. “PCANet: A Simple Deep Learning Baseline for Image Classification?.” *IEEE Transactions on Image Processing*, 2015, 24(12), 5017-5032. doi:[10.1109/TIP.2015.2475625](https://doi.org/10.1109/TIP.2015.2475625). Source of the PCA network.
10. <a id="ref-10"></a>Sepas-Moghaddam, A., Pereira, F., Correia, P. L., Etemad, A. “Multi-Perspective LSTM for Joint Visual Representation Learning.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 16535-16543. doi:[10.1109/CVPR46437.2021.01627](https://doi.org/10.1109/CVPR46437.2021.01627). arXiv:[2105.02802](https://arxiv.org/abs/2105.02802). 96.8% on the ten OuluVS2 phrases with three combined views, 95.6% with two, speaker independent, Table 3. [later] [wiki: arxiv-2105.02802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.02802/article.md)
11. <a id="ref-11"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML 2011)*, 2011, 689-696. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; cited by the target; deep autoencoder features from PCA-whitened mouth regions. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
12. <a id="ref-12"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42(4), 722-737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Prior; cited by the target; CNN phoneme-posterior visual features in a multi-stream HMM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
13. <a id="ref-13"></a>Takashima, Y., Kakihara, Y., Aihara, R., Takiguchi, T., Ariki, Y., Mitani, N., et al. “Audio-Visual Speech Recognition Using Convolutive Bottleneck Networks for a Person with Severe Hearing Loss.” *IPSJ Transactions on Computer Vision and Applications*, 2015, 7, 64-68. doi:[10.2197/ipsjtcva.7.64](https://doi.org/10.2197/ipsjtcva.7.64). Prior; bottleneck features from lip-image pixels in audio-visual recognition, one speaker.
14. <a id="ref-14"></a>Sui, C., Bennamoun, M., Togneri, R. “Listening with Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines.” *2015 IEEE International Conference on Computer Vision (ICCV)*, 2015, 154-162. doi:[10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26). Prior; cited by the target; deep Boltzmann machine features from LBP-TOP input with a GMM-HMM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma) [wiki: iccv15-sui_dboltzmann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv15-sui_dboltzmann/article.md)
15. <a id="ref-15"></a>Ninomiya, H., Kitaoka, N., Tamura, S., Iribe, Y., Takeda, K. “Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition.” *Interspeech 2015*, 2015, 563-567. doi:[10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204). Prior; deep bottleneck features from eigenface (PCA) scores in audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition) [wiki: isca-ninomiya15-dbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15-dbnf/article.md) [wiki: isca-ninomiya15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15_interspeech/article.md)
16. <a id="ref-16"></a>Takashima, Y., Aihara, R., Takiguchi, T., Ariki, Y., Mitani, N., Omori, K., et al. “Audio-Visual Speech Recognition Using Bimodal-Trained Bottleneck Features for a Person with Severe Hearing Loss.” *Interspeech 2016*, 2016, 277-281. doi:[10.21437/Interspeech.2016-721](https://doi.org/10.21437/Interspeech.2016-721). CNN and DNN bottleneck features from lip images. [concurrent] [wiki: isca-takashima16-bimodalbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takashima16-bimodalbnf/article.md) [wiki: isca-takashima16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takashima16_interspeech/article.md)
17. <a id="ref-17"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Computer Vision – ACCV 2016, Lecture Notes in Computer Science 10112*, 2017, 87-103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). 93.2% top-1 on frontal OuluVS2 phrases after BBC pre-training, speaker independent, Table 4. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
18. <a id="ref-18"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Corpus distributed at ibug-avs.eu with the ten OuluVS2 phrases in normal, whispered and silent speech; 69.7% for normal speech with 11 held-out participants, Table 2. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
19. <a id="ref-19"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). 91.02% frontal OuluVS2 phrases with 12 test speakers, Table 4. [later] [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)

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
- [`components/M06/deep-bottleneck-visual-features-lipreading.csv`](../../components/M06/deep-bottleneck-visual-features-lipreading.csv): M06 topic "deep-bottleneck-visual-features-lipreading", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 96, 7 read in full)
- [`components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv`](../../components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv): M06 topic "ten-phrase-lipreading-temporal-model-and-test-split", every candidate paper with its decision (7345 slot-filled, 90 pattern match, usual design in 12, 4 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
