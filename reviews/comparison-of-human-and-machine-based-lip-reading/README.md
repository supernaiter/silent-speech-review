# Comparison of human and machine-based lip-reading

Sarah Hilder, Richard Harvey, Barry-John Theobald. Auditory-Visual Speech Processing (AVSP 2009), Norwich, UK, pp. 86-89, 2009. [ISCA Archive](https://www.isca-archive.org/avsp_2009/hilder09_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Letters A-F, five talkers; one talker's words and nonsense words | Read words or letters |  | ● Standard (A-F subset of AVLetters2; seven repetitions per letter and talker.) |
| M02 Teacher signal | Hand-marked phone boundaries for the word task | Forced-alignment or hand labels |  | ● Standard (Segmented from visual gestures (Sec. 4.2).) |
| M03 Train / calibrate | One AAM per talker; speaker-dependent HMMs | Speaker-dependent training |  | ● Standard (No held-out talker.) |
| M04 Use-time act | Offline, silent video | Offline |  | ● Standard (Voiced speech viewed without audio.) |
| M05 Sensing | HD camera, full frontal face | Camera mouth region |  | ● Standard (50 Hz for letters, 25 Hz for words.) |
| M06 Decoding | AAM shape alone against shape and appearance; HTK HMMs | Matched comparisons favour appearance (2 of 2) | 2 of 2 | ● Standard (No gain on six letters; phone and viseme gains on words.) |
| M07 Runtime aids | No word list for the machine | Varies by task; no count |  | ● Standard (Authors credit the viewers' word-level lead to it (Sec. 4.3.3).) |
| M08 Output | Letters, words, phones, visemes | Word or letter labels |  | ● Standard (Phone and viseme scoring unstated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted letters and word lists | Prompt transcripts |  | ● Standard (Viseme classes from Walden et al.) |
| M12 Evaluation | 17 untrained and 19 briefly trained viewers on a one-repetition subset of the machine's test items; point-light shape stimuli | No human panel; humans on the decoder's own items in 1 of 77 prior | 1 of 77 | ● Standard (Machine trained on the test talkers; point-lights confound shape with familiarity.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device constraints.) |

</details>

## Verdict

The letters are the A-F subset of the group's AVLetters2 recordings [[1]](#ref-1), on which no earlier result exists: the machine scores 74.29% with shape alone and 75.24% with shape and appearance against 42.9% and 71.6% for 17 untrained viewers (Table 1) [[2]](#ref-2). Among 77 earlier decoders, the only same-sample comparison had an HMM level with six untrained viewers on four digits (89.58% against 89.93%) but behind three trained ones (95.49%) [[3]](#ref-3); the closest later match to the word task puts a VSR model at 0.65 WER against 0.83 for human lipreaders on the same 2,189 isolated words [[4]](#ref-4). Both changed components are standard. Point-lights rendered from the machine's shape model (M12) are the one new design; the appearance viewers saw the original video (Sec. 3.1). The finding that appearance adds little for the machine (M06) contradicts both earlier matched comparisons [[5]](#ref-5), [[6]](#ref-6) and the group's [concurrent] GRID study [[7]](#ref-7), and the paper's own phone and viseme scores reverse it (Table 4). Neither experiment shows a like-for-like machine advantage: the letter lead is significant only with shape-only displays of talkers the machine had trained on, as the authors note (Sec. 4), and the phone lead compares viewers' written words with a lexicon-free phone recognizer (Sec. 4.3.3).

## Against the field, component by component

### M12 Evaluation: human lipreaders on the machine's test items

**Usual approach:** no human panel; only 1 of 77 earlier decoders measured humans on its own test sample (Appendix): Movellan's six untrained viewers at 89.93% against 89.58% for the HMM, with three trained hearing-impaired viewers at 95.49%, "significantly better than our network" [[3]](#ref-3).
**State of the art:** in 2026, on 2,189 isolated words, a VSR model at 0.65 WER against 0.83 for human lipreaders on the same items [[4]](#ref-4); in 2018, professionals at 92.9% WER on a 274-clip subset, against 40.9% for a model with a language model on the full test set [[8]](#ref-8).

None of the 77 earlier decoders shows viewers a rendering of the machine's own features (Appendix), so the point-light condition is new, but it confounds shape with familiarity: the authors judge it "more likely" that viewers are not used to point-lights (Sec. 3.3). The machine trained on the other repetitions of each talker (Sec. 3.2) while viewers were untrained; the authors concede this and say speaker-independent features are "not yet available" (Sec. 4). The machine's figure averages all folds (Table 1), not the one repetition per letter and talker viewers saw (Sec. 3.2). Verdict: standard, because of the familiarity confound and an appearance arm that is not feature-matched.

### M06 Visual features: AAM shape alone against shape and appearance

**Usual approach:** in both earlier matched comparisons (2 of 77 decoders, Appendix) appearance-bearing features win: Luettin et al. on Tulips1 [[5]](#ref-5) and Matthews et al. on 26 AVLetters letters, 26.9% for ASM shape against 41.9% for the AAM [[6]](#ref-6). The paper uses per-talker AAMs, as the group's AVLetters2 work did on all 26 letters [[1]](#ref-1), and adds a shape-only arm.
**State of the art:** in 2009, the [concurrent] GRID study with 15 held-out speakers gives word accuracy 0.42 for shape against 0.62 for appearance and 0.65 combined [[7]](#ref-7); [concurrent] CUAVE digits give 74% with three shape coefficients against 83% with shape and texture [[9]](#ref-9).

The authors blame the six-class task (Sec. 3.3); a second difference goes unmentioned: Matthews et al. fitted one model across all ten talkers [[10]](#ref-10), whereas a per-talker AAM puts more of each talker's articulation into its shape modes<!--calc-->. The 0.95-point letter gain<!--calc--> comes with no spread across folds (Table 1). On words, appearance raises phones from 72.97% to 80.27% and visemes from 88.11% to 91.6%, though word accuracy falls from 5% to 3.75% (Table 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Letters A-F, five talkers; one talker's words and nonsense words | Read words or letters | – | standard |
| M02 Training-only supervision | Hand-marked phone boundaries for the word task | Forced-alignment or hand labels | – | standard |
| M03 Training and adaptation | One AAM per talker; speaker-dependent HMMs | Speaker-dependent training | – | standard |
| M04 Use-time action | Offline, silent video | Offline | – | standard |
| M05 Sensors | HD camera, full frontal face | Camera mouth region | – | standard |
| M06 Processing and decoding | AAM shape alone against shape and appearance; HTK HMMs | Matched comparisons favour appearance (2 of 2) (2) | – | standard |
| M07 Lexicon and LM | No word list for the machine | Varies by task; no count | – | standard |
| M08 Output | Letters, words, phones, visemes | Word or letter labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted letters and word lists | Prompt transcripts | – | standard |
| M12 Evaluation | 17 untrained and 19 briefly trained viewers on a one-repetition subset of the machine's test items; point-light shape stimuli | No human panel; humans on the decoder's own items in 1 of 77 prior (1) | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- "The automated system outperforms human lip-readers" (Abstract): with full video the gap is 3.6 points<!--calc-->, not significant by the authors' own test (Sec. 3.3), and on whole words viewers lead, 18.42% against at most 5% (Table 4).
- Table 4 gives the machine 80.27% phones but 3.75% words; with about three phones per monosyllable and independent errors, that phone rate would get about half the words right<!--calc-->. Phone and viseme scoring is not stated (Secs. 4.2-4.3), nor the level at which p < 0.02 holds.
- A VCV gain at p < 0.07 is called "significant" (Sec. 4.3.2).

## What the field needs next

- M06: add a shape-only arm to the 26-letter AVLetters2 recognizer [[1]](#ref-1), with per-talker and pooled AAMs, separating class count from model scope.
- M12: show viewers AAM renderings of shape and appearance, not the original video.
- M12: give viewers the machine's exposure to each talker, and report per-item agreement.

## Questions for the authors

- How were phone and viseme accuracy scored for the machine and for viewers: alignment, insertions and deletions?
- Was the 16-state topology chosen on the same leave-one-out folds that give Table 1?
- What is the machine's accuracy on the 30 items per stimulus type that viewers saw?
- Which test gives the p-values in Tables 1-4: paired per participant, or pooled responses?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2009-09 (AVSP 2009, 10-13 September 2009): 76 prior (before 2009-03) plus one decoder outside the collection found through a prior decoder's citation [[3]](#ref-3), 77 prior in all; 7 [concurrent] (2009-03 to 2010-03); 783 [later]. Matthews et al. 2002 [[10]](#ref-10) is merged with its conference version [[6]](#ref-6).

- M12 human-lipreader-baseline (topic table, appended). Inclusion rule: studies that place machine lipreading and human lipreaders reading the same test items on the same metric; quoted literature values and listening tests excluded. Collection counts: slot-filled 6960, keyword matches 64 unique studies. Prior keyword matches (main text, of 76): human lipreaders 14, human and machine together 4. Checked design labels (of 77): humans measured on the decoder's own items 1 [[3]](#ref-3); human figure quoted from another paper on the same database 3, among them [[5]](#ref-5); humans on other stimuli or without a visual-only condition 2 [[11]](#ref-11), [[12]](#ref-12); no human panel 71 (10 labelled at the matching passage, 61 with no keyword match); viewers shown a rendering of the machine's features 0. [Concurrent] (of 7): 1 [[13]](#ref-13). [Later] same-item comparisons: 5, including [[8]](#ref-8) and [[4]](#ref-4). Usual design: no human panel on the decoder's items, 71 of 77. Read: [[3]](#ref-3), [[5]](#ref-5), [[11]](#ref-11), [[12]](#ref-12), [[1]](#ref-1) (prior), [[13]](#ref-13) ([concurrent], HMM scored on its training recordings), [[8]](#ref-8), [[4]](#ref-4) ([later]). Known-item recall 1.0 in this review (3 of 3); 0.8 in the topic table.
- M06 aam-shape-versus-appearance-features. Inclusion rule: decoders of the same population whose own experiment trains one recognizer on the same data and split with shape-only lip features and with appearance-bearing features and reports both; cross-dataset comparisons excluded. Collection counts: slot-filled 7345, keyword matches 193 unique studies. Prior keyword matches (main text, of 76): AAM 7, ASM or lip contour 35, shape-versus-appearance wording 3, speaker-dependent 16, letters 11. Recall sample: all 10 prior decoders matching the AAM or comparison keywords plus 2 contour or geometric decoders, each given a design label; same design found in 2. Checked design count: matched comparisons 2 of 77 [[5]](#ref-5), [[6]](#ref-6), both favouring appearance; with speaker-specific AAMs 0. [Concurrent]: 2 [[9]](#ref-9), [[7]](#ref-7). Usual design: appearance-bearing features win 2 of 2 matched comparisons; the group's per-talker AAM recognizer on all 26 AVLetters2 letters has no shape-only arm [[1]](#ref-1). Read: [[6]](#ref-6), [[5]](#ref-5) (prior), [[9]](#ref-9), [[7]](#ref-7) ([concurrent]). Known-item recall 1.0 (the one cited decoder, [[10]](#ref-10)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; same group; AVLetters2 corpus and per-talker AAM letter recognizer. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
2. <a id="ref-2"></a>Hilder, S., Harvey, R., Theobald, B. “Comparison of human and machine-based lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 86-89. <https://www.isca-archive.org/avsp_2009/hilder09_avsp.html> Target. [concurrent] [wiki: isca-hilder09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hilder09_avsp/article.md)
3. <a id="ref-3"></a>Movellan, J. R. “Visual Speech Recognition with Stochastic Networks.” *Advances in Neural Information Processing Systems 7 (NIPS 1994)*, 1995, 851-858. <https://papers.nips.cc/paper/1994/hash/7b13b2203029ed80337f27127a9f1d28-Abstract.html> Prior; humans and HMM on the same Tulips1 sample.
4. <a id="ref-4"></a>Jain, R., Harte, N. “The Lipreading Gap: Do VSR Models Perceive Visual Speech Like Human Lipreaders?.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2498](https://doi.org/10.21437/Interspeech.2026-2498). arXiv:[2606.07435](https://arxiv.org/abs/2606.07435). Later; humans and VSR models on the same isolated words. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/the-lipreading-gap-do-vsr-models-perceive-visual-speech-like-human-lipreaders) [wiki: arxiv-2606.07435](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435/article.md) [wiki: arxiv-2606-07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-07435-lipgap/article.md) [wiki: arxiv-2606.07435-lipgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.07435-lipgap/article.md) [wiki: isca-jain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jain26_interspeech/article.md)
5. <a id="ref-5"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; shape against intensity on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
6. <a id="ref-6"></a>Matthews, I., Cootes, T., Cox, S., Harvey, R., Bangham, J. A. “Lipreading Using Shape, Shading and Scale.” *Auditory-Visual Speech Processing (AVSP 1998)*, 1998. <https://www.isca-archive.org/avsp_1998/matthews98_avsp.html> Prior; ASM against AAM on AVLetters; conference version of the paper's reference [5]. [wiki: isca-matthews98_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews98_avsp/article.md)
7. <a id="ref-7"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing Visual Features for Lipreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> Concurrent; same group; AAM shape against appearance on GRID. [concurrent] [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)
8. <a id="ref-8"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Interspeech 2019*, 2019, 4135-4139. doi:[10.21437/Interspeech.2019-1669](https://doi.org/10.21437/Interspeech.2019-1669). arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). Later; professional lipreaders against the model on one held-out set. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: arxiv-1807.05162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.05162/article.md) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
9. <a id="ref-9"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Concurrent; AAM shape-only against shape and texture on CUAVE. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
10. <a id="ref-10"></a>Matthews, I., Cootes, T. F., Bangham, J. A., Cox, S., Harvey, R. “Extraction of Visual Features for Lipreading.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2002, 24(2), 198-213. doi:[10.1109/34.982900](https://doi.org/10.1109/34.982900). Prior; the paper's reference [5]; journal version of Matthews et al. 1998.
11. <a id="ref-11"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant confusion structure based on machine classification of visual features in continuous speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; machine and human confusions on different stimuli. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
12. <a id="ref-12"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; human listeners audio-only and audio-visual. [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
13. <a id="ref-13"></a>Ma, Z., Leijon, A. “Human Audio-Visual Consonant Recognition Analyzed with Three Bimodal Integration Models.” *Interspeech 2009*, 2009, 812-815. doi:[10.21437/Interspeech.2009-60](https://doi.org/10.21437/Interspeech.2009-60). Concurrent; visual-only HMM against listeners on the same consonants. [concurrent] [wiki: isca-ma09_avcon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma09_avcon/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/aam-shape-versus-appearance-features.csv`](../../components/M06/aam-shape-versus-appearance-features.csv): M06 topic "aam-shape-versus-appearance-features", every candidate paper with its decision (7345 slot-filled, 193 pattern match, usual design in 2, 5 read in full)
- [`components/M12/human-lipreader-baseline.csv`](../../components/M12/human-lipreader-baseline.csv): M12 topic "human-lipreader-baseline", every candidate paper with its decision (6960 slot-filled, 64 pattern match, usual design in 40, 116 read in full)


## More reviews in Lip & face video

- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Information Theoretic Feature Extraction for Audio-Visual Speech Recognition](../information-theoretic-feature-extraction-for-audio-visual-speech-recognition/) (2009). Its 92.0% connected-digit accuracy at 10 dB babble noise has no matched comparison; the redundancy-aware selection comes from the authors' 2007 paper, which this article extends.
- [Multistream Articulatory Feature-Based Models for Visual Speech Recognition](../multistream-articulatory-feature-based-models-for-visual-speech-recognition/) (2009). Beats the authors’ own 2005 results on the same data (rank 125.6 vs 149.4; 79% vs 65.8%), via a teeth feature and retrained classifiers; one or two speakers, no tests.
- [Voice activity detection based on fusion of audio and visual information](../voice-activity-detection-based-on-fusion-of-audio-and-visual-information/) (2009). No shared measure: 4.7% clean and 8.0% at 0 dB detection error on its own corpus, but weights were tuned on test results and the fusion ranking shifts with noise and confounds features.
- [A robust audio-visual speech recognition using audio-visual voice activity detection](../a-robust-audio-visual-speech-recognition-using-audio-visual-voice-activity-detection/) (2010). No shared measure: an audio-visual speech detector before audio-visual digit recognition adds 3.3 and 1.4 points at 5 dB, but the pairing existed in 2009 and the gains carry no spread or test.
- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
