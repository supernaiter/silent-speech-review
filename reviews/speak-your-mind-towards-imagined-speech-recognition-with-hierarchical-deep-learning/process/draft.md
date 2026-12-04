# SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning

Pramit Saha, Muhammad Abdul-Mageed, Sidney Fels. Interspeech 2019 (first public April 2019). [arXiv:1904.05746](https://arxiv.org/abs/1904.05746) · [doi:10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041)

## Verdict

The paper changes M06: a channel covariance input, six binary phonological classifiers, and an 11-way token classifier over their stacked bottlenecks [[1]](#ref-1). The phonological intermediate departs from every classified prior decoder (Appendix), but it is shown on one shuffled split and one held-out subject, so it is standard; the covariance input is standard because earlier imagined-speech EEG decoders built features on channel covariance [[2]](#ref-2), [[3]](#ref-3). Evaluation (M12) is behind the best comparable work [[4]](#ref-4): the binary tasks are unbalanced [[5]](#ref-5), yet the held-out-subject and token accuracies carry no chance or majority reference. The abstract's "subject-independent classification of 11 speech tokens" does not hold: 53.36% comes from a shuffled trial split pooled over 14 participants (§3.2), and no leave-one-subject-out token mean is reported; under that protocol later work reaches 35.82% [[6]](#ref-6).

## Against the field, component by component

### M06 Processing: phonological intermediate and covariance input

**Usual approach:** Prior decoders classify the prompted classes directly from per-channel features: 12 of 12 classified prior studies carry no phonological-category term and no deep-network term (pattern match, 13 unique studies, Appendix). On KARA ONE the five binary phonological tasks were the benchmark [[7]](#ref-7), [[8]](#ref-8), with no second stage using the predicted categories. The paper adds that stage.

**State of the art:** Under leave-one-subject-out testing with 14 subjects, Sharon and Murthy (2020) [later] report 75.64, 76.5, 89.39, 82.58 and 80.30% for bilabial, nasal, C/V, /uw/ and /iy/, against the target's 75.55, 73.45, 85.23, 81.99 and 73.30% (Table 4), and 35.82% for all 11 prompts [[6]](#ref-6). The target trails on all five by 0.09 to 7.0 points (inference).

The token gain credited to phonology (28.08% to 53.36%, Table 5) has two confounds. The six labels are fixed functions of the prompt; without a control using six non-phonological partitions, the "brain imagery footprint" (§4) is not separated from output-code decomposition. And the token input stacks six supervised encoders (6×256, §2.3) against one for direct covariance data, with no statement that token test trials were kept out of their training (§3.2). The covariance "novel method" (§4) follows Nguyen et al. and Mohanchandra and Saha, whom the target cites for another purpose (Appendix); the same group's AAAI-19 abstract with the covariance and autoencoder hierarchy [[9]](#ref-9) is [concurrent]. Verdict: standard.

### M12 Evaluation: partition and chance reference

**Usual approach:** 11 of 12 classified prior studies reference accuracy to chance (pattern match, Appendix); Deng et al. derive a binomial bound with n = 300, p = 1/3 [[4]](#ref-4), and Nguyen et al. and Yoshimura et al. test against chance [[2]](#ref-2), [[10]](#ref-10). Within-subject trial splits are the usual partition (9 of 12).

**State of the art:** Carvalho et al. (2024) [later] report KARA ONE binary tasks as AUC because "most of which are unbalanced", find subject-independent leave-one-out not significantly above chance, and reach median AUC 0.81 to 0.87 only subject-dependently [[5]](#ref-5).

The authors credit Kappa on the shuffled split as "beyond mere chance" (§3.4, Table 3); Table 4, which carries the subject-independent claim, has no such reference. With labels over the 11 prompts of §3.1, a constant majority guess scores about 64% on bilabial, nasal and /iy/ and 82% on C/V and /uw/ (inference); the LOSO 81.99% on /uw/ sits at that floor (inference). Three read priors state a chance reference [[4]](#ref-4), [[10]](#ref-10), [[2]](#ref-2); yardstick: best comparable work. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KARA ONE cued imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Six binary phonological labels from the prompt (KARA ONE tasks plus voiced) | Class or category labels | – | standard |
| M03 Training and adaptation | Development-set grid search on a pooled split | Per-subject or pooled supervised training | – | standard |
| M04 Use-time action | Cued single-trial imagined-speech epochs, offline | Cued imagined speech | – | standard |
| M05 Sensors | KARA ONE 64-channel scalp EEG; 61×61 covariance | Scalp EEG | – | standard |
| M06 Processing and decoding | Channel covariance → CNN+TCNN → autoencoder → XGBoost per phonological task; stacked bottlenecks → token classifier | Direct classification, no phonological intermediate; 12 classified of 13 prior (pattern match 12) | KARA ONE LOSO, 14 subjects: 11 prompts 35.82% [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None (closed 11-token set) | No lexicon | – | standard |
| M08 Output | Class labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | KARA ONE prompt labels | Prompt identity as reference | – | standard |
| M12 Evaluation | Pooled shuffled split for headline; LOSO for five binary tasks; Kappa only on the shuffled split | Accuracy referenced to chance; 12 classified of 13 prior (pattern match 11) | KARA ONE binary tasks as AUC; subject-independent not above chance [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- The only held-out-subject token evidence is one sample confusion matrix (§3.5, Fig. 4): 73 of 132 correct against 20 of 132 for direct covariance input, one subject (inference).
- §3.4 calls 78.32% and 56.66% the maximum and minimum "above-chance accuracy"; both are Kappa values (Table 3).
- The gains of 18.91 to 67.15 points over Zhao and Rudzicz (§3.4) set 14 subjects against a baseline Sharon and Murthy list at 8 [[6]](#ref-6); the C/V baseline of 18.08% lies below any majority floor (inference).
- Numbers do not reconcile: 83.42% six-task mean (Abstract) against 84.27% over five tasks (Table 2); 11 presentations (§3.1), 1913 signals (§3.2), 12 trials per token and "pit" for "pot" in Fig. 4; 64 channels (§2.1) against 61×61 (§3.2).
- "Repeated runs" are mentioned (§3.4), but no run count or spread.

## What the field needs next

- M06: rerun phase two with six random binary partitions of the 11 tokens; only a gap over that control supports an articulatory footprint.
- M12: report all tasks under 14-fold leave-one-subject-out with spread over subjects, AUC or balanced accuracy and per-task majority baselines, with token test trials kept out of every phase-one encoder.

## Questions for the authors

- What is the class balance and majority accuracy of each binary task?
- Were the phase-one networks trained on a split excluding the token test trials?
- What is the mean leave-one-subject-out token accuracy over 14 subjects, with and without the phonological stage?
- Which channels are dropped for 61×61, and how do 1913 signals arise?

## Appendix: literature search

Shared setting for M06 and M12: electrophysiological imagined, covert or inner speech decoders (population of the M12 partition topic below), first public before 2018-10 (target first public 2019-04; [concurrent] 2018-10 to 2019-10). 13 prior unique studies, 12 classified by body-text pattern, 1 unclassified (Torres-Garcia 2012); 2 date unresolved (Jahangiri and Sepulveda 2018; Rezazadeh Sereshkeh 2018 thesis); [concurrent] include Dash et al. 2018-12 and the same group's AAAI-19 abstract.

- M06 articulatory-intermediate. Inclusion rule: published rule (explicit articulatory or phonological intermediate decoded from non-acoustic signals, then converted in a next stage); for the design count, a phonological-category term in a prior study of the shared setting. Ledger: slot-filled 7,345, pattern match 12 unique studies; published usual design 2 of 4 confirmed. Target time: phonological-category term 0 of 12; direct classification 12 of 12 (pattern match). Read: Sharon and Murthy 2020 [[6]](#ref-6). Known-item recall 1.0.
- M06 covariance-tangent-space-features-imagined-speech-eeg. Inclusion rule: a per-trial channel covariance matrix used as the input or basis of features; covariance inside LDA or CSP excluded. Ledger: slot-filled 7,345, pattern match 167 unique studies; published usual design 6 of 7. Target time: channel covariance features 2 of 12 (read: [[2]](#ref-2), [[3]](#ref-3)); per-channel features 10 of 12. Known-item recall 0.25.
- M12 imagined-speech-neural-test-partition-and-artifact-controls. Inclusion rule: how test data are separated from training data. Ledger: slot-filled 6,960, pattern match 309 unique studies; published usual design 14 of 16. Target time: trial-level split or cross-validation term 9 of 12, held-out-subject term 5 of 12 (pattern match, upper bounds). Read: [[6]](#ref-6). Known-item recall 1.0.
- M12 imagined-speech-eeg-chance-reference. Inclusion rule: whether accuracy is referenced against chance (stated level, above-chance test or permutation null); a term in related work counts. Ledger: slot-filled 6,960, pattern match 167 unique studies; published usual design 95 of 167 (no chance term, all years). Target time: chance term 11 of 12, Kappa 1 of 12. Read: [[4]](#ref-4), [[10]](#ref-10), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning.bib](speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning.bib).

1. <a id="ref-1"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Target. [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; channel covariance features and chance reference. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1), 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Prior; channel covariance matrix; cited by the target as [11]. [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
4. <a id="ref-4"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
5. <a id="ref-5"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; same dataset; AUC on unbalanced binary tasks. [later] [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md)
6. <a id="ref-6"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Proc. Speech, Music and Mind 2020 (SMM20)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Later; same dataset and LOSO protocol. [later] [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
7. <a id="ref-7"></a>Zhao, S., Rudzicz, F. “Classifying phonological categories in imagined and articulated speech.” *Proc. IEEE ICASSP 2015*, 2015, 992-996. doi:[10.1109/ICASSP.2015.7178118](https://doi.org/10.1109/ICASSP.2015.7178118). Prior; KARA ONE dataset and phonological tasks; cited by the target as [16].
8. <a id="ref-8"></a>Sun, P., Qin, J. “Neural networks based EEG-speech models.” *arXiv preprint*, 2016. arXiv:[1612.05369](https://arxiv.org/abs/1612.05369). Prior; cited by the target as [17].
9. <a id="ref-9"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Concurrent; same group; cited by the target as [15]. [concurrent] [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
10. <a id="ref-10"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; chance test. [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
