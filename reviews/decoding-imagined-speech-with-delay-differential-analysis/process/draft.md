# Decoding imagined speech with delay differential analysis

Vinícius Rezende Carvalho, Eduardo Mazoni Andrade Marçal Mendes, Aria Fallah, Terrence J. Sejnowski, Lindy Comstock, Claudia Lainscsek. Frontiers in Human Neuroscience 18:1398065, 2024 (first public May 2024). [doi:10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065)

## Verdict

The paper [[1]](#ref-1) changes the features (M06) to delay differential analysis (DDA) coefficients with an SVM. DDA is in 0 of 60 prior imagined-speech EEG decoders (Appendix), but the group had used it on phoneme-perception EEG [[2]](#ref-2) and no run compares it with other features on the same splits, so M06 is standard. Subject-dependent UNL-CONICET accuracy (36.8% on five vowels, Section 3) is untested against chance and contrasts with a [later] nested benchmark that finds within-vowel pairs of the same participants at chance [[3]](#ref-3). Leave-one-participant-out models (M03) stay at chance, 19% against 50.08% for a prior CNN on the same held-out-participant task [[4]](#ref-4). Evaluation (M12) is standard, but its tables mark two comparators that test seen subjects as not subject-dependent [[5]](#ref-5), [[6]](#ref-6). The claim that DDA "consistently" beats chance (Section 4) does not hold for the subject-independent runs (Section 3).

## Against the field, component by component

### M06 Processing and decoding: DDA features with an SVM

**Usual approach:** Of 60 prior decoders, 44 use hand-crafted features with a shallow classifier (37 an SVM), 39 a deep network, 11 nonlinear-dynamics features such as entropy, and 0 DDA (pattern match, overlapping, Appendix). The paper keeps the SVM and swaps the features: a three-term, two-delay DDA model with delays searched over 1 to 30 samples per participant (Sec. 2.2, 2.3).

**State of the art:** On UNL-CONICET, Van Dyck and Van Hulle (2026) [later] ran seven decoders under subject-specific nested 5-fold cross-validation on 15 participants: within-vowel pairs at best 50.6% and within-word pairs 50.1% balanced accuracy (chance 50%), all 11 targets 13.9% (chance 9.1%) [[3]](#ref-3). The best reported five-vowel figure is 65.62%, a CNN on random 70/30 splits (2021) [[4]](#ref-4).

The target's 36.8% is 16.8 points above five-class chance (inference); that needs pairwise discrimination well above 50%, which no decoder of the seven reaches on the same recordings (inference). No same-split control (other features, label permutation) settles it (Sec. 2.3). The authors concede that deep-learning models "appear to perform better" (Sec. 5). The group's 2021 preprint reported "essentially perfect classification" after testing "on all available data" [[2]](#ref-2); the connected-trial test here is stricter. Verdict: standard.

### M03 Training and adaptation: per-participant delays, no calibration

**Usual approach:** 37 of the 60 priors train and test within subjects only; 23 carry a held-out-subject term (pattern match, upper bound, Appendix). The paper adds leave-one-participant-out with delays chosen on the others and no calibration (Sec. 2.3).

**State of the art:** On the same five vowels, a CNN trained on 14 participants reached 50.08% on the held-out one (2021, chance 20%) [[4]](#ref-4). On another 15-subject five-class set, [later] work finds zero-shot transfer near chance and 53.71% after 60 calibration trials per class [[7]](#ref-7).

SI accuracy is 19% and 17% (Table 1), Kara One SI AUC 0.47 to 0.56 (Table 2); the authors blame participant-specific delays (Sec. 5), untested. The gap to Sarmiento et al. is 31 points (inference). Verdict: standard (field protocol, negative result).

### M12 Evaluation: test partition, metric and comparison tables

**Usual approach:** Of the 60 priors, 45 cross-validate, 37 name chance, 21 seeds or repeats, 16 a validation set and 2 AUC (pattern match, upper bounds, Appendix). The paper holds out time-connected test trials (Sec. 2.3), tests SI against chance (Sec. 3) and reports AUC (Table 2).

**State of the art:** Van Dyck and Van Hulle (2026) [later] apply one nested protocol to seven datasets including both of the target's and show that selection across outer folds "introduces model-selection leakage" [[3]](#ref-3).

AUC follows the authors' own warning about majority-class accuracy (Sec. 4). Missing: seeds and spread, a chance test for UNL-CONICET SD, and Kara One class shares; SI /uw/ scores 91% at recall 0.01 (Table 2), the negative-class share (inference). Table 1 marks Cooney et al. 2020 as not subject-dependent, but its test folds are per subject with shared hyperparameters [[5]](#ref-5); Table 2 does the same for Saha et al. 2019, a shuffled split pooled over 14 individuals [[6]](#ref-6). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Per-participant delays and SVM; leave-one-participant-out, no calibration | Per-subject training only (pattern match 37) | Same vowels, held-out participant: 50.08% [[4]](#ref-4); 53.71% with calibration [[7]](#ref-7) [later] | standard |
| M04 Use-time action | Cued imagined speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | 6- and 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | DDA coefficients per channel triple, Gaussian SVM | Hand-crafted features + shallow classifier (pattern match 44) | Nested CV: within-vowel pairs 50.6% (chance 50%) [[3]](#ref-3) [later]; 65.62% on 70/30 splits [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None (closed sets) | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | Connected-trial test; SI chance tests; AUC; no seeds | k-fold or leave-one-out CV (pattern match 45) | One nested protocol over seven datasets [[3]](#ref-3) [later] | standard |
| M13 Device and cost | Speed claimed, no runtime | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Section 2.3 does not state that the permuted training trials exclude the connected test trials; if they overlap, the SD test is not held out (inference).
- SD word accuracy is 32.0% (Sec. 3), 33.6% (Sec. 6) and 34% (Table 1); Zhao and Rudzicz are 87% C/V and 82% /uw/ in Table 2 but 91% and 80% in Sec. 4.
- The Kara One epoch is 500 ms, the sliding window 700 ms (Sec. 2.2).
- "Fast" and real-time use (Abstract, Sec. 2.2) come with no runtime or latency (M13).

## What the field needs next

- M06: DDA against spectral and CSP features with the same SVM, delay search, test trials and a label-permutation null.
- M12: the pipeline under the nested protocol of [[3]](#ref-3), with seeds and balanced accuracy.
- M03: cohort delays, SVM refit on a few trials of the held-out participant.

## Questions for the authors

- Are the permuted training trials disjoint from the connected test trials?
- Which window produced Tables 1 and 2?
- What are the Kara One class shares and majority accuracies?
- How many permutations and seeds were run, with what spread?

## Appendix: literature search

Shared setting for all topics: scalp-EEG decoders of imagined, covert or inner speech into a closed set, first public before 2023-11 (target first public 2024-05-17; [concurrent] 2023-11 to 2024-11). 60 prior unique studies: the 33 listed for an earlier target in the published imagined-speech-eeg-chance-reference table, the decoders included in the published split table, the 2023 decoders among its candidates, and decoders on UNL-CONICET or Kara One found by dataset name; reviews, dataset papers, synthetic data, MEG, intracranial recordings, speech-activity detection and subject identification excluded; versions merged by title. Counts are body-text pattern matches with reference lists removed (design terms at three mentions, others at one; upper bounds, categories overlap). Pattern "delay differential" over all texts: 37 texts; before 2023-11 only the same group's 2021 [[2]](#ref-2) and 2022 [[8]](#ref-8) preprints use DDA, both outside imagined speech; same-group [concurrent]: [[9]](#ref-9). The target's Tables 1 and 2 also cite 15 decoders on its two datasets that are not in the population (among them Zhao and Rudzicz 2015, Cooney et al. 2019 and Hernandez-Galvan et al. 2023).

- M06 imagined-speech-eeg-word-classification (published table, appended). Inclusion rule: features and classifier family (shallow classifier, deep network, nonlinear-dynamics features, DDA). Ledger: slot-filled 7,345, pattern match 167 unique studies. Target time: shallow classifier 44 of 60 (SVM 37), deep network 39, nonlinear-dynamics features 11, DDA 0. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[8]](#ref-8). Known-item recall 1.0.
- M03 imagined-speech-eeg-cross-subject-calibration (published table, appended). Inclusion rule: per-subject only against held-out-subject testing, with or without calibration; the term count is an upper bound (it includes Cooney et al. 2020, whose inter-subject mode shares hyperparameters only). Ledger: slot-filled 1,526, pattern match 141 unique studies. Target time: held-out-subject term 23 of 60, none 37. Read: [[4]](#ref-4), [[3]](#ref-3); [[7]](#ref-7). Known-item recall 1.0.
- M12 imagined-speech-eeg-split-repetition-and-selection (published table, appended). Inclusion rule: cross-validation, named selection data, seeds or repeated runs, chance and AUC. Ledger: slot-filled 6,960, pattern match 167 unique studies. Target time: cross-validation 45 of 60, chance 37, seeds or repeated runs 21, validation set or nested selection 16, AUC 2. Read: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6). Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-with-delay-differential-analysis.bib](decoding-imagined-speech-with-delay-differential-analysis.bib).

1. <a id="ref-1"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Target. [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
2. <a id="ref-2"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Prior; same group; DDA on TMS-EEG during phoneme listening; cited by the target. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
3. <a id="ref-3"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark on UNL-CONICET, Kara One and five other datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
4. <a id="ref-4"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; UNL-CONICET vowels, intra- and inter-subject CNN. [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
5. <a id="ref-5"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; UNL-CONICET, nested cross-validation within subjects. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
6. <a id="ref-6"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; Kara One, pooled shuffled split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
7. <a id="ref-7"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Later; cross-subject calibration on BCI Competition 2020 Track 3. [later] [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md) [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md)
8. <a id="ref-8"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Prior; same group; DDA on TMS-EEG with listened and repeated phonemes. [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md) [wiki: doi-10.1038-s41597-025-05187-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-025-05187-2/article.md)
9. <a id="ref-9"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Concurrent; same group. [concurrent] [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md) [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md)
