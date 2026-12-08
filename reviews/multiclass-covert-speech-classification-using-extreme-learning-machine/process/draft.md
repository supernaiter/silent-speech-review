# Multiclass covert speech classification using extreme learning machine

Dipti Pawar, Sudhir Dhage. *Biomedical Engineering Letters*, 10(2):217–226, 2020. [doi:10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x)

## Verdict

The paper [[1]](#ref-1) changes the classifier (M06) to a Gaussian kernel extreme learning machine (ELM) and the electrode set (M05) to anatomical channel sets; both are standard. ELM was in 2 of 23 prior covert-speech EEG decoders [[2]](#ref-2) [[3]](#ref-3), neither cited, and BA1 repeats the regions ranked highest in its own ref. 22 [[4]](#ref-4) (Appendix). Evaluation (M12) is behind the best comparable work [[5]](#ref-5): 5 of 23 priors, each read, bound or test chance (Appendix); the paper gives none for its own results. The 47.92% four-class mean rests on undescribed test folds and settings chosen by the best cross-validated accuracy (§3), the oracle selection that a later nested benchmark on four direction words separates from nested scores of 23.0% to 25.2% at 25.0% chance [[6]](#ref-6). The gamma-band claim has neither band-wise numbers nor an EMG control (§2, §4).

## Against the field, component by component

### M06 Decoder: Gaussian kernel ELM

**Usual approach:** Hand-crafted features with a non-ELM shallow classifier in 17 of 23 priors (1 unclassified; term search, Appendix), including the authors' own KNN paper [[7]](#ref-7). ELM is in 2: Min et al. ran ELM, two kernel ELM variants and an RBF-kernel SVM on imagined vowels [[2]](#ref-2), and Qureshi et al. found ELM ahead of SVMs, RF and KNNs in accuracy and computation time on five imagined words, 40.30% at best [[3]](#ref-3), as reported by Alsaleh [[8]](#ref-8). The paper's accuracy-and-efficiency claim (§5) repeats Qureshi's with four words.

**State of the art:** On four Spanish direction words (10 participants, 128 electrodes, 2.5 s imagery), Van Dyck and Van Hulle (2026) [later] ran seven decoders under subject-specific nested 5×5 cross-validation: 23.0% to 25.2% balanced accuracy at 25.0% chance, none above chance (Supplementary Table 4) [[6]](#ref-6). At the time, four covert phonemic structures reached 96.4% (10 participants, 64 channels) with one class per run [[4]](#ref-4), a block design the paper avoids (§2).

The authors report Gaussian-ELM above all comparators (Tukey, p < 0.05, §3): 47.92% against 39.42% for polynomial SVM and 38.31% for plain ELM on BA3 (Tables 1, 2). Without the RBF-kernel SVM of [[2]](#ref-2), the 8.50-point gain (21.6% relative) is not separated from the Gaussian kernel (inference). Language, trial length and montage differ [[6]](#ref-6), so this is no ranking. Verdict: standard.

### M05 Electrode set: language-area subsets

**Usual approach:** The recorded montage or a data-driven selection in 15 of 17 classified priors (6 unclassified; term search, Appendix). Two use language-area subsets: four channels in [[9]](#ref-9) and Wang et al.'s 15 Broca and Wernicke channels (target ref. 11), as reported by [[10]](#ref-10).

**State of the art:** Jahangiri and Sepulveda (2018), the paper's ref. 22, ranked features over all 64 channels and found prefrontal cortex, Wernicke's area, right IFG and Broca's area most significant [[4]](#ref-4): exactly BA1 (§2).

Table 1 gives 44.35% (BA1), 45.07% (BA2) and 47.92% (BA3), not significantly different (§3), and the authors call language regions "sufficient" (§5). BA3 is highest in all 6 subjects (Table 1), p = 0.031 by sign test (inference), so the subset costs accuracy. Verdict: standard.

### M12 Evaluation: folds, selection and chance

**Usual approach:** 13 of 16 classified priors mention chance (mention count, term search; 7 unclassified, Appendix); 5 of the 13, each read, bound or test their own accuracies, e.g. a binomial bound [[11]](#ref-11) and 95% chance limits per session and pooled [[5]](#ref-5). The paper quotes Sereshkeh's 57.8% and 39.1% thresholds (Introduction) and states none for itself (§3).

**State of the art:** Van Dyck and Van Hulle (2026) [later] tune inside each outer training fold, test with permutations, and report oracle beside nested selection [[6]](#ref-6).

Tenfold cross-validation is named only for tuning, and "the best average cross-validated accuracy" is kept (§3); the scoring folds, session use and per-subject training are not stated (§2, §3). Oracle selection lifts CTNet on four direction words from 25.2% to 29.2% [[6]](#ref-6), 4.0 points without real decoding (inference). Verdict: behind (5 read priors meet the condition); yardstick, the best comparable work [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Coached, rehearsed participants | Cued trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per subject; settings by CV accuracy | Per-subject calibration | – | standard |
| M04 Use-time action | Arrow-cued covert repetition, 10 s, offline | Cued imagined speech | – | standard |
| M05 Sensors | 64-ch EEG; language-area sets vs whole head | No anatomical subset: 15 of 23 (6 unclassified) | Data-driven ranking, 64 ch, four classes, 96.4% (2018) [[4]](#ref-4) | standard |
| M06 Processing and decoding | Gaussian kernel ELM, wavelet energy and entropy | Non-ELM shallow classifier: 17 of 23 (1 unclassified) | Four direction words, nested CV, 23.0-25.2%, chance 25.0% (2026) [[6]](#ref-6) | standard |
| M07 Lexicon and LM | None; four words | None | – | standard |
| M08 Output | One of four labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Undescribed folds; no own chance level | Chance term, mention count: 13 of 23 (7 unclassified) | Nested 5x5 CV, permutation tests (2026) [[6]](#ref-6) | behind |
| M13 Device and cost | Offline; calibration time | Offline | – | standard |

## Where the claims outrun the evidence

- With 50 trials per word, kappa equals (accuracy − 25)/75: 47.92% implies 30.6%, not 33.90% (Table 1), and all 18 Table 1 kappas exceed the implied value (inference).
- The Abstract's 85.57% is one subject's best class pair (Table 3); the authors note the article "is focused on multiclass classification" (§3).
- Gamma-band significance is called possibly new (§4) without band-wise accuracies, though ref. 22 placed the best features at 70–128 Hz and warned that EMG elicits 20–200 Hz oscillations [[4]](#ref-4); here ICA removes ocular components only (§2).
- The class is the on-screen arrow direction and the analysed part of the 15-s trial is not stated (§2), so arrow-evoked responses may drive it (inference).

## What the field needs next

- M12: nested selection, a held-out session and a permutation null for four direction words.
- M06: kernel ELM against an RBF-kernel SVM, both tuned inside training folds.
- M05: EMG during covert repetition; band-wise accuracy with EMG regressed out.
- M04: a cue-locked pre-imagery window as a control.

## Questions for the authors

- Which part of the 15-s trial was analysed, and were models per subject?
- Did folds mix sessions, and were scoring folds apart from those that chose L, σ, slack and degree?
- How was kappa computed; what were C, N_k and per-band accuracies?

## Appendix: literature search

Population for all three topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-09 (target 2020-03; [concurrent] 2019-09 to 2020-09). Prior studies 23: 16 from the published M12 study list (the 167-study term-search population and earlier entries), 6 further decoders cited by the target (refs. 8, 9, 10, 11, 17, 36; ref. 17 same group [[7]](#ref-7)) and Qureshi 2018 [[3]](#ref-3). [Concurrent] 9. Reviews, perception-only studies, MEG and intracranial recordings excluded; versions merged.

- M06 elm-classifier-imagined-speech-eeg (published table, entries appended). Inclusion rule: ELM or kernel ELM against other shallow classifiers and networks; ELM named only in related work does not count. Slot-filled 7,345; term search 167 unique studies. Prior designs: non-ELM shallow 17, ELM 2 (kernel ELM 1), CNN or recurrent 3, unclassified 1. Term search "extreme learning machine" over all folders: 103 folders, 6 in the prior population (one decoder study in 3 versions; related work or references in 3) and 3 [concurrent], each decided at the term. Read: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[6]](#ref-6). Known-item recall of the published table 0.4.
- M05 imagined-speech-eeg-a-priori-electrode-subset (published table, entries appended). Inclusion rule: recorded montage or data-driven selection against an a-priori anatomical subset. Slot-filled 7,329; term search 167 unique studies. Prior designs: no anatomical subset 15, a-priori subset 2, unclassified 6. Read: [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4).
- M12 imagined-speech-eeg-chance-reference (published table, entries appended). Inclusion rule: chance reference on the study's own accuracies and separation of selection and test data; a chance term in related work is a mention. Slot-filled 6,960; term search 167 unique studies. Prior designs: chance term 13 (mention count), none 3, unclassified 7; bound or test on own accuracies 5 of the 13 (read). Read: [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5), [[6]](#ref-6). Known-item recall of the published table 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [multiclass-covert-speech-classification-using-extreme-learning-machine.bib](multiclass-covert-speech-classification-using-extreme-learning-machine.bib).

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
