# Comparison of human and machine-based lip-reading

Sarah Hilder, Richard Harvey, Barry-John Theobald. Auditory-Visual Speech Processing (AVSP 2009), Norwich, UK, pp. 86-89, 2009. [ISCA Archive](https://www.isca-archive.org/avsp_2009/hilder09_avsp.html)

## Verdict

The six-letter task has no shared benchmark: the machine scores 74.29% with shape alone and 75.24% with shape and appearance against 42.9% and 71.6% for 17 untrained viewers (Table 1) [[1]](#ref-1); the only earlier same-sample comparison had an HMM level with untrained viewers on four digits (89.58% against 89.93%) [[2]](#ref-2), and today's comparisons use open-vocabulary sentences, with professional lipreaders at 92.9% WER against 40.9% for the machine [[3]](#ref-3). Both changed components are standard. Point-lights rendered from the machine's own shape model (M12) are the one new design, but the matching stops there: the appearance viewers saw the original video (Sec. 3.1). The finding that appearance adds little for the machine (M06) contradicts both earlier matched comparisons [[4]](#ref-4), [[5]](#ref-5) and the group's [concurrent] GRID study [[6]](#ref-6), and the paper's own word task reverses it (Sec. 4.3.3). The headline "the automated system outperforms human lip-readers" holds only for shape-only displays of six letters by talkers the machine had trained on, a confound the authors name (Sec. 4).

## Against the field, component by component

### M12 Evaluation: human lipreaders on the machine's test items

**Usual approach:** no human panel; only 1 of 77 earlier decoders measured humans on its own test sample (Appendix): Movellan's 9 subjects, untrained viewers at 89.93% against 89.58% for the HMM [[2]](#ref-2). Three more quote another paper's human figure on the same database [[4]](#ref-4).
**State of the art:** in 2018, professional lipreaders at 92.9% WER without context and 86.4% with context against 40.9% for the model on one held-out set [[3]](#ref-3); in 2009, a [concurrent] Swedish consonant study put the visual-only HMM at 59% against 28% for ten listeners [[7]](#ref-7).

None of the 77 earlier decoders shows viewers a rendering of the machine's own features (Appendix), so the point-light condition is new, but it answers a narrower question than the paper draws. The authors judge it "more likely" that viewers are not used to point-lights (Sec. 3.3), so the 42.9% measures unfamiliar displays as much as shape. The machine trained on the other repetitions of each talker (Sec. 3.2) while viewers were untrained; the authors concede this exposure and say speaker-independent features are "not yet available" (Sec. 4). Verdict: standard. Same-sample comparison dates to Movellan, and the new stimulus is used once, on six letters.

### M06 Visual features: AAM shape alone against shape and appearance

**Usual approach:** 2 of 77 earlier decoders compare shape-only and appearance-bearing features on the same data (Appendix), and both find appearance better: Luettin et al. on Tulips1 [[4]](#ref-4) and Matthews et al. on 26 AVLetters letters, 26.9% for ASM shape against 41.9% for the AAM [[5]](#ref-5). The paper departs by training one AAM per talker (Sec. 3.1).
**State of the art:** in 2009, the [concurrent] GRID study with 15 held-out speakers gives word accuracy 0.42 for shape against 0.62 for appearance and 0.65 combined [[6]](#ref-6); [concurrent] CUAVE digits give 74% with three shape coefficients against 83% with shape and texture [[8]](#ref-8).

The authors attribute their null to the six-class task (Sec. 3.3). A second difference goes unmentioned: Matthews et al. fitted one model across all ten talkers [[9]](#ref-9), whereas a per-talker AAM puts more of each talker's articulation into its shape modes<!--calc-->; per-speaker-adapted shape coefficients alone reached 74% on digits [[8]](#ref-8). The 0.95-point letter gain<!--calc--> comes with no spread across folds (Table 1). On the word task shape and appearance is significantly better (p < 0.02, Sec. 4.3.3), so the paper's own data side with the field. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Letters A-F, five talkers; one talker's words and nonsense words | Read words or letters | – | standard |
| M02 Training-only supervision | Hand-marked phone boundaries for the word task | Forced-alignment or hand labels | – | standard |
| M03 Training and adaptation | One AAM per talker; speaker-dependent HMMs | Speaker-dependent training | – | standard |
| M04 Use-time action | Offline, silent video | Offline | – | standard |
| M05 Sensors | HD camera, full frontal face | Camera mouth region | – | standard |
| M06 Processing and decoding | AAM shape alone against shape and appearance; HTK HMMs | Appearance-bearing features; matched shape-versus-appearance tests in 2 of 77 prior (2) | – | standard |
| M07 Lexicon and LM | No word list for the machine | Varies by task; no count | – | standard |
| M08 Output | Letters, words, phones, visemes | Word or letter labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted letters and word lists | Prompt transcripts | – | standard |
| M12 Evaluation | 17 and 19 untrained viewers on the machine's test items; point-light shape stimuli | No human panel; humans on the decoder's own items in 1 of 77 prior (1) | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- "The automated system outperforms human lip-readers" (Abstract): with full video the gap is 3.6 points<!--calc-->, not significant by the authors' own test (Sec. 3.3), and on whole words viewers lead, 18.42% against 3.75% (Table 4).
- "Appearance is significant for human viewers, but not for the automated system" (Sec. 5) compares unlike inputs: AAM parameters for the machine, the original video for viewers (Sec. 3.1).
- Table 4 gives the machine 80.27% phones but 3.75% words; with about three phones per monosyllable and independent errors, that phone rate would get about half the words right<!--calc-->. Phone and viseme scoring is not stated (Secs. 4.2-4.3).
- A VCV gain at p < 0.07 is called "significant" (Sec. 4.3.2).

## What the field needs next

- M06: test shape-only and full features on all 26 letters with per-talker and pooled AAMs, separating class count from model scope; the authors propose the first half (Sec. 3.3).
- M12: show viewers AAM renderings of shape and appearance, not the original video, so both sides receive the same information.
- M12: give viewers the machine's exposure to each talker, and report per-item agreement.

## Questions for the authors

- How were phone and viseme accuracy scored for the machine and for viewers: alignment, insertions and deletions?
- Was the 16-state topology chosen on the same leave-one-out folds that give Table 1?
- Was the repetition shown to viewers also a test fold for the machine?
- Which test gives the p-values in Tables 1-4: paired per participant, or pooled responses?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2009-09 (AVSP 2009, 10-13 September 2009): 76 prior (before 2009-03) plus one decoder outside the collection found through a prior decoder's citation [[2]](#ref-2), 77 prior in all; 7 [concurrent] (2009-03 to 2010-03); 783 [later]. Matthews et al. 2002 [[9]](#ref-9) is merged with its conference version [[5]](#ref-5).

- M12 human-lipreader-baseline (topic table, appended). Inclusion rule: studies that place machine lipreading and human lipreaders reading the same test items on the same metric; quoted literature values and listening tests excluded. Collection counts: slot-filled 6960, keyword matches 64 unique studies. Prior keyword matches (main text, of 76): human lipreaders 14, human and machine together 4. Checked design labels (of 77): humans measured on the decoder's own items 1 [[2]](#ref-2); human figure quoted from another paper on the same database 3, among them [[4]](#ref-4); humans on other stimuli or without a visual-only condition 2 [[10]](#ref-10), [[11]](#ref-11); no human panel 71 (10 labelled at the matching passage, 61 with no keyword match); viewers shown a rendering of the machine's features 0. [Concurrent] (of 7): 1 [[7]](#ref-7). [Later] same-item comparisons: 5, including [[3]](#ref-3). Usual design: no human panel on the decoder's items, 71 of 77. Read: [[2]](#ref-2), [[4]](#ref-4), [[10]](#ref-10), [[11]](#ref-11) (prior), [[7]](#ref-7) ([concurrent]), [[3]](#ref-3) ([later]). Known-item recall 1.0 in this review (3 of 3); 0.8 in the topic table.
- M06 aam-shape-versus-appearance-features. Inclusion rule: decoders of the same population whose own experiment trains one recognizer on the same data and split with shape-only lip features and with appearance-bearing features and reports both; cross-dataset comparisons excluded. Collection counts: slot-filled 7345, keyword matches 193 unique studies. Prior keyword matches (main text, of 76): AAM 7, ASM or lip contour 35, shape-versus-appearance wording 3, speaker-dependent 16, letters 11. Recall sample: all 10 prior decoders matching the AAM or comparison keywords plus 2 contour or geometric decoders, each given a design label; same design found in 2. Checked design count: matched comparisons 2 of 77 [[4]](#ref-4), [[5]](#ref-5), both favouring appearance; with speaker-specific AAMs 0. [Concurrent]: 2 [[8]](#ref-8), [[6]](#ref-6). Usual design: appearance-bearing features, 2 of 2 matched comparisons. Read: [[5]](#ref-5), [[4]](#ref-4) (prior), [[8]](#ref-8), [[6]](#ref-6) ([concurrent]). Known-item recall 1.0 (the one cited decoder, [[9]](#ref-9)).

## References

Numbered by first citation. BibTeX in the same order and keys: [comparison-of-human-and-machine-based-lip-reading.bib](comparison-of-human-and-machine-based-lip-reading.bib).

1. <a id="ref-1"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 86-89. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> Target. [wiki: isca-hilder09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)
2. <a id="ref-2"></a>Movellan, J. R. “Visual Speech Recognition with Stochastic Networks.” *Advances in Neural Information Processing Systems 7 (NIPS 1994)*, 1995, 851-858. <https://papers.nips.cc/paper/1994/hash/7b13b2203029ed80337f27127a9f1d28-Abstract.html> Prior; humans and HMM on the same Tulips1 sample.
3. <a id="ref-3"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Later; professional lipreaders against the model on one held-out set. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
4. <a id="ref-4"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape against intensity on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
5. <a id="ref-5"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP 1998)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM against AAM on AVLetters; conference version of the paper's reference [5]. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
6. <a id="ref-6"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Concurrent; same group; AAM shape against appearance on GRID. [concurrent] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
7. <a id="ref-7"></a>Ma, Z., Leijon, A. “Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models.” *Interspeech 2009*, 2009, 812-815. doi:[10.21437/Interspeech.2009-60](https://doi.org/10.21437/Interspeech.2009-60). Concurrent; visual-only HMM against listeners on the same consonants. [concurrent] [wiki: isca-ma09_avcon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avcon/article.md)
8. <a id="ref-8"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Concurrent; AAM shape-only against shape and texture on CUAVE. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
9. <a id="ref-9"></a>Matthews, I., Cootes, T. F., Bangham, J. A., Cox, S., Harvey, R. “Extraction of Visual Features for Lipreading.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2002, 24(2), 198-213. doi:[10.1109/34.982900](https://doi.org/10.1109/34.982900). Prior; the paper's reference [5]; journal version of Matthews et al. 1998.
10. <a id="ref-10"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant confusion structure based on machine classification of visual features in continuous speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; machine and human confusions on different stimuli. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
11. <a id="ref-11"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; human listeners audio-only and audio-visual. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
