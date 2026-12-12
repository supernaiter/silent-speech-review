# Comparison of Classifiers for EMG based Speech Recognition

N. Srisuwan, P. Prukpattaranont, C. Limsakul. Journal of Physics: Conference Series 1438, 012032 (CCISP 2019), 2020. [doi:10.1088/1742-6596/1438/1/012032](https://doi.org/10.1088/1742-6596/1438/1/012032)

## Verdict

At publication the headline, 90.01% audible and 79.18% silent on 11 Thai digit words over ten speakers [[1]](#ref-1), was below the group's own 2017 audible result and level with its silent one on apparently the same recordings (93.25% and 80.12%, best of 14 feature criteria by four classifiers) [[2]](#ref-2), and below the highest earlier digit result on another corpus, 98.1% audible and 96.8% silent on ten English digits from three practised speakers [[3]](#ref-3); today the strongest closed-set silent EMG word result is 97.2% on 30 words over three subjects (2026) [[4]](#ref-4) [later]. The one changed component, the classifier, is standard: hand-crafted features with a classical classifier was the design of 23 of 40 earlier surface-EMG closed-set classifiers (Appendix), and the group had compared four classifiers on what appears to be the same corpus in 2017 [[2]](#ref-2), a paper it does not cite. All eight classifiers score below that 2017 best, by 3.24 points audible and within one point silent (Figs. 3-4)<!--calc-->: the paper adds breadth, not accuracy. The "optimal classifier" claim (Abstract) rests on leads over the ANN of 2.19 and 1.95 points with no spread (Sec. 3), which the authors themselves call "slightly different" (Sec. 3). The computing-time argument behind their recommendation names no hardware, phase or settings (Fig. 6).

## Against the field, component by component

### M06 Decoding: classifier family on hand-crafted EMG features

**Usual approach:** 23 of 40 earlier surface-EMG closed-set classifiers used hand-crafted features with a classical or shallow classifier, 3 a learned deep network, 14 not resolved (Appendix); typical are HMMs [[3]](#ref-3) and a feature SVM [[5]](#ref-5). The paper stays inside this design (nine RES-index features, Sec. 2.3; eight classical classifiers, Sec. 2.4); only the width of the comparison departs.

**State of the art:** the best closed-set silent EMG word result is 97.2 ± 1.3% on 30 words over three subjects, a DNN on MFCC features (2026 journal version; the 2025 preprint reports 94.3%) [[4]](#ref-4) [later]. The highest earlier digit result, 96.8% on ten silent English digits [[3]](#ref-3), is 17.6 points above the paper's silent 79.18%<!--calc-->, but with another language, three practised speakers and a same-session test: context, not a matched comparison.

Classifier comparisons on fixed EMG features precede the paper. Chan et al. reached 93% with LDA against 86% with an HMM on audible digits, as Maier-Hein et al. report [[3]](#ref-3); Dobrucki et al. judged the differences among three classifiers "considerably insignificant" [[6]](#ref-6); and the group's 2017 paper, on a corpus with the same subject count, words, modes, positions and protocol, found LBN on D_FLDA-selected features best at 93.25% audible and 80.12% silent [[2]](#ref-2). The 2020 paper uses RES-index features (Sec. 2.3) instead, and its best scores are 3.24 points audible and 0.94 points silent lower<!--calc-->. The 2017 figure is a maximum over 56 configurations, the 2020 one over eight<!--calc-->, so the gap does not isolate the feature effect.

What it does show is that linear rules match a small network at a fraction of the computing time (Figs. 3-6). It also shows what the paper leaves undiscussed: LBN and FLDA, both linear discriminants on the same features, differ by 8.47 points audible (81.54% against 90.01%) and swap order silently (79.18% against 76.72%)<!--calc-->, see Figs. 3-4. That swing, nearly four times the gap used to name a winner<!--calc-->, points to estimation settings rather than classifier family, and Sec. 2.4 gives none.

Thai tone classification from EMG with an ANN was reported by the group in 2013 [[7]](#ref-7) (Sec. 1), so the tone task is not new to this paper; the five-tone 68.36% stands against 20% chance<!--calc-->.

Verdict: standard: the usual design, an earlier-precedented comparison, and no gain over the group's 2017 numbers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued audible and silent digit words; tonal words aloud | Cued word lists | – | standard |
| M02 Training-only supervision | Class labels only | Class labels, no audio or text | – | standard |
| M03 Training and adaptation | Per-speaker supervised | Per-speaker supervised | – | standard |
| M04 Use-time action | Audible and silent isolated words | Isolated words | – | standard |
| M05 Sensors | Five face and neck sites, 1024 Hz | Several surface EMG channels | – | standard |
| M06 Processing and decoding | RES-index features; eight classical classifiers | Hand-crafted features, classical classifier (23) | 97.2%, 30 silent words [[4]](#ref-4) [later] (2026) | standard |
| M07 Lexicon and LM | None (closed set) | Closed set, no language model | – | not applicable |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Own corpus, ten speakers | Own prompted corpus | – | standard |
| M12 Evaluation | Per-speaker 10-fold CV, means only | Test trials from training recordings | – | not reported |
| M13 Device and cost | Offline; ANN, SVM over 100 s | Offline host evaluation | – | not reported |

## Where the claims outrun the evidence

- "To find an optimal classifier" (Abstract) is not supported: the winners lead the ANN by 2.19 and 1.95 points (Sec. 3) and by 0.20 points on tones<!--calc--> (Fig. 5), as means over ten speakers with no spread. No per-speaker or per-fold accuracies are given to test them (Figs. 3-5).
- The RES index ranked the 22 features (Sec. 2.3) with no statement that the ranking stayed inside the training folds; if it saw test folds, every score in Figs. 3-5 is optimistic.
- The silent NM accuracy is 31.52% in the text (Sec. 3) and 37.52% in Fig. 4.
- The recommendation of FLDA, LBN and LOGL over the ANN (Sec. 3) rests on "more than 100 second" against "less than 10 second" (Fig. 6), with no hardware, no timed phase and no ANN or SVM size.
- The paper omits the group's 2017 results on apparently the same recordings [[2]](#ref-2), higher audible and level silent (Figs. 3-4).

## What the field needs next

- M06: rerun the eight classifiers with the 2017 feature criterion fixed and per-speaker accuracies, separating classifier from feature effects.
- M12: nest feature selection inside the training folds and test on a re-attached electrode session, as Maier-Hein et al. did [[3]](#ref-3).
- M13: report per-utterance latency on named hardware.

## Questions for the authors

- Was the RES-index ranking computed on all utterances of a subject or within each training fold?
- Were the 50 repetitions per word recorded in one session?
- What were the per-speaker accuracies and their spread for FLDA, LBN, LOGL and the ANN?
- Is the silent NM accuracy 31.52% (Sec. 3) or 37.52% (Fig. 4)?
- Which hardware, phase and settings produced Fig. 6?
- Are these the recordings of the 2017 paper, and why are its results not discussed?

## Appendix: literature search

- M06 emg-command-classifier-family. Inclusion rule: surface-EMG closed-set classifiers of isolated words, phrases, syllables, vowels or commands, silent or voiced; the design compared is the classifier family (hand-crafted features with a classical or shallow classifier versus a learned deep network). Prior = first public before 2019-07 (target first public 2020-01); [concurrent] = 2019-07 to 2020-07. Continuous recognizers, recognizers that fuse the acoustic signal at test, non-decoders and reviews excluded; versions merged by title; same-group papers counted separately. Slot-filled 7345 unique studies; keyword matches 95 unique studies (surface EMG, all years). Population: 40 prior unique studies, from the earlier members of this topic table, the closed-set EMG classifiers in the target's own reference list, and two same-group papers (the 2014 Thai number-word paper and the 2017 journal paper [[2]](#ref-2), labelled from its abstract). Usual design at the target's time: hand-crafted features with a classical or shallow classifier, 23 of 40 (confirmed, unique studies: 10 labelled from source text, 13 from abstracts, the target's citations or earlier topic-table labels); learned deep network 3; not resolved 14. Five [concurrent] studies excluded from the count. State of the art: [[4]](#ref-4) [later], journal version; highest earlier digit result, on a different corpus: [[3]](#ref-3). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4); [[2]](#ref-2) read at its abstract.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Srisuwan, N., Prukpattaranont, P., Limsakul, C. “Comparison of Classifiers for EMG based Speech Recognition.” *Journal of Physics: Conference Series*, 2020, 1438, 012032. doi:[10.1088/1742-6596/1438/1/012032](https://doi.org/10.1088/1742-6596/1438/1/012032). Target. CCISP 2019 proceedings, volume 1438 (2020). [wiki: doi-10.1088-1742-6596-1438.1.012032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1742-6596-1438.1.012032/article.md)
2. <a id="ref-2"></a>Srisuwan, N., Phukpattaranont, P., Limsakul, C. “Comparison of feature evaluation criteria for speech recognition based on electromyography.” *Medical & Biological Engineering & Computing*, 2018, 56(6), 1041-1051. doi:[10.1007/s11517-017-1723-x](https://doi.org/10.1007/s11517-017-1723-x). Prior; same group, apparently the same 11-word corpus; online 2017-11-14; PubMed 29134413.
3. <a id="ref-3"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session independent non-audible speech recognition using surface electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; highest earlier EMG digit result, different language, corpus and protocol. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
4. <a id="ref-4"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Later; Research Square preprint 2025-11-07 reports 94.3%; journal version 2026-06-09 reports 97.2 ± 1.3%; state of the art today for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md)
5. <a id="ref-5"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; feature SVM, typical design for M06. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
6. <a id="ref-6"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology (InTech)*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). Prior; three-classifier comparison on EMG features. [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)
7. <a id="ref-7"></a>Srisuwan, N., Phukpattaranont, P., Limsakul, C. “Three steps of Neuron Network classification for EMG-based Thai tones speech recognition.” *10th International Conference on Electrical Engineering/Electronics, Computer, Telecommunications and Information Technology (ECTI-CON)*, 2013. doi:[10.1109/ECTICON.2013.6559639](https://doi.org/10.1109/ECTICON.2013.6559639). Prior; same group, Thai tone classification with an ANN (target ref. [20]).
