# Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible

Foteini Simistira Liwicki, Vibha Gupta, Rajkumar Saini, Kanjar De, Marcus Liwicki. NeuroSci 3(2):226-244, 2022 (bioRxiv v1 23 March 2022). DOI: [10.3390/neurosci3020017](https://doi.org/10.3390/neurosci3020017)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent pronunciation of a cued vowel or word | Silent pronunciation of a cued item |  | ● Standard (Same protocol as the public recordings.) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (No auxiliary training targets.) |
| M03 Train / calibrate | Per-subject models; leave-one-subject-out and pooled models for vowels only | Per-subject models; transfer learning with calibration once before |  | ● Standard (Subject-independent vowel results at chance, as the authors state (Sec. 4.2).) |
| M04 Use-time act | Offline inner speech, 5 vowels and 6 words, 15 participants | Offline imagined speech, closed set |  | ● Standard (Other recordings left to future work (Sec. 7).) |
| M05 Sensing | Six scalp electrodes as recorded | Six electrodes as recorded |  | ● Standard (All six channels kept; ICA in place of channel rejection.) |
| M06 Decoding | Reference CNN at native 1024 Hz, 40 early-layer filters, band-pass and ICA | Convolutional network, of 10 prior on these recordings (5 downsample to 128 Hz) | 6 of 10 | ● Standard (Gains of 1.26 to 2.69 points over the re-run reference network under one protocol; one architecture only.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set.) |
| M08 Output | One of five vowels or six words | One class per trial |  | ● Standard (Vowels and words trained as separate networks.) |
| M09 Confirmation | None, offline | None, offline |  | – Not applicable (Offline study.) |
| M10 Correction | None, offline | None, offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels of the recordings | Cue labels |  | ● Standard (Labels from the recording protocol.) |
| M12 Evaluation | Five random 80-10-10 splits per subject; selection data for filters and rate not stated | Per-subject k-fold, selection data not stated, of 4 prior with a detailed protocol | 3 of 4 | ✕ Not reported (Selection data for filters and rate not stated; significance from one-tailed paired t-tests over pooled test trials.) |
| M13 Hardware & limits | Offline; code and processed data public | Offline; own code rarely released |  | ● Standard (Public code and processed data on GitHub (Sec. 4).) |

</details>

## Verdict

The six-word headline, 29.21% within-subject accuracy on the UNL-CONICET recordings [[1]](#ref-1), was below the best earlier result on the same recordings and task, 45.00% from deep metric learning under per-subject 5-fold cross-validation [[2]](#ref-2), and below an earlier Siamese network's 31.40% [[3]](#ref-3) and a 2018 classifier listed at 33.63% [[4]](#ref-4); no later within-subject study on these recordings passes 45.00% (best [later] matched figure 34%, 2024 [[5]](#ref-5); Appendix). Higher listed figures, 60.42% and 72.36% subject-independent [later] [[4]](#ref-4) and 96.49% with no stated protocol [concurrent], are not matched. The state-of-the-art claim for words (Sec. 1) is contradicted by the earlier studies; for vowels, Sec. 6 restricts the claim to work without transfer learning, which reached 35.68% [[6]](#ref-6), but Sec. 7 states it without that restriction. The one changed component, the reference CNN [[6]](#ref-6) fed at the native 1024 Hz with 40 instead of 20 filters in its early layers, is standard: under the paper's own splits it adds 2.55 points on words and 4.30 on vowels over the re-run reference network<!--calc-->, with no stated selection data and significance from pooled test trials. Public code and data stand.

## Against the field, component by component

### M06 Decoder: reference CNN at native sampling rate with more filters

**Usual approach:** Of the 10 earlier decoders on these recordings, 6 use a convolutional network and 4 a shallow classifier on hand-crafted features; 5 downsample to 128 Hz, among them the reference network [[6]](#ref-6) and the Siamese network [[3]](#ref-3), and one feeds the native 1024 Hz, to a covariance-feature classifier [[7]](#ref-7) (Appendix). The paper keeps the band-pass and ICA and changes the input rate and filter count.

**State of the art:** For six words within subject, 45.00% (2021; 32 training and 8 test trials per class per fold) [[2]](#ref-2); the [later] delay-differential decoder reaches 34% on words and 37% on vowels under 5-fold cross-validation; for vowels the best [concurrent] figure is 65.62% on random 70/30 splits [[8]](#ref-8).

Under one protocol, keeping 1024 Hz adds 1.29 points on words to the reference network (27.95% against 26.66%, Table A7) and the extra filters 1.26 more (29.21%, Table A8)<!--calc-->; on vowels the filters add 2.69 points (Tables A2, A5) and dropping downsampling 0.32, which the authors find not significant (Secs. 4.1.1, 6)<!--calc-->. One word test trial per subject and run is worth about 3.7 points<!--calc-->. The input rate does not separate it from the best earlier work: 31.40% came at 128 Hz [[3]](#ref-3), 45.00% from metric learning [[2]](#ref-2). Verdict: standard; the changes tune the majority design within one architecture (Sec. 5).

### M12 Evaluation: model selection and significance

**Usual approach:** 3 of the 4 earlier decoders on these recordings whose test protocol is reported in detail test by per-subject k-fold cross-validation without stating selection data [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7); one chose hyperparameters by 4-fold nested cross-validation [[9]](#ref-9) (Appendix). The paper uses five random 80-10-10 splits per subject, picks the epoch on validation (Sec. 2.4), and does not say on which data the filters and rate were chosen (Secs. 4.1, 5).

**State of the art:** Under nested cross-validation, seven decoders reach 48.0 to 50.1% on a different, two-class measure, within-category pairwise balanced accuracy on the six words (chance 50%), and choosing hyperparameters on test data adds 5.2 points to it (2026) [[10]](#ref-10) [later].

This weakens the named conclusion that "the correct selection of preprocessing methods and the number of filters in the CNN, greatly add to the performance" (Sec. 6). The gains credited, 1.26 to 2.69 points, rest on one-tailed paired t-tests over 332 and 403 pooled test samples (Sec. 6), which treat trials from 15 subjects and five splits as independent<!--calc-->, and the authors find 128 against 1024 Hz at 40 filters not significant for vowels (Sec. 4.1.1). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent pronunciation of a cued vowel or word | Silent pronunciation of a cued item | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-subject models; leave-one-subject-out and pooled models for vowels only | Per-subject models; transfer learning with calibration once before | – | standard |
| M04 Use-time action | Offline inner speech, 5 vowels and 6 words, 15 participants | Offline imagined speech, closed set | – | standard |
| M05 Sensors | Six scalp electrodes as recorded | Six electrodes as recorded | – | standard |
| M06 Processing and decoding | Reference CNN at native 1024 Hz, 40 early-layer filters, band-pass and ICA | Convolutional network, of 10 prior on these recordings (5 downsample to 128 Hz) (6) | 45.00% six words within subject [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of five vowels or six words | One class per trial | – | standard |
| M09 Confirmation | None, offline | None, offline | – | not applicable |
| M10 Correction | None, offline | None, offline | – | not applicable |
| M11 Reference construction | Cue labels of the recordings | Cue labels | – | standard |
| M12 Evaluation | Five random 80-10-10 splits per subject; selection data for filters and rate not stated | Per-subject k-fold, selection data not stated, of 4 prior with a detailed protocol (3) | – | not reported |
| M13 Device and cost | Offline; code and processed data public | Offline; own code rarely released | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art performance on the six word classification task" (Abstract, Secs. 1, 5): earlier studies on the same recordings and setting report 31.40% and 45.00% [[3]](#ref-3), [[2]](#ref-2), and a 2018 classifier is listed at 33.63% [[4]](#ref-4); none appears in the paper's references (Appendix).
- Sec. 5 gives 29.12% as the best word accuracy, Table A8 29.21%.
- Table 3 gives a weighted vowel F-score of 41.12%, above precision (34.85%) and accuracy (35.20%) and far from the unweighted 28.45%; with five near-equal classes the two should nearly coincide<!--calc-->.
- Sec. 2.4 puts 40 filters in the first four layers, Sec. 4.1.3 in the initial three.
- Sec. 6 reports a significant word difference against its reference 7, which classified vowels only [[6]](#ref-6).

## What the field needs next

- M12: re-run both networks at 128 and 1024 Hz inside one nested cross-validation with several seeds, on folds matching Lee et al. [[2]](#ref-2).
- M06: test the native-rate gain on a second recording set (future work in Sec. 7).

## Questions for the authors

- On which data were the 40 filters and the 1024 Hz rate chosen?
- Why are the earlier six-word results of 31.40% and 45.00% not compared?
- Which word value is correct, 29.12% or 29.21%, and how is the weighted F-score computed?

## Appendix: literature search

Window: prior = first public before 2021-09; [concurrent] 2021-09 to 2022-09 (target first public 2022-03, bioRxiv v1); [later] after 2022-09. Both topics use one population: decoders evaluated on the UNL-CONICET imagined-speech EEG recordings [[11]](#ref-11) (five Spanish vowels, six Spanish words, 15 participants, six electrodes), any class set; versions merged by title; reviews, dataset descriptions without a decoder, subject identification and decoders on other recordings excluded. Candidates: 63 records (37 unique titles) from keyword match on the dataset names in the study records (8 unique studies) and in the main text, each included or excluded, unclassified 0. Prior population: 10 unique studies, 4 with source text (Cooney et al. 2020 [[9]](#ref-9), Lee et al. 2020 [[3]](#ref-3), Singh and Gumaste 2020 [[7]](#ref-7), Lee et al. 2021 [[2]](#ref-2)) and 6 known from citations and result tables without source text (Pressel Coretto et al. 2017; Biswas and Sinha 2018, six words 33.63% as listed by [[4]](#ref-4); García-Salinas et al. 2018, first three participants only; Cooney et al. 2019 SMC [[6]](#ref-6); Cooney et al. 2019, binary word pairs; Tamm et al. 2020, vowels). [Concurrent]: the target, Sarmiento et al. 2021 [[8]](#ref-8), Varshney and Khan 2022, and three without source text (Biswas and Sinha 2022, Dash et al. 2022, Mahapatra and Bhuyan 2022, six words 96.49% as listed in a 2026 thesis, protocol not stated). [Later]: Gasparini et al. 2022, Kamble et al. 2022 and 2023 (six classes, 60.42% and 72.36%, subject-independent, as listed by [[4]](#ref-4); no source text), Carvalho et al. 2024 [[5]](#ref-5), Bras et al. 2024, Van Dyck and Van Hulle 2026 [[10]](#ref-10), Tates 2026. The target cites three decoders on these recordings (Pressel Coretto 2017, Cooney 2019 SMC, Cooney 2020) and neither Lee et al. study; same-group earlier decoders: 0. Read in full or at the deciding passage besides the target: Lee et al. 2021 and 2020, Cooney et al. 2020, Singh and Gumaste 2020, Sarmiento et al. 2021, Carvalho et al. 2024, Van Dyck and Van Hulle 2026, and the results table of Alzahrani et al. 2024.

- M06, unl-conicet-imagined-speech-classification. Inclusion rule: the population above; design compared: decoder family and the sampling rate fed to the decoder. Slot-filled: 7,345 unique studies; keyword match: 8 unique studies. Prior designs (of 10, labelled study by study): convolutional network 6, shallow classifier on hand-crafted features 4; input downsampled to 128 Hz 5 (two as listed by [[4]](#ref-4)), native 1024 Hz 1 (covariance features), rate not stated 4. Known-item recall 1.0 (4 of 4 seeds).
- M12, unl-conicet-model-selection-and-split. Inclusion rule: the population above; design compared: how test data are separated from the data used to choose hyperparameters and architecture, and the test protocol; early stopping on a validation split alone does not count as stated selection data. Slot-filled: 6,960 unique studies; keyword match: 8 unique studies. Prior designs (of 4 with source text, labelled study by study): selection data not stated with per-subject k-fold test 3, nested cross-validation 1, repeated random 80-10-10 splits 0; 6 without source text unclassified. Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Liwicki, M. “Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible.” *NeuroSci*, 2022, 3(2), 226-244. doi:[10.3390/neurosci3020017](https://doi.org/10.3390/neurosci3020017). Target. Version of record, 19 April 2022; bioRxiv preprint 10.1101/2022.03.22.485286, v1 posted 23 March 2022 with the same headline numbers. [wiki: pmc-11523721-rethink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-rethink/article.md) [wiki: pmc-11523721-ispeechcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-ispeechcnn/article.md) [wiki: doi-10.3390-neurosci3020017](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-neurosci3020017/article.md) [wiki: doi-10.1101-2022.03.22.485286](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.03.22.485286/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Published 13 July 2021. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
3. <a id="ref-3"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *arXiv preprint (IEEE SMC 2020)*, 2020. arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
4. <a id="ref-4"></a>Alzahrani, S., Banjar, H., Mirza, R. “Systematic Review of EEG-Based Imagined Speech Classification Methods.” *Sensors*, 2024, 24(24), 8168. doi:[10.3390/s24248168](https://doi.org/10.3390/s24248168). Review; cited for its table of results on these recordings. [later] [wiki: pmc-11679664-srcls](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-srcls/article.md) [wiki: pmc-11679664-eegrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-eegrev/article.md)
5. <a id="ref-5"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
6. <a id="ref-6"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 1311-1316. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246).
7. <a id="ref-7"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv preprint*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). [concurrent] [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md)
9. <a id="ref-9"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md)
10. <a id="ref-10"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
11. <a id="ref-11"></a>Pressel Coretto, G. A., Gareis, I. E., Rufiner, H. L. “Open access database of EEG signals recorded during imagined speech.” *12th International Symposium on Medical Information Processing and Analysis, Proc. SPIE*, 2017, 10160, 1016002. doi:[10.1117/12.2255697](https://doi.org/10.1117/12.2255697).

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
- [`components/M06/unl-conicet-imagined-speech-classification.csv`](../../components/M06/unl-conicet-imagined-speech-classification.csv): M06 topic "unl-conicet-imagined-speech-classification", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/unl-conicet-model-selection-and-split.csv`](../../components/M12/unl-conicet-model-selection-and-split.csv): M12 topic "unl-conicet-model-selection-and-split", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- [Deep Speech Synthesis from MRI-Based Articulatory Representations](../deep-speech-synthesis-from-mri-based-articulatory-representations/) (2023). No earlier ASR score to compare: the first learned MRI-to-speech model fed tracked contours, at 69.2% character error on one speaker; later systems do far better. Contours never tested against images.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis](../multi-view-temporal-alignment-for-non-parallel-articulatory-to-acoustic-speech-synthesis/) (2021). First articulator-to-speech system trained on audio aligned directly from another session or speaker: 7.65 dB distortion vs 7.81 dB oracle; shown only for reading aloud, not silent users.
- [MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction](../mindspeech-continuous-imagined-speech-decoding-using-high-density-fnirs-and-prompt-tuning-for-advanc/) (2024). First fNIRS decoder to generate free text (sentence continuations); its gain over shuffled brain input is small and, corrected over seven metrics, holds for two of four participants.
- ["Notic My Speech" - Blending Speech Patterns With Multimedia](../notic-my-speech-blending-speech-patterns-with-multimedia/) (2020). No shared measure at publication: 13.70% viseme error on five-view OuluVS2; a later table puts the architecture at 87.0% phrase accuracy, below 96.8%. Its 4.99-point gain is over its own baseline.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
