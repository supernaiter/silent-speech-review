# Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects

Yousef A. Radwan, Eslam Ahmed Mohamed, Donia Metwalli, Mariam Barakat, Anas Ahmed, Antony E. Kiroles, Sahar Selim. Frontiers in Human Neuroscience 19:1484470, 2025. DOI: [10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470)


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
| M03 Train / calibrate | Per-participant models; pooled models tested on two held-out participants | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline, four words, 10 participants | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | One ExtraTreeClassifier, best of 1,000-2,500 refits by test accuracy | Of 9 prior here: shallow classifier (learned networks 6) | 3 of 8,995 | ● Standard (Refit choice is evaluation, not decoder.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | One split per participant; best fit kept by test accuracy | Of 8 classified prior here: repeated partitions (one split or none stated 4) | 4 of 8,995 | ▼ Behind (Best comparable: Gasparini et al. 2022.) |
| M13 Hardware & limits | Offline; no timings | Offline analysis |  | ✕ Not reported (Runtime parity claimed (Sec. 2.3).) |

</details>

## Verdict

At publication in January 2025 the 46.6% four-word accuracy per participant on the Thinking Out Loud recordings [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: it is the best of 1,000-2,500 tree fits kept by test accuracy, as Sec. 2.3 states and the released held-out-participant code does, so it ranks neither above the earlier 36.1% under nested cross-validation [[3]](#ref-3), whose trial counts suggest pooled conditions, nor below the 59.55% from 5-fold cross-validation [[4]](#ref-4); today a nested cross-validation benchmark puts seven decoders on these words at 23.0% to 25.2% balanced accuracy against 25% chance [[5]](#ref-5) [later]. The changed decoder, BruteExtraTree, is standard: one randomized tree is a shallow classifier, the family of 3 of 9 earlier decoders here (Appendix). The evaluation is behind: 4 of 8 classified earlier decoders on these recordings average over repeated partitions (Appendix), the closest design being Gasparini et al.'s nested cross-validation per subject [[3]](#ref-3). Chance-level classifiers picked this way would be expected to score about 32% on two held-out participants and 43% to 47% on 45 to 67 test trials per participant<!--calc-->, covering both headline numbers.

## Against the field, component by component

### M06 Processing and decoding: one randomized tree kept from many refits

**Usual approach:** Of 9 earlier decoders on these recordings, 6 use learned networks and 3 hand-crafted features with a shallow classifier [[6]](#ref-6) [[7]](#ref-7) [[4]](#ref-4) (Appendix). The paper joins the shallow line with one ExtraTreeClassifier, refitted 1,000-2,500 times and kept by test accuracy (Sec. 2.3).

**State of the art:** Nested 5×5 cross-validation puts seven decoders at 23.0% to 25.2% balanced accuracy, chance 25% (2026) [[5]](#ref-5) [later]; without it the best per-participant figures are 90.23% (5-fold, 2026) [[8]](#ref-8) [later] and 81.13% (10-fold) [[9]](#ref-9) [concurrent].

Each seed draws another random tree; keeping the one with the best test accuracy ("to find the best seed for test accuracy", Sec. 2.3; `if test_acc > best_acc` in the released notebook) moves overfitting from the training to the test trials rather than countering it. Sec. 2.3 reports one fit per competing model, so "significantly outperforms all other models" (Sec. 3.1.1) sets a maximum over at least 1,000 draws against single draws, with no test named. Verdict: standard; the one design no earlier decoder used, choosing among refits by test score (Appendix), shows no better decoder.

### M12 Evaluation: one split, model kept by its test score

**Usual approach:** 4 of 8 classified earlier decoders on these recordings average over repeated partitions (k-fold or leave-one-subject-out), 2 use one hold-out split and 2 state no unit (Appendix).

**State of the art:** Subject-specific nested 5×5 cross-validation, hyperparameters chosen inside each training partition (2026) [[5]](#ref-5) [later].

Each participant contributes about 224<!--calc--> of the 2,236 trials (Sec. 2.1). The per-participant test fraction is not stated; at 20% to 30% the test set holds 45 to 67 trials, where the best of 1,000 chance-level fits is expected at 43% to 47%<!--calc-->. On two held-out participants, 480 trials in the released notebook, the best of 2,500 is expected near 32%<!--calc-->, and the reported 32% is also the best of seven preprocessing variants on those test trials (Sec. 3.2.1; Table 3). Correlated refits lower that maximum, so these figures bound rather than measure the inflation<!--calc-->. They undo two conclusions (Abstract): that BruteExtraTree "surpasses the state-of-the-art" at 46.6%, and that it "matches" ShallowFBCSPNet at 32%, against the network's 0.29 (Table 2), with no repeated runs reported. The authors concede that accuracy "was unstable and sometimes unreproducible" (Sec. 3.3) and that the search "does not guarantee that the selected model will generalize perfectly to unseen data", before calling the approach robust (Sec. 2.3); the development set named in Sec. 2.3 is absent from the listed steps. Verdict: behind the best comparable work, Gasparini et al., who kept model choice inside the training folds per subject on the same recordings [[3]](#ref-3); Lopez-Bernal et al. [[4]](#ref-4), the EEG-Transformer [[10]](#ref-10) and a deep metric learning decoder [[11]](#ref-11) average over five folds.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech of four Spanish direction words | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models; pooled models tested on two held-out participants | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 participants | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | One ExtraTreeClassifier, best of 1,000-2,500 refits by test accuracy | Of 9 prior here: shallow classifier (learned networks 6) (3) | 90.23%, 5-fold [[8]](#ref-8) [later]; nested CV 23.0-25.2%, chance 25% [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | One split per participant; best fit kept by test accuracy | Of 8 classified prior here: repeated partitions (one split or none stated 4) (4) | Nested 5x5 CV [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline; no timings | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Sec. 1 and Table 3 file Gasparini et al. as subject-independent, but they trained and tested "each subject individually" [[3]](#ref-3); their 36.1% is the nearest per-participant figure, but their 475 to 570 four-class trials per subject (Sec. 4.1) exceed the inner-speech trials each participant has (Sec. 2.1), so it likely pools conditions<!--calc-->.
- "Surpasses the state-of-the-art" (Abstract) is measured against 0.297 for van den Berg et al. alone (Table 3) [[12]](#ref-12); 59.55% from four months before submission [[4]](#ref-4) and 99.24% [[6]](#ref-6) go uncited.
- The per-participant pretrain-and-tune paradigm rests on the 46.6% alone; the authors call its practicality uncertain (Sec. 3.3).

## What the field needs next

- **M12:** seed chosen inside training, test trials scored once, nested cross-validation [[5]](#ref-5).
- **M12:** a label-shuffled run of the same best-of-N search, giving the selection's floor.
- **M06:** the averaged tree ensemble against the selected tree.

## Questions for the authors

- What fraction of each participant's trials formed the test split, and was a development split held out from it?
- Was the per-participant seed also chosen on the test trials?

## Appendix: literature search

Window: prior = first public before 2024-07-24; [concurrent] 2024-07-24 to 2025-07-24; [later] after 2025-07-24 (published 2025-01-24, received 2024-08-21; no earlier version found).

- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded; every decoder the paper cites decided. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, every candidate included or excluded; five earlier decoders are added, [[12]](#ref-12) and [[7]](#ref-7) from the paper's Sec. 1, [[13]](#ref-13), [[14]](#ref-14) and [[15]](#ref-15) from Table 4 of [[16]](#ref-16) [later]. Prior designs (of 9, labelled study by study): learned network 6; hand-crafted features with a shallow classifier 3; tree classifier among the study's own runs 2; one fit kept among random refits by its test score 0. Priors: [[12]](#ref-12), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[13]](#ref-13), [[14]](#ref-14), [[17]](#ref-17), [[4]](#ref-4), [[15]](#ref-15). [Concurrent]: [[18]](#ref-18), [[9]](#ref-9). [Later]: [[8]](#ref-8), [[5]](#ref-5), [[16]](#ref-16), STCCA, BrainStack and three further 2026 decoders. Same-group priors: 0. Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[9]](#ref-9), [[5]](#ref-5), [[8]](#ref-8). Known-item recall: 1 of 1 decoders on these recordings that the paper cites and the collection holds (1.0).
- M12, thinking-out-loud-inner-speech-partition-unit. Inclusion rule: the same population; design compared: whether the reported score is averaged over repeated partitions or comes from one split, and whether a model is chosen on the reported test data. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior partitions (of 9, 8 classified; van den Berg et al. unclassified): repeated partitions 4 ([[3]](#ref-3) 4-fold, nested for networks; [[4]](#ref-4) 5-fold; [[13]](#ref-13) and [[15]](#ref-15) leave-one-subject-out); one hold-out split 2; no partition unit 2; a model kept among fits by its test score 0. Behind rule: four earlier imagined-speech decoders read at the deciding passage average over repeated partitions, two on these recordings [[3]](#ref-3) [[4]](#ref-4) and two on other recordings [[10]](#ref-10) [[11]](#ref-11); best comparable work [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Radwan, Y. A., Ahmed Mohamed, E., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Target. Published 24 January 2025; received 21 August 2024, accepted 6 January 2025; code: github.com/yradwan147/InnerSpeechMLPipeline. [wiki: pmc-11802819-stochovf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-stochovf/article.md) [wiki: pmc-11802819-bruteextratree](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-bruteextratree/article.md) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor; ten participants, four Spanish direction words; cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM trained and tested per subject (nested cross-validation for networks), 36.1% four-word mean; 475-570 multiclass trials per subject (Sec. 4.1); cited by the target, listed there as subject-independent. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inter-trial coherence features with SVM and kNN, 5-fold per subject and session, 59.55% and 56.08%; not cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested 5x5 cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions of these recordings, 99.24% per participant with no partition unit stated (Table 6); not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
7. <a id="ref-7"></a>Merola, N. R., Venkataswamy, N. G., Imtiaz, M. H. “Can Machine Learning Algorithms Classify Inner Speech from EEG Brain Signals?.” *2023 IEEE World AI IoT Congress (AIIoT)*, 2023, 466-470. doi:[10.1109/AIIoT58121.2023.10174580](https://doi.org/10.1109/AIIoT58121.2023.10174580). Prior; random forest, SVM and kNN (target Sec. 1); cited by the target.
8. <a id="ref-8"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; version 1 (7 November 2025) on other recordings; version 3 (5 October 2026) adds Thinking Out Loud, 90.23% per participant, 5-fold. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
9. <a id="ref-9"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Concurrent; stacked logistic regression, 10-fold per subject, 81.13%. [concurrent] [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
10. <a id="ref-10"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior; imagined-speech EEG decoder on other recordings, 5-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
11. <a id="ref-11"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; imagined-speech EEG decoder on other recordings (six-word and five-word public sets), 5-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
12. <a id="ref-12"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet per subject, 29.67% (target Sec. 1); cited by the target.
13. <a id="ref-13"></a>Ng, H. W., Guan, C. “Efficient Representation Learning for Inner Speech Domain Generalization.” *Computer Analysis of Images and Patterns (CAIP 2023), Lecture Notes in Computer Science*, 2023, 131-141. doi:[10.1007/978-3-031-44237-7_13](https://doi.org/10.1007/978-3-031-44237-7_13). Prior; Siamese VAE with domain generalization, leave-one-subject-out; cited by the target in its Introduction only.
14. <a id="ref-14"></a>Tyrrell, K., Kapourchali, M. H. “Unsupervised Learning for Exploring Hidden Structures in Self-Talk.” *2023 IEEE 19th International Conference on Body Sensor Networks (BSN)*, 2023, 1-4. doi:[10.1109/BSN58485.2023.10331182](https://doi.org/10.1109/BSN58485.2023.10331182). Prior; sparse coding with a CNN, one hold-out split; not cited by the target.
15. <a id="ref-15"></a>Ng, H. W., Guan, C. “Subject-independent meta-learning framework towards optimal training of EEG-based classifiers.” *Neural Networks*, 2024, 172, 106108. doi:[10.1016/j.neunet.2024.106108](https://doi.org/10.1016/j.neunet.2024.106108). Prior; subject-independent meta-learning, leave-one-subject-out; not cited by the target.
16. <a id="ref-16"></a>Karakaş, M. F. “Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach.” *Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi*, 2026, 34(1), 2156-2166. doi:[10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961). Later; its Table 4 lists earlier decoders on these recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-brain-signals-for-inner-speech-eeg-signal-sub-band-decomposition-and-machine-learning-appro) [wiki: doi-10.31796-ogummf.1871961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31796-ogummf.1871961/article.md)
17. <a id="ref-17"></a>Sun, S. “A hybrid neural network based on the small-world network for inner speech recognition.” *Applied and Computational Engineering*, 2024, 42, 254-262. doi:[10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786). Prior; hybrid small-world network on these recordings; partition unit not stated; not cited by the target. [wiki: doi-10.54254-2755-2721-42-20230786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.54254-2755-2721-42-20230786/article.md)
18. <a id="ref-18"></a>Abdulghani, M. M., Walters, W. L., Abed, H. K. “Enhancing the Classification Accuracy of EEG-Informed Inner Speech Decoder Using Multi-Wavelet Feature and Support Vector Machine.” *IEEE Access*, 2024, 12, 147929-147941. doi:[10.1109/ACCESS.2024.3474854](https://doi.org/10.1109/ACCESS.2024.3474854). Concurrent; multi-wavelet features with SVM, 68.2% on a public Spanish inner-speech dataset (target Sec. 1); cited by the target. [concurrent]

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
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
