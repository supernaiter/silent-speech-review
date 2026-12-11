# EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model

Hussna Elnoor M. Abdalla, Hamidon Basri, Ishak Aris, Abdul Hanif Khan Yusof Khan, Sureshkumar Natarajan, Muhammad Shaufil Adha, Wurood Fadhil Abbasa, Siti Hajjar Zakaria, Syed Abdul Rahman Al-Haddad. Open Research Africa 8:26, 2026 (version 3, 5 October 2026; version 1, 7 November 2025). DOI: [10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3); version 1: [10.12688/openresafrica.16257.1](https://doi.org/10.12688/openresafrica.16257.1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech, four-word sets | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models; one pooled model | Per-participant training |  | ● Standard (Pooled model called subject-independent.) |
| M04 Use-time act | Offline, four words, 4 and 10 participants | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 64-channel EEG; 60 of 128 electrodes (second set) | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | Trial-averaged phase locking into an RNN; CSP into an MLP | Of 7 prior on Thinking Out Loud: shallow classifier on hand-crafted features | 4 of 8,995 | ● Standard (No single-branch result.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Trial folds; features across trials; fitting of CSP and PCA unstated | Of 7 prior on Thinking Out Loud: own-trial features, stated partition | 3 of 8,995 | ✕ Not reported (Fitting steps unstated.) |
| M13 Hardware & limits | Offline; no code or compute reported | Offline analysis |  | ✕ Not reported (–) |

</details>

## Verdict

At first public the 96.88% (social) and 96.17% (numerical) four-word accuracies within participants on the Luleå recordings [[1]](#ref-1) [[2]](#ref-2) had no shared measure with the best earlier EEG figures for the same word sets, 30.2% and 19.5% [[3]](#ref-3), from 5-fold runs of unstated grouping at or below 25% chance, while version 1 scores one 80/20 split with a phase feature that does not match its own Eq. 3 (version 1). Version 3's 90.23% on the Thinking Out Loud recordings [[4]](#ref-4) lies between earlier reports of 81.13% [[5]](#ref-5) and 99.24% (no partition stated) [[6]](#ref-6); today nested cross-validation puts seven decoders there at 23.0% to 25.2% balanced accuracy [[7]](#ref-7) [later]. The decoder, an RNN over phase locking beside an MLP over common spatial patterns (CSP), is standard: each part came earlier [[8]](#ref-8) [[9]](#ref-9) [[3]](#ref-3), and no single-branch result is reported. Evaluation is not reported where it decides the score: neither version states that CSP, PCA or the trials in each phase average are fitted inside the folds. The "subject-independent" folds pool all participants' trials in the four-participant set and are not shown to hold participants out in the ten-participant set, so neither the state-of-the-art claim nor the cross-subject reading of 64.09% holds.

## Against the field, component by component

### M06 Decoder: phase-locking RNN branch plus CSP branch

**Usual approach:** All 3 earlier decoders on the Luleå recordings use hand-crafted EEG features with a shallow classifier and 1 fuses EEG and fMRI branches by attention [[3]](#ref-3); on the Thinking Out Loud recordings 4 of 7 are shallow classifiers, 1 builds phase features from per-word averages across trials [[8]](#ref-8) and 1 uses CSP [[9]](#ref-9) (Appendix).

**State of the art:** On four Thinking Out Loud words, nested cross-validation puts seven decoders at 23.0% to 25.2% balanced accuracy, chance 25% (2026) [[7]](#ref-7) [later]; on the Luleå four-word sets the best EEG figures remain 30.2% and 19.5% (2024), 47.2% social with fMRI fused [[3]](#ref-3).

Phase-locking features fed imagined-speech classifiers before [[10]](#ref-10); Lopez-Bernal et al. computed a mean phase "separately for each word, subject, and recording session" and scored each trial against it (59.55%) [[8]](#ref-8); CSP appears in Radwan et al. [[9]](#ref-9) and in the group's own 2024 decoder [[11]](#ref-11) (Introduction). The pairing is new on both recording sets (0 of 7 and 0 of 3, Appendix), but neither branch is run alone (Tables 1 to 5), so its benefit is unshown. Version 1's Eq. 3 averages over time within each trial, yet its feature keeps 1,025 time samples; version 3's averages "across trials at each time sample" but keeps a trial axis and names no trial set: if those of one word, the feature carries the label. With the social score nearly unchanged (96.88% to 95.16%), neither equation identifies the computation behind Tables 1 to 3. Standard.

### M12 Evaluation: fitting steps and the subject-independent split

**Usual approach:** 3 of 7 earlier decoders on the Thinking Out Loud recordings score each test trial from its own features inside a stated partition [[12]](#ref-12) [[5]](#ref-5) [[9]](#ref-9), Tasin et al. after feature selection on each subject's data; 1 uses per-word averages across trials [[8]](#ref-8); 3 are not determined (Appendix).

**State of the art:** Nested 5×5 cross-validation gives 23.0% to 25.2% balanced accuracy (2026) [[7]](#ref-7) [later]; with participants held out, 32% on four words (2025) [[9]](#ref-9).

CSP is "a supervised spatial filtering method", yet neither it, the principal components nor the 60 electrodes chosen on the grand average are stated to be fitted on training folds (Features extraction; Evaluation methodology). "S-Ind" uses "the combined data from all participants"; four participants cannot each be held out in the five folds of Table 1<!--calc-->, and for ten participants the grouping is not stated. Not reported. This undoes the state-of-the-art claim (Conclusion), as the 90.23% and 95.96% rest on steps that may see test trials or labels, and the cross-subject reading of 64.09% and 52.19% (Abstract), as no participant is shown to be unseen.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four-word sets | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models; one pooled model | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 4 and 10 participants | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 64-channel EEG; 60 of 128 electrodes (second set) | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Trial-averaged phase locking into an RNN; CSP into an MLP | Of 7 prior on Thinking Out Loud: shallow classifier on hand-crafted features (4) | 23.0-25.2% balanced accuracy, nested CV, chance 25% [[7]](#ref-7) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Trial folds; features across trials; fitting of CSP and PCA unstated | Of 7 prior on Thinking Out Loud: own-trial features, stated partition (3) | 23.0-25.2% balanced accuracy, nested CV [[7]](#ref-7) [later] | not reported |
| M13 Device and cost | Offline; no code or compute reported | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- The Conclusion denies earlier subject-independent results, then concedes a leave-one-subject-out 82.4% [[13]](#ref-13); Qin et al. and Radwan et al. had held out participants [[3]](#ref-3) [[9]](#ref-9).
- Relative gains disagree: 16.46% and 51.56% (Comparative analysis) against 217.75% and 51.52% (Conclusion); the 16.46% is over a LOSO figure (Table 5), the second-dataset gain over 59.55% though 81.13% [[5]](#ref-5) and 99.24% [[6]](#ref-6) were reported.
- Table 3, Subject 1: five folds at 97.50% but macro recall 87.50%; for the other nine subjects the two agree within 0.05 points<!--calc-->.
- The authors concede few participants and the gap between the two settings (Conclusion); Table 4 tests subjects and folds, not chance.

## What the field needs next

- **M12:** compute phase locking within each trial, fit CSP, PCA and electrode choice inside training folds, and report nested cross-validation beside the nested benchmark [[7]](#ref-7).
- **M03:** leave-one-participant-out on both recording sets, against 32% [[9]](#ref-9).
- **M06:** each branch alone and the pair, at equal size, on that protocol.

## Questions for the authors

- Which computation, version 1's or version 3's Eq. 3, produced Tables 1 to 3, and which trials enter each average?
- Were CSP filters and principal components fitted on training folds only?
- How were the "S-Ind" folds grouped (Table 1, Table 3)?

## Appendix: literature search

Window: prior = first public before 2025-05-07; [concurrent] 2025-05-07 to 2026-05-07; [later] after 2026-05-07 (target first public 2025-11-07 as version 1; this review reads version 3).

- M06, luleaa-inner-speech-word-set-decoder-family. Inclusion rule: word-level decoders evaluated on the Luleå eight-word social and numerical inner-speech recordings (OpenNeuro ds004196; ds006033), any modality and class subset; versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Slot-filled: 7,345 unique studies; keyword match: 16 unique studies, every candidate included or excluded. Prior designs (of 3, labelled study by study): shallow classifier on hand-crafted EEG features 3 (decoder or baseline), convolutional network 2, two branches fused in one network 1 (EEG and fMRI), phase-synchrony features 0, phase and spatial-filter branches 0. Priors: [[14]](#ref-14) (version 1 of [[2]](#ref-2)), [[15]](#ref-15), [[3]](#ref-3); [concurrent]: [[13]](#ref-13). Same group: [[11]](#ref-11), recordings not named. Known-item recall 1.0 (3 of 3).
- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, plus a main-text search for the dataset name; every candidate included or excluded. Prior designs (of 7, labelled study by study): shallow classifier on hand-crafted features 4, phase consistency across trials 1, CSP among the features 1, two feature branches in one network 0. Priors: van den Berg et al. 2021, [[12]](#ref-12), [[6]](#ref-6), Sun 2024, [[8]](#ref-8), [[5]](#ref-5), [[9]](#ref-9). [Later]: [[7]](#ref-7). Read at the deciding passage: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[7]](#ref-7).
- M12, thinking-out-loud-inner-speech-partition-unit. Inclusion rule: the population above; design compared: whether each test trial is scored from its own features inside a stated partition. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior designs (of 7): own features in a stated partition 3, per-word averages across trials 1, not determined 3 ([[6]](#ref-6) gives 99.24% with no partition unit). Of the 3, [[5]](#ref-5) selects features on each subject's data before its folds; the target states no fitting step inside its folds. Read: [[12]](#ref-12), [[5]](#ref-5), [[9]](#ref-9), [[8]](#ref-8), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Target. Version 3, 5 October 2026; version 1 (doi:10.12688/openresafrica.16257.1), 7 November 2025, first public, first dataset only; version 2, 25 February 2026. [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
2. <a id="ref-2"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition.” *Scientific Data*, 2023, 10, 378. doi:[10.1038/s41597-023-02286-w](https://doi.org/10.1038/s41597-023-02286-w). Dataset descriptor (OpenNeuro ds004196); an earlier bioRxiv version (May 2022) reported the decoding baselines. [wiki: doi-10.1038-s41597-023-02286-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-023-02286-w/article.md) [wiki: pmc-10264396-bimodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal/article.md) [wiki: pmc-10264396-bimodal-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal-innerspeech/article.md)
3. <a id="ref-3"></a>Qin, J., Zong, L., Liu, F. “Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI.” *Applied Sciences*, 2024, 14(17), 7720. doi:[10.3390/app14177720](https://doi.org/10.3390/app14177720). Prior; four words per category from EEG (random forest 30.2% social, 19.5% numerical, 5-fold) and EEG-fMRI attention fusion; leave-one-participant-out test; cited by the target. [wiki: doi-10.3390-app14177720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app14177720/article.md) [wiki: applsci-14177720-crossperc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/applsci-14177720-crossperc/article.md)
4. <a id="ref-4"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor (bioRxiv 2021-04), trials per condition (Table 4); cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
5. <a id="ref-5"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; stacked logistic regression, one feature vector per trial, 10-fold per subject after feature selection. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
6. <a id="ref-6"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions, four Thinking Out Loud words; partition unit not stated (Table 6); not cited by the target with its number. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; posted 21 May 2026, more than six months after the target's version 1; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; per-word mean phase across trials, each trial scored against it, SVM and kNN, 5-fold; cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
9. <a id="ref-9"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; CSP among the feature extractors; held-out-subject and per-subject results on Thinking Out Loud; not cited by the target. [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
10. <a id="ref-10"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Prior; PLV and PLI connectivity features with conventional models, imagined speech among four paradigms. [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
11. <a id="ref-11"></a>Abdalla, H. E. M., Al-Haddad, S. A. R., Basri, H., Aris, I., Yusof Khan, A. H. K. “Brain-Computer Interface System Based on Common Spatial Patterns for Inner Speech Recognition from Electroencephalography Signal by Using a Convolutional Neural Networks.” *2024 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2024, 2021-2027. doi:[10.1109/SMC54092.2024.10831764](https://doi.org/10.1109/SMC54092.2024.10831764). Prior, same group; CSP features with a CNN; cited by the target (Introduction, ref. 14).
12. <a id="ref-12"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM on raw single-trial signals, per-subject folds; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
13. <a id="ref-13"></a>Milyani, A. H., Attar, E. T. “Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data.” *Frontiers in Human Neuroscience*, 2025, 19, 1668935. doi:[10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935). Concurrent; transformer and EEGNet on the Lulea recordings, leave-one-subject-out; cited by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-for-inner-speech-recognition-a-pilot-comparative-study-of-eegnet-and-a-spectro-tempora) [wiki: doi-10.3389-fnhum.2025.1668935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1668935/article.md) [wiki: fhn-41209398-eegnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fhn-41209398-eegnet/article.md) [wiki: pmc-12589180-egx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-egx/article.md) [wiki: pmc-12589180-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-innersp/article.md)
14. <a id="ref-14"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.05.24.492109](https://doi.org/10.1101/2022.05.24.492109). Prior; version 1 (May 2022) of the dataset descriptor listed separately, with the eight-word EEG baseline, within participants, 5-fold, chance 12.5%. [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md)
15. <a id="ref-15"></a>Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V., Saini, R., De, K., et al. “Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models.” *arXiv preprint*, 2023. arXiv:[2306.10854](https://arxiv.org/abs/2306.10854). Prior; EEGNet and random forest on the Lulea eight words; cited by the target (Table 5). [wiki: arxiv-2306.10854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10854/article.md)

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
- [`components/M06/luleaa-inner-speech-word-set-decoder-family.csv`](../../components/M06/luleaa-inner-speech-word-set-decoder-family.csv): M06 topic "luleaa-inner-speech-word-set-decoder-family", every candidate paper with its decision (7345 slot-filled, 16 pattern match, usual design in 3, 5 read in full)
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
