# Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory

Y. Lu, H. Li. Applied Sciences 9(8), 1599, 2019. [doi:10.3390/app9081599](https://doi.org/10.3390/app9081599)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Private ten-digit set, six speakers, up to 100 repetitions | Public corpora, prior deep isolated-unit recognizers | 20 of 20 | ▼ Behind (Not released (Sec. 3.1).) |
| M02 Teacher signal | Digit class labels | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | ImageNet-initialised VGG19; LSTM and attention from random weights | Supervised training, image-pretrained front end |  | ● Standard (Batch 50, rate 0.001.) |
| M04 Use-time act | Voiced digits; video only at classification | Video of voiced speech |  | ● Standard (Non-native speakers.) |
| M05 Sensing | Frontal RGB video, landmark mouth crop | Mouth-region video crops |  | ● Standard (224 x 224 crops (Sec. 2.1).) |
| M06 Decoding | VGG19 per keyframe, attention-weighted LSTM, two dense layers | No learned weighting over frames, prior deep isolated-unit recognizers | 19 of 20 | ● Standard (Precedent: WAS [@chung2017lip]; one run.) |
| M07 Runtime aids | Words cut with the audio track | Segmented isolated utterances |  | ● Standard (Ten keyframes per word.) |
| M08 Output | 10-way digit class | Word or digit class |  | ● Standard (SoftMax over ten classes.) |
| M09 Confirmation | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M11 Eval reference | Digit labels from the recording script | Corpus labels |  | ● Standard (As recorded.) |
| M12 Evaluation | Random 80/20 clip split, no validation set, one run | Held-out speakers with validation data, prior deep isolated-unit recognizers | 8 of 20 | ▼ Behind (Undoes the lead over the CNN-LSTM.) |
| M13 Hardware & limits | No compute, latency or parameter figure | Not reported |  | ✕ Not reported (VR use motivates it.) |

</details>

## Verdict

The headline 88.2% on ten English digits [[1]](#ref-1) shares no measure with earlier work: it comes from a private six-speaker set split at random by clip, the seen-speaker protocol under which ten MIRACL-VC1 words reached 98% but fell to 63.22% with the test speaker held out [[2]](#ref-2), while held-out ten-digit results ranged from 68.0% over ten runs [[3]](#ref-3) to 78.6% on CUAVE, where a traditional AAM-HMM system was listed at 83.0% [[4]](#ref-4). The changed component, attention over ten VGG19 frame vectors before an LSTM, is standard: the video-only Watch, Attend and Spell model already attended over frames [[5]](#ref-5), and per-frame features from a pretrained VGGNet fed to an LSTM were used by Garg et al. in 2016, as Parekh et al. describe [[2]](#ref-2). Its support is a 3.3-point lead over the authors' CNN-LSTM from one run. Evaluation and corpus are behind (Appendix), so neither the claimed superiority over traditional methods nor the VR use is tested.

## Against the field, component by component

### M06 Temporal model: attention over keyframe features

**Usual approach:** 19 of 20 deep recognizers of isolated words, digits, letters or phrases first public 2016-01 to 2018-09 use no learned weights over frames (Appendix). The exception, the video-only Watch, Attend and Spell model (WAS), attends over the visual frames at every decoder step and reached 23.8% word error on LRW against 38.9% before [[5]](#ref-5). Garg et al. had fed per-frame features of a pretrained VGGNet to an LSTM in 2016, as Parekh et al. describe [[2]](#ref-2); the paper adds additive attention over the ten VGG19 vectors (Eqs. 9-12).

**State of the art:** no result shares the paper's corpus. The closest later design, ten self-recorded Indonesian words with eight seen speakers and a separate test part, reports 95.42% from a CNN-LSTM without attention (2024) [later] [[6]](#ref-6). With held-out speakers, ten digits stood at 68.0% (2018) [[3]](#ref-3) and CUAVE digits at 78.6% (2017) [[4]](#ref-4).

Both arms take the same 4096 × 10 VGG19 features and initial parameters and differ only by the attention step (Sec. 3.2, Fig. 7). A [concurrent] LRW study finds attention adds about 4% to a video-only model [[7]](#ref-7). Verdict: standard; attention over visual frames had a prior [[5]](#ref-5), and no repeated runs show the lead.

### M12 Evaluation: random clip split, one run, no external baseline

**Usual approach:** of the 20 earlier recognizers, 9 test on held-out speakers, 8 of them with validation or tuning data kept apart, and 8 on a fixed benchmark split; 2 test seen speakers, one tuning on separate development speakers [[8]](#ref-8); 2 report repeated runs (Appendix). The paper shuffles all clips, splits them 80/20 at random, names no validation set and reports one run (Sec. 3.2).

**State of the art:** 30, 10 and 13 participants for training, validation and test, mean and standard deviation over ten runs on ten digits (2018) [[3]](#ref-3).

Two conclusions are left unsupported. "The proposed model was stronger than the general CNN-LSTM structure" (Sec. 3.2) rests on 88.2% against 84.9%. Both arms share the split, but with one run and no stated selection rule (Sec. 3.2, Fig. 8) the lead is not shown to exceed run-to-run variation; the only ten-digit spread on record, 2.1 points under a held-out-speaker protocol [[3]](#ref-3), would cover it<!--calc-->. "Therefore, our proposed method is superior to the traditional lip-reading recognition methods and the general neural networks" (Abstract) has no baseline of either kind: the paper cites traditional recognizers (refs. 9-12) and one deep audio-visual recognizer (ref. 4) but reports no result from any, while an AAM-HMM system was listed at 83.0% on CUAVE digits with held-out speakers [[4]](#ref-4). The authors themselves name speaker-independent tests as future work (Sec. 4). Verdict: behind, against the best comparable work [[3]](#ref-3): 8 of 20 earlier studies test held-out speakers with validation data kept apart, three read [[2]](#ref-2) [[4]](#ref-4).

### M01 Training-time action: private six-speaker digit set

**Usual approach:** all 20 earlier recognizers in the window report on public corpora (Appendix), including ten-digit sets [[4]](#ref-4) [[3]](#ref-3); the paper's six-speaker set (Sec. 3.1) is not released.

**State of the art:** public ten-digit sets with held-out speakers (2017-2018) [[3]](#ref-3). Verdict: behind; no later work can be compared on this corpus.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Private ten-digit set, six speakers, up to 100 repetitions | Public corpora, prior deep isolated-unit recognizers (20) | 68.0% ten digits [[3]](#ref-3); 78.6% CUAVE digits [[4]](#ref-4); held-out speakers | behind |
| M02 Training-only supervision | Digit class labels | Utterance class labels | – | standard |
| M03 Training and adaptation | ImageNet-initialised VGG19; LSTM and attention from random weights | Supervised training, image-pretrained front end | – | standard |
| M04 Use-time action | Voiced digits; video only at classification | Video of voiced speech | – | standard |
| M05 Sensors | Frontal RGB video, landmark mouth crop | Mouth-region video crops | – | standard |
| M06 Processing and decoding | VGG19 per keyframe, attention-weighted LSTM, two dense layers | No learned weighting over frames, prior deep isolated-unit recognizers (19) | – | standard |
| M07 Lexicon and LM | Words cut with the audio track | Segmented isolated utterances | – | standard |
| M08 Output | 10-way digit class | Word or digit class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Digit labels from the recording script | Corpus labels | – | standard |
| M12 Evaluation | Random 80/20 clip split, no validation set, one run | Held-out speakers with validation data, prior deep isolated-unit recognizers (8) | Held-out speakers, validation set, ten runs [[3]](#ref-3) | behind |
| M13 Device and cost | No compute, latency or parameter figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- VR use (Abstract): the system classifies ten digits cut from the recording with the audio track (Sec. 3.1); video-only recognition of continuous input is not shown.
- Frames three, four, seven and eight "contained the main information of the lip motion" (Sec. 3.2, Fig. 9): no frame-removal control tests this.
- VGG19 is said to "overcome the image deformation" (Sec. 1); no perturbation test is reported.

## What the field needs next

- M12: held-out speakers with a validation speaker and repeated runs [[3]](#ref-3), here and on a public digit set [[4]](#ref-4).
- M06: attention against mean pooling and last-state readout over several seeds, with a frame-ablation test.
- M07: word segmentation from video alone.

## Questions for the authors

- Which epoch produced 88.2%, chosen how?
- Are keyframes drawn at random again at test time (Sec. 2.1)?
- Does attention still lead when each speaker is held out in turn?

## Appendix: literature search

- M06, M12 and M01, isolated-word-lipreading-frame-attention-and-test-split; inclusion rule: deep-network recognizers that report their own visual-only accuracy for a closed set of isolated words, digits, letters or short phrases from camera video, any corpus, merged by real title; sentence, connected-digit or continuous transcription, keyword spotting, audio-visual-only or phone-level results, hand-engineered features without a deep network, synthesis, enhancement, separation, synchrony and perception studies, surveys and theses excluded (Afouras et al. 2018 excluded: LRW only pre-trains its front end). Dated against 2019-04: prior 2016-01 to 2018-09, [concurrent] 2018-10 to 2019-10. The window opens with deep end-to-end recognizers; before it, Noda et al. 2014 trained a CNN lip reader on a six-speaker corpus of the authors' group and tested on the same speakers [[9]](#ref-9).
- Candidates: slot-filled 77 records selected by component text and title (2015-2019); pattern match 131 unique records after adding a main-text keyword scan for digit and lip-reading terms (reference lists cut); added 2 OuluVS2 phrase recognizers and 2 LRW-era word decoders from topic tables, 1 study described by a read paper and 1 recognizer cited by the target; all 137 candidates decided. Known-item recall 0.56 (5 of 9 earlier deep recognizers listed in two topic tables; all four missed ones added).
- Labels, prior (20 unique studies; 17 in the collection, 1 described by Parekh et al. 2018, Secs. 2 and 4.1, 2 known from a topic table): learned weighting over frames 1 [[5]](#ref-5), none 19; test separation: held-out speakers 9 [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2), fixed benchmark split 8, seen speakers only 2 [[8]](#ref-8), not stated 1; validation or tuning data stated 14, held-out speakers with such data 8; repeated runs 2; public corpus 20, private 0. [Concurrent] (17): learned weighting over frames or features 3 [[7]](#ref-7). The target cites traditional recognizers (refs. 3, 9-12) and one deep audio-visual recognizer (ref. 4, no visual-only closed-set result); the collection holds no earlier decoder by either author.
- Read: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[9]](#ref-9).
- Standing: ten-class isolated digit or word accuracy, visual only at test; seen-speaker and held-out-speaker protocols compared separately.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Target. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
2. <a id="ref-2"></a>Parekh, D., Gupta, A., Chhatpar, S., Kumar, A. Y., Kulkarni, M. “Lip Reading Using Convolutional Auto Encoders as Feature Extractor.” *arXiv preprint*, 2018. arXiv:[1805.12371](https://arxiv.org/abs/1805.12371). MIRACL-VC1 ten words: 98% seen speakers, 63.22% held-out speaker (15 folds). [wiki: arxiv-1805.12371](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.12371/article.md)
3. <a id="ref-3"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Ten digits, 13 held-out participants, mean of ten runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
4. <a id="ref-4"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). CUAVE ten digits, held-out speakers, 78.6%; lists visemic AAM + HMM at 83.0%. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
5. <a id="ref-5"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Attention over visual frames; video-only WAS 23.8% WER on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
6. <a id="ref-6"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Ten self-recorded words, eight speakers, 95.42%. [later] [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
7. <a id="ref-7"></a>Walawalkar, D., He, Y., Pillai, R. “An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1812.09336](https://arxiv.org/abs/1812.09336). Attention adds about 4% to a video-only LRW model. [concurrent] [wiki: arxiv-1812.09336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1812.09336/article.md)
8. <a id="ref-8"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). GRID 51 words, speaker-dependent, tuning on separate development speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
9. <a id="ref-9"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Interspeech*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). CNN lip reader, six speakers, 300 Japanese words, closed-speaker test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)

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
- [`components/M06/isolated-word-lipreading-frame-attention-and-test-split.csv`](../../components/M06/isolated-word-lipreading-frame-attention-and-test-split.csv): M06 topic "isolated-word-lipreading-frame-attention-and-test-split", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images](../lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/) (2019). Not above the best earlier result: 90.9% on the OuluVS2 phrases against 91.8% for an uncited 2017 model; its landmark-patch gain rests on choices tuned on reported test accuracies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
