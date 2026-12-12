# Multiclass covert speech classification using extreme learning machine

Dipti Pawar, Sudhir Dhage. *Biomedical Engineering Letters*, 10(2):217–226, 2020. [doi:10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Coached, rehearsed participants | Cued trials |  | ● Standard (Participants rehearsed before recording (§2).) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (Four word labels.) |
| M03 Train / calibrate | Per subject; settings by CV accuracy | Per-subject calibration |  | ● Standard (No scoring folds separate from tuning are described (§3); see M12.) |
| M04 Use-time act | Arrow-cued covert repetition, offline | Cued imagined speech |  | ● Standard (Class equals the on-screen arrow direction (§2).) |
| M05 Sensing | Language-area sets vs whole head | Recorded montage or data-driven selection |  | ● Standard (No anatomical subset in 15 of 23 priors, 6 unclassified (Appendix); BA1 equals the regions ranked highest in ref. 22; BA3 highest in all 6 subjects.) |
| M06 Decoding | Gaussian kernel ELM, wavelet features | Non-ELM shallow classifier |  | ● Standard (ELM in 2 of 23 priors (kernel ELM in 1), 1 unclassified (Appendix); no RBF-kernel SVM comparator (§3).) |
| M07 Runtime aids | None; four words | None |  | ● Standard (Maximum-output class.) |
| M08 Output | One of four labels | Class label |  | ● Standard (Binary pair results reported separately (Table 3).) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-defined labels | Cue-defined labels |  | ● Standard (The arrow shown defines the label.) |
| M12 Evaluation | No own chance level; settings by CV | Chance term (mention count) |  | ▼ Behind (Chance term in 13 of 23 priors, 7 unclassified; 5 of 23 read priors bound or test chance (Appendix); kappa values disagree with accuracies (inference).) |
| M13 Hardware & limits | Offline; calibration time | Offline |  | ● Standard (Speed claim matches Qureshi et al. 2018 (via Alsaleh 2019).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the classifier (M06) to a Gaussian kernel extreme learning machine (ELM) and the electrode set (M05) to anatomical subsets; both are standard. ELM was in 2 of 23 prior covert-speech EEG decoders, kernel ELM in 1 [[2]](#ref-2) [[3]](#ref-3), neither cited, and BA1 repeats the regions ranked highest in its own ref. 22 [[4]](#ref-4). Evaluation (M12) is behind the best comparable work [[5]](#ref-5): 5 of 23 priors, each read, bound or test chance (Appendix); the paper states none for its own results. The 47.92% four-class mean rests on settings chosen by the best cross-validated accuracy, on the same folds as far as §3 states; nested evaluation on four direction words gives 23.0% to 25.2% at 25.0% chance [[6]](#ref-6).

## Against the field, component by component

### M06 Decoder: Gaussian kernel ELM

**Usual approach:** Hand-crafted features with a non-ELM shallow classifier in 17 of 23 priors (1 unclassified; term search, Appendix), the authors' own KNN paper among them [[7]](#ref-7). ELM is in 2 of 23: Min et al. ran ELM, two kernel ELM variants and an RBF-kernel SVM on imagined vowels [[2]](#ref-2), and Qureshi et al. found a sigmoid ELM ahead of SVMs, RF and KNNs in accuracy and time on five imagined words including left and right, 40.30% at best [[3]](#ref-3), as reported by Alsaleh [[8]](#ref-8). The authors call their result consistent with earlier EEG ELM work (§4) but cite neither covert-speech precedent.

**State of the art:** On four Spanish direction words (10 participants; language and montage differ), Van Dyck and Van Hulle (2026) [later] ran seven decoders under subject-specific nested 5×5 cross-validation: 23.0% to 25.2% balanced accuracy at 25.0% chance, none above chance (Supplementary Table 4) [[6]](#ref-6).

The authors report Gaussian-ELM above all comparators (Tukey, §3): 47.92% against 39.42% for polynomial SVM and 38.31% for plain ELM on BA3 (Tables 1, 2). [[2]](#ref-2) ran the RBF-kernel SVM on vowel pairs, where it stayed near 50% chance and the ELM variants scored well above it; here it is missing, so the 8.50-point gain (21.6% relative) is not separated from the Gaussian kernel<!--calc-->. Verdict: standard.

### M05 Electrode set: language-area subsets

**Usual approach:** The recorded montage or a data-driven selection in 15 of 23 priors (6 unclassified; term search, Appendix). Two use language-area subsets: four channels in [[9]](#ref-9), and 15 Broca–Wernicke channels against 30 in Wang et al. (target ref. 11), with no accuracy effect of the montage, as reported by [[10]](#ref-10): the paper's conclusion (§5).

**State of the art:** Jahangiri and Sepulveda (prior, online 2018-12), the paper's ref. 22, ranked features over all 64 channels (four covert classes, one class per run, 96.4%) and found prefrontal cortex, Wernicke's area, right IFG and Broca's area most significant [[4]](#ref-4): exactly BA1 (§2).

Table 1 gives 44.35% (BA1), 45.07% (BA2) and 47.92% (BA3), not significantly different (§3); the authors concede a "marginal penalty" for dropping motor cortex (§4) and call language regions "sufficient" (§5). BA3 is highest in all 6 subjects (Table 1), p = 0.031 by sign test<!--calc-->, so the subset costs accuracy. Verdict: standard.

### M12 Evaluation: folds, selection and chance

**Usual approach:** 13 of 23 priors mention chance (mention count, term search; 7 unclassified, Appendix); 5 of 23, each read, bound or test their own accuracies, e.g. a binomial bound [[11]](#ref-11) and 95% chance limits per session and pooled [[5]](#ref-5). The paper quotes Sereshkeh's 57.8% and 39.1% thresholds (Introduction) and states none for itself (§3).

**State of the art:** Van Dyck and Van Hulle (2026) [later] tune inside training folds and test with permutations [[6]](#ref-6).

On the §3 wording, reported accuracies are the best tenfold cross-validated accuracy over each grid, so selection and scoring share folds<!--calc-->; fold construction and session use are not stated (§2, §3). On four direction words, per-subject oracle selection moves seven decoders by −1.0 to +4.0 points over nested selection [[6]](#ref-6); with one setting per algorithm (§3), selection cannot alone account for 47.92%<!--calc-->. Verdict: behind (5 read priors state a chance reference on their own accuracies; the paper does not); yardstick, the best comparable work [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Coached, rehearsed participants | Cued trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per subject; settings by CV accuracy | Per-subject calibration | – | standard |
| M04 Use-time action | Arrow-cued covert repetition, offline | Cued imagined speech | – | standard |
| M05 Sensors | Language-area sets vs whole head | Recorded montage or data-driven selection | Ranking over 64 ch, one class per run, 96.4% (prior, 2018-12) [[4]](#ref-4) | standard |
| M06 Processing and decoding | Gaussian kernel ELM, wavelet features | Non-ELM shallow classifier | Four direction words, nested CV, 23.0-25.2% balanced accuracy, none above 25.0% chance (2026) [[6]](#ref-6) | standard |
| M07 Lexicon and LM | None; four words | None | – | standard |
| M08 Output | One of four labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | No own chance level; settings by CV | Chance term (mention count) | Nested 5x5 CV, permutation tests (2026) [[6]](#ref-6) | behind |
| M13 Device and cost | Offline; calibration time | Offline | – | standard |

## Where the claims outrun the evidence

- With 50 trials per word, kappa equals (accuracy − 25)/75: 47.92% implies 30.6%, not 33.90% (Table 1), and all 18 Table 1 kappas exceed the implied value<!--calc-->.
- Both Abstract maxima are single subjects: 49.77% (S4, Table 1) and 85.57%, one subject's best class pair (Table 3); the authors note the article "is focused on multiclass classification" (§3).
- Gamma-band significance is called possibly new (§4) without band-wise accuracies, but ref. 22 placed the best features at 70–128 Hz and warned that EMG elicits 20–200 Hz oscillations [[4]](#ref-4); here ICA removes ocular components only (§2).
- The class is the arrow shown and the analysed part of the 15-s trial is unstated (§2), so arrow-evoked responses may drive it<!--calc-->.

## What the field needs next

- M12: nested selection, a held-out session and a permutation null for four direction words.
- M06: kernel ELM against an RBF-kernel SVM, both tuned inside training folds.
- M05: EMG during covert repetition; band-wise accuracy without EMG.

## Questions for the authors

- Which part of the 15-s trial was analysed, and were models per subject?
- Did folds mix sessions, and were scoring folds apart from those that chose L, σ, slack and degree?
- How was kappa computed; what were C, N_k and band-wise accuracies?

## Appendix: literature search

Population for all three topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-09 (target 2020-03; [concurrent] 2019-09 to 2020-09). Prior studies 23: 16 from the published M12 study list (the 167-study term-search population and earlier entries), 6 further decoders cited by the target (refs. 8, 9, 10, 11, 17, 36; ref. 17 same group [[7]](#ref-7)) and Qureshi 2018 [[3]](#ref-3). [Concurrent] 9. Reviews, perception-only studies, MEG and intracranial recordings excluded; versions merged.

- M06 elm-classifier-imagined-speech-eeg Inclusion rule: ELM or kernel ELM against other shallow classifiers and networks; ELM named only in related work does not count. Slot-filled 7,345; term search 167 unique studies. Prior designs: non-ELM shallow 17, ELM 2 (kernel ELM 1), CNN or recurrent 3, unclassified 1. Term search "extreme learning machine" over all records: 103 records, 6 in the prior population (one decoder study in 3 versions; related work or references in 3) and 3 [concurrent]. Read: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[6]](#ref-6). Known-item recall of the published table 0.4.
- M05 imagined-speech-eeg-a-priori-electrode-subset Inclusion rule: recorded montage or data-driven selection against an a-priori anatomical subset. Slot-filled 7,329; term search 167 unique studies. Prior designs: no anatomical subset 15, a-priori subset 2, unclassified 6. Read: [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4).
- M12 imagined-speech-eeg-chance-reference Inclusion rule: chance reference on the study's own accuracies and separation of selection and test data; a chance term in related work is a mention. Slot-filled 6,960; term search 167 unique studies. Prior designs: chance term 13 (mention count), none 3, unclassified 7; bound or test on own accuracies 5 of 23 (Suppes 1997, Deng 2010, Yoshimura 2016, Nguyen 2017, Sereshkeh 2018; read). Read: [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5), [[6]](#ref-6). Known-item recall of the published table 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Target. [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md) [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md)
2. <a id="ref-2"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; ELM and two kernel ELM variants against an RBF-kernel SVM and LDA on imagined vowels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
3. <a id="ref-3"></a>Qureshi, M. N. I., Min, B., Park, H., Cho, D., Choi, W., Lee, B. “Multiclass Classification of Word Imagination Speech With Hybrid Connectivity Features.” *IEEE Transactions on Biomedical Engineering*, 2018, 65(10), 2168–2177. doi:[10.1109/TBME.2017.2786251](https://doi.org/10.1109/TBME.2017.2786251). Prior; five imagined words, ELM against SVMs, RF and KNNs (as reported in Alsaleh 2019).
4. <a id="ref-4"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; four covert phonemic structures, 64-channel EEG, one class per run; target ref. 22. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; reproduces the 2017 covert yes/no/rest EEG study (target ref. 12) with per-session and combined chance bounds. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark over nine imagined-speech EEG datasets including Thinking Out Loud. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
7. <a id="ref-7"></a>Pawar, D., Dhage, S. N. “Recognition of unvoiced human utterances using brain-computer interface.” *Fourth International Conference on Image Information Processing (ICIIP)*, 2017, 1–4. doi:[10.1109/ICIIP.2017.8313744](https://doi.org/10.1109/ICIIP.2017.8313744). Prior, same group; KNN classifier according to the target (ref. 17).
8. <a id="ref-8"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; imagined-speech EEG decoders; reports Qureshi et al. 2018. [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
9. <a id="ref-9"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; four channels chosen near the Geschwind-Wernicke areas. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
10. <a id="ref-10"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; accuracies above chance; reports the Wang et al. 2013 montages. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
11. <a id="ref-11"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound from the trial count. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)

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
- [`components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv`](../../components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv): M05 topic "imagined-speech-eeg-a-priori-electrode-subset", every candidate paper with its decision (7329 slot-filled, 167 pattern match, usual design in 31, 3 read in full)
- [`components/M06/elm-classifier-imagined-speech-eeg.csv`](../../components/M06/elm-classifier-imagined-speech-eeg.csv): M06 topic "elm-classifier-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 4, 5 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
