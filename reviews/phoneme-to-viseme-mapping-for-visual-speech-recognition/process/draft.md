# Phoneme-to-Viseme Mapping for Visual Speech Recognition

Luca Cappelletta, Naomi Harte. Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012), pp. 322-329, 2012. [doi:10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329)

## Verdict

The paper [[1]](#ref-1) changes the recognition unit (M08), scoring five phoneme-to-viseme maps as HMM units on VidTIMIT. That is standard, not ahead: the authors' EUSIPCO 2011 paper [[2]](#ref-2) ran four of the maps through the same pipeline and already ranked Jeffers first, and Xue et al. [[3]](#ref-3) had compared viseme and phoneme inventories on one talker. The claim that a linguistically motivated map wins is not supported (Sec. 5.2): the winner has the fewest classes, other linguistic maps do not win, and settings were tuned on Jeffers alone (Sec. 4.2). Correctness across 12- to 16-class problems with map-specific references is not like-for-like. Later word-level comparisons (isolated letters; RMAV sentences) do not put Jeffers first [[4]](#ref-4), [[5]](#ref-5), and phonemes beat visemes on TCD-TIMIT word accuracy [[6]](#ref-6).

## Against the field, component by component

### M08 Output: viseme inventory as the recognition unit

**Usual approach:** before 2011-08 a recognizer fixed one unit inventory: of 95 prior lip-reading decoders (pattern match, mention counts, Appendix), 14 name viseme units, 14 phoneme units, 73 neither, and 1 compares inventories [[3]](#ref-3). The paper scores five maps (Table 6).

**State of the art:** Thangthai et al. (2017) [[6]](#ref-6), TCD-TIMIT speaker-independent (39 training, 17 test talkers): 38 phoneme units reach 42.97% word accuracy against 19.15% for 13 viseme units (CD-DNN, Eigenlips, lexicon). Today's units are sub-word tokens: USR 2.0 (2026), 17.6% WER on LRS3 with 1,000 SentencePiece tokens [[7]](#ref-7). No numeric gap is drawn: the target reports VidTIMIT viseme correctness with map-specific class counts.

EUSIPCO 2011 [[2]](#ref-2) tested Jeffers, Neti, Hazen and Bozkurt with the same tracker, labels, HTK models and per-class mixture tracking (PCA, Table 2: Jeffers 60.1%, Hazen 46.1%, Neti 46.3%, Bozkurt 41.8%); ICPRAM 2012 adds Lee, DCT, accuracy and a speaker-disjoint 297/113 split. On word-level yardsticks Jeffers does not recur: on AVLetters2 (four talkers, speaker-dependent) Lee is best [[4]](#ref-4); on RMAV continuous speech Woodward with Disney visemes is best and coarser sets do better [[5]](#ref-5). Harte and Gillen's later TCD-TIMIT baseline uses Neti visemes [[6]](#ref-6). Verdict: standard; class count, not linguistic origin, explains the ranking.

### M03 Training: settings tuned on the winning map

**Usual approach:** 7 of 95 prior decoders name a validation or development set (pattern match, Appendix); the target selects mixture counts by Viterbi recognition "to monitor system performance" (Sec. 4.2) without naming the data.

**State of the art:** 240 of 768 [later] decoders name a validation or development set (pattern match, Appendix); TCD-TIMIT has fixed lists, used in 2017 [[6]](#ref-6).

DCT and HMM parameters were tuned on Jeffers only (Sec. 4.2); the PCA and optical-flow settings come from the 2011 paper, also searched with Jeffers [[2]](#ref-2). Verdict: not reported; the selection data are unstated and the tuning favours the winning map.

### M12 Evaluation: scoring maps of different sizes

**Usual approach:** of 95 prior decoders (pattern match, Appendix), 41 name speaker-independent evaluation, 23 speaker-dependent, 44 neither, 24 a spread or significance test, 4 a chance or guessing rate. The target's disjoint-speaker split without spread is common practice.

**State of the art:** Thangthai et al. (2017) [[6]](#ref-6): 44.61% speaker-independent viseme accuracy on TCD-TIMIT with Neti visemes, against the corpus baseline of 34.77%. For map comparison, Bear et al. (2014) [[4]](#ref-4) call viseme recognition "not a fair test since each viseme set has a different number of visemes" and score words.

The same 113 test sentences give T = 3523 reference labels under Jeffers and T = 3662 under Neti (Figs. 5-6), hence 61.0% versus 51.0% correctness for 3-state optical flow (inference). Class priors are skewed: Jeffers /I and /J carry 31.46% and 21.10% of occurrences (Table 1), 52.56% together (inference), so the coarse map pools frequent phonemes into two large classes (Sec. 5.2). The 2011 guessing rate, the reciprocal of class count (8.33% to 6.25%) [[2]](#ref-2), ignores this skew. Verdict: standard; this yardstick does not rank maps (Sec. 5.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences | Read speech | – | standard |
| M02 Training-only supervision | Forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Tuned on Jeffers; 1-60 mixtures per class | Selection set named in 7 of 95 | – | not reported |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | VidTIMIT camera, mouth ROI | Camera mouth ROI | – | standard |
| M06 Processing and decoding | PCA, DCT or optical flow; HMMs | Hand-crafted features, HMMs | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Five maps, 11-15 visemes + silence | One fixed inventory, 95 prior decoders (pattern match 14) | [[6]](#ref-6) (2017): 42.97% vs 19.15% word accuracy, phonemes vs visemes | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Map-specific viseme transcriptions | Corpus references | – | standard |
| M12 Evaluation | Corr, Acc; disjoint speakers; no spread | Speaker-independent named, 95 prior decoders (pattern match 41) | [[6]](#ref-6) (2017): 44.61% SI viseme accuracy | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract credits a "linguistically motivated viseme set"; their own analysis credits fewer, larger classes (Sec. 5.2, Sec. 6), and Lee is linguistic only by assumption (Sec. 2).
- The 2011 predecessor is cited only for feature settings (Sec. 3), not as a four-map comparison with the same conclusion, and the map descriptions disagree: Table 6 gives 43, 52 and 45 phonemes for Jeffers, Hazen and Bozkurt, the 2011 paper 50, 42 and 54 [[2]](#ref-2).
- One split of 113 test sentences, no spread reported, bar plots only (Figs. 3-4), "significant" without a test (Sec. 5.1), and "little better than a guess rate" (Sec. 5.2) with no rate stated.

## What the field needs next

- M08 and M12: score every map on a common output (words through a lexicon, or phonemes), with chance computed from each map's class priors.
- M03: tune features and mixture counts per map on held-out speakers before ranking maps.
- M12: rerun the maps on TCD-TIMIT's speaker-independent lists with per-speaker spread.

## Questions for the authors

- Were mixture counts per viseme class selected on the 113 test sentences or on held-out training data?
- What are the numeric correctness and accuracy values behind Figs. 3-4, and each map's guessing rate?
- Was the parameter search repeated for maps other than Jeffers?
- Why do Table 6 phoneme counts differ from the 2011 paper, and how are adjacent identical visemes merged?

## Appendix: literature search

Population for all topics: one filtered lip-reading decoder population (camera input with lip reading, VSR or AVSR in the ledger or title; perception, neuroimaging, synthesis, enhancement and survey items removed; versions merged by ledger key and real title). Target first public 2012-02 (ICPRAM 2012, 6-8 February 2012): prior before 2011-08, [concurrent] 2011-08 to 2012-08, [later] after 2012-08. Population: 95 prior, 6 [concurrent], 768 [later]. All design counts are full-text pattern matches (mention counts, upper bounds); a study counts under every design its text names.

**M08 viseme-map-recognition-units.** Inclusion rule: decoders of the population classified by the recognition unit their text names (viseme units, phoneme units, continuous speech, data-driven viseme derivation, comparison of two or more viseme sets as recognition units). Ledger: slot-filled 3,268 unique studies; pattern match 139 unique studies. Prior (95): viseme named 31, viseme units 14, phoneme units 14, both 6, neither 73, data-driven viseme derivation 7; continuous speech 49, of which viseme units 6, phoneme units 7, neither 40; comparison of viseme sets 1 [[3]](#ref-3). [Concurrent] (6): viseme units 1, comparison 0. Same-group prior added from the target's reference list: [[2]](#ref-2) (first public 2011-08-29, inside the window; counted as a prior because the target builds on it). [Later] (768): viseme units 93, phoneme units 95, viseme-set comparison by pattern 8. Usual design: one fixed unit inventory (viseme units 14 of 95, pattern match). Read in full: [[2]](#ref-2), [[3]](#ref-3) (deciding priors); [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) ([later], state of the art). Passages read: [[8]](#ref-8) (data-driven Spanish visemes, about 58% viseme recognition with 20 visemes), [[7]](#ref-7). Known-item recall 1.0 (4 seeds).

**M12 lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the same population, classified by evaluation partition, reported spread or significance test, named selection set and stated chance or guessing rate. Ledger: slot-filled 6,960; pattern match 975 unique studies. Prior (95): speaker-independent 41, speaker-dependent 23, both 13, neither 44, spread or significance 24, validation or development set 7, chance or guessing rate 4. [Concurrent] (6): 2, 1, 2, 0, 0. [Later] (768): 254, 203, 288, 240, 32. Usual design: speaker-independent evaluation named (41 of 95, pattern match). State of the art read: [[6]](#ref-6).

M03 has no topic audit; its selection-set count is the M12 count above.

## References

Numbered by first citation. BibTeX in the same order and keys: [phoneme-to-viseme-mapping-for-visual-speech-recognition.bib](phoneme-to-viseme-mapping-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Target. [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
2. <a id="ref-2"></a>Cappelletta, L., Harte, N. “Viseme Definitions Comparison for Visual-Only Speech Recognition.” *19th European Signal Processing Conference (EUSIPCO 2011)*, 2011, 2109-2113. doi:[10.5281/zenodo.42653](https://doi.org/10.5281/zenodo.42653). Same group; earlier four-map comparison with the same pipeline, cited by the target; counted as a same-group prior. [concurrent]
3. <a id="ref-3"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant Confusion Structure Based on Machine Classification of Visual Features in Continuous Speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; deciding prior for M08. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014), Lecture Notes in Computer Science*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Later map comparison on a word-level yardstick. [later] [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Later map comparison including continuous speech (RMAV). [later] [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
6. <a id="ref-6"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing phonemes and visemes with DNN-based lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). State of the art for M08 and M12. [later] [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
7. <a id="ref-7"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Sub-word output units today (USR 2.0). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
8. <a id="ref-8"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISAPP 2017)*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Later data-driven viseme vocabulary for Spanish continuous speech. [later] [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
