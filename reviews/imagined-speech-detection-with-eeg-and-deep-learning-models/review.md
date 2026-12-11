# Imagined Speech detection with EEG and Deep Learning Models

Warren, C. · Master of Engineering (Research) thesis, Swinburne University of Technology · 2026 · [doi:10.25916/sut.32131414](https://doi.org/10.25916/sut.32131414)

## Verdict

No earlier result shares the thesis's data or protocol: its 25.63% mean six-class accuracy (EEGNet, ten participants, own English commands, chance 16.66%, Table 4-3) [[1]](#ref-1) has only unmatched anchors on the Spanish six-word Coretto set: 45.00% under 5-fold cross-validation [[2]](#ref-2) and 25.1% under nested cross-validation [[3]](#ref-3), and 96.49% listed without protocol in the thesis's Table 2-3; today a [concurrent] benchmark finds within-category pairwise balanced accuracy at or near chance [[4]](#ref-4). Testing neurotypical-trained decoders on a participant with Friedreich ataxia (M03) has no earlier counterpart among the patient studies screened (Appendix) [[5]](#ref-5), but runs once, on one patient, and fails: 14.89–16.92% on uncleaned data and about 22% on 63 cleaned trials, not above chance <!--calc-->. Electrode subsets (M05) are standard. For evaluation (M12) the data that ranked window and electrodes are unstated, and the same pooled numbers then support the temporal and spatial hypotheses.

## Against the field, component by component

### M03 Training: neurotypical-trained decoders tested on a patient

**Usual approach:** among 71 candidate studies screened, one earlier non-invasive decoder reports results from patients, and it trains on each patient: MEG, three participants with ALS, best 75% on five imagined phrases [[5]](#ref-5) (Appendix).

**State of the art:** Ko et al. (2025, [concurrent]): one participant with aphasia, four Korean classes (chance 25%), EEG decoder trained on that participant, over 60% online; patient-trained [[6]](#ref-6) <!--calc-->.

The test has no prior counterpart (Appendix), but its three feature pipelines reuse the same 63 cleaned trials of one patient (Fig. 4-13). Raw features reach about 22% (Sec. 4.2.6); 14 of 63 correct gives a one-sided binomial p of about 0.15, and 17 correct would be needed for p < 0.05 <!--calc-->. Sec. 4.2.6 reads this as support for H1, while Sec. 5.6 states that the neurotypical-trained models failed to decode the participant's imagined speech. The authors concede the data asymmetry "may have artificially inflated the clinical score" (Sec. 5.2). The firm finding is retention: 63 of 1,050 clinical trials (6.0%) survive cleaning against 64.7% in controls (Sec. 5.3). Verdict: standard; the design is new but shown once, with a null result.

### M05 Sensors: a-priori electrode subsets

**Usual approach:** the full montage, with a-priori anatomical subsets tested earlier: frontal and temporal electrodes [[7]](#ref-7), Broca, Wernicke and prefrontal groups [[8]](#ref-8), channels over Broca and Wernicke areas [[9]](#ref-9).

**State of the art:** Shah et al. (2024): 2020 BCI Competition data, five classes, kNN, 10-fold cross-validation; 19 selected channels 75.2% against 71.2% with all 64 [[10]](#ref-10).

The claim that subsets "outperform full electrode arrays" (Sec. 5.5) rests on Fig. 4-4, which averages over all time windows (Sec. 4.2.1); no held-out subset-versus-64 test is reported, and the clinical participant did best with all 64 (Sec. 5.5). The thesis's own check on the same competition data reaches about 35% over five classes (Sec. 3.6.4), about 36 points below Shah's all-channel 71.2% (40 below the 75.2% subset) under unmatched protocols <!--calc-->. Verdict: standard.

### M12 Evaluation: selection of window and electrodes

**Usual approach:** earlier six-word and covert-vowel studies that tune choices nest them inside training folds [[11]](#ref-11), [[3]](#ref-3) or use per-subject 5-fold cross-validation [[2]](#ref-2). The thesis tunes hyperparameters by 10-fold cross-validation inside its 90% training part (Sec. 3.6.3) but ranks window and electrodes on pooled results of unstated origin (Sec. 4.2.1).

**State of the art:** Van Dyck and Van Hulle (2026, [concurrent]): nested 5×5 cross-validation over nine datasets, pairwise balanced accuracy; within-category decoding at or near chance [[4]](#ref-4).

The 200–500 ms window and electrode set were ranked on accuracy pooled across participants, electrode sets and models (19.28%, Sec. 4.2.1) and then cited as support for H2 and H3 (Sec. 5.4, Sec. 5.5), so the window is declared best by the score that picked it. Five imagery cues follow each word presentation (Sec. 3.4.3) and the per-participant partition is drawn with one seed (Sec. 3.6.3); a random utterance-level split would place repetitions of one presentation on both sides, and the thesis does not say otherwise. With 37–91 test trials per participant, 24–30% is needed for p < 0.05 <!--calc-->. Verdict: not reported; the circular support stands either way.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagined six words; 10 neurotypical, 1 with Friedreich ataxia | Imagined-speech task trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Trained on 10 neurotypical participants, tested on the clinical participant | Model trained on the patient (1) | – | standard |
| M04 Use-time action | Imagined speech; five cues per visual word | Imagined speech after a cue | – | standard |
| M05 Sensors | 64-channel EEG; a-priori sets of 15 and 26 | Full montage | – | standard |
| M06 Processing and decoding | Wavelet, PCA or raw EEG into MLP, LSTM, EEGNet and others | Standard EEG classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of six labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Hyperparameters by 10-fold CV in 90%; window and electrodes ranked on pooled results, data unstated | Nested selection inside training folds | – | not reported |
| M13 Device and cost | Offline; 6.0% clinical retention | Offline laboratory recording | – | standard |

## Where the claims outrun the evidence

- The Abstract gives 25.63% to LSTM; Table 4-3 gives it to EEGNet.
- "Within 1–2%" of neurotypical averages (Sec. 4.2.2) against Table 4-4: Deep LSTM 19% against 25%, EEGNet 26% against 21%.
- H2 predicted 20–450 ms (Sec. 3.2.1); per-participant best windows run to 800–1000 ms (Table 4-2).
- The paradigm is said to remove public-dataset confounds (Sec. 5.6), yet a visual word precedes every imagery epoch (Sec. 3.4.3) with no control condition.

## What the field needs next

- M03: neurotypical- against patient-trained decoders on several patients, with chance bounds.
- M12: window and electrode selection nested in training folds; test folds split by presentation.
- M05: subset against 64 channels on held-out data.

## Questions for the authors

- Were the rankings in Sec. 4.2.1 computed on the held-out 10%?
- Were the five repetitions of one presentation kept on one side of the split?
- How many clinical test trials lie behind each clinical value in Table 4-4?

## Appendix: literature search

**M03 healthy-to-patient-imagined-speech-transfer.** Inclusion rule: non-invasive (scalp EEG, MEG or fNIRS) decoders of imagined, inner or covert speech content that report decoding results from at least one participant with a neurological or speech-motor condition; the design compared is whether the patient's model is trained on that patient's data or on healthy participants only. Patients named only as motivation or in cited work, reviews, datasets, disease detection, neuroscience without a decoder and intracranial recordings are excluded; versions count once; prior = first public before 2025-11. Counts: 1,526 unique studies slot filled for training; pattern match over the texts of non-invasive imagined-speech papers naming such participants, 105 entries, 71 unique studies, every one dispositioned; a second pass on recruitment sentences added none. Included: 1 prior [[5]](#ref-5) and 1 [concurrent] [[6]](#ref-6). Usual design: model trained on the patient's own data, 1 of 1 prior (confirmed); healthy-trained models tested on a patient, 0 of 1 prior. Read in full: [[5]](#ref-5), [[6]](#ref-6).

**M05 imagined-speech-eeg-a-priori-electrode-subset.** Inclusion rule: imagined, covert or inner speech closed-set decoders from scalp EEG, prior = first public before 2025-11; the design compared is the electrode set fed to the decoder (full montage, data-driven selection, a-priori anatomical subset). Counts: 7,329 unique studies slot filled for sensors; topic population 167 unique studies by pattern match. No field share is stated; design labels were assigned to the read priors: a-priori subsets [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); data-driven selection [[10]](#ref-10). Known-item recall for these four items 0.75.

**M12 imagined-speech-eeg-split-repetition-and-selection.** Inclusion rule: imagined, covert or inner speech decoders from scalp EEG, prior = first public before 2025-11; the design compared is fold-averaged, nested or leave-one-out estimation against one fixed split, and whether every tuned choice is selected apart from the test data. Counts: 6,960 unique studies slot filled for evaluation; topic population 167 unique studies by pattern match. Read priors: nested selection [[11]](#ref-11), [[3]](#ref-3); per-subject 5-fold cross-validation [[2]](#ref-2); [concurrent] benchmark [[4]](#ref-4). Known-item recall for four items 0.75 (topic seeds 0.67).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Warren, C. “Imagined Speech detection with EEG and Deep Learning Models.” *Master of Engineering (Research) thesis, Swinburne University of Technology*, 2026. doi:[10.25916/sut.32131414](https://doi.org/10.25916/sut.32131414). Target. [wiki: sut-warren26_thesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sut-warren26_thesis/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; six Coretto words, per-subject 5-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; six Coretto words, per-subject nested cross-validation; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Concurrent; nested cross-validation benchmark over nine datasets. [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Hernandez, A., Heitzman, D., Austin, S. G., Wang, J. “Neural Speech Decoding for Amyotrophic Lateral Sclerosis.” *Interspeech 2020*, 2020, 2782-2786. doi:[10.21437/Interspeech.2020-3071](https://doi.org/10.21437/Interspeech.2020-3071). Prior; MEG, imagined and spoken phrases, three participants with ALS, per-participant decoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-decoding-for-amyotrophic-lateral-sclerosis) [wiki: isca-dash20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dash20_interspeech/article.md)
6. <a id="ref-6"></a>Ko, E., Kim, S., Jo, H. “Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia.” *arXiv preprint*, 2025. arXiv:[2511.07920](https://arxiv.org/abs/2511.07920). Concurrent; one participant with aphasia, patient-trained online decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia) [wiki: arxiv-2511.07920](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07920/article.md)
7. <a id="ref-7"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; frontal and temporal electrodes only. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
8. <a id="ref-8"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10, 217-226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Prior; anatomical channel groups. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multiclass-covert-speech-classification-using-extreme-learning-machine) [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md)
9. <a id="ref-9"></a>Lee, S., Lee, Y., Lee, S. “Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG.” *arXiv preprint*, 2021. arXiv:[2105.14787](https://arxiv.org/abs/2105.14787). Prior; channels over Broca and Wernicke areas. [wiki: arxiv-2105.14787](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.14787/article.md)
10. <a id="ref-10"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; 2020 BCI Competition data, backward channel selection, 10-fold cross-validation. [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
11. <a id="ref-11"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; hyperparameters by nested cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
