# Comparison of Classifiers for EMG based Speech Recognition

N. Srisuwan, P. Prukpattaranont, C. Limsakul. Journal of Physics: Conference Series 1438, 012032 (CCISP 2019), 2020. [doi:10.1088/1742-6596/1438/1/012032](https://doi.org/10.1088/1742-6596/1438/1/012032)

## Verdict

At publication the headline, 90.01% audible and 79.18% silent on 11 Thai digit words over ten speakers [[1]](#ref-1), was below the best comparable earlier results: 98.1% audible and 96.8% silent on ten English digits over three speakers [[2]](#ref-2), and 93.25% and 80.12% on these same Thai recordings in the group's own 2017 paper [[3]](#ref-3); today the strongest closed-set silent EMG word result is 97.2% on 30 words over three subjects [[4]](#ref-4) [later]. The one changed component, the classifier, is standard: hand-crafted features with a classical classifier was the design of 23 of 40 earlier surface-EMG closed-set classifiers (Appendix), and the group had compared four classifiers on the same corpus in 2017 [[3]](#ref-3), a paper it does not cite. All eight classifiers score below that 2017 best in both modes (Figs. 3-4): the paper adds breadth, not accuracy. The "optimal classifier" claim (Abstract) rests on leads over the ANN of 2.19 and 1.95 points with no spread (Sec. 3), which the authors themselves call "slightly different" (Sec. 3). The computing-time argument behind their recommendation names no hardware, phase or settings (Fig. 6).

## Against the field, component by component

### M06 Decoding: classifier family on hand-crafted EMG features

**Usual approach:** 23 of 40 earlier surface-EMG closed-set classifiers used hand-crafted features with a classical or shallow classifier, 3 a learned deep network, 14 not resolved (Appendix); typical are HMMs [[2]](#ref-2) and a feature SVM [[5]](#ref-5). The paper stays inside this design (nine RES-index features, Sec. 2.3; eight classical classifiers, Sec. 2.4); only the width of the comparison departs.

**State of the art:** the best closed-set silent EMG word result is 97.2 ± 1.3% on 30 words over three subjects, a DNN on MFCC features (2025) [[4]](#ref-4) [later]. The closest matched earlier result, 96.8% on ten silent English digits in a same-session test [[2]](#ref-2), is 17.6 points above the paper's silent 79.18%, with three speakers and seven channels<!--calc-->.

Classifier comparisons on fixed EMG features precede the paper. Chan et al. reached 93% with LDA against 86% with an HMM on audible digits, as Maier-Hein et al. report [[2]](#ref-2); Dobrucki et al. judged the differences among three classifiers "considerably insignificant" [[6]](#ref-6); and the group's 2017 paper ran four classifiers on the same ten speakers, 11 words, five positions and 10-fold protocol, LBN best at 93.25% audible and 80.12% silent [[3]](#ref-3). The 2020 paper doubles the classifiers but swaps the feature criterion, from one tied to the FLDA classifier [[3]](#ref-3) to the RES index (Sec. 2.3), and its best scores fall 3.24 points audible and 0.94 points silent below 2017<!--calc-->. It compares classifiers on the weaker of the group's two feature sets.

What it does show agrees with Dobrucki et al. [[6]](#ref-6): linear rules match a small network at a fraction of the computing time. It also shows what the paper leaves undiscussed: LBN and FLDA, both linear discriminants on the same features, differ by 8.47 points audible (81.54% against 90.01%) and swap order silently (79.18% against 76.72%)<!--calc-->, see Figs. 3-4. That swing, nearly four times the gap used to name a winner<!--calc-->, points to estimation settings rather than classifier family, and Sec. 2.4 gives none.

The tone task continues the group's 2013 ANN tone classifier [[7]](#ref-7), which undercuts the claim that tone-bearing word recognition is a challenge specific to this study (Sec. 1); the five-tone 68.36% stands against 20% chance<!--calc-->.

Verdict: standard: the usual design, a comparison with earlier precedents, and a result below the group's own earlier number on the same data.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued audible and silent digit words; tonal words aloud | Cued word lists | – | standard |
| M02 Training-only supervision | Class labels only | Class labels, no audio or text | – | standard |
| M03 Training and adaptation | Per-speaker supervised | Per-speaker supervised | – | standard |
| M04 Use-time action | Audible and silent isolated words | Isolated words | – | standard |
| M05 Sensors | Five face and neck sites, 1024 Hz | Several surface EMG channels | – | standard |
| M06 Processing and decoding | RES-index features; eight classical classifiers | Hand-crafted features, classical classifier (23) | 97.2%, 30 silent words [[4]](#ref-4) [later] (2025) | standard |
| M07 Lexicon and LM | None (closed set) | Closed set, no language model | – | not applicable |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Own corpus, ten speakers | Own prompted corpus | – | standard |
| M12 Evaluation | Per-speaker 10-fold CV, means only | Test trials from training recordings | – | not reported |
| M13 Device and cost | Offline; ANN, SVM over 100 s | Offline host evaluation | – | not reported |

## Where the claims outrun the evidence

- "To find an optimal classifier" (Abstract) is not supported: the winners lead the ANN by 2.19 and 1.95 points (Sec. 3) and by 0.20 points on tones<!--calc--> (Fig. 5), as means over ten speakers with no spread. Speaker spread is larger: Maier-Hein et al.'s three speakers range from 93.5% to 99.8% silent (Table 5 of [[2]](#ref-2)).
- The RES index ranked the 22 features (Sec. 2.3) with no statement that the ranking stayed inside the training folds; if it saw test folds, every score in Figs. 3-5 is optimistic.
- The silent NM accuracy is 31.52% in the text (Sec. 3) and 37.52% in Fig. 4.
- The recommendation of FLDA, LBN and LOGL over the ANN (Sec. 3) rests on "more than 100 second" against "less than 10 second" (Fig. 6), with no hardware, no timed phase and no ANN or SVM size.
- The paper omits the group's higher 2017 results on the same recordings [[3]](#ref-3) (Figs. 3-4).

## What the field needs next

- M06: rerun the eight classifiers with the 2017 feature criterion fixed and per-speaker accuracies, separating classifier from feature effects.
- M12: nest feature selection inside the training folds and test on a re-attached electrode session, as Maier-Hein et al. did [[2]](#ref-2).
- M13: report per-utterance latency on named hardware, apart from training time.

## Questions for the authors

- Was the RES-index ranking computed on all utterances of a subject or within each training fold?
- Were the 50 repetitions per word recorded in one session?
- What were the per-speaker accuracies and their spread for FLDA, LBN, LOGL and the ANN?
- Is the silent NM accuracy 31.52% (Sec. 3) or 37.52% (Fig. 4)?
- Which hardware, which phase and which ANN and SVM settings produced the times in Fig. 6?
- Why are the 2017 results on the same recordings not discussed?

## Appendix: literature search

- M06 emg-command-classifier-family. Inclusion rule: surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands, silent or voiced; the design compared is the classifier family (hand-crafted features with a classical or shallow classifier versus a learned deep network). Prior = first public before 2019-07 (target first public 2020-01); [concurrent] = 2019-07 to 2020-07. Continuous recognizers, recognizers that fuse the acoustic signal at test, non-decoders and reviews excluded; versions merged by title; same-group papers counted separately. Slot-filled 7345 unique studies; keyword matches 95 unique studies (surface EMG, all years). Population: 40 prior unique studies, from the earlier members of this topic table, the closed-set EMG classifiers in the target's own reference list, and two same-group papers (the 2014 Thai number-word paper and the 2017 journal paper [[3]](#ref-3), labelled from its abstract). Usual design at the target's time: hand-crafted features with a classical or shallow classifier, 23 of 40 (confirmed, unique studies); learned deep network 3; not resolved 14. Five [concurrent] studies excluded from the count. State of the art: [[4]](#ref-4) [later]; matched earlier anchor [[2]](#ref-2). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4); [[3]](#ref-3) read at its abstract.

## References

Numbered by first citation. BibTeX in the same order and keys: [comparison-of-classifiers-for-emg-based-speech-recognition.bib](comparison-of-classifiers-for-emg-based-speech-recognition.bib).

1. <a id="ref-1"></a>Srisuwan, N., Prukpattaranont, P., Limsakul, C. “Comparison of Classifiers for EMG based Speech Recognition.” *Journal of Physics: Conference Series*, 2020, 1438, 012032. doi:[10.1088/1742-6596/1438/1/012032](https://doi.org/10.1088/1742-6596/1438/1/012032). Target. CCISP 2019 proceedings, volume 1438 (2020). [wiki: doi-10.1088-1742-6596-1438.1.012032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1742-6596-1438.1.012032/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session independent non-audible speech recognition using surface electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; matched digit anchor for standing and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Srisuwan, N., Phukpattaranont, P., Limsakul, C. “Comparison of feature evaluation criteria for speech recognition based on electromyography.” *Medical & Biological Engineering & Computing*, 2018, 56(6), 1041-1051. doi:[10.1007/s11517-017-1723-x](https://doi.org/10.1007/s11517-017-1723-x). Prior; same group and same 11-word corpus; online 2017-11-14; PubMed 29134413.
4. <a id="ref-4"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Later; Research Square preprint 2025-11-07, journal version 2026-06-09 (97.2%); state of the art today for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md)
5. <a id="ref-5"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; feature SVM, typical design for M06. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
6. <a id="ref-6"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology (InTech)*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). Prior; three-classifier comparison on EMG features. [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)
7. <a id="ref-7"></a>Srisuwan, N., Phukpattaranont, P., Limsakul, C. “Three steps of Neuron Network classification for EMG-based Thai tones speech recognition.” *10th International Conference on Electrical Engineering/Electronics, Computer, Telecommunications and Information Technology (ECTI-CON)*, 2013. doi:[10.1109/ECTICON.2013.6559639](https://doi.org/10.1109/ECTICON.2013.6559639). Prior; same group, Thai tone classification with an ANN (target ref. [20]).
