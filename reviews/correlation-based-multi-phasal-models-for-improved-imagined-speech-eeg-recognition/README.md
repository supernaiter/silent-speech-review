# Correlation based Multi-phasal models for improved imagined speech EEG recognition

Rini A. Sharon, Hema A. Murthy. Workshop on Speech, Music and Mind (SMM 2020), 2020, pp. 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5) · arXiv:[2011.02195](https://arxiv.org/abs/2011.02195)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | KARA ONE cue, imagined and spoken states | Cued imagery trials |  | ● Standard (Dataset protocol.) |
| M02 Teacher signal | Prompt labels with in-trial non-activity states | Prompt labels |  | ● Standard (Not tested alone.) |
| M03 Train / calibrate | CorrNet on imagined plus spoken or articulated EEG; imagined only at test | Imagined trials only | 12 of 16 | ▲ Ahead (Jointly trained EEG view new (Appendix); gain not isolated.) |
| M04 Use-time act | Cued imagined prompts, offline | Cued imagined prompts |  | ● Standard (Dataset task.) |
| M05 Sensing | 10 of 64 channels from earlier work | Scalp montage |  | ● Standard (Inherited.) |
| M06 Decoding | Hand-crafted features, CorrNet, HMM-aligned DNN, channel vote | Features plus classifier |  | ● Standard (Baseline classifier unnamed (Sec. 5.1).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | Five binary phonological labels; 11 prompts | Phonological categories |  | ● Standard (Zhao and Rudzicz task set.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cued prompt | Cued prompt |  | ● Standard (From the cue.) |
| M12 Evaluation | Leave-one-subject-out, 14 subjects; accuracy only | Held-out-subject accuracy only | 2 of 6 | ✕ Not reported (No chance, balance or spread (Sec. 4-5).) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | – Not applicable (No device claim.) |

</details>

## Verdict

At publication the best imagined-only model led Saha et al. on all five KARA ONE binary phonological tasks under leave-one-subject-out testing over 14 subjects, 75.64, 76.5, 89.39, 82.58 and 80.30% [[1]](#ref-1) against 75.55, 73.45, 85.23, 81.99 and 73.30% [[2]](#ref-2), and its 35.82% on 11 prompts was the first 11-prompt accuracy averaged over all held-out subjects (Appendix); today the one later leave-one-subject-out study of these tasks finds 65-91% accuracy at AUC 0.47-0.56, not above chance, with 91% on /uw/ above both papers [[3]](#ref-3). Training jointly on imagined EEG and a spoken or articulated EEG view that is absent at test (M03) is ahead by design: none of 16 earlier imagined-speech decoders with an overt condition does this (Appendix), the nearest being Sun and Qin, whose INES model learns from overt audio [[4]](#ref-4), and Martin et al., who apply an overt-trained model [[5]](#ref-5). The paper does not show that the support phase carries the gain: its baseline row names no classifier (Sec. 5.1), and no run removes the support phase while keeping the network. The evaluation (M12) is the weak point: accuracy alone on unbalanced binary tasks, with no chance level or spread, so leads of 0.09 and 0.59 points over Saha et al. are not evidence of better decoding<!--calc-->.

## Against the field, component by component

### M03 Training: spoken and articulated EEG as a training-only view

**Usual approach:** Of 16 earlier neural decoders of imagined speech with an overt condition, 12 use imagined trials alone, including the KARA ONE decoder the paper compares with [[2]](#ref-2), [[6]](#ref-6); one applies an overt-trained model to covert speech [[5]](#ref-5); Sun and Qin train INES on the acoustic features of the spoken prompt and give their IANES models spoken EEG "as either bias or gate information" at test [[4]](#ref-4); Zhao and Rudzicz add facial and audio features at test, as the target describes them (Sec. 2) [[7]](#ref-7); one is unclassified (Appendix).

**State of the art:** Within subjects on another corpus, overt-speech EEG features gave DAL (2021) 48.41% on four imagined words [[8]](#ref-8) [later]; across speakers, articulated-speech EEG "did not improve classification of vowels in imagined speech" (2024) [[9]](#ref-9) [later].

The design removes the test-time EEG dependence the authors criticise (Sec. 2) and borrows multi-view training with a single-view test, which they credit [[10]](#ref-10). Verdict: ahead by design.

The size of the support-phase gain is open. The authors report about 3 points from CorrNet features (Sec. 5.1), but BL(EA) and BP(EA) in Table 1 differ by 6.51 points on average, 74.38% against 80.88%, and the classifier of the BL row is not named<!--calc--> (Sec. 5.1). No control trains CorrNet with the imagined phase in both views.

### M12 Evaluation: held-out subjects, accuracy only

**Usual approach:** Two of six earlier KARA ONE studies report leave-one-subject-out accuracy [[7]](#ref-7), [[2]](#ref-2), as this paper does; for 11 prompts, Saha et al. show only a confusion matrix for one held-out subject, 73 of 132 trials correct, and kappa appears only on a mixed-subject split (Appendix)<!--calc-->.

**State of the art:** Carvalho et al. (2024) [later], on the same tasks with held-out subjects, report 82% for C/V at AUC 0.47 and 91% for /uw/ at AUC 0.52, with the subject-independent approach not significantly above chance [[3]](#ref-3).

Table 1 gives accuracy alone; class proportions, chance, spread and tests are absent (Sec. 4-5). With 2 of 11 prompts vowel-only (Sec. 4.1), a constant "consonant" answer scores about 82% on C/V, or 71% over the seven syllables<!--calc-->. Taking Carvalho et al.'s chance-level accuracies (82, 65, 65, 67 and 91%) as empirical floors, the best row exceeds them by 7-13 points on four tasks and falls 8 points short on /uw/, where Saha et al. are also below<!--calc-->. Saha et al. had already seen a classifier "heavily biased towards the class label which sees more training data" [[6]](#ref-6). The 35.82% on 11 prompts, about four times a uniform guess, is the only averaged held-out-subject 11-prompt figure, and it sits below the 55% of Saha et al.'s one-subject matrix<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KARA ONE cue, imagined and spoken states | Cued imagery trials | – | standard |
| M02 Training-only supervision | Prompt labels with in-trial non-activity states | Prompt labels | – | standard |
| M03 Training and adaptation | CorrNet on imagined plus spoken or articulated EEG; imagined only at test | Imagined trials only (12) | – | ahead |
| M04 Use-time action | Cued imagined prompts, offline | Cued imagined prompts | – | standard |
| M05 Sensors | 10 of 64 channels from earlier work | Scalp montage | – | standard |
| M06 Processing and decoding | Hand-crafted features, CorrNet, HMM-aligned DNN, channel vote | Features plus classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Five binary phonological labels; 11 prompts | Phonological categories | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued prompt | Cued prompt | – | standard |
| M12 Evaluation | Leave-one-subject-out, 14 subjects; accuracy only | Held-out-subject accuracy only (2) | 65-91% at AUC 0.47-0.56, held-out subjects (2024) [[3]](#ref-3) [later] | not reported |
| M13 Device and cost | Offline analysis | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- "Higher than previously reported" (Sec. 6): the authors note that Table 1 mixes subject counts (Sec. 5.2); the /uw/ exception is an 8-subject within-subject result [[11]](#ref-11).
- Selection: the grid search uses unnamed data (Sec. 4) and the feature-layer choice is "performance-based" (Sec. 3.2); on test subjects, either would inflate the rows.
- "The speaking phase EEG contains more supportive information" (Sec. 6): the imagined-only comparison of the two support phases appears only as Fig. 3 bars without spread or test, and the tabulated rows, which use both phases at decode, differ by -0.05 to 0.89 points<!--calc-->.

## What the field needs next

- M03: CorrNet with the imagined phase in both views and with trial-shuffled support data, classifier fixed.
- M12: balanced accuracy or AUC with per-subject spread and the majority-class rate for each binary task [[3]](#ref-3).
- M03: training-only overt EEG tested across speakers on a second corpus, where Bras et al. saw no gain [[9]](#ref-9).

## Questions for the authors

- Which data chose the architecture and the feature layer: training subjects or test results?
- Is CorrNet retrained per fold without the held-out subject?
- Which classifier does BL(EA) use, and what are the class proportions and per-subject accuracies?
- Which support phase does the 11-prompt result use?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: neural decoders (scalp EEG, MEG, ECoG, sEEG, intracortical) of imagined, covert or inner speech in studies that also record an overt or articulated condition, plus every such decoder the target cites; design compared: how overt or articulated recordings enter the imagined decoder (none; an overt-trained model applied to imagined trials; the other phase or modality given at test; training-only use with imagined-only test). Reviews, perception-only studies, speech-mode classification and speaker identification are excluded; versions counted once; prior = first public before 2020-04, [concurrent] 2020-04 to 2021-04.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text).
- Prior population: 16 unique studies: 12 with records (10 from the topic's dated population plus Saha et al. [[2]](#ref-2), [[6]](#ref-6), one experiment in two reports, from the target's references); Sun and Qin 2016 [[4]](#ref-4); Zhao and Rudzicz 2015 [[7]](#ref-7), design as given by the target (Sec. 2); Bakhshali et al. 2020 [[11]](#ref-11); the authors' 2020 NCC paper (unclassified). Excluded 9 (reviews, perception or non-speech studies, no decoder, no overt condition); 8 versions or reports merged.
- Designs (keyword matches, tier pattern match; checked at the matching passage for [[5]](#ref-5), [[2]](#ref-2) and [[4]](#ref-4)): imagined trials only 12; overt-trained model applied to imagined trials 1; overt audio as a training-only target with spoken EEG at test 1; other modality at test 1; jointly trained overt or articulated EEG view with imagined-only test 0; unclassified 1.
- [concurrent], excluded from the count: 6, among them [[12]](#ref-12).
- Usual design: imagined trials only, 12 of 16.
- Read at the matching passage: [[2]](#ref-2) (Sec. 3.1, Table 4), [[4]](#ref-4) (Abstract, Sec. III-A, Sec. IV), [[5]](#ref-5) (Abstract), [[8]](#ref-8) (Abstract), [[9]](#ref-9) (Abstract); also [[13]](#ref-13) (prior), [[12]](#ref-12) [concurrent], and [later] [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19).
- Known-item recall: 0.0 (0 of 2) for this population, since [[2]](#ref-2) and [[6]](#ref-6) are not among the keyword matches and were added from the target's references; 1.0 for the topic's 2022 population.

M12 kara-one-imagined-speech-cross-subject-test. Inclusion rule: decoders that classify imagined speech from the KARA ONE EEG corpus, first public before 2020-04 ([concurrent] 2020-04 to 2021-04), plus the KARA ONE decoders the target cites without source text; design compared: held-out-subject accuracy, 11-prompt held-out-subject accuracy, and chance, majority-class or class-balanced reporting for the binary tasks. Reviews, dataset papers, studies that only cite KARA ONE and overt-only analyses are excluded; versions and reports of one experiment merged.

- Counts: 6,960 slot-filled studies for the evaluation slot; 16 unique studies with keyword matches (main text).
- Prior population: 6 KARA ONE studies ([[7]](#ref-7), [[4]](#ref-4), one 2018 decoder without source text, Saha et al. [[2]](#ref-2), [[6]](#ref-6) as one experiment, one 2020 within-subject study, [[11]](#ref-11)); 3 [concurrent].
- Designs (confirmed): held-out-subject accuracy 2 of 6; 11-prompt result on held-out subjects 1 (one-subject confusion matrix), averaged over all held-out subjects 0; mixed- or within-subject split only 3; kappa 1, on a mixed-subject split; split not stated 1.
- Usual design: leave-one-subject-out accuracy without a chance or class-balanced measure, 2 of 6 (confirmed).
- Read at the matching passage: [[2]](#ref-2) (Sec. 3.3-3.5, Tables 4-5, Fig. 4), [[6]](#ref-6) (Sec. 3.2-3.3), [[3]](#ref-3) (Sec. 3, Table 2).
- Known-item recall: 1.0 (2 of 2: [[6]](#ref-6), [[2]](#ref-2)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Target; SMM 2020 proceedings dated 2020-10-23; arXiv v1 2020-11-04. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
2. <a id="ref-2"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; leave-one-subject-out KARA ONE baseline of the target's Table 1 (ref. [36]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
3. <a id="ref-3"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; leave-one-subject-out on KARA ONE binary tasks with AUC. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
4. <a id="ref-4"></a>Sun, P., Qin, J. “Neural networks based EEG-Speech Models.” *arXiv preprint*, 2016. arXiv:[1612.05369](https://arxiv.org/abs/1612.05369). Prior; target ref. [27]; spoken EEG as bias or gate input to the imagined-EEG model.
5. <a id="ref-5"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; overt-trained model applied to covert speech (ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
6. <a id="ref-6"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; same group as Saha et al. 2019, same leave-one-subject-out values. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
7. <a id="ref-7"></a>Zhao, S., Rudzicz, F. “Classifying phonological categories in imagined and articulated speech.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 992-996. doi:[10.1109/ICASSP.2015.7178118](https://doi.org/10.1109/ICASSP.2015.7178118). Prior; KARA ONE corpus; target ref. [26].
8. <a id="ref-8"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Later; overt-speech EEG features for imagined word classification. [later] [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md) [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md)
9. <a id="ref-9"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Later; articulated-speech EEG in imagined vowel training. [later] [wiki: isca-bras24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24_interspeech/article.md) [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md) [wiki: doi-10.21437-interspeech.2024-1289](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2024-1289/article.md)
10. <a id="ref-10"></a>Wang, W., Arora, R., Livescu, K., Bilmes, J. “On deep multi-view representation learning.” *Proceedings of the 32nd International Conference on Machine Learning (ICML), PMLR 37*, 2015, 1083-1092. <https://proceedings.mlr.press/v37/wangb15.html> Prior; multi-view training with single-view test (target ref. [29]).
11. <a id="ref-11"></a>Bakhshali, M. A., Khademi, M., Ebrahimi-Moghadam, A., Moghimi, S. “EEG signal classification of imagined speech based on Riemannian distance of correntropy spectral density.” *Biomedical Signal Processing and Control*, 2020, 59, 101899. doi:[10.1016/j.bspc.2020.101899](https://doi.org/10.1016/j.bspc.2020.101899). Prior (online 2020-02-27); KARA ONE, 8 subjects; target ref. [37].
12. <a id="ref-12"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Concurrent; intracranial imagined and overt speech. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
13. <a id="ref-13"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6(1), 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Prior; imagined trials only (ECoG). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md) [wiki: pmc-4863149-ecog-word-pairs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-ecog-word-pairs/article.md) [wiki: pmc-4863149-wordpair](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4863149-wordpair/article.md) [wiki: pmc-pmc4863149](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc4863149/article.md)
14. <a id="ref-14"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
15. <a id="ref-15"></a>Lee, S., Lee, Y., Kim, S., Ko, B., Lee, S. “Towards Neural Decoding of Imagined Speech based on Spoken Speech.” *arXiv preprint*, 2022. arXiv:[2212.02047](https://arxiv.org/abs/2212.02047). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-neural-decoding-of-imagined-speech-based-on-spoken-speech) [wiki: arxiv-2212.02047](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02047/article.md)
16. <a id="ref-16"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-nested-hierarchy-of-overt-mouthed-and-imagined-speech-activity-evident-in-intracranial-recording) [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
17. <a id="ref-17"></a>Duraisamy, S., Dubiel, M., Rekrut, M., Leiva, L. A. “Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10888880](https://doi.org/10.1109/ICASSP49660.2025.10888880). arXiv:[2502.04132](https://arxiv.org/abs/2502.04132). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-) [wiki: arxiv-2502-04132-covtr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502-04132-covtr/article.md) [wiki: arxiv-2502.04132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04132/article.md)
18. <a id="ref-18"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
19. <a id="ref-19"></a>Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., Shinoda, K., et al. “Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech.” *Scientific Reports*, 2024, 14, 12446. doi:[10.1038/s41598-024-62230-9](https://doi.org/10.1038/s41598-024-62230-9). Later; decoder with an overt and an imagined condition. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech) [wiki: doi-10.1038-s41598-024-62230-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-62230-9/article.md)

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)
- [`components/M12/kara-one-imagined-speech-cross-subject-test.csv`](../../components/M12/kara-one-imagined-speech-cross-subject-test.csv): M12 topic "kara-one-imagined-speech-cross-subject-test", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 6, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Classification of Imagined Speech Using Siamese Neural Network](../classification-of-imagined-speech-using-siamese-neural-network/) (2020). Level with, not above, the best earlier six-word result on its dataset (31.4% vs a reported 33.6%); the earliest Siamese imagined-speech EEG decoder, with margins over near-chance in-house baselines.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
