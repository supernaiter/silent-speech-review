# Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM)

Xiao Wei, Alvin Immanuel Surjana, Dirk Söffker. Research Square preprint, 2022. DOI: [10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech, four words | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-subject models and one model pooled over subjects | Per-participant training |  | ● Standard (Pooled model tested on the same subjects.) |
| M04 Use-time act | Offline, four words, 10 subjects, public recordings | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 28 of 128 electrodes chosen from anatomy | Scalp EEG, recorded channels |  | ● Standard (No all-channel comparison under the same classifier.) |
| M06 Decoding | Five intrinsic mode functions (EMD); polynomial-kernel SVM | Of 62 classified earlier imagined-speech EEG decoders: no mode decomposition | 59 of 62 | ● Standard (Kernel, not EMD, carries most of the gain in the paper's tables.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Partition not stated; configuration chosen on reported scores | Trial-level folds per subject stated (concurrent [@gasparini2022inner]); one prior unclassified |  | ✕ Not reported (Leaves the superiority claim without a comparable figure.) |
| M13 Hardware & limits | Offline; no code | Offline analysis |  | ✕ Not reported (–) |

</details>

## Verdict

When it appeared in November 2022, the paper's 99.24% per-subject accuracy on the four Thinking Out Loud words [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: the one earlier decoder on these recordings reached 29.67% (EEGNet on eight participants [[3]](#ref-3); the paper's Table 1 lists ten), the concurrent best under stated trial folds was 36.12% [[4]](#ref-4) [concurrent], and today nested cross-validation gives 23.0% to 25.2% balanced accuracy, chance 25% [[5]](#ref-5) [later], fold-internal feature selection 54.13% [[6]](#ref-6) [later], and 5-fold cross-validation without stated fold-internal fitting 90.23% [[7]](#ref-7) [later]. The changed component, empirical mode decomposition (EMD) into intrinsic mode functions (IMFs) fed to a kernel SVM, is standard: 3 of 62 classified earlier imagined-speech EEG decoders already decomposed EEG this way (Appendix), and the paper's own tables credit the polynomial kernel, not the decomposition, with most of the gain. The paper never states its train/test partition and reports the best of seven IMF sets and seven kernels as compared on the reported scores (Tables 4 to 6), so its claim to "outperform other approaches" cannot be set against any earlier figure; its gamma, beta and alpha band claim rests on a fixed IMF-to-band mapping shown for one example (Fig. 7). A model pooled over ten subjects scoring 99.67%, above the per-subject models, suggests to us that test samples share trials with training samples.

## Against the field, component by component

### M06 Features: intrinsic mode functions into a polynomial-kernel SVM

**Usual approach:** Of 62 classified earlier scalp-EEG decoders of imagined, covert or inner speech, 59 use no mode decomposition and 3 build features on IMFs: Deng et al. with the Hilbert spectrum [[8]](#ref-8), Sarmiento et al. with a multivariate EMD before CNNs [[9]](#ref-9), and Dash et al. with a multivariate fast and adaptive EMD [[10]](#ref-10) (Appendix). The paper applies univariate EMD to 28 of 128 electrodes, keeps five IMFs, and uses a fourth-order polynomial SVM.

**State of the art:** The three 2026 figures of the Verdict [[7]](#ref-7) [[6]](#ref-6) [[5]](#ref-5) [later]; the 54.13% is the best with feature selection fitted inside the folds.

EMD had been applied to imagined-speech EEG since 2010 [[8]](#ref-8); only its pairing with an SVM on these recordings is new. The paper's own tables place the gain elsewhere: on raw signals of the same 28 electrodes the fourth-order polynomial kernel lifts accuracy from 93.12% (linear) to 97.90% (Table 5), and IMF1-3 with that kernel adds at most 1.34 points, to 99.24% (Table 6), under the same unstated split<!--calc-->. The two searches were never crossed (Tables 4, 5). IMF1 is mapped to gamma by a fixed rule, although EMD modes are data-adaptive (Fig. 7). Standard: a known decomposition with a small increment over raw data and no band-power or all-channel baseline.

### M12 Evaluation: partition and selection

**Usual approach:** The one earlier decoder on these recordings is unclassified for partition [[3]](#ref-3); the concurrent Gasparini et al. state per-subject folds of 118 to 142 whole test trials [[4]](#ref-4) [concurrent]. The paper defines its schemes only as same-subject data, or training on all subjects and testing on part of each subject's data (Metrics), with no ratio, folds, sample unit or time window.

**State of the art:** Subject-specific nested 5x5 cross-validation (2026) gives 23.0% to 25.2% balanced accuracy for seven decoders, chance 25% [[5]](#ref-5) [later].

Not reported, and the gap changes the conclusions. The Metrics section says the training-stage solution "is discriminated and selected using the evaluation metric" before testing, but no section says on which data Tables 4 and 5 were computed, and the winning combination is reported as the result (Table 6). The pooled model rises from 51.58% with a linear kernel (Table 3) to 99.67% (Table 6), and even the linear per-subject 93.12% (Table 3) is about three times the earlier 29.67%<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four words | Cued inner speech | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-subject models and one model pooled over subjects | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 subjects, public recordings | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 28 of 128 electrodes chosen from anatomy | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Five intrinsic mode functions (EMD); polynomial-kernel SVM | Of 62 classified earlier imagined-speech EEG decoders: no mode decomposition (59) | 90.23%, per participant, 5-fold CV, fold-internal fitting not stated [[7]](#ref-7) [later]; 54.13% with fold-internal selection [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Partition not stated; configuration chosen on reported scores | Trial-level folds per subject stated (concurrent [[4]](#ref-4)); one prior unclassified | – | not reported |
| M13 Device and cost | Offline; no code | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- "The proposed approach outperforms other approaches" (item vii) rests on Table 1, which mixes other recordings, fNIRS and other class sets; only [[3]](#ref-3) shares the recordings, and "significantly improved" over it (item viii) has no test.
- The text says subjects 02 and 03 reach 100% in the individual scheme (item ii); Table 6 gives subject 02 96.83%, and subjects 03 and 04 100%.
- The band conclusion (conclusion ii; Table 4) infers physiology from which IMFs classify best, through an IMF-to-band mapping shown for one example (Fig. 7).
- The 28 electrodes, picked from anatomy (Fig. 5), are compared only with single electrodes (best F-score below 32%, Fig. 4), not with all channels.
- A Savitzky-Golay filter is named as a keyword (p. 1) but not described.
- The authors themselves state that the approach should be tested on other EEG datasets to verify generalization (p. 14).

## What the field needs next

- M12: rerun with whole trials held out per fold and the IMF set and kernel chosen in inner folds, and report beside [[5]](#ref-5).
- M06: a label-shuffle control and band-power and all-channel baselines on the same split.
- M03: test the pooled model on held-out subjects.

## Questions for the authors

- What is one sample: a trial, a segment or a time point, and from which time window?
- On which data were the IMF set and the kernel chosen?
- What were the filter settings, and is the code available?

## Appendix: literature search

Window: prior = first public before 2022-05-23; [concurrent] 2022-05-23 to 2023-05-23; [later] after 2023-05-23 (target first public 2022-11-23, Research Square v1; no journal version found).

- M06, imagined-speech-eeg-hilbert-huang-time-frequency-features (topic table, append-only). Inclusion rule: scalp-EEG closed-set decoders of imagined, covert or inner speech first public before 2022-05-23, plus decoders the target cites; reviews, dataset descriptors, perceived or overt speech, speech-activity detection, MEG, fNIRS-only and intracranial recordings excluded; versions merged by title. Slot-filled: 7,345 unique studies; keyword match: 180 unique studies. Prior population: 74 decoders, 62 classified study by study, 12 unclassified (four of them cited by the target and without a record: Zhao and Rudzicz 2015, Cooney 2019, Hashim 2017, Rezazadeh Sereshkeh 2019). Designs: no mode decomposition 59 of 62; EMD into IMFs 3 of 62 ([[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10)). Read at the deciding passage: [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7), [[6]](#ref-6). Same group: one earlier master's thesis (target ref. 56), single-electrode results, no decoder report in the population.
- M12, thinking-out-loud-inner-speech-partition-unit (topic table, append-only). Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews and decoders on other recordings excluded; design compared: stated partition unit and size, and whether configuration choices use data other than the reported test data. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior: 1 ([[3]](#ref-3), unclassified). [Concurrent]: 1 ([[4]](#ref-4), trial-level folds stated). [Later]: 15, among them [[7]](#ref-7) and [[5]](#ref-5); two theses of 2026 are date unresolved. The target cites one decoder on these recordings ([[3]](#ref-3)); its other cited decoders use other recordings or modalities. Read: [[4]](#ref-4), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Target; Research Square v1, posted 23 November 2022; no journal version found. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor of the Thinking Out Loud recordings (bioRxiv 2021-04); cited by the target (ref. 55). [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on four inner-speech words from eight subjects of the Thinking Out Loud recordings (abstract), 29.67% as listed in the target's Table 1 (ref. 41), which gives ten subjects.
4. <a id="ref-4"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Concurrent; BiLSTM 36.12% four-word mean (Table 2), per-subject four folds over trials with sessions pooled, nested cross-validation for the networks; not cited by the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Karakaş, M. F. “Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach.” *Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi*, 2026, 34(1), 2156-2166. doi:[10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961). Later; EMD sub-bands with LASSO fitted inside each training fold and a linear SVM on Thinking Out Loud, 54.13% per participant. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-brain-signals-for-inner-speech-eeg-signal-sub-band-decomposition-and-machine-learning-appro) [wiki: doi-10.31796-ogummf.1871961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31796-ogummf.1871961/article.md)
7. <a id="ref-7"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; dual-branch phase-locking and CSP network; Thinking Out Loud added in version 3 (5 October 2026), 90.23% per participant, 5-fold cross-validation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; empirical mode decomposition and Hilbert spectrum for imagined syllable rhythm; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; multivariate EMD (APIT-MEMD) before CNNs, five imagined vowels; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-of-eeg-signals-from-imagined-vowels-using-deep-learning-methods) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
10. <a id="ref-10"></a>Dash, S., Tripathy, R. K., Panda, G., Pachori, R. B. “Automated Recognition of Imagined Commands From EEG Signals Using Multivariate Fast and Adaptive Empirical Mode Decomposition Based Method.” *IEEE Sensors Letters*, 2022, 6(2), 1-4. doi:[10.1109/LSENS.2022.3142349](https://doi.org/10.1109/LSENS.2022.3142349). Prior; multivariate fast and adaptive EMD for imagined-command EEG; not cited by the target.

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
- [`components/M06/imagined-speech-eeg-hilbert-huang-time-frequency-features.csv`](../../components/M06/imagined-speech-eeg-hilbert-huang-time-frequency-features.csv): M06 topic "imagined-speech-eeg-hilbert-huang-time-frequency-features", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A user-friendly headset for radar-based silent speech recognition](../a-user-friendly-headset-for-radar-based-silent-speech-recognition/) (2022). No matched benchmark: a radar headset reaches 76.50% on 40 words with sessions held out, vs 68.18% with tape and 79.5% for the group's earlier taped system; voicing is never stated.
- [Analysis of EEG frequency bands for Envisioned Speech Recognition](../analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition/) (2022). Level with the best earlier per-window accuracy on the Kumar EEG recordings (87.3/85.9/87.5%), but its band and lobe rankings come from a random split of windows that shares recordings.
- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Data Augmentation for End-to-end Silent Speech Recognition for Laryngectomees](../data-augmentation-for-end-to-end-silent-speech-recognition-for-laryngectomees/) (2022). No shared measure with earlier laryngectomee results: best patient error 56.79% and 29.85% with fine-tuning; the time masking that helps is borrowed from speech recognition, and rests on two patients.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [Decoding High-level Imagined Speech using Attention-based Deep Neural Networks](../decoding-high-level-imagined-speech-using-attention-based-deep-neural-networks/) (2022). No shared benchmark: 56.5% on four imagined syllables (lab's own data). Attention after EEGNet was new against prior imagined-speech EEG work and beats plain EEGNet; split and chance unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
