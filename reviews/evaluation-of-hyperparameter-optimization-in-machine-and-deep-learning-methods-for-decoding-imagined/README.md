# Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG

Ciaran Cooney, Attila Korik, Raffaella Folli, Damien Coyle. Sensors 20(16):4629, 2020 (first public August 2020). [doi:10.3390/s20164629](https://doi.org/10.3390/s20164629)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery of prompted words and vowels, no user training | Cued imagery |  | ● Standard (Source dataset protocol; user training not studied, as the authors note.) |
| M02 Teacher signal | Class labels from the prompts | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Grid search per participant or shared; training within each participant | Within-subject training |  | ● Standard (The shared mode pools validation accuracy across participants; no participant is held out (Sec. 2.3).) |
| M04 Use-time act | Cued imagined speech, offline | Cued imagined speech |  | ● Standard (Segmented 4 s trials.) |
| M05 Sensing | Six-channel scalp EEG, 2 to 40 Hz, 128 Hz | Scalp EEG |  | ● Standard (Input normalization not stated; the authors concede low spatial resolution.) |
| M06 Decoding | Shallow and deep ConvNets and EEGNet; wavelet-SVM, random forest and FBCSP-rLDA baselines | Of 20 prior, shallow classifier on hand-crafted features | 12 of 20 | ● Standard (Unchanged published CNNs; lead over baselines comes with larger grids and single-setting selection.) |
| M07 Runtime aids | None (closed sets) | No lexicon |  | ● Standard (Separate six-word and five-vowel classifiers.) |
| M08 Output | One class label per trial | Class label |  | ● Standard (Accuracy only.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt identity | Prompt identity as reference |  | ● Standard (Imagined trials only; overt trials of the source dataset unused.) |
| M12 Evaluation | 4 x 4 cross-validation with one setting chosen across all outer folds; no seeds, no held-out participant | Of 20 prior, k-fold or leave-one-out cross-validation | 16 of 20 | ● Standard (Called nested, but selection pools all outer folds (Algorithm 1); proper nesting in 1 of 20 prior.) |
| M13 Hardware & limits | Offline; training time discussed, no runtime | Offline analysis |  | ● Standard (The authors flag training cost for real-time use.) |

</details>

## Verdict

On the six imagined UNL-CONICET words, the paper's best mean of 24.90% (chance 16.67%) [[1]](#ref-1) was above the dataset paper's 18.58% [[2]](#ref-2) but below the 33.63% that a 2024 systematic review lists for Biswas and Sinha 2018 (six classes, subject-dependent K-fold) [[3]](#ref-3), [[4]](#ref-4); today within-subject cross-validation reports 45.00% [[5]](#ref-5), per-subject nested cross-validation 25.1% [[6]](#ref-6), and a [later] nested benchmark puts within-word pairs at 48.0 to 50.1% (chance 50%) [[7]](#ref-7). The paper's "nested" cross-validation picks one setting from inner-fold scores pooled over all outer folds (Sec. 2.3, Algorithm 1), so each test fold helps choose the model scored on it; [[7]](#ref-7) names this oracle selection, shows it leaks, and finds that it favours compact neural networks. Evaluation (M12) is standard in form but leaky, which weakens the 24.90% and the claim that CNNs beat the baselines; the decoders (M06) are standard, unchanged CNNs the group had already applied here [[8]](#ref-8).

## Against the field, component by component

### M06 Processing and decoding: three EEG CNNs against feature baselines

**Usual approach:** Of 20 classified earlier imagined-speech EEG decoders, 12 use a shallow classifier and 8 a deep network (Appendix). On these recordings wavelet features with an SVM or random forest [[2]](#ref-2), [[4]](#ref-4) and the group's vowel CNN [[8]](#ref-8) came first; the paper runs shallow and deep ConvNets and EEGNet unchanged (Sec. 2.2).

**State of the art:** For six words within subjects, 45.00% with deep metric learning under 5-fold cross-validation (2021) [[5]](#ref-5); subject-independent reports of 60.42% and 72.36% use a different condition [[3]](#ref-3). For five vowels, 65.62% on random 70/30 splits (2021) [[9]](#ref-9). Under per-subject nesting, 25.1% on the six words [[6]](#ref-6).

All classifiers share trials and folds. In the same mode the CNNs lead the best baseline, regularized LDA, by 3.32 to 4.11 points on words (Table 3)<!--calc-->, and the authors' Tukey tests over 15 subjects give p < 1 × 10–6 (Sec. 3.5); the 3.94 to 6.54 range is their own (Sec. 4). But the setting is chosen across all outer folds for every classifier, and the CNNs search 128 settings against 64 per baseline<!--calc-->; under the same selection [[7]](#ref-7) finds compact networks gain most and lose their edge under proper nesting, so the lead may be partly selection. On vowels the group's 2019 CNN reported 32.75% under 5-fold cross-validation with validation-split selection [[8]](#ref-8), a different protocol from the paper's 30.25%. Verdict: standard.

### M12 Evaluation: one setting chosen across all outer folds

**Usual approach:** Of 20 classified earlier decoders, 16 cross-validate, 7 name selection data apart from test data, 4 report a hyperparameter search and 1 nests the selection (Appendix); Saha et al. grid-searched on a development split [[10]](#ref-10) and Yoshimura et al. nested it [[11]](#ref-11). The paper calls its procedure nested cross-validation (Sec. 1) but averages inner-fold accuracy over all outer folds and fixes one setting per classifier (Sec. 2.3, Algorithm 1); in inter-subject mode the pool also spans all participants.

**State of the art:** Van Dyck and Van Hulle (2026) [later] select inside each outer fold of a 5 x 5 scheme and report that choosing "by averaging inner cross-validation scores across outer folds" leaks; on these six words it adds 5.2 points of pairwise balanced accuracy over proper nesting (Table 2) [[7]](#ref-7).

Each outer test fold lies in the inner data of the other three, so selection sees test trials<!--calc-->; fold assignment is a further open point (Sec. 2.3). The authors cite earlier nested selection in EEG deep learning (Sec. 1). Verdict: standard, with the leak named.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of prompted words and vowels, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Grid search per participant or shared; training within each participant | Within-subject training | – | standard |
| M04 Use-time action | Cued imagined speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | Six-channel scalp EEG, 2 to 40 Hz, 128 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Shallow and deep ConvNets and EEGNet; wavelet-SVM, random forest and FBCSP-rLDA baselines | Of 20 prior, shallow classifier on hand-crafted features (12) | Six words within subjects: 45.00% [[5]](#ref-5) [later]; per-subject nested: 25.1% [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None (closed sets) | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | 4 x 4 cross-validation with one setting chosen across all outer folds; no seeds, no held-out participant | Of 20 prior, k-fold or leave-one-out cross-validation (16) | Per-outer-fold nesting on the same recordings: within-word pairs 50.1% (chance 50%) [[7]](#ref-7) [later] | standard |
| M13 Device and cost | Offline; training time discussed, no runtime | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The selection leak is presented as nested cross-validation giving "a more reliable estimation of performance" (Sec. 2.3).
- The abstract's 24.97% and 30.00% match no cell of Tables 3 and 4; Sec. 3.5 gives 24.90% a standard deviation of 1.27 where Table 3 gives 0.93 and 1.75, and a vowel CNN low of 28.95% where no Table 4 CNN cell is below 29.06.
- The MIQL grid is 6, 8, 10, 12 (Sec. 2.3), yet selected values include 2 and 4 (Sec. 3.1).
- The dataset paper's figures are cited to reference 60 (batch normalization), not 56 (Sec. 3.5); Lee et al. quote it as 19.60%, not 18.58% [[5]](#ref-5).
- "HP optimization is of greater importance with regards to CNN approaches" (Sec. 4) rests on unequal grids and on the leaky selection.

## What the field needs next

- M12: per-outer-fold selection against this single-setting protocol on the same trials, with block-wise folds and a label-permutation null as in [[7]](#ref-7).
- M06: CNNs and FBCSP with equal search budgets under proper nesting.
- M03: shared settings tested on a participant left out of selection and training.

## Questions for the authors

- Was the setting chosen once across all outer folds or separately per outer fold?
- Were trials assigned to folds shuffled, stratified or in recording order?
- Which model and mode give the abstract's 24.97% and 30.00%?
- How do selected MIQL values 2 and 4 arise from the grid 6 to 12?

## Appendix: literature search

Shared setting: scalp-EEG decoders of imagined, covert or inner speech into a closed set, first public before 2020-02 (target first public 2020-08-17; [concurrent] 2020-02 to 2021-02). 34 prior unique studies: the 19 dated before 2020-02 in the topic table entry for an earlier target, the group's 2019 SMC vowel CNN (target ref. 41), 12 decoders cited by the target that the collection lacks (among them the dataset paper, Zhao and Rudzicz 2015, DaSalla 2009, Chi 2011, and the group's 2018 and 2019 Graz papers), and two UNL-CONICET decoders listed by [[3]](#ref-3) (Biswas and Sinha 2018, closed access; García-Salinas 2018, first three subjects only). 20 are classified; 14 are unclassified. Excluded: subject identification, speech-versus-idle detection, MEG and intracranial studies cited by the target; versions merged by title. Counts are keyword matches over the main text with reference lists removed (one mention; upper bounds; categories overlap). [concurrent]: 13 decoders, among them the Siamese six-word study at 31.40% [[12]](#ref-12).

- M06 unl-conicet-imagined-speech-classification. Inclusion rule: decoders evaluated on the UNL-CONICET recordings with multi-class accuracy per class set; binary word pairs, pairwise balanced accuracy and 11-target pooling are kept apart. Counts: slot-filled 7,345, keyword matches 8 unique studies, plus 54 texts that name the dataset; after decisions, 5 prior decoders on the dataset (the dataset paper, the group's two 2019 papers, Biswas and Sinha 2018, García-Salinas 2018; the last excluded from the six-word comparison as 3 of 15 participants), none in the collection, 2 [concurrent], the rest later, reviews or other datasets. Known-item recall 1.0 (8 of 8). Shared setting: shallow classifier 12 of 20, deep network 8 of 20. Read: [[2]](#ref-2) (as quoted by the target), [[8]](#ref-8), [[10]](#ref-10), [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7).
- M12 imagined-speech-eeg-split-repetition-and-selection (topic table, appended). Inclusion rule: nested selection, selection data named apart from test data, hyperparameter search, cross-validation and a held-out-subject term. Counts: slot-filled 6,960, keyword matches 167 unique studies. Target time: cross-validation 16 of 20, held-out-subject term 10, selection data 7, hyperparameter search 4, nested selection 1. Read: [[11]](#ref-11), [[10]](#ref-10), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Target. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
2. <a id="ref-2"></a>Pressel Coretto, G. A., Gareis, I. E., Rufiner, H. L. “Open access database of EEG signals recorded during imagined speech.” *12th International Symposium on Medical Information Processing and Analysis (Proc. SPIE 10160)*, 2017, 1016002. doi:[10.1117/12.2255697](https://doi.org/10.1117/12.2255697). Prior; the UNL-CONICET dataset and its wavelet-feature SVM and random-forest baselines; cited by the target (ref. 56).
3. <a id="ref-3"></a>Alzahrani, S., Banjar, H., Mirza, R. “Systematic Review of EEG-Based Imagined Speech Classification Methods.” *Sensors*, 2024, 24(24), 8168. doi:[10.3390/s24248168](https://doi.org/10.3390/s24248168). Later; systematic review with a table of UNL-CONICET six-class results. [later] [wiki: pmc-11679664-srcls](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-srcls/article.md) [wiki: pmc-11679664-eegrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-eegrev/article.md)
4. <a id="ref-4"></a>Biswas, S., Sinha, R. “Lateralization of Brain During EEG Based Covert Speech Classification.” *2018 15th IEEE India Council International Conference (INDICON)*, 2018, 1–5. doi:[10.1109/INDICON45594.2018.8986984](https://doi.org/10.1109/INDICON45594.2018.8986984). Prior; six UNL-CONICET words, SVM on wavelet energy features; result as listed by Alzahrani et al. 2024.
5. <a id="ref-5"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363–1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Later; six UNL-CONICET words, per-subject 5-fold CV. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
6. <a id="ref-6"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Later; six UNL-CONICET words, BiLSTM, per-subject nested cross-validation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark on UNL-CONICET, Kara One and five other datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 1311–1316. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246). Prior; same group; CNN on the five UNL-CONICET vowels, within-subject 5-fold CV; cited by the target (ref. 41) only as transfer-learning work.
9. <a id="ref-9"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Later; UNL-CONICET vowels, intra- and inter-subject CNN. [later] [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
10. <a id="ref-10"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; Kara One, pooled shuffled split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
11. <a id="ref-11"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; nested cross-validation for hyperparameters in covert-vowel EEG decoding; cited by the target (ref. 22). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
12. <a id="ref-12"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2979–2984. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Concurrent; six UNL-CONICET words, per-subject 5-fold CV. [concurrent] [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)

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
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
