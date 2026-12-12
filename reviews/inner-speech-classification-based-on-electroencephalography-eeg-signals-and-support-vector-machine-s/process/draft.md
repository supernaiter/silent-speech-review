# Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM)

Xiao Wei, Alvin Immanuel Surjana, Dirk Söffker. Research Square preprint, 2022. DOI: [10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1)

## Verdict

When it appeared in November 2022, the paper's 99.24% per-subject accuracy on the four Thinking Out Loud words [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: the one earlier decoder on these recordings reached 29.67% (EEGNet [[3]](#ref-3), as listed in the paper's Table 1), the concurrent best under stated trial folds was 36.12% [[4]](#ref-4) [concurrent], and today subject-specific nested cross-validation puts seven decoders at 23.0% to 25.2% balanced accuracy against 25% chance [[5]](#ref-5) [later], while the best per-participant figure under 5-fold cross-validation is 90.23% [[6]](#ref-6) [later]. The changed component, empirical mode decomposition (EMD) into intrinsic mode functions (IMFs) fed to a kernel SVM, is standard: 3 of 62 classified earlier imagined-speech EEG decoders already decomposed EEG this way (Appendix), and no experiment separates the decomposition from the way the scores were obtained. The paper never states its train/test partition, and it reports the best of seven IMF sets and seven kernels as compared on the reported scores (Tables 4 to 6). That gap undoes both headline conclusions, that the approach "outperforms other approaches" and that gamma, beta and alpha bands carry inner speech. A model pooled over ten subjects scoring 99.67%, above the per-subject models, suggests to us that test samples share trials with training samples<!--calc-->.

## Against the field, component by component

### M06 Features: intrinsic mode functions into a polynomial-kernel SVM

**Usual approach:** Of 62 classified earlier scalp-EEG decoders of imagined, covert or inner speech, 59 use no mode decomposition and 3 build features on IMFs: Deng et al. with the Hilbert spectrum [[7]](#ref-7), Sarmiento et al. with a multivariate EMD before CNNs [[8]](#ref-8), and Dash et al. 2022 (Appendix). The paper applies univariate EMD to 28 of 128 electrodes, keeps five IMFs, and uses a fourth-order polynomial SVM.

**State of the art:** The best per-participant figure on these recordings is 90.23% (2026, 5-fold cross-validation) [[6]](#ref-6) [later]; under nested cross-validation (2026) seven decoders reach 23.0% to 25.2% [[5]](#ref-5) [later].

The paper's 99.24% lies above both, which says more about its protocol than its features. EMD had been applied to imagined-speech EEG since 2010 [[7]](#ref-7); what is new is only its pairing with an SVM on these recordings. IMF1 alone gives a 93.34% F-score (Table 4), and the authors map IMF1 to gamma by a fixed rule, although EMD modes are data-adaptive and only one example spectrum is shown (Fig. 7). Standard: a known decomposition, with no band-power, raw-signal or all-channel baseline under the same split.

### M12 Evaluation: partition and selection

**Usual approach:** The one earlier decoder on these recordings is unclassified for partition [[3]](#ref-3); the concurrent Gasparini et al. state per-subject folds over whole trials, 118 to 142 test trials per fold, and nested cross-validation for their networks [[4]](#ref-4) [concurrent]. The paper defines its schemes only as same-subject training and test data, or training on all subjects and testing on part of each subject's data (Metrics); no section gives the ratio, folds, sample unit or time window.

**State of the art:** Subject-specific nested 5x5 cross-validation (2026) gives 23.0% to 25.2% balanced accuracy for seven decoders, chance 25% [[5]](#ref-5) [later].

Not reported, and the gap changes the conclusions: the IMF set and kernel are picked on the reported scores (Tables 4, 5) and the winner is reported as the result (Table 6), with no validation data. The pooled model rises from 51.58% with a linear kernel (Table 3) to 99.67% (Table 6), and even the linear per-subject 93.12% (Table 3) is about three times the earlier 29.67%<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four words | Cued inner speech | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-subject models and one model pooled over subjects | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 subjects, public recordings | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 28 of 128 electrodes chosen from anatomy | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Five intrinsic mode functions (EMD); polynomial-kernel SVM | Of 62 classified earlier imagined-speech EEG decoders: no mode decomposition (59) | 90.23%, per participant, 5-fold CV [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Partition not stated; configuration chosen on reported scores | One earlier decoder on these recordings, partition unclassified | 23.0-25.2% balanced accuracy under nested CV [[5]](#ref-5) [later] | not reported |
| M13 Device and cost | Offline; no code | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- "The proposed approach outperforms other approaches" (item vii) rests on Table 1, which mixes other recordings, fNIRS and other class sets; only [[3]](#ref-3) shares the recordings, and "significantly improved" over it (item viii) has no test.
- The text says subjects 02 and 03 reach 100% in the individual scheme (item ii); Table 6 gives subject 02 96.83%, and subjects 03 and 04 100%.
- The band conclusion (conclusion ii; Table 4) infers physiology from which IMFs classify best under an unstated split.
- Electrode choice: 28 electrodes are picked from anatomy (Fig. 5) and compared only with single electrodes, whose best F-score is below 32% in the second author's thesis (Data selection, Fig. 4), not with all channels.
- A Savitzky-Golay filter is named among the keywords (p. 1) and not described in the Methods.
- The authors themselves state that the approach should be tested on other EEG datasets to verify generalization (p. 14).

## What the field needs next

- M12: rerun with whole trials held out per fold and the IMF set and kernel chosen in inner folds, and report beside [[5]](#ref-5).
- M06: a label-shuffle control and band-power and all-channel baselines on the same split.
- M03: test the pooled model on held-out subjects.

## Questions for the authors

- What is one sample: a trial, a segment or a time point, and from which time window?
- What was the train/test ratio, and were trials split before segmentation?
- On which data were the IMF set and the kernel chosen?
- What were the Savitzky-Golay settings, and is the code available?

## Appendix: literature search

Window: prior = first public before 2022-05-23; [concurrent] 2022-05-23 to 2023-05-23; [later] after 2023-05-23 (target first public 2022-11-23, Research Square v1; no journal version found).

- M06, imagined-speech-eeg-hilbert-huang-time-frequency-features (topic table, append-only). Inclusion rule: scalp-EEG closed-set decoders of imagined, covert or inner speech first public before 2022-05-23, plus decoders the target cites; reviews, dataset descriptors, perceived or overt speech, speech-activity detection, MEG, fNIRS-only and intracranial recordings excluded; versions merged by title. Slot-filled: 7,345 unique studies; keyword match: 180 unique studies. Prior population: 74 decoders, 62 classified study by study, 12 unclassified (four of them cited by the target and without a record: Zhao and Rudzicz 2015, Cooney 2019, Hashim 2017, Rezazadeh Sereshkeh 2019). Designs: no mode decomposition 59 of 62; EMD into IMFs 3 of 62 ([[7]](#ref-7), [[8]](#ref-8), Dash et al. 2022). Read at the deciding passage: [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6). Same group: one earlier master's thesis (target ref. 56), single-electrode results, no decoder report in the population.
- M12, thinking-out-loud-inner-speech-partition-unit (topic table, append-only). Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews and decoders on other recordings excluded; design compared: stated partition unit and size, and whether configuration choices use data other than the reported test data. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior: 1 ([[3]](#ref-3), unclassified). [Concurrent]: 1 ([[4]](#ref-4), trial-level folds stated). [Later]: 15, among them [[6]](#ref-6) and [[5]](#ref-5); two theses of 2026 are date unresolved. The target cites one decoder on these recordings ([[3]](#ref-3)); its other cited decoders use other recordings or modalities. Read: [[4]](#ref-4), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [inner-speech-classification-based-on-electroencephalography-eeg-signals-and-support-vector-machine-s.bib](inner-speech-classification-based-on-electroencephalography-eeg-signals-and-support-vector-machine-s.bib).

1. <a id="ref-1"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Target; Research Square v1, posted 23 November 2022; no journal version found. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor of the Thinking Out Loud recordings (bioRxiv 2021-04); cited by the target (ref. 55). [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on the four Thinking Out Loud words, 29.67% as listed in the target's Table 1 (ref. 41).
4. <a id="ref-4"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Concurrent; BiLSTM 36.12% four-word mean (Table 2), per-subject four folds over trials with sessions pooled, nested cross-validation for the networks; not cited by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; dual-branch phase-locking and CSP network; Thinking Out Loud added in version 3 (5 October 2026), 90.23% per participant, 5-fold cross-validation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
7. <a id="ref-7"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; empirical mode decomposition and Hilbert spectrum for imagined syllable rhythm; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; multivariate EMD (APIT-MEMD) before CNNs, five imagined vowels; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-of-eeg-signals-from-imagined-vowels-using-deep-learning-methods) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
