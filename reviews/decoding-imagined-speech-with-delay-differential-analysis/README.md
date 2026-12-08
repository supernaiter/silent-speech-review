# Decoding imagined speech with delay differential analysis

Vinícius Rezende Carvalho, Eduardo Mazoni Andrade Marçal Mendes, Aria Fallah, Terrence J. Sejnowski, Lindy Comstock, Claudia Lainscsek. Frontiers in Human Neuroscience 18:1398065, 2024 (first public May 2024). [doi:10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery, no user training | Cued imagery |  | ● Standard (Dataset protocols of UNL-CONICET and Kara One.) |
| M02 Teacher signal | Class labels from the prompts | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-participant delays and SVM; leave-one-participant-out, no calibration | No held-out-subject term (derived complement) |  | ● Standard (Held-out-subject term in 23 of 60 prior (pattern match, upper bound); 37 without (derived complement).) |
| M04 Use-time act | Cued imagined speech, offline | Cued imagined speech |  | ● Standard (Segmented trials.) |
| M05 Sensing | 6- and 64-channel scalp EEG | Scalp EEG |  | ● Standard (Raw-signal normalization before DDA not stated.) |
| M06 Decoding | DDA coefficients per channel triple, Gaussian SVM | Hand-crafted features + shallow classifier | 44 of 60 | ● Standard (DDA in 0 of 60 prior; earlier DDA classification of neural time series cited by the paper; same group used DDA on phoneme-perception EEG in 2021; no same-split feature control.) |
| M07 Runtime aids | None (closed sets) | No lexicon |  | ● Standard (Fixed class sets.) |
| M08 Output | One class label per trial | Class label |  | ● Standard (Scores averaged over channel triples.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Prompt identity | Prompt identity as reference |  | ● Standard (Dataset labels.) |
| M12 Evaluation | Connected-trial test; SI chance tests; AUC; no seeds | k-fold or leave-one-out CV | 45 of 60 | ● Standard (AUC in 2 of 60 prior; seeds or repeated runs in 21. Three comparators testing seen subjects marked not SD.) |
| M13 Hardware & limits | Speed claimed, no runtime | Offline analysis |  | ✕ Not reported (No runtime reported for a speed claim.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the features (M06) to delay differential analysis (DDA) coefficients with an SVM. DDA is in 0 of 60 prior imagined-speech EEG decoders (Appendix), but the paper cites earlier DDA classification of neural signals (Sec. 2.2), the group used it on phoneme-perception EEG [[2]](#ref-2), and no same-split feature control exists, so M06 is standard. Subject-dependent UNL-CONICET results (36.8% on five vowels, AUC 0.64 to 0.67, Section 3) carry no chance test, and a [later] nested benchmark finds within-vowel pairs of the same participants at chance [[3]](#ref-3). Leave-one-participant-out models (M03) stay at or near chance, as the authors report (Sec. 3, 5, 6): 19% against 50.08% for a prior CNN [[4]](#ref-4); only words with the 4 s window differ from chance (p = 0.008). Evaluation (M12) is standard. Section 4 states: "Overall, the DDA approach has been shown to consistently perform above chance levels, with median AUC values ranging from 0.76 to 0.9 across participants." That range matches neither Section 3 (0.81 to 0.87) nor Section 6 (0.82 to 0.88), and UNL-CONICET AUCs are untested.

## Against the field, component by component

### M06 Processing and decoding: DDA features with an SVM

**Usual approach:** Of 60 prior decoders, 44 use hand-crafted features with a shallow classifier (37 an SVM), 39 a deep network, 7 carry a nonlinear-dynamics term such as entropy (cross-entropy excluded) and 0 DDA (pattern match, upper bounds, overlapping, Appendix). The paper keeps the SVM and swaps the features for a three-term, two-delay DDA model (Sec. 2.2).

**State of the art:** On UNL-CONICET (15 participants), Van Dyck and Van Hulle (2026) [later] ran seven decoders under subject-specific nested 5-fold cross-validation: within-vowel pairs at best 50.6% and within-word pairs 50.1% balanced accuracy (chance 50%), all 11 targets 13.9% (chance 9.1%) [[3]](#ref-3). The best reported five-vowel figure is 65.62%, a CNN on random 70/30 splits (2021) [[4]](#ref-4).

The target's 36.8% is 16.8 points above five-class chance; that needs pairwise discrimination well above 50%, which no decoder of the seven reaches on the same recordings (inference). No same-split control (other features, label permutation) settles it. The authors concede that deep-learning models "appear to perform better" (Sec. 5). Verdict: standard.

### M03 Training and adaptation: per-participant delays, no calibration

**Usual approach:** 23 of the 60 priors carry a held-out-subject term (pattern match, upper bound); 37 have none (derived complement, including pooled shuffled splits; Appendix). The paper adds leave-one-participant-out without calibration (Sec. 2.3).

**State of the art:** On the same five vowels, a CNN trained on 14 participants reached 50.08% on the held-out one (2021, chance 20%) [[4]](#ref-4), a result the target itself reports (Sec. 4). On another 15-subject five-class set, [later] work finds zero-shot transfer near chance and 53.71% after 60 calibration trials per class [[5]](#ref-5).

SI accuracy is 19% and 17% (Table 1), Kara One SI AUC 0.47 to 0.56 (Table 2). The authors blame participant-specific delays or lost dynamical similarity, "a considerable limitation" (Sec. 5). Verdict: standard (field protocol, negative result).

### M12 Evaluation: test partition, metric and comparison tables

**Usual approach:** Of the 60 priors, 45 cross-validate, 37 name chance, 21 seeds or repeats, 16 a validation set and 2 AUC (pattern match, upper bounds, Appendix). The paper holds out time-connected test trials (Sec. 2.3), tests SI against chance (Sec. 3) and reports AUC (Table 2).

**State of the art:** Van Dyck and Van Hulle (2026) [later] apply one nested protocol to nine datasets (seven public, both of the target's among them) and show that selection across outer folds "introduces model-selection leakage" [[3]](#ref-3).

AUC follows the authors' warning about majority-class accuracy, and they call for leakage checks (Sec. 4). Missing: seeds and spread, a chance test for UNL-CONICET SD, Kara One class shares (SI /uw/: 91% at recall 0.01, Table 2). Three comparators that test seen subjects are marked not SD: Table 1's inter-subject row for Cooney et al. 2020 (per-subject test folds) [[6]](#ref-6); in Table 2, Rusnac and Grigore 2022a (each recording split between training and test) [[7]](#ref-7) and Saha et al. 2019 (shuffled split, called subject-independent by its authors) [[8]](#ref-8). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Per-participant delays and SVM; leave-one-participant-out, no calibration | No held-out-subject term (derived complement) | Same vowels, held-out participant: 50.08% [[4]](#ref-4); 53.71% with calibration [[5]](#ref-5) [later] | standard |
| M04 Use-time action | Cued imagined speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | 6- and 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | DDA coefficients per channel triple, Gaussian SVM | Hand-crafted features + shallow classifier (pattern match 44) | Nested CV: within-vowel pairs 50.6% (chance 50%) [[3]](#ref-3) [later]; 65.62% on 70/30 splits [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None (closed sets) | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | Connected-trial test; SI chance tests; AUC; no seeds | k-fold or leave-one-out CV (pattern match 45) | One nested protocol over nine datasets (seven public) [[3]](#ref-3) [later] | standard |
| M13 Device and cost | Speed claimed, no runtime | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Section 2.3 separates permuted training from time-connected test trials but not their recordings; if shared, the SD test is not held out (inference).
- UNL-CONICET SD is 36.8% vowels and 32.0% words (Sec. 3), 36.7% and 33.6% (Sec. 6), 37% and 34% (Table 1); Bakhshali et al. 2020 is 87 and 84 in Table 2, 86 and 83 in Sec. 4.
- Sec. 2.2 gives a 500 ms Kara One single epoch; Figures 3, 4 and 6 label it 4 s.
- "Fast" (Abstract, Sec. 2.2) comes with no runtime (M13).

## What the field needs next

- M06: DDA against spectral and CSP features on the same SVM and test trials, with a label-permutation null.
- M12: the nested protocol of [[3]](#ref-3), with seeds.
- M03: cohort delays, SVM refit on a few held-out-participant trials.

## Questions for the authors

- Do the permuted training trials and the connected test trials come from the same recordings?
- Which window produced Tables 1 and 2?
- What are the Kara One class shares?

## Appendix: literature search

Shared setting for all topics: scalp-EEG decoders of imagined, covert or inner speech into a closed set, first public before 2023-11 (target first public 2024-05-17; [concurrent] 2023-11 to 2024-11). 60 prior unique studies: the 33 listed for an earlier target in the published imagined-speech-eeg-chance-reference table, the decoders included in the published split table, the 2023 decoders among its candidates, and decoders on UNL-CONICET or Kara One found by dataset name; reviews, dataset papers, synthetic data, MEG, intracranial recordings, speech-activity detection and subject identification excluded; versions merged by title. Counts are body-text pattern matches with reference lists removed (design terms at three mentions, others at one; upper bounds, categories overlap). Pattern "delay differential" over all 8,995 texts: 37 texts; before 2023-11 only the same group's 2021 [[2]](#ref-2) and 2022 [[9]](#ref-9) preprints use DDA, both outside imagined speech; same-group [concurrent]: [[10]](#ref-10). The target also cites earlier DDA detection and classification of neural time series, including iEEG (Sec. 2.2), and 14 decoders on its two datasets that are not in the population (among them Zhao and Rudzicz 2015, Cooney et al. 2019 and Hernandez-Galvan et al. 2023).

- M06 imagined-speech-eeg-word-classification (published table, appended). Inclusion rule: features and classifier family (shallow classifier, deep network, nonlinear-dynamics term with cross-entropy and transfer entropy excluded, DDA). Ledger: slot-filled 7,345, pattern match 167 unique studies. Target time: shallow classifier 44 of 60 (SVM 37), deep network 39, nonlinear-dynamics term 7 (upper bound), DDA 0. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[9]](#ref-9). Known-item recall 1.0.
- M03 imagined-speech-eeg-cross-subject-calibration (published table, appended). Inclusion rule: held-out-subject testing, with or without calibration, against none; the term count is an upper bound (it includes Cooney et al. 2020, whose inter-subject mode shares hyperparameters only). Ledger: slot-filled 1,526, pattern match 141 unique studies. Target time: held-out-subject term 23 of 60; no such term 37 (derived complement). Read: [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5). Known-item recall 1.0.
- M12 imagined-speech-eeg-split-repetition-and-selection (published table, appended). Inclusion rule: cross-validation, named selection data, seeds or repeated runs, chance and AUC. Ledger: slot-filled 6,960, pattern match 167 unique studies. Target time: cross-validation 45 of 60, chance 37, seeds or repeated runs 21, validation set or nested selection 16, AUC 2. Read: [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Target. [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
2. <a id="ref-2"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Prior; same group; DDA on TMS-EEG during phoneme listening; cited by the target. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
3. <a id="ref-3"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark on UNL-CONICET, Kara One and five other datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
4. <a id="ref-4"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; UNL-CONICET vowels, intra- and inter-subject CNN. [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
5. <a id="ref-5"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Later; cross-subject calibration on BCI Competition 2020 Track 3. [later] [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md) [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md)
6. <a id="ref-6"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; UNL-CONICET, nested cross-validation within subjects. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
7. <a id="ref-7"></a>Rusnac, A., Grigore, O. “CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition.” *Sensors*, 2022, 22, 4679. doi:[10.3390/s22134679](https://doi.org/10.3390/s22134679). Prior; Kara One, eight subjects pooled, half of each recording's timeframes in training. [wiki: pmc-9268757-eeg-cnn-imagined](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9268757-eeg-cnn-imagined/article.md)
8. <a id="ref-8"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; Kara One, pooled shuffled split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
9. <a id="ref-9"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Prior; same group; DDA on TMS-EEG with listened and repeated phonemes. [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md) [wiki: doi-10.1038-s41597-025-05187-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-05187-2/article.md)
10. <a id="ref-10"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Concurrent; same group. [concurrent] [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md) [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md)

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
- [`components/M03/imagined-speech-eeg-cross-subject-calibration.csv`](../../components/M03/imagined-speech-eeg-cross-subject-calibration.csv): M03 topic "imagined-speech-eeg-cross-subject-calibration", every candidate paper with its decision (1526 slot-filled, 141 pattern match, usual design in 61, 3 read in full)
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores (M07) and cross-language pretraining (M03) are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding (M06) and autoencoder guidance (M02) are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Reaches 2.5% online large-vocabulary WER and 248 h of home use in one participant; rapid calibration is a cross-study claim and the 97.5% conversation accuracy matches the Copy Task figure.
- [Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features](../decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach/) (2024). 3D-CNN plus LSTM on topographic maps (M06) is standard; five-class 44.7% trails earlier Track 3 work (48.10%, 82.6%); one 80/20 split, no validation or chance (M12, behind).
- [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/) (2024). Overt-to-covert ECoG transfer (M03) and an 8-sentence closed set (M04) are standard; overt-trained TER 46.3% is 3.6 points under its shuffled control, and shared on-screen text is uncontrolled.
- [Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects](../imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and/) (2024). ECoG imagined-speech detection (M06), mode and subject transfer (M03) and overt-timed labels (M11) are standard: Martin 2017 and Soroush 2022 came first; go-cue-locked activity is not controlled.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
