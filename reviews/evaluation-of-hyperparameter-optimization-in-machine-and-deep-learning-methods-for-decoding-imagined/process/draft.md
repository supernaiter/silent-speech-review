# Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG

Ciaran Cooney, Attila Korik, Raffaella Folli, Damien Coyle. Sensors 20(16):4629, 2020 (first public August 2020). [doi:10.3390/s20164629](https://doi.org/10.3390/s20164629)

## Verdict

On the six imagined UNL-CONICET words, the paper's best mean of 24.90% (chance 16.67%) [[1]](#ref-1) was the best six-class result at publication, ahead of the 18.58% random forest of the dataset paper [[2]](#ref-2); its five-vowel 30.25% (chance 20%) was below the same group's earlier within-subject CNN on the same vowels, 32.75% (35.68% with transfer) [[3]](#ref-3). Today per-subject 5-fold cross-validation reports 45.00% on the six words [[4]](#ref-4), while a [later] nested benchmark on the same recordings puts within-word pairs at 48.0 to 50.1% for seven decoders (chance 50%) [[5]](#ref-5). The decoders (M06) are ahead on words by result: the CNNs beat baselines on the same folds by 3.94 to 6.54 points, beyond the subject spread of Table 3. The nested protocol (M12) is standard: Yoshimura et al. had already used nested selection for imagined-speech EEG [[6]](#ref-6), and the authors credit nested selection in EEG deep learning to earlier work (Sec. 1). The "inter-subject" hyperparameter mode holds out no participant (Sec. 2.3), and the Discussion omits the group's own 2019 vowel figure.

## Against the field, component by component

### M06 Processing and decoding: three EEG CNNs against feature baselines

**Usual approach:** Of 20 classified earlier imagined-speech EEG decoders, 12 use a shallow classifier and 8 a deep network (Appendix). On these recordings the baseline was wavelet features with an SVM or random forest [[2]](#ref-2); the paper keeps it, adds FBCSP with regularized LDA, and runs shallow and deep ConvNets and EEGNet unchanged (Sec. 2.2).

**State of the art:** For six words, 45.00% with deep metric learning under per-subject 5-fold cross-validation (2021) [[4]](#ref-4); [concurrent] Siamese work reached 31.40% [[7]](#ref-7). For five vowels, 65.62% on random 70/30 splits per subject (2021) [[8]](#ref-8). Under nested cross-validation within-word pairs fall to chance [[5]](#ref-5).

The gain is label-matched: all classifiers share trials and folds, and EEGNet's 24.90% stands against 18.72% (random forest) and 21.03% (regularized LDA) in Table 3, inter-subject mode, where subject standard deviations run from 0.93 to 3.16 points. The CNNs do not differ from each other (Sec. 3.5): the credit goes to CNNs as a class. On vowels the paper trails its own lineage: the 2019 within-subject CNN on the same participants reported 32.75% [[3]](#ref-3), while the Discussion compares vowels only with three-class and binary tasks elsewhere. Verdict: ahead (result, six words).

### M12 Evaluation: nested selection for every classifier

**Usual approach:** Of 20 classified earlier decoders, 16 cross-validate, 7 name selection data apart from test data, 4 report a hyperparameter search and 1 nests the selection (Appendix). Saha et al. grid-searched on a development split [[9]](#ref-9); the group's 2019 CNN picked its model on a validation split with fixed learning rate [[3]](#ref-3). The paper nests four inner folds in four outer folds for all six classifiers, 128 settings per CNN (Sec. 2.3).

**State of the art:** Van Dyck and Van Hulle (2026) [later] run subject-specific nested 5 x 5 cross-validation over these and other recordings and show that choosing configurations across outer folds "introduces model-selection leakage" [[5]](#ref-5).

Nesting was rare in imagined-speech EEG (Appendix), but Yoshimura et al. had used it [[6]](#ref-6) and the authors cite earlier nested selection in EEG deep learning (Sec. 1). It removes selection on test folds, yet the same recordings give 24.90% six-way here and chance-level word pairs under the later nesting; undescribed fold assignment (Sec. 2.3) letting adjacent trials straddle training and test folds would explain the gap<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of prompted words and vowels, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Grid search per participant or shared; training within each participant | Within-subject training | – | standard |
| M04 Use-time action | Cued imagined speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | Six-channel scalp EEG, 2 to 40 Hz, 128 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Shallow and deep ConvNets and EEGNet; wavelet-SVM, random forest and FBCSP-rLDA baselines | Of 20 prior, shallow classifier on hand-crafted features (12) | Six words: 45.00% [[4]](#ref-4) [later]; nested pairs at chance [[5]](#ref-5) [later] | ahead |
| M07 Lexicon and LM | None (closed sets) | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | Nested 4 x 4 cross-validation for all classifiers; no seeds, no held-out participant | Of 20 prior, k-fold or leave-one-out cross-validation (16) | Nested 5 x 5 on the same recordings: within-word pairs 50.1% (chance 50%) [[5]](#ref-5) [later] | standard |
| M13 Device and cost | Offline; training time discussed, no runtime | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The abstract's 24.97% and 30.00% match no model or mode in Tables 3 and 4; the Discussion gives 24.90% a standard deviation of 1.27, Table 3 gives 0.93 (inter) and 1.75 (intra).
- The original-paper figures (18.26% and 18.58% for words) are cited to reference 60, the batch-normalization paper; the dataset paper is reference 56 (Sec. 3.5).
- "Inter-subject" selection pools validation accuracy across participants, then trains and tests within each (Sec. 2.3); the null difference between modes (Sec. 3.5) shows shared settings suffice, not transfer to a new person.
- "HP optimization is more important for CNNs" (Sec. 4) rests on unequal grids: 128 settings per CNN against 64 per benchmark<!--calc-->.
- Blink rejection uses a template from subject one; whether it preceded fold assignment is not stated (Sec. 2.1).
- The authors concede at most 40 imagined trials per class, six electrodes and a training-test accuracy gap (Sec. 4).

## What the field needs next

- M12: rerun the nesting with block-wise against shuffled folds and a label-permutation null, reporting within-word pair balanced accuracy as in [[5]](#ref-5).
- M03: test the shared settings on a participant left out of selection and training.
- M06: the 2019 vowel CNN [[3]](#ref-3) and the three ConvNets on identical nested folds.

## Questions for the authors

- Were trials assigned to folds shuffled, stratified or in recording order?
- Which model and mode give the abstract's 24.97% and 30.00%?
- Was ICA template matching done on all trials before cross-validation?
- How many training runs or seeds stand behind each CNN accuracy?

## Appendix: literature search

Shared setting: scalp-EEG decoders of imagined, covert or inner speech into a closed set, first public before 2020-02 (target first public 2020-08-17; [concurrent] 2020-02 to 2021-02). 32 prior unique studies: the 19 dated before 2020-02 in the topic table entry for an earlier target, the group's 2019 SMC vowel CNN (target ref. 41) and 12 decoders cited by the target that the collection lacks (among them the dataset paper, Zhao and Rudzicz 2015, DaSalla 2009, Chi 2011, and the group's 2018 and 2019 Graz papers), which are unclassified. 20 are classified. Excluded: subject identification, speech-versus-idle detection, MEG and intracranial studies cited by the target; versions merged by title. Counts are keyword matches over the main text with reference lists removed (one mention; upper bounds; categories overlap). [concurrent]: 13 decoders, among them the Siamese six-word study [[7]](#ref-7).

- M06 unl-conicet-imagined-speech-classification. Inclusion rule: decoders evaluated on the UNL-CONICET recordings with multi-class accuracy per class set; binary word pairs, pairwise balanced accuracy and 11-target pooling are kept apart. Counts: slot-filled 7,345, keyword matches 8 unique studies, plus 54 texts that name the dataset; after decisions, 3 prior decoders on the dataset (the dataset paper and the group's two 2019 papers, none in the collection), 2 [concurrent], the rest later, reviews or other datasets. Known-item recall 1.0 (8 of 8). Shared setting: shallow classifier 12 of 20, deep network 8 of 20. Read: [[2]](#ref-2) (as quoted by the target), [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5).
- M12 imagined-speech-eeg-split-repetition-and-selection (topic table, appended). Inclusion rule: nested selection, selection data named apart from test data, hyperparameter search, cross-validation and a held-out-subject term. Counts: slot-filled 6,960, keyword matches 167 unique studies. Target time: cross-validation 16 of 20, held-out-subject term 10, selection data 7, hyperparameter search 4, nested selection 1. Read: [[6]](#ref-6), [[9]](#ref-9), [[3]](#ref-3), [[5]](#ref-5). Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined.bib](evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined.bib).

1. <a id="ref-1"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Target. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
2. <a id="ref-2"></a>Pressel Coretto, G. A., Gareis, I. E., Rufiner, H. L. “Open access database of EEG signals recorded during imagined speech.” *12th International Symposium on Medical Information Processing and Analysis (Proc. SPIE 10160)*, 2017, 1016002. doi:[10.1117/12.2255697](https://doi.org/10.1117/12.2255697). Prior; the UNL-CONICET dataset and its wavelet-feature SVM and random-forest baselines; cited by the target (ref. 56).
3. <a id="ref-3"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 1311–1316. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246). Prior; same group; CNN on the five UNL-CONICET vowels, within-subject 5-fold CV; cited by the target (ref. 41) only as transfer-learning work.
4. <a id="ref-4"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363–1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Later; six UNL-CONICET words, per-subject 5-fold CV. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark on UNL-CONICET, Kara One and five other datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; nested cross-validation for hyperparameters in covert-vowel EEG decoding; cited by the target (ref. 22). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
7. <a id="ref-7"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2979–2984. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Concurrent; six UNL-CONICET words, per-subject 5-fold CV. [concurrent] [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; UNL-CONICET vowels, intra- and inter-subject CNN. [later] [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
9. <a id="ref-9"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; Kara One, pooled shuffled split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
