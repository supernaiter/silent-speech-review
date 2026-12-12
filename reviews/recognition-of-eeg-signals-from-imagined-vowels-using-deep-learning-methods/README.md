# Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods

Luis Carlos Sarmiento, Sergio Villamizar, Omar López, Ana Claros Collazos, Jhon Sarmiento, Jan Bacca Rodríguez. Sensors 21(19):6503, 2021. [doi:10.3390/s21196503](https://doi.org/10.3390/s21196503)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery, 4 s continuous | Cued trials |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (–) |
| M03 Train / calibrate | Per-subject; held-out-subject variant | Per-subject classifiers |  | ● Standard (–) |
| M04 Use-time act | Five vowels; BD2 in one-vowel blocks | Five imagined vowels |  | ● Standard (Class order: see M12.) |
| M05 Sensing | BD2: 14-electrode Emotiv, left hemisphere | Of 8 prior: whole-head montage | 4 of 8 | ● Standard (Placement credit confounded.) |
| M06 Decoding | Ten pairwise CNNs, one-against-one voting | Of 8 prior: one multi-class model only | 6 of 8 | ● Standard (Tuning asymmetry; no single-network ablation.) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | One of five vowel labels | Class label |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | Offline | Offline |  | – Not applicable (–) |
| M11 Eval reference | Cue identity as label | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Random split of 85%-overlapping segments | Of 8 prior: random order, trial-level CV | 5 of 8 | ▼ Behind (Test segments overlap training; BD2 class equals block.) |
| M13 Hardware & limits | Healthy participants, offline | Healthy participants |  | ● Standard (–) |

</details>

## Verdict

The reported 65.62% on the five UNL-CONICET vowels [[1]](#ref-1) nearly doubled the best earlier figure, 35.68% from a CNN pretrained on the other participants [[2]](#ref-2)<!--calc-->, but it scores 64-sample windows under one random 70/30 hold-out rather than recorded trials, so the two share no measure; today trial-level results on the same vowels stand at 36.8% [later] [[3]](#ref-3) and 35.20% [concurrent] [[4]](#ref-4). The decoder (M06), ten pairwise CNNs with voting, is standard: its margin over EEGNet rests on tuning the proposed model alone, with no single-network ablation (§ 3.2.1). The left-hemisphere montage of the new 50-person set (M05) is standard, and its credit for that set's higher accuracy is confounded (§ 3.1, § 5). The evaluation (M12) is behind earlier vowel studies that interleave classes and cross-validate over whole trials (Appendix), so the 65.62% rests on window-level scoring, and the 85.66% also on block order within one session.

## Against the field, component by component

### M06 Decoder: pairwise CNN ensemble

**Usual approach:** 6 of 8 earlier imagined-vowel decoders with available methods train only one multi-class model [[5]](#ref-5), as § 5 notes; Cooney et al. already fuse pairwise SVMs by one-vs-one voting on these vowels [[6]](#ref-6) (Appendix). The paper fuses ten pairwise CNNs on inter-electrode FFT-difference images (§ 3.2.1).

**State of the art:** 36.8% on the same vowels with a one-vs-one SVM tested on time-connected whole trials (2024, [later]) [[3]](#ref-3), 28.8 points below the paper's figure on a different scoring unit<!--calc-->.

The baselines get the same images and split (§ 5) and reach 31.71% and 35.06% on BD1 (Table 4), but the gap is not the design's: only CNNeeg1-1 was grid-swept "looking to maximize accuracy", on unnamed data (§ 3.2.1), the baselines' layer outputs (6 × 52 × 40, 6 × 64 × 8) do not fit their stated 15 × 32 or 91 × 32 inputs (Appendices A–B), and no single five-class network with the same layers is trained. Under nested cross-validation its vowel pairs are separated at 48.9–50.6% balanced accuracy, chance 50% [later] [[7]](#ref-7). In the paper's favour, its EEGNet stays at 35.06%, near the 28.95–30.25% of the CNNs of Cooney et al. [[6]](#ref-6), so the split alone does not lift every model. Verdict: standard.

### M05 Sensors: left-hemisphere montage

**Usual approach:** 4 of 8 earlier vowel decoders record a whole-head montage of 60 or more channels [[8]](#ref-8), and Chengaiyan et al. already restrict analysis to frontal and temporal electrodes for Broca's and Wernicke's areas [[9]](#ref-9) (Appendix). BD2 puts a 14-electrode Emotiv EPOC+ on a left-hemisphere grid (§ 3.1.2).

**State of the art:** none for a left-only montage; the 36.8% result (2024, [later]) [[3]](#ref-3) uses six bilateral electrodes; a word study comparing 30 whole-head with 15 left Broca–Wernicke channels found no specific effect, per Nguyen et al. [[5]](#ref-5).

The placement is credited for 0.700 against 0.441 between the datasets (§ 4.1, § 5), but BD1 and BD2 also differ in participants, sampling rate (1024 against 128 Hz), electrode count (6 against 14), closed eyes and class order, random in BD1 [[10]](#ref-10); the authors also cite the controlled conditions (§ 5). Verdict: standard.

### M12 Evaluation: test unit and class order

**Usual approach:** 5 of 8 earlier vowel decoders present classes in random order and cross-validate over recorded trials (Appendix) [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6). The paper splits 64-sample segments with 85% overlap at random (§ 3.2.1, § 4.1); BD2 records blocks of 25 in the order /a/ to /u/ in one session (§ 3.1.2).

**State of the art:** 36.8% on time-connected whole trials, near chance with held-out participants (2024, [later]) [[3]](#ref-3).

If the split runs over windows, as § 4.1 reads, test windows have neighbours in training that share about 54 of 64 samples<!--calc-->; the paper does not say that windows of one repetition stay together. The image counts, 1888 and 1274 per vowel per database (§ 3.2.1), imply about 3.1 and 1.0 windows per repetition, which 85%-overlapping windows over 4-s repetitions cannot produce<!--calc-->. In BD2 the vowel also equals the block, so session drift labels the class; Nguyen et al. cite an earlier word study whose accuracy fell to chance once order was randomised [[5]](#ref-5). Verdict: behind: Min et al., Nguyen et al. and Cooney et al. meet the condition, and the best comparable work, Cooney et al. on the same recordings, reports up to 30.25% [[6]](#ref-6). This leaves two conclusions of § 5 unsupported: that CNNeeg1-1 beats earlier deep-learning decoders and that left-hemisphere placement aids recognition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, 4 s continuous | Cued trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject; held-out-subject variant | Per-subject classifiers | – | standard |
| M04 Use-time action | Five vowels; BD2 in one-vowel blocks | Five imagined vowels | – | standard |
| M05 Sensors | BD2: 14-electrode Emotiv, left hemisphere | Of 8 prior: whole-head montage (4) | – | standard |
| M06 Processing and decoding | Ten pairwise CNNs, one-against-one voting | Of 8 prior: one multi-class model only (6) | [[3]](#ref-3) (2024): 36.8%, time-connected whole trials | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of five vowel labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | Random split of 85%-overlapping segments | Of 8 prior: random order, trial-level CV (5) | [[3]](#ref-3) (2024): 36.8%, time-connected whole trials | behind |
| M13 Device and cost | Healthy participants, offline | Healthy participants | – | standard |

## Where the claims outrun the evidence

- Table 1 and § 5 set the five-class result beside 57–82% (ELM) and 55–80% (LDA), but Min et al. report pairwise accuracies with chance at 50% [[8]](#ref-8).
- The held-out-subject 62.76% (BD2) and 50.08% (BD1) in Tables 4–5 contrast with near-chance held-out-subject accuracy on the BD1 vowels [later] [[3]](#ref-3).

## What the field needs next

- M12: rescore both sets with whole repetitions as the test unit.
- M04: record BD2 with vowels interleaved within blocks, or test on later blocks.
- M06: a five-class network with the same layers, and equal nested tuning for all models.
- M05: compare left-only and bilateral subsets within participants.

## Questions for the authors

- Are all segments of one repetition on the same side of the 70/30 split?
- Which data selected the CNNeeg1-1 grid sweep?
- Are the 1888 and 1274 images per vowel counted per database or per participant, and was BD1 resampled?
- What input did Shallow CNN and EEGNet receive (Appendices A–B)?
- Is the SD in Tables 4–5 across participants or repeated splits?

## Appendix: literature search

- **M06 / unl-conicet-imagined-speech-classification** (also used for M05). Inclusion rule: decoders that classify imagined or covert isolated vowels (two or more vowel classes) from scalp EEG, first public before 2021-03 (target first public 2021-09), from the works the target cites (Tables 1–2, § 5) and from the collection by title and vowel-task search; versions merged by real title; intracranial, MEG and animal recordings, reviews, synthetic data and studies without vowel classes excluded; 2021-03 to 2022-03 is [concurrent]. Collection counts for the topic: 7,345 studies with the slot filled; 8 unique studies from the record keyword pattern. Prior population: 14 (8 with available methods; 6 cited by the target without available text, unclassified: Kamalakkannan et al. 2014, Matsumoto and Hori 2014, Lee and Sim 2015, Pressel Coretto et al. 2017, Cooney et al. 2019 [[2]](#ref-2), Tamm et al. 2020). Design counts (confirmed, of 8): one multi-class model only 6; pairwise classifiers combined by one-vs-one voting 1 (Cooney et al. 2020, SVM benchmark following Pressel Coretto et al. 2017); pairwise binary classifiers only 1 (Min et al. 2016); pairwise CNNs combined by voting 0. Montage (of 8): whole-head research montage of 60 or more channels 4; six bilateral UNL-CONICET electrodes 2; a-priori frontal and temporal subset 1; not established 1; left-hemisphere-only consumer headset 0. Deciding prior outside the population: Wang et al., 30-channel against 15-channel left-hemisphere montage, as reported by Nguyen et al. [[5]](#ref-5). Usual design: one multi-class model only, 6 of 8. [concurrent]: Simistira Liwicki et al. 2022 [[4]](#ref-4), 35.20%; Panachakel and Ganesan 2021. [later]: Carvalho et al. 2024 [[3]](#ref-3), 36.8%; Van Dyck and Van Hulle 2026 [[7]](#ref-7). Known-item recall 1.0 (3 cited vowel decoders with available text). Read in full or at the matching passage: [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7).
- **M12 / imagined-speech-class-order-and-test-split.** Inclusion rule: the same population as the M06 topic; design compared: class order during recording and the unit that separates test from training data; a dataset used by several studies counts once as a recording design. Collection counts for the topic: 6,960 studies with the slot filled; 7 unique studies from the record keyword pattern. Design counts (confirmed, of 8): classes in random or pseudo-random order 7 (4 of 5 distinct recording designs; Chengaiyan et al. 2020 does not state the order); one vowel per block 0 of the 7 that state it; cross-validation over recorded trials named 6; overlapping sub-trial segments split at random 0. Usual design: random class order with trial-level cross-validation, 5 of 8. UNL-CONICET class order from Singh and Gumaste [[10]](#ref-10). Known-item recall 1.0. Read in full or at the matching passage: [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sarmiento, L. C., Villamizar, S., López, O., Claros Collazos, A., Sarmiento, J., Bacca Rodríguez, J. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Target; received 2021-08-24, accepted 2021-09-24, published 2021-09-29 [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
2. <a id="ref-2"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 1311–1316. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246). Five-vowel value as listed in the target, Table 2
3. <a id="ref-3"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md)
4. <a id="ref-4"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Liwicki, M. “Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible.” *NeuroSci*, 2022, 3(2), 226–244. doi:[10.3390/neurosci3020017](https://doi.org/10.3390/neurosci3020017). bioRxiv preprint 2022-03-22 (doi:10.1101/2022.03.22.485286) [concurrent] [wiki: doi-10.3390-neurosci3020017](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-neurosci3020017/article.md) [wiki: doi-10.1101-2022.03.22.485286](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.03.22.485286/article.md) [wiki: pmc-11523721-ispeechcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-ispeechcnn/article.md) [wiki: pmc-11523721-rethink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-rethink/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
6. <a id="ref-6"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
9. <a id="ref-9"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1–19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
10. <a id="ref-10"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)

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
- [`components/M12/imagined-speech-class-order-and-test-split.csv`](../../components/M12/imagined-speech-class-order-and-test-split.csv): M12 topic "imagined-speech-class-order-and-test-split", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
