# Inner speech recognition through electroencephalographic signals

Francesca Gasparini, Elisa Cazzaniga, Aurora Saibene. arXiv preprint 2210.06472 (cs.HC), 2022 (first public October 2022). [arXiv:2210.06472](https://arxiv.org/abs/2210.06472)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech, no user training | Cued imagery |  | ● Standard (Dataset protocols of Thinking Out Loud and the Imagined Speech dataset.) |
| M02 Teacher signal | Class labels from the cues | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-subject training; XGBoost and PCA feature selection | Per-subject training |  | ● Standard (Fold confinement of the XGBoost and PCA selection is not stated (Sec. 4.1, 4.2).) |
| M04 Use-time act | Cued inner speech, offline | Cued imagined speech |  | ● Standard (Segmented 2.5 s action intervals.) |
| M05 Sensing | 128- and 6-channel scalp EEG; channel subsets as ablations | Scalp EEG |  | ● Standard (No difference between all channels and left-hemisphere channels for SVM and XGBoost (Sec. 5.1).) |
| M06 Decoding | LSTM and BiLSTM on raw EEG or ranked PSD features | Hand-crafted features + shallow classifier | 36 of 55 | ● Standard (Recurrent term in up to 15 of 55 prior (pattern match), 3 confirmed, one in the paper's own reference list; bidirectional gain shown on one dataset without spread.) |
| M07 Runtime aids | None (closed sets) | No lexicon |  | ● Standard (Fixed class sets.) |
| M08 Output | One class label per trial | Class label |  | ● Standard (Four or six command words.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Cue identity from the datasets | Prompt identity |  | ● Standard (Labels taken from the dataset files.) |
| M12 Evaluation | Per-subject 4-fold and nested CV; chance not tested | k-fold or leave-one-out cross-validation | 33 of 55 | ● Standard (Chance named, not tested; test-against-chance term in 9 of 45 with text (pattern match); SVM/XGBoost four-class folds exceed the inner-speech trials of the dataset (inference).) |
| M13 Hardware & limits | Offline analysis of laboratory recordings | Offline |  | – Not applicable (The authors name real-time classification as a BCI requirement (Sec. 6); no runtime is measured.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06) to an LSTM or BiLSTM on raw scalp EEG and calls these models "generally not used" (Abstract); they were a minority but not new: recurrent terms appear in up to 15 of 55 prior imagined-speech EEG decoders (pattern match, Appendix), and three read priors use LSTMs, one of them in the paper's own reference list [[2]](#ref-2); M06 is standard. The BiLSTM gain over the LSTM (Table 1) has no spread or second-dataset repeat, and the "superior" claim rests on a left-hemisphere EEGNet (29.67%, Table 3) and a 0.13-point margin on six words, where an uncited prior CNN reached 29.21% on a within-subject 80/10/10 split [[3]](#ref-3) (inference). Evaluation (M12) is standard: per-subject cross-validation, chance named but not tested. The strongest confound: the SVM and XGBoost four-class folds sum to 475 to 570 trials per subject (Sec. 4.1; none given for the networks), against 180 to 240 inner-speech trials per participant [[4]](#ref-4), so the four-class set pools conditions (inference). A [later] nested benchmark on inner-speech trials of the same four words puts seven decoders at 23.0% to 25.2% balanced accuracy against 25.0% chance [[5]](#ref-5).

## Against the field, component by component

### M06 Processing and decoding: LSTM and BiLSTM on raw EEG

**Usual approach:** Of 55 prior decoders, 36 use hand-crafted features with a shallow classifier (5 unclassified), 21 carry a CNN term and up to 15 a recurrent term (pattern match, upper bounds, Appendix). Read priors put LSTMs in their own decoders: LSTM and CNN+LSTM rows on KARA ONE (Table 2) [[2]](#ref-2), a 1D CNN-LSTM [[6]](#ref-6), LSTM and GRU baselines on the six Imagined Speech words [[3]](#ref-3). Only direction differs; the one bidirectional term among the 55 describes an MEG decoder (Appendix).

**State of the art:** On the same four Thinking Out Loud words, Van Dyck and Van Hulle (2026) [later] ran seven decoders, EEGNet included, under subject-specific nested 5-fold cross-validation: 23.0% to 25.2% balanced accuracy, chance 25.0%, none marked above chance (Table 4) [[5]](#ref-5). [Later] claims of 98.69% (BLSTM) and 98.81% (Transformer) describe no held-out partition [[7]](#ref-7).

The BiLSTM gain is 8.9 points (33% relative) on raw data but 0.9 points on XGBoost-ranked features (31.3% against 30.4%, Table 1) (inference); with no seeds reported and no LSTM on the second dataset, direction is not isolated. Against EEGNet the paper changes model and channels together (all 128 against left-hemisphere, Table 3). On the six words, 25.1% is 0.13 points above the cited CNN [[8]](#ref-8) and 4.11 points below iSpeech-CNN (29.21 ± 3.12%, Table A8) [[3]](#ref-3) (inference), whose LSTM stayed at "theoretical chance accuracies" (Sec. 4.1). The authors concede that performance "is still very low" (Sec. 6). Verdict: standard.

### M12 Evaluation: folds, chance and comparison tables

**Usual approach:** Of the 55 priors, 33 cross-validate, 30 name chance, 9 carry test-against-chance wording, 2 nest model selection and 10 carry a held-out-subject term (pattern match, upper bounds; 10 without text unclassified; Appendix). The paper uses per-subject four-fold and nested cross-validation (Sec. 4.1, 4.2).

**State of the art:** Van Dyck and Van Hulle (2026) [later] apply one subject-specific nested protocol (outer 5-fold, inner 5-fold) to nine datasets including Thinking Out Loud, with permutation tests (Table 3 caption) [[5]](#ref-5).

On the same six words Cooney et al. also nest selection within subjects (Sec. 2.3) [[8]](#ref-8), and Yoshimura et al. test against chance with permutations [[9]](#ref-9). At 475 to 570 trials the one-sided 5% binomial threshold is 28.2% to 28.4%, which every subject clears (Table 2) (inference); the authors flag subjects 4 and 5 as weakest and suspect electrode placement or noise (Sec. 5.2). The SVM and XGBoost fold sizes (118 to 142 test plus 357 to 428 training trials, Sec. 4.1) are 95% of the 500 to 600 trials each participant has across pronounced, inner and visualized conditions (Table 4) [[4]](#ref-4) (inference). For XGBoost importance intersected "in common to all subjects" and PCA (Sec. 4.1), held-out test folds are not stated. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels from the cues | Class labels | – | standard |
| M03 Training and adaptation | Per-subject training; XGBoost and PCA feature selection | Per-subject training | – | standard |
| M04 Use-time action | Cued inner speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | 128- and 6-channel scalp EEG; channel subsets as ablations | Scalp EEG | – | standard |
| M06 Processing and decoding | LSTM and BiLSTM on raw EEG or ranked PSD features | Hand-crafted features + shallow classifier (pattern match 36) | Same four words, inner speech, nested CV: 23.0-25.2% balanced accuracy, chance 25.0% [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None (closed sets) | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity from the datasets | Prompt identity | – | standard |
| M12 Evaluation | Per-subject 4-fold and nested CV; chance not tested | k-fold or leave-one-out cross-validation (pattern match 33) | Nested 5x5 CV with permutation tests [[5]](#ref-5) [later] | standard |
| M13 Device and cost | Offline analysis of laboratory recordings | Offline | – | not applicable |

## Where the claims outrun the evidence

- "in line with or superior to those present in the state-of-the-art" (Abstract) and "confirming the validity of our proposal" (Sec. 6): only the BiLSTM ran on the second dataset, at a 0.13-point margin (Table 4).
- "all subjects achieve an accuracy above randomness" (Sec. 5.2, Fig. 4) carries no test and no fold spread.
- The cues are triangles pointing in the four word directions and vanish as the action interval starts (Sec. 3.1); the authors attribute occipital features to "the visual signals presented on the screen" (Sec. 5.1), so cue direction is a class-correlated confound (inference).

## What the field needs next

- M12: the BiLSTM on inner-speech trials only, with nested selection and a label-permutation null.
- M06: BiLSTM, LSTM and EEGNet on identical folds, channels and seeds on both datasets.
- M05: drop occipital channels or the first 0.5 s of the action interval to separate cue direction from inner speech.

## Questions for the authors

- Which conditions, and how many trials per subject, enter the four-class task?
- Were XGBoost importance, the cross-subject intersection and PCA fitted on training folds only?
- How many nested folds, which selection metric, epochs and seeds?
- Which window and folds produced 25.1% on the Imagined Speech dataset?

## Appendix: literature search

Shared setting for both topics: scalp-EEG decoders of imagined, covert or inner speech into a closed set, first public before 2022-04 (target first public 2022-10-11, arXiv v1; [concurrent] 2022-04 to 2023-04). 45 prior unique studies with text, 0 date unresolved: the 33 classified for a 2021-10 target in the published cnn-recurrent-hybrid-imagined-speech-eeg table, the 2021-04 to 2022-03 decoders of the published split table population, and a 1D CNN-LSTM preprint [[6]](#ref-6); reviews, dataset papers without a decoder, synthetic data, MEG, intracranial recordings, speech-activity detection and subject identification excluded; versions merged by title; every candidate of the split table carries an include or exclude decision, and the 33-study list of the cnn-recurrent table is reused as published. Counts are body-text pattern matches with reference lists removed (design terms at three mentions, others at one; upper bounds, categories overlap). Same group: no earlier speech decoder. The target cites 16 priors inside the setting: 6 with text among the 45 and 10 classified from its own descriptions (Sec. 2): van den Berg et al. 2021 (EEGNet on the four Thinking Out Loud words, Table 3, the only earlier decoder on them), Pressel Coretto et al. 2017 (random forest, six words, Table 4), DaSalla 2009 (two reports), Brigham 2010, D'Zmura 2009, Gonzalez-Castaneda 2017, Idrees 2016, Riaz 2014, Salama 2014, Wang 2013; 55 priors in all. [concurrent]: 9 decoders, none cited.

- M06 cnn-recurrent-hybrid-imagined-speech-eeg (reused table, entries appended). Inclusion rule: recurrent layers in the study's own decoder against CNN-only and hand-crafted features with a shallow classifier. Slot-filled 7,345, pattern match 167 unique studies. Target time: shallow classifier 36 of 55 (5 unclassified), CNN 21, recurrent up to 15 (3 confirmed, 0 among the 10 described), bidirectional 1 (an MEG decoder in related work). Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7). Known-item recall of the table 0.33.
- M12 imagined-speech-eeg-split-repetition-and-selection (reused table, entries appended). Inclusion rule: cross-validation, nested selection, a stated chance level, a test against chance, held-out-subject terms. Slot-filled 6,960, pattern match 167 unique studies. Target time (55, 10 unclassified): cross-validation 33, chance 30, test-against-chance wording 9, permutation 3, nested 2, held-out subject 10. Read: [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5). Known-item recall of the table 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Target. [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
2. <a id="ref-2"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; KARA ONE, LSTM and CNN+LSTM rows; reference [23] of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
3. <a id="ref-3"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Liwicki, M. “Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible.” *NeuroSci*, 2022, 3(2), 226-244. doi:[10.3390/neurosci3020017](https://doi.org/10.3390/neurosci3020017). Prior (bioRxiv 2022-03-23); results checked in the journal version (19 Apr 2022); six Imagined Speech words, iSpeech-CNN, LSTM and GRU baselines; not cited by the target. [wiki: doi-10.3390-neurosci3020017](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-neurosci3020017/article.md) [wiki: doi-10.1101-2022.03.22.485286](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.03.22.485286/article.md) [wiki: pmc-11523721-ispeechcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-ispeechcnn/article.md) [wiki: pmc-11523721-rethink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11523721-rethink/article.md)
4. <a id="ref-4"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior (bioRxiv 2021-04); dataset paper, trials per participant and condition (Table 4). [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark including Thinking Out Loud. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Prior; 1D CNN-LSTM on envisioned digits, characters and images (Emotiv EEG). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
7. <a id="ref-7"></a>Nayeemulla Khan, A., Shahina, A., Kesavan, M., Mitul Krishna, B., Likhith Venkat, P. “Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-8963357/v1](https://doi.org/10.21203/rs.3.rs-8963357/v1). Later; LSTM, BLSTM and Transformer on Thinking Out Loud. [later] [wiki: doi-10.21203-rs.3.rs-8963357-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8963357-v1/article.md)
8. <a id="ref-8"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; same six-word dataset, per-subject nested cross-validation. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
9. <a id="ref-9"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; permutation tests against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)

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
- [`components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv`](../../components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv): M06 topic "cnn-recurrent-hybrid-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention (M06) standard: no attention-free baseline. Channel subset (M05) standard: 4 of 33 priors. Evaluation (M12) behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling (M04), closed-lexicon beam search (M07) and a hand-squeeze stop (M09) are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding (M06); CFC effect unshown: 12 of 144 uncorrected tests.
- [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/) (2022). Fine-tuned BART decoder (M06) and 50,265-token output (M08) standard; evaluation (M12) behind: teacher-forced scores, and without it EEG equals random input (BLEU-1 11.6 vs 11.8).
- [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/) (2022). One-shaft MI selection (M05), a frozen log-mel stage (M02) and the group's compact network (M06) are standard; 58% (bioRxiv v1; 55% in the journal) rests on one sEEG patient.
- [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/) (2022). Attention encoder-decoder for sEEG (M06) is standard: the design preceded it in EEG and video and the baseline is handicapped; evaluation (M12) is behind, with no null for r or MSE.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
