# Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation

Shahamat Mustavi Tasin, Muhammad E. H. Chowdhury, Shona Pedersen, Malek Chabbouh, Diala Bushnaq, Raghad Aljindi, Saidul Kabir, Anwarul Hasan. arXiv preprint, 2024. arXiv: [2412.17824](https://arxiv.org/abs/2412.17824); journal version IEEE Access 14, 10811-10827, 2026, DOI: [10.1109/ACCESS.2025.3644494](https://doi.org/10.1109/ACCESS.2025.3644494)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech of four Spanish direction words | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-subject feature selection and models | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline, four words, 10 subjects, inner-speech condition only | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | 191 time, frequency and wavelet features per channel (24,448 per subject); MRMR keeps 590; stack of five logistic regressions | Learned network, 6 of 9 earlier decoders on these recordings (hand-crafted features with a shallow classifier 3) | 6 of 8,995 | ● Standard (Shallow-classifier line of Wei et al. 2022 and Lopez-Bernal et al. 2024; XGBoost-selected pooled spectral features in Gasparini et al. 2022; stacking cited by the authors from other EEG tasks.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Per-subject 10-fold over trials; MRMR fold placement not stated; K = 590 chosen on fold results; no repeats | Trial-level folds within each participant, 2 of 9 earlier (held-out participants 2, no checkable unit 5) | 2 of 8,995 | ✕ Not reported (Gasparini et al. 2022 fit their models with nested cross-validation.) |
| M13 Hardware & limits | Offline analysis; no deployment claim; processed data on request, no code | Offline analysis |  | – Not applicable (–) |

</details>

## Verdict

At first public in December 2024 the 81.13% four-word accuracy per subject on the Thinking Out Loud recordings [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: it lies above the 36.12% Gasparini et al. obtained with nested cross-validation [[3]](#ref-3) and the 59.55% of Lopez-Bernal et al., whose per-word templates span each session's trials [[4]](#ref-4), and below the 99.24% Wei et al. report with no partition stated [[5]](#ref-5), and its own selection is not stated to sit inside the folds (Sec. 2.7); today a later pooled-feature pipeline with selection inside each training fold reaches 54.13% [[6]](#ref-6) [later], a nested benchmark puts seven decoders at 23.0% to 25.2% balanced accuracy against 25% chance [[7]](#ref-7) [later], and the highest later per-subject figure, 90.23% (5-fold, fold-internal fitting not stated) [[8]](#ref-8) [later], is not comparable either. The changed decoder (24,448 pooled features, MRMR, five stacked logistic regressions) is standard: it turns from the learned networks of 6 of 9 earlier decoders on these recordings (Appendix) to the shallow line, but the authors themselves cite stacking for EEG sleep staging (Sec. 2.7), and its 3.24-point gain is unrepeated (Table 2). The headline is not shown to be a held-out estimate: MRMR is not stated to be fitted inside the folds (Secs. 2.6.1, 2.7, 2.8) and K = 590 was taken where one subject's cross-validated accuracy peaked (Sec. 3.1), although the authors report that the mean varies by only 1.4% RSD across K. The claimed lead "by a significant margin" (Sec. 1) rests on EEGNet at 29.67% [[9]](#ref-9) and omits the three earlier studies named above.

## Against the field, component by component

### M06 Processing and decoding: pooled features, MRMR, stacked logistic regression

**Usual approach:** Of 9 earlier decoders on these recordings, 6 are learned networks and 3 use hand-crafted features with a shallow classifier [[5]](#ref-5) (Appendix). The paper joins the shallow line and adds stacking, used by none of the 8 classified earlier decoders (Appendix).

**State of the art:** With LASSO fitted inside each training fold, a pooled-feature SVM reaches 54.13% per subject (2026) [[6]](#ref-6) [later], 27.0 points below the paper<!--calc-->.

Gasparini et al. had selected pooled spectral features by XGBoost importance before SVM and XGBoost (Sec. 4.1), at 26.2% and 27.9% (Sec. 5.1) [[3]](#ref-3) (single-domain, so outside the Appendix count). The stacking gain is small and unrepeated: 3.24 points over one logistic regression (77.89% to 81.13%, Table 2), 4.2% relative<!--calc-->, with no spread over repeated splits (Sec. 2.8) and no statement of how the five models differ (Sec. 3.2). That pipeline differs in features and classifier, so the gap does not isolate selection, but it fits selection on test trials<!--calc-->. Verdict: standard.

### M12 Evaluation: selection not stated inside the folds

**Usual approach:** Of 9 earlier decoders, 2 state trial-level folds within each participant, 2 hold out participants and 5 state no checkable unit; 1 fits its models with nested cross-validation [[3]](#ref-3) (Appendix). The paper's per-subject 10-fold folds over trials (Sec. 2.8) match the trial-level pair.

**State of the art:** Nested selection yields 23.0% to 25.2% against 25% chance (2026) [[7]](#ref-7) [later].

MRMR is "applied to the data of each subject separately" (Sec. 2.6.1), with no fold-internal fitting stated. If it saw all trials, keeping 590 of 24,448 features with at most 240 labelled trials per subject (Sec. 3.2) let the labels of every test fold choose the features<!--calc-->. K was fixed at 590 because subject 06 scored 87.04% there, but by the authors' 1.4% RSD across K (Sec. 3.1) any large inflation would come from where MRMR was fitted<!--calc-->. This leaves unsupported the named conclusion that the ensemble "has produced the best results in this dataset" (Sec. 4): Table 2 does not bear on it, and every cross-study comparison is unmatched. The authors concede that subject-wise selection limits generalizability (Sec. 4). Verdict: not reported, the fold placement of selection; behind is not met because 1 earlier study states nested fitting (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech of four Spanish direction words | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-subject feature selection and models | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 subjects, inner-speech condition only | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | 191 time, frequency and wavelet features per channel (24,448 per subject); MRMR keeps 590; stack of five logistic regressions | Learned network, 6 of 9 earlier decoders on these recordings (hand-crafted features with a shallow classifier 3) (6) | 54.13%, per-subject 10-fold, LASSO inside training folds, 30 repeats [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Per-subject 10-fold over trials; MRMR fold placement not stated; K = 590 chosen on fold results; no repeats | Trial-level folds within each participant, 2 of 9 earlier (held-out participants 2, no checkable unit 5) (2) | Nested-CV benchmark: 23.0-25.2% balanced accuracy, chance 25% [[7]](#ref-7) [later] | not reported |
| M13 Device and cost | Offline analysis; no deployment claim; processed data on request, no code | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- "Surpassed the existing works on this dataset by a significant margin" (Sec. 1) ignores 99.24% [[5]](#ref-5), 59.55% [[4]](#ref-4) and 36.12% [[3]](#ref-3), all prior; the cited EEGNet figure [[9]](#ref-9) comes with no protocol, so the 2.15-point ResNet18 gain over it (Sec. 3.2) is unmatched.
- Subject-specific analysis is called underexplored (Sec. 1), yet all three trained per subject [[3]](#ref-3) [[5]](#ref-5) [[4]](#ref-4).

## What the field needs next

- **M12:** MRMR, K and the stack refitted inside each training fold, with repeated splits and a permutation baseline [[7]](#ref-7).
- **M06:** a stacking ablation stating how the five models differ, with the spread of the 3.24-point gain.

## Questions for the authors

- Was MRMR fitted on all trials of each subject before the folds were drawn?
- What distinguishes the five logistic regression models, and was the meta-learner trained on out-of-fold predictions?
- Were EMG-tagged mouth-movement trials (Sec. 2.2) excluded, and how many trials per subject entered?

## Appendix: literature search

Window: prior = first public before 2024-06-09; [concurrent] 2024-06-09 to 2025-06-09; [later] after 2025-06-09 (arXiv v1, 9 December 2024).

- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded; every decoder the target cites on these recordings decided. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, every candidate included or excluded. Prior designs (of 9, labelled study by study): learned network 6; hand-crafted features with a shallow classifier 3; several classifiers combined by stacking or voting 0; multi-domain features pooled across channels with a supervised selection step 0 (Merola et al. 2023 undetermined for the last two; Gasparini et al. pool single-domain spectral features with XGBoost-importance selection, outside the multi-domain boundary). Priors: [[9]](#ref-9), [[3]](#ref-3), [[5]](#ref-5), Merola et al. 2023, Ng and Guan 2023 and 2024, Tyrrell and Kapourchali 2023, Sun 2024, [[4]](#ref-4). [Concurrent]: [[10]](#ref-10); Abdulghani et al. 2024 excluded (recordings not identified). [Later]: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) and seven further decoders or theses from 2025-11 to 2026. Partition units of the 9: trial-level folds 2; held-out participants 2; no unit stated 4; van den Berg et al. 2021 unclassified. Same-group priors: 0. Read at the deciding passage: [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Known-item recall: 0 of 1 (van den Berg et al. 2021, cited by the target, has no record and is added).
- M12, thinking-out-loud-inner-speech-partition-unit. Inclusion rule: the same population; design compared: stated unit of the train/test partition, and whether selection or hyperparameters are fitted inside training folds. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior partition units (of 9): trial-level folds within each participant 2; held-out participants 2; hold-out split, unit not stated 2; no partition stated 2; unclassified 1. Nested fitting stated: 1 of the 4 priors with available text.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Target. arXiv v1, 9 December 2024 (the only arXiv version); journal version: IEEE Access 14, 10811-10827, 2026, doi:10.1109/ACCESS.2025.3644494. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor (bioRxiv 2021-04); ten participants, four Spanish direction words, three conditions; cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM, per-subject folds over trials with nested cross-validation, 36.12% four-word average; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; Morlet-wavelet inter-trial coherence with SVM and kNN, 5-fold per subject and session, phase templates per word and session, 59.55% and 56.08% averages; not cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
5. <a id="ref-5"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions of these recordings; 99.24% per participant with no partition unit stated (Table 6); not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
6. <a id="ref-6"></a>Karakaş, M. F. “Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach.” *Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi*, 2026, 34(1), 2156-2166. doi:[10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961). Later; EMD sub-bands, 19,968 pooled features, LASSO fitted inside each training fold, linear SVM; 54.13% per participant, 10-fold, 30 repeats. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-brain-signals-for-inner-speech-eeg-signal-sub-band-decomposition-and-machine-learning-appro) [wiki: doi-10.31796-ogummf.1871961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31796-ogummf.1871961/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; posted 21 May 2026; subject-specific nested 5x5 cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; version 1 (7 November 2025) on other recordings; version 3 (5 October 2026) adds Thinking Out Loud, 90.23% per participant, 5-fold. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
9. <a id="ref-9"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet, 29.67% as listed in the target's Table 2; cited by the target.
10. <a id="ref-10"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Concurrent; tree ensembles on CSP and learned features, 46.6% per subject and 32% on held-out subjects. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
