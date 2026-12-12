# Speaker-independent classification of phonetic segments from raw ultrasound in child speech

Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. · ICASSP 2019, pp. 1328–1332 · 2019 · [doi:10.1109/ICASSP.2019.8683564](https://doi.org/10.1109/ICASSP.2019.8683564) · [arXiv:1907.01413](https://arxiv.org/abs/1907.01413)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced words and non-words, 58 children (UXTD) | Voiced speech recorded with ultrasound |  | ● Standard (Corpus from the same group.) |
| M02 Teacher signal | Forced-aligned phone labels | Labels from acoustic alignment |  | ● Standard (Audio used only to label training and test frames.) |
| M03 Train / calibrate | Speaker-mean input; fine-tuning on the new child | Labelled adaptation, of 17 earlier decoders | 12 of 17 | ● Standard (A per-utterance i-vector appended to the input existed (flesh-point recognizer, 2017); the mean channel adds 7.58 points on unseen children.) |
| M04 Use-time act | Voiced articulated speech | Voiced speech |  | ● Standard (No silent condition.) |
| M05 Sensing | Midsagittal B-mode ultrasound, raw scan lines | Midsagittal B-mode ultrasound |  | ● Standard (Probe placement not measured.) |
| M06 Decoding | DNN on raw, PCA or DCT input; small CNN on raw frames | PCA or DCT features into a neural classifier |  | ● Standard (CNN on raw frames best in 6 of 7 rows.) |
| M07 Runtime aids | None | None |  | – Not applicable (Frame classification.) |
| M08 Output | Four place classes per mid-phone frame | Phone or word classes |  | ● Standard (Coarse classes; /r/ is a class of one phone.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Automatic forced alignment of the audio | Forced-aligned phone boundaries |  | ● Standard (No manual check of the labels reported.) |
| M12 Evaluation | Leave-one-child-out, 58 children; accuracy | No held-out speaker, of 29 earlier ultrasound decoders | 23 of 29 | ● Standard (Largest held-out-speaker ultrasound test of its time; cohort cross-validation existed for flesh-point recognizers.) |
| M13 Hardware & limits | Not stated | Not stated |  | ✕ Not reported (No model size or runtime.) |

</details>

## Verdict

The paper is the first of its kind: its 67.00% four-class accuracy on 58 held-out children (CNN with the speaker-mean channel) [[1]](#ref-1) had no earlier result on the task, the closest being a tongue-gesture classifier tested on one unseen speaker of three [[2]](#ref-2); on the same split it now stands 18.18 points below the best later accuracy, 85.18% with self-supervised pretraining on unlabelled frames that include the test children's [[3]](#ref-3)<!--calc-->. Both changed components are standard. The speaker-mean input (M03) carries the gain, 7.58 points on unseen children<!--calc-->, but a signal-derived per-utterance i-vector appended to the input already existed [[4]](#ref-4). Leave-one-child-out testing (M12) is the largest held-out-speaker ultrasound test of its time (Appendix), but cohort cross-validation already existed for other articulatory signals [[4]](#ref-4). The mean frame helps unseen speakers, but not in every scenario as claimed (Table 1).

## Against the field, component by component

### M03 Training and adaptation: speaker-mean input and fine-tuning

**Usual approach:** of 17 earlier non-acoustic decoders reporting a speaker-handling step against none, 12 adapt with the new speaker's labelled data, 6 normalize with label-free statistics of the speaker's recordings and one appends a signal-derived speaker vector; none is an ultrasound decoder (Appendix). The paper does both: fine-tuning on the new child's labelled frames (usual) and a label-free mean frame as a second CNN channel.

**State of the art:** no later system conditions on the speaker; the best later accuracy on the same split, 85.18% (2024), uses none [[3]](#ref-3).

The mean channel lifts speaker-independent accuracy from 59.42% to 67.00% for the CNN and 54.15% to 60.52% for the raw DNN (Table 1) [[1]](#ref-1), halving the gap to seen speakers, from 15.28 to 7.81 points<!--calc-->. The idea is older: Kim et al. appended a per-utterance i-vector computed from the articulatory data, which alone degraded their LSTM and BLSTM recognizers [[4]](#ref-4), and lip reading used per-speaker z-score normalization [[5]](#ref-5). Feeding the mean is a new form (the four earlier ultrasound systems that handled a new speaker adapted with that speaker's data, Appendix), but the design is standard, and not ahead: no earlier matched value exists and held-out-speaker ultrasound classification had been shown [[2]](#ref-2), [[6]](#ref-6).

### M12 Evaluation: leave-one-child-out over 58 children

**Usual approach:** 23 of 29 earlier ultrasound decoders and estimators test on training speakers, 4 adapt to a new speaker with its data, and 2 hold out one speaker with no data: one of three [[2]](#ref-2), one after training on 8 [[6]](#ref-6) (Appendix). The paper holds out each of 58 children in turn.

**State of the art:** a 2024 extension of the [later] line begun by Xiong et al. [[7]](#ref-7) reuses this protocol, reproduces the target's no-mean rows and reaches 85.18% accuracy, pretraining on all frames of every utterance, test children's included [[3]](#ref-3).

The authors state this difference (Sec. 1.2). But rotating every speaker through the test set was already the protocol of flesh-point recognizers, with six leave-two-subjects-out folds [[4]](#ref-4), so the design is standard; the scale is the contribution. It reports overall accuracy only, with the test class balance not given (Sec. 2.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced words and non-words, 58 children (UXTD) | Voiced speech recorded with ultrasound | – | standard |
| M02 Training-only supervision | Forced-aligned phone labels | Labels from acoustic alignment | – | standard |
| M03 Training and adaptation | Speaker-mean input; fine-tuning on the new child | Labelled adaptation, of 17 earlier decoders (12) | – | standard |
| M04 Use-time action | Voiced articulated speech | Voiced speech | – | standard |
| M05 Sensors | Midsagittal B-mode ultrasound, raw scan lines | Midsagittal B-mode ultrasound | – | standard |
| M06 Processing and decoding | DNN on raw, PCA or DCT input; small CNN on raw frames | PCA or DCT features into a neural classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Four place classes per mid-phone frame | Phone or word classes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic forced alignment of the audio | Forced-aligned phone boundaries | – | standard |
| M12 Evaluation | Leave-one-child-out, 58 children; accuracy | No held-out speaker, of 29 earlier ultrasound decoders (23) | 85.18% accuracy, same 58-child split, self-supervised pretraining (2024) [[3]](#ref-3) | standard |
| M13 Device and cost | Not stated | Not stated | – | not reported |

## Where the claims outrun the evidence

- "Speaker means improve results across all scenarios" (Sec. 3) is contradicted by Table 1: the adapted CNN falls from 72.67% to 71.30% and the adapted PCA DNN from 68.37% to 68.02% with the mean, and the multi-speaker CNN gains 0.11 points<!--calc--> from one run each. Only the gain on unseen speakers is supported.
- The conclusion attributes the drop "mostly" to speaker differences and "also" to probe shifts (Sec. 5); neither was measured, as the authors note for image quality (Sec. 4).
- The 50-frame claim (Sec. 5; Fig. 3: 68.89% against 66.56%) compares a model pretrained on the other 57 children and then fine-tuned<!--calc--> with a model trained from scratch on about 185 frames, from one run each. It shows the value of pooled pretraining, already reported for contour tracking with fewer than 40 target images [[6]](#ref-6), not that 50 frames suffice.
- The speaker mean is "the pixel-wise mean of all raw frames associated with a given speaker" (Sec. 2.4), and the conclusion uses "the mean of all ultrasound frames for a new speaker" (Sec. 5): as described, the speaker-independent condition uses the held-out child's unlabelled test frames.

## What the field needs next

- M03: compute the speaker statistic from an unlabelled enrolment recording kept apart from the test frames, and compare it with an ultrasound-derived speaker embedding on the same split.
- M12: report balanced accuracy, chance level and confusions on the 58-child split, and pretrain only on training children, so that later figures [[3]](#ref-3), [[8]](#ref-8) can be ranked.
- M05: measure probe placement per session to test the probe-shift explanation.

## Questions for the authors

- Please confirm whether the held-out child's mean frame includes that child's test frames, and give the accuracy when it is computed from training utterances only.
- What is the class distribution of the test frames, and what is the majority-class accuracy?
- How much do the Table 1 cells vary across random seeds?

## Appendix: literature search

- M03, topic articulatory-recognizer-speaker-adaptation. Inclusion rule: decoders that output text or classes from non-acoustic speech signals measured on the speaker (flesh-point magnetic sensing, EMG, ultrasound, lip video, neural recordings) and report a speaker- or session-adapted, normalized or conditioned system against an unadapted one, first public before 2018-10 (target first public 2019-04); contour or articulatory-model estimators, audio-at-test systems and reviews excluded; versions merged by title. Slot-filled: 1,526 unique studies in M03. Keyword matches for the topic over the whole collection: 48 unique studies (main text). Dated population: 17 prior unique studies, design labels from their method passages: labelled adaptation 12, label-free normalization 6, unsupervised adaptation 2, appended speaker vector 1 (a study counts under each design it uses); ultrasound members 0. Usual design: labelled adaptation, 12 of 17 (confirmed). [Concurrent]: visual identity vectors for lip reading (2019-09). Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall: 1.0 (3 of 3).
- M12, topic ultrasound-tongue-speaker-split. Inclusion rule: ultrasound tongue-imaging decoders and estimators with an evaluated output, first public before 2018-10, labelled by whether the test speaker is absent from training, present only through adaptation data, or present in training; corpora, phonetics, perception, visualization, hardware, clinical reports and reviews excluded; versions merged by title; decoders the target cites are included. Keyword matches: 148 unique studies with ultrasound input, each given a decision: 27 prior decoders and estimators included, 13 [concurrent], 69 [later], the rest excluded or merged as versions; plus 2 prior decoders cited by the target and outside the collection, [[2]](#ref-2) (held-out speaker, per the target's Sec. 1.2) and Liu et al. 2016 (speaker-dependent, per the same section), for 29 prior. Design labels: no held-out-speaker test 23, new speaker with adaptation data 4, held-out speaker with no data 2, every speaker held out in turn 0 (confirmed). Read: [[6]](#ref-6), [[3]](#ref-3), [[8]](#ref-8), [[4]](#ref-4). Known-item recall: 1.0 (10 of 10 ultrasound decoders cited by the target and held in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Speaker-independent Classification of Phonetic Segments from Raw Ultrasound in Child Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 1328–1332. doi:[10.1109/ICASSP.2019.8683564](https://doi.org/10.1109/ICASSP.2019.8683564). arXiv:[1907.01413](https://arxiv.org/abs/1907.01413). [wiki: arxiv-1907.01413](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01413/article.md)
2. <a id="ref-2"></a>Xu, K., Roussel, P., Csapó, T. G., Denby, B. “Convolutional neural network-based automatic classification of midsagittal tongue gestural targets using B-mode ultrasound images.” *The Journal of the Acoustical Society of America*, 2017, 141(6), EL531–EL537. doi:[10.1121/1.4984122](https://doi.org/10.1121/1.4984122).
3. <a id="ref-3"></a>Xu, K., You, K., Zhu, B., Feng, M., Feng, D., Yang, C. “Masked Modeling-Based Ultrasound Image Classification via Self-Supervised Learning.” *IEEE Open Journal of Engineering in Medicine and Biology*, 2024, 5, 226–237. doi:[10.1109/OJEMB.2024.3374966](https://doi.org/10.1109/OJEMB.2024.3374966). [later] [wiki: doi-10.1109-ojemb.2024.3374966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-ojemb.2024.3374966/article.md)
4. <a id="ref-4"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323–2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
5. <a id="ref-5"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
6. <a id="ref-6"></a>Fabre, D., Hueber, T., Bocquelet, F., Badin, P. “Tongue Tracking in Ultrasound Images using EigenTongue Decomposition and Artificial Neural Networks.” *Interspeech*, 2015, 2410–2414. doi:[10.21437/Interspeech.2015-521](https://doi.org/10.21437/Interspeech.2015-521). [wiki: doi-10.21437-interspeech.2015-521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-521/article.md) [wiki: isca-fabre15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fabre15_interspeech/article.md)
7. <a id="ref-7"></a>Xiong, Y., Xu, K., Jiang, M., Cheng, L., Dou, Y., Wang, J. “Improving the Classification of Phonetic Segments from Raw Ultrasound Using Self-Supervised Learning and Hard Example Mining.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8262–8266. doi:[10.1109/ICASSP43922.2022.9746804](https://doi.org/10.1109/ICASSP43922.2022.9746804). [later]
8. <a id="ref-8"></a>Al Ani, S., Cleland, J., Zoha, A. “Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging.” *Proceedings of the 17th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS)*, 2024, 326–331. doi:[10.5220/0012592700003657](https://doi.org/10.5220/0012592700003657). arXiv:[2402.17482](https://arxiv.org/abs/2402.17482). [later] [wiki: arxiv-2402.17482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.17482/article.md)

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
- [`components/M03/articulatory-recognizer-speaker-adaptation.csv`](../../components/M03/articulatory-recognizer-speaker-adaptation.csv): M03 topic "articulatory-recognizer-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 48 pattern match, usual design in 27, 4 read in full)
- [`components/M12/ultrasound-tongue-speaker-split.csv`](../../components/M12/ultrasound-tongue-speaker-split.csv): M12 topic "ultrasound-tongue-speaker-split", every candidate paper with its decision (6960 slot-filled, 148 pattern match, usual design in 48, 4 read in full)


## More reviews in Ultrasound & tongue imaging

- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.
- [SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks](../sottovoce/) (2019). Audio route into an unmodified smart speaker is ahead; CNN mapping and ultrasound-only input are standard; silent use and the unreported held-out split are behind.
- [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/) (2019). Continuous F0 targets from articulation were prior work; MVF carrying voicing instead of a flag is new but unproven: the F0 RMSE gain uses different reference contours and naturalness is not better.
- [3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces](../3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces/) (2020). (2+1)D front end is standard: established in lip reading, ported to ultrasound; a 6.3% MSE edge over CNN+LSTM, one speaker, no spread; MSE-only evaluation (evaluation behind).
- [Ultra2Speech - A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images](../ultra2speech-a-deep-learning-framework-for-formant-frequency-estimation-and-tracking-from-ultrasound-tongue-images/) (2020). Formant target and hybrid front end are standard; evaluation is behind: random one-second clip split of one speaker, where earlier ultrasound work held out whole utterances.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
