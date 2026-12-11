# Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory

Y. Lu, H. Li. Applied Sciences 9(8), 1599, 2019. [doi:10.3390/app9081599](https://doi.org/10.3390/app9081599)

## Verdict

The headline 88.2% on ten English digits [[1]](#ref-1) shares no measure with earlier work: it comes from a private six-speaker set split at random by clip, the seen-speaker protocol under which ten MIRACL-VC1 words reached 98% but fell to 63.22% with the test speaker held out [[2]](#ref-2), while the best held-out ten-digit result was 68.0% over ten runs [[3]](#ref-3); the closest [later] self-recorded design reports 95.42% [[4]](#ref-4). The changed component, attention over ten VGG19 frame vectors before an LSTM, is standard: an earlier recognizer already attended over frames [[5]](#ref-5), and per-frame pretrained VGGNet features feeding LSTMs were a 2016 baseline [[2]](#ref-2). Its support is a 3.3-point lead over the authors' own CNN-LSTM from one split and one run, less than twice the run spread known for ten-digit recognition [[3]](#ref-3)<!--calc-->. Evaluation and corpus are behind (Appendix), so neither the claimed superiority over traditional methods nor the VR use is tested.

## Against the field, component by component

### M06 Temporal model: attention over keyframe features

**Usual approach:** 17 of 18 deep recognizers of isolated words, digits, letters or phrases first public 2016-01 to 2018-09 use no learned weights over frames (Appendix). The exception, WLAS, attends over the visual frames at every decoder step and reached 23.8% word error on LRW against 38.9% before [[5]](#ref-5). Per-frame pretrained VGGNet features fed to LSTMs were the 2016 baseline of Parekh et al. [[2]](#ref-2); the paper adds additive attention over the ten VGG19 vectors (Eqs. 9-12).

**State of the art:** with seen speakers on ten self-recorded words, 95.42% from a CNN-LSTM without attention, eight speakers, separate test part (2024) [later] [[4]](#ref-4), 7.2 points above the paper on another corpus<!--calc-->. With held-out speakers, ten digits stood at 68.0% (2018) [[3]](#ref-3) and CUAVE digits at 78.6% (2017) [[6]](#ref-6).

Both arms take the same 4096 × 10 VGG19 features and initial parameters and differ only by the attention step (Sec. 3.2, Fig. 7). A [concurrent] LRW study also finds attention adds about 4% to a video-only model [[7]](#ref-7). Neither shows the gain beyond run spread. Verdict: standard; attention over visual frames had a prior [[5]](#ref-5), and no matched result exceeds repeated-run spread.

### M12 Evaluation: random clip split, one run, no external baseline

**Usual approach:** of the 18 earlier recognizers, 9 test on held-out speakers and 6 on a fixed benchmark split; 2 test seen speakers on splits fixed in advance, one tuning on separate development speakers [[8]](#ref-8); 1 states no split (Appendix). The paper shuffles all clips, splits them 80/20 at random, names no validation set and reports one run (Sec. 3.2).

**State of the art:** 30, 10 and 13 participants for training, validation and test, mean and standard deviation over ten runs on ten digits (2018) [[3]](#ref-3).

This undoes two conclusions. "The proposed model was stronger than the general CNN-LSTM structure" (Sec. 3.2) rests on 88.2% against 84.9% from one split, while ten-digit accuracy varies with a standard deviation of 2.1 points over ten runs, under a speaker-held-out protocol [[3]](#ref-3). "Superior to the traditional lip-reading recognition methods" (Abstract) has no traditional or published baseline behind it, and the reference list cites no earlier deep lip-reading recognizer (Sec. 3.2; References). The authors note that non-native pronunciation lowers accuracy (Sec. 3.2) and name speaker-independent tests as future work (Sec. 4). Verdict: behind, against the best comparable work [[3]](#ref-3): 15 of 18 earlier studies meet the condition the paper lacks.

### M01 Corpus: private six-speaker digit set

**Usual approach:** all 18 earlier recognizers report on public corpora (Appendix), including ten-digit sets [[6]](#ref-6) [[3]](#ref-3); the paper's six-speaker set (Sec. 3.1) is not released.

**State of the art:** public ten-digit sets with held-out speakers, 68.0% over ten runs (2018) [[3]](#ref-3). Verdict: behind; no later work can be compared on this corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Private ten-digit set, six speakers, up to 100 repetitions | Public corpora: prior deep isolated-unit recognizers (18) (18) | 68.0% ten digits, held-out speakers, ten runs [[3]](#ref-3) | behind |
| M02 Training-only supervision | Digit class labels | Utterance class labels | – | standard |
| M03 Training and adaptation | ImageNet-initialised VGG19; LSTM and attention from random weights | Supervised training, image-pretrained front end | – | standard |
| M04 Use-time action | Voiced digits; video only at classification | Video of voiced speech | – | standard |
| M05 Sensors | Frontal RGB video, landmark mouth crop | Mouth-region video crops | – | standard |
| M06 Processing and decoding | VGG19 per keyframe, attention-weighted LSTM, two dense layers | No learned weighting over frames: prior deep isolated-unit recognizers (18) (17) | 95.42% ten self-recorded words, seen speakers [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Words cut with the audio track | Segmented isolated utterances | – | standard |
| M08 Output | 10-way digit class | Word or digit class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Digit labels from the recording script | Corpus labels | – | standard |
| M12 Evaluation | Random 80/20 clip split, no validation set, one run | Held-out speakers or fixed benchmark split: prior deep isolated-unit recognizers (18) (15) | Held-out speakers, validation set, ten runs [[3]](#ref-3) | behind |
| M13 Device and cost | No compute, latency or parameter figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- VR use (Abstract): the system classifies ten digits cut from the recording with the audio track (Sec. 3.1); video-only recognition of continuous input is not shown.
- Frames three, four, seven and eight "contained the main information of the lip motion" (Sec. 3.2, Fig. 9): no frame-removal control tests this.
- VGG19 is said to "overcome the image deformation" (Sec. 1) and the features to be "fault-tolerant" (Abstract); no perturbation test is reported.

## What the field needs next

- M12: held-out speakers with a validation speaker and repeated runs [[3]](#ref-3), here and on a public digit set [[6]](#ref-6).
- M06: attention against mean pooling and last-state readout over several seeds, with a frame-ablation test.
- M07: word segmentation from video alone.

## Questions for the authors

- How many clips are in the corpus and in the test set?
- Which epoch produced 88.2%, chosen how?
- Are keyframes drawn at random again at test time (Sec. 2.1)?
- Does attention still lead when each speaker is held out in turn?

## Appendix: literature search

- M06, M12 and M01, isolated-word-lipreading-frame-attention-and-test-split; inclusion rule: deep-network recognizers that report their own visual-only accuracy for a closed set of isolated words, digits, letters or short phrases from camera video, any corpus, merged by real title; sentence, connected-digit or continuous transcription, keyword spotting, audio-visual-only or phone-level results, hand-engineered features without a deep network, synthesis, enhancement, separation, synchrony and perception studies, surveys and theses excluded. Dated against 2019-04: prior 2016-01 to 2018-09, [concurrent] 2018-10 to 2019-10.
- Candidates: slot-filled 77 records selected by component text and title (2015-2019); pattern match 131 unique records after adding a main-text keyword scan for digit and lip-reading terms (reference lists cut); 2 OuluVS2 phrase recognizers added from a topic table and 1 study outside the collection described by a read paper; all 134 candidates decided. Known-item recall 0.71 (5 of 7 earlier deep recognizers listed in the OuluVS2 ten-phrase topic table; both missed ones added).
- Labels, prior (18 unique studies; 17 in the collection, 1 described by Parekh et al. 2018, Secs. 2 and 4.1): learned weighting over frames 1 [[5]](#ref-5), none 17; test separation: held-out speakers 9 [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), fixed benchmark split 6, seen speakers only 2 [[8]](#ref-8), not stated 1; public corpus 18, private 0. [Concurrent] (17): learned weighting over frames or features 3 [[7]](#ref-7). The target cites no earlier deep lip-reading recognizer; the collection holds no earlier decoder by either author.
- Read: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[4]](#ref-4).
- Standing: ten-class isolated digit or word accuracy, visual only at test; seen-speaker and held-out-speaker protocols compared separately.

## References

Numbered by first citation. BibTeX in the same order and keys: [automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho.bib](automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho.bib).

1. <a id="ref-1"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Target. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
2. <a id="ref-2"></a>Parekh, D., Gupta, A., Chhatpar, S., Kumar, A. Y., Kulkarni, M. “Lip Reading Using Convolutional Auto Encoders as Feature Extractor.” *arXiv preprint*, 2018. arXiv:[1805.12371](https://arxiv.org/abs/1805.12371). MIRACL-VC1 ten words: 98% seen speakers, 63.22% held-out speaker (15 folds). [wiki: arxiv-1805.12371](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.12371/article.md)
3. <a id="ref-3"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Ten digits, 13 held-out participants, mean of ten runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
4. <a id="ref-4"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Ten self-recorded words, eight speakers, 95.42%. [later] [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
5. <a id="ref-5"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Attention over visual frames; LRW 23.8% WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
6. <a id="ref-6"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). CUAVE ten digits, held-out speakers, 78.6%. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
7. <a id="ref-7"></a>Walawalkar, D., He, Y., Pillai, R. “An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1812.09336](https://arxiv.org/abs/1812.09336). Attention adds about 4% to a video-only LRW model. [concurrent] [wiki: arxiv-1812.09336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1812.09336/article.md)
8. <a id="ref-8"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). GRID 51 words, speaker-dependent, tuning on separate development speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
