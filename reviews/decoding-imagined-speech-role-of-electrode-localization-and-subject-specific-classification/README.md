# Decoding imagined speech: role of electrode localization and subject-specific classification

K. Vaishnavi, G. Sudha Sadasivam. *Scientific Reports* 16:35960, 2026 (first public 10 August 2026). [doi:10.1038/s41598-026-66298-3](https://doi.org/10.1038/s41598-026-66298-3)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Word shown as a visual cue, imagined for 60 s per recording | Cued imagined-speech trials |  | ● Standard (Number and order of recordings per word not stated.) |
| M02 Teacher signal | Word labels only | Class labels |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | Per-subject training (extra trees; LSTM with attention) | Per-subject training |  | ● Standard (Authors suggest federated learning for a general model.) |
| M04 Use-time act | Eight imagined words, offline | Imagined words or commands, offline |  | ● Standard (Ten participants; a verbal-speech recording used only for channel lists.) |
| M05 Sensing | 8 of 19 channels by mean Gini importance | Electrodes fixed before decoding (cited decoders, 4 of 5) | 4 of 8,995 | ● Standard (Ranking pools all subjects; selection data and Table 5 classifier not stated. Best earlier selector: 71.80% vs 71.50% under 10-fold.) |
| M06 Decoding | LSTM with sliding windows and attention; extra trees on band features | Classical classifiers or CNN/LSTM |  | ● Standard (Baselines use other window sizes; attention not isolated.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set of eight words.) |
| M08 Output | One of eight word labels | Class label |  | ● Standard (No rest or unknown class.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued word identity | Cue as ground truth |  | ● Standard (No check that the word was imagined throughout the 60 s.) |
| M12 Evaluation | 70/15/15 and 5-fold, unit not stated; data are samples and stride-1 windows of 60 s one-word recordings | Whole trials or recordings held out (cited decoders, 3 of 5) | 3 of 8,995 | ▼ Behind (Shuffled splits would put neighbours from the same recording in training; no chance level or spread.) |
| M13 Hardware & limits | 21-channel clinical EEG system, offline | Laboratory EEG, offline |  | ● Standard (Low-cost device claimed but not built or tested (see claims section).) |

</details>

## Verdict

The headline 92.02% over eight imagined words [[1]](#ref-1) has no comparable result before or since, because the recordings are new; the closest earlier protocol, four commands each imagined in one 60 s recording with whole recordings held out, reached 92.50% [[2]](#ref-2), and five imagined vowels and rest reached 73.09% on held-out trials [[3]](#ref-3). Evaluation (M12) is behind and leaves the 92.02% and 88.77% unsupported until whole recordings are held out: words were imagined in continuous 60 s recordings, the public files concatenate them per subject with no recording index [[4]](#ref-4), and the split names no unit, so if it is shuffled over samples or stride-1 windows, as the per-instance description implies, test points have neighbours from the same recording in training. The electrode ranking (M05) is standard, as data-driven channel selection precedes it [[5]](#ref-5), and its gain is measured on the data that ranked it. The decoder (M06) is standard.

## Against the field, component by component

### M12 Evaluation: what is held out

**Usual approach:** among the earlier imagined-speech EEG decoders the paper cites, 3 of the 5 with available methods keep whole units out: a random quarter of the trials [[6]](#ref-6), 80 test recordings against 320 for training [[2]](#ref-2), or trials in 10-fold cross-validation [[5]](#ref-5); one splits overlapping windows [[7]](#ref-7), one names no unit [[8]](#ref-8) (Appendix).

**State of the art:** no result on eight imagined words uses a held-out-recording split; the closest protocol is Abdulghani et al. (2023), 92.50% on four commands with whole 60 s recordings held out [[2]](#ref-2).

Recordings per word are not counted (Fig. 2a). The extra-trees classifier "treats each feature vector as an independent instance" and LIME explains "the 1500th instance". The authors' Subject 9 file ([concurrent] with the paper) has one row of 19 channel values and a word label per sample, words in alphabetical runs and "no" again near the end: many recordings per word joined without an index [[4]](#ref-4); the record nonetheless calls each file "an individual imagined speech trial". If the split is shuffled over such rows, or over 20-sample windows that overlap by 19 samples, each test point has neighbours from its own recording in training. Porbadnigk et al., as reported by Nguyen et al., found accuracy "dropped to the chance level" when words were recorded in random order; Nguyen et al. reproduced the blocked effect at 99.3%, "erroneously optimistic" [[9]](#ref-9). Verdict: behind the best comparable work; three cited earlier decoders hold whole units out, and the best of them, Abdulghani et al., holds whole 60 s recordings out.

### M05 Sensors: eight of nineteen channels by Gini importance

**Usual approach:** 4 of the 5 earlier decoders the paper cites with available methods fix the electrodes before decoding: the device montage (16 channels [[6]](#ref-6), 64 [[7]](#ref-7)) or an anatomical subset (near Broca's and Wernicke's areas [[2]](#ref-2); 15 frontal electrodes [[8]](#ref-8)); one selects channels from data [[5]](#ref-5) (Appendix).

**State of the art:** Shah et al. (2024), five imagined words and phrases (2020 BCI Competition): 19 of 64 channels give 75.2% against 71.2% in the selection phase, but 71.80% against 71.50% under 10-fold cross-validation, which the authors call "exactly the same performance" [[5]](#ref-5).

Table 4 scores run from 0.050162 (P4) to 0.056378 (FP1) around a uniform 0.0526, and ranks 8 and 9 differ by 0.0003 <!--calc-->. Its subject 3 and 4 columns are identical in all 19 rows, as are those of subjects 7 and 8, yet Table 5 gives 3 and 4 different accuracies (0.906 and 0.926 with eight channels). The ranking pools all subjects and is not said to use training folds only, so the 5.77-point gain of eight channels over nineteen (0.9208 against 0.8631) is scored on the data that chose them <!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word shown as a visual cue, imagined for 60 s per recording | Cued imagined-speech trials | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject training (extra trees; LSTM with attention) | Per-subject training | – | standard |
| M04 Use-time action | Eight imagined words, offline | Imagined words or commands, offline | – | standard |
| M05 Sensors | 8 of 19 channels by mean Gini importance | Electrodes fixed before decoding (cited decoders, 4 of 5) (4) | – | standard |
| M06 Processing and decoding | LSTM with sliding windows and attention; extra trees on band features | Classical classifiers or CNN/LSTM | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of eight word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cued word identity | Cue as ground truth | – | standard |
| M12 Evaluation | 70/15/15 and 5-fold, unit not stated; data are samples and stride-1 windows of 60 s one-word recordings | Whole trials or recordings held out (cited decoders, 3 of 5) (3) | – | behind |
| M13 Device and cost | 21-channel clinical EEG system, offline | Laboratory EEG, offline | – | standard |

## Where the claims outrun the evidence

- **Anatomy.** T3 and T6 "capture the neural activity from Broca's and Wernicke's areas" (Localization of electrodes), but the paper lists T6 among right-hemisphere electrodes without source analysis; FZ, CZ and PZ, called references, are ranked 13th to 15th in Table 4.
- **Device.** The "effective low cost AAC device" rests on that ranking and is never built or tested; the verbal-speech channels (Table 1) have no accuracies.
- **Decoder.** LSTM-SWA (92.02%) beats LSTM-SW (71.04%) and Bi-LSTM (65.66%) with windows of 20, 10 and 50 samples (Fig. 8); attention is not isolated.
- **Gamma band.** It rests on statistics and PCA loadings of subject 9 alone (Fig. 5).
- The authors themselves suggest federated learning for a general classifier (§ Conclusions).

## What the field needs next

- **M12:** several separated recordings per word in interleaved order, with whole recordings held out, and a shuffled-label control.
- **M05:** ranking inside the training folds only, against random eight-channel subsets.
- **M06:** attention ablated at equal window size.

## Questions for the authors

- How many 60 s recordings per word did each participant give, and in what order?
- Are the 70/15/15 split and the five folds drawn over samples, windows or recordings?
- Was the Gini ranking computed on training data only, and which classifier produced Table 5?
- Why are two pairs of subject columns in Table 4 identical?
- What is the accuracy when whole recordings are held out, and are trial-level files, as the data record describes, available?

## Appendix: literature search

- **M12 imagined-speech-eeg-recording-and-test-unit.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech items that the target cites (refs. 9-12, 15, 16, 18, 20-22, 24-27, 32-34, 36), all first public before 2026-02-10 (prior; target first public 2026-08-10); versions merged by title; simulations on synthetic EEG (ref. 15), intracranial recordings (ref. 22), connectivity analyses without a decoder (ref. 13), reviews and non-speech work excluded; cited decoders absent from the collection counted as unclassified. Design compared: the unit that separates test from training data. Collection counts: 6,960 unique studies with the slot filled; title keyword matches 8 unique keys (17 records), merging into 5 included studies and 2 excluded works (a simulation and an intracranial study). Boundary: the comparison is with the earlier decoders the target cites and builds on, so the counts describe that cited set, not the whole field. Design counts (confirmed, 5 prior studies with available text): whole trials or recordings held out 3 (a random quarter of trials, held-out recordings, 10-fold over trials) ([[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5)); windows of one trial on both sides 1 [[7]](#ref-7); unit not stated 1 [[8]](#ref-8); 11 cited decoders unclassified. Usual design in the cited set: whole units held out, 3 of 5; closest protocol and best of them: [[2]](#ref-2). Deciding priors outside the population, read: [[9]](#ref-9), [[3]](#ref-3). Same-group earlier work: none in the collection or the target's reference list. Known-item recall 1.0 (5 of 5 cited decoders in the collection).
- **M05 imagined-speech-eeg-electrode-subset-selection.** Inclusion rule: the same population; design compared: the electrode set fed to the decoder (full device montage, a-priori anatomical subset, data-driven selection) and whether data-driven selection is kept off the scored data. Collection counts: 7,329 unique studies with the slot filled; the same 17 records. Design counts (confirmed, 5 prior studies): full device montage 2; a-priori subset 2; data-driven selection 1 ([[5]](#ref-5), separation from the scored data not stated); 11 unclassified. Usual design in the cited set: electrodes fixed before decoding, 4 of 5. Read: all five, [[5]](#ref-5) also as state of the art (selection-phase and 10-fold results). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Vaishnavi, K., Sadasivam, G. S. “Decoding imagined speech: role of electrode localization and subject-specific classification.” *Scientific Reports*, 2026, 16, 35960. doi:[10.1038/s41598-026-66298-3](https://doi.org/10.1038/s41598-026-66298-3). Target; accelerated article preview published 2026-08-10 (received 2026-03-07, accepted 2026-08-06); Version of Record 16:35960 with the same numbers. [wiki: scirep-66298-elecloc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-66298-elecloc/article.md) [wiki: srep-66298-electrode-is](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/srep-66298-electrode-is/article.md)
2. <a id="ref-2"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “Imagined Speech Classification Using EEG and Deep Learning.” *Bioengineering*, 2023, 10(6), 649. doi:[10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649). Prior; four imagined commands, one 60 s recording per example, whole recordings held out; cited by the target (ref. 34). Preprint v1 posted 2023-04-19. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-classification-using-eeg-and-deep-learning) [wiki: bioeng-10-00649-imagined-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bioeng-10-00649-imagined-eeg/article.md) [wiki: doi-10.3390-bioengineering10060649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-bioengineering10060649/article.md) [wiki: pmc-10295790-eegwst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-eegwst/article.md) [wiki: pmc-10295790-imagedl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-imagedl/article.md)
3. <a id="ref-3"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). Prior; five imagined vowels and rest, training and test trials separated before processing; not cited by the target. [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
4. <a id="ref-4"></a>Vaishnavi, K., Sadasivam, G. S. “Imagined speech.” *Zenodo dataset*, 2026. doi:[10.5281/zenodo.21619002](https://doi.org/10.5281/zenodo.21619002). The target's public data: per-sample rows of 19 channel values and a word label for each of ten subjects. [concurrent]
5. <a id="ref-5"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; data-driven channel selection on five imagined words and phrases (2020 BCI Competition); cited by the target (ref. 12). [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
6. <a id="ref-6"></a>LaRocco, J., Tahmina, Q., Lecian, S., Moore, J., Helbig, C., Gupta, S. “Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography.” *Frontiers in Neuroinformatics*, 2023, 17, 1306277. doi:[10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277). Prior; 16-channel low-cost headset, phonemes in random order, a random quarter of trials held out; cited by the target (ref. 9). [wiki: doi-10.3389-fninf.2023.1306277](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2023.1306277/article.md) [wiki: pmc-10773705-phoneme44](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme44/article.md)
7. <a id="ref-7"></a>Ko, B., Kim, J., Lee, S. “Imagined Speech State Classification for Robust Brain-Computer Interface.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.12215](https://doi.org/10.48550/arXiv.2412.12215). arXiv:[2412.12215](https://arxiv.org/abs/2412.12215). Prior; 64-channel cap, overlapping windows split after segmentation; cited by the target (ref. 27, conference version 2025). [wiki: arxiv-2412.12215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.12215/article.md)
8. <a id="ref-8"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Prior; 15 frontal electrodes; cited by the target (ref. 26). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md) [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md)
9. <a id="ref-9"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; reproduces the blocked-recording effect; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)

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
- [`components/M05/imagined-speech-eeg-electrode-subset-selection.csv`](../../components/M05/imagined-speech-eeg-electrode-subset-selection.csv): M05 topic "imagined-speech-eeg-electrode-subset-selection", every candidate paper with its decision (7329 slot-filled, 8 pattern match, usual design in 4, 5 read in full)
- [`components/M12/imagined-speech-eeg-recording-and-test-unit.csv`](../../components/M12/imagined-speech-eeg-recording-and-test-unit.csv): M12 topic "imagined-speech-eeg-recording-and-test-unit", every candidate paper with its decision (6960 slot-filled, 8 pattern match, usual design in 3, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
