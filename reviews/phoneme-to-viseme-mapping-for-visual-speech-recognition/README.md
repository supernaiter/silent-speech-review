# Phoneme-to-Viseme Mapping for Visual Speech Recognition

Luca Cappelletta, Naomi Harte. Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012), pp. 322-329, 2012. [doi:10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read TIMIT sentences | Read speech |  | ● Standard (No user training action.) |
| M02 Teacher signal | Forced-aligned viseme labels | Forced-alignment labels |  | ● Standard (Same labelling as the 2011 pipeline.) |
| M03 Train / calibrate | Selection data not stated | No named selection set |  | ✕ Not reported (Feature search on Jeffers; other maps asserted similar.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (Audio unused at test.) |
| M05 Sensing | VidTIMIT camera, mouth ROI | Camera mouth ROI |  | ● Standard (ROI from the 2010 tracker.) |
| M06 Decoding | PCA, DCT or optical flow; HMMs | Hand-crafted features, HMMs |  | ● Standard (DCT added to the 2011 pipeline.) |
| M07 Runtime aids | None | None |  | ● Standard (Raw unit recognition.) |
| M08 Output | Five maps, 11-15 visemes + silence | Viseme units named, 95 prior decoders | 14 of 95 | ● Standard (Unit inventories compared before (2 prior); no repetition across corpora or splits.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Map-specific viseme transcriptions | Corpus references |  | ● Standard (Reference label count differs per map.) |
| M12 Evaluation | Corr, Acc; disjoint speakers; no spread | Speaker-independent named, 95 prior decoders | 41 of 95 | ● Standard (Class count and class priors differ per map.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device constraints.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the recognition unit (M08), scoring five phoneme-to-viseme maps as HMM units on VidTIMIT. That is standard, not ahead: the result rests on one corpus, one split and no spread (Sec. 4.1, Figs. 3-4), unit inventories had been compared before [[2]](#ref-2), [[3]](#ref-3), and it repeats the four-map ranking of the authors' own predecessor [[4]](#ref-4). The abstract credits a linguistically motivated set, but the authors attribute Jeffers' lead to fewer, larger classes (Sec. 5.2, Sec. 6) and concede that class counts differ (Sec. 2), so the correctness figures cannot separate map origin from class count. Feature settings were searched on Jeffers, with other maps only asserted to give "similar results" (Sec. 4.2). Later word-level studies rank whole Jeffers below other pairings [[5]](#ref-5), [[6]](#ref-6), and phonemes beat visemes on TCD-TIMIT word accuracy [[7]](#ref-7).

## Against the field, component by component

### M08 Output: viseme inventory as the recognition unit

**Usual approach:** of 95 prior lip-reading decoders (mention counts, Appendix), 14 name viseme units, 14 phoneme units, 73 neither; 2 compare unit inventories [[2]](#ref-2), [[3]](#ref-3). The paper scores five maps (Table 6).

**State of the art:** Thangthai et al. (2017) [[7]](#ref-7), TCD-TIMIT speaker-independent (39 training, 17 test talkers): 38 phoneme units reach 42.97% word accuracy against 19.15% for 13 viseme units (CD-DNN, Eigenlips, lexicon and word bigram LM). USR 2.0 Huge (2026; about 2,500 h unlabelled data) reaches 17.6% WER on LRS3 with 1,000 SentencePiece tokens [[8]](#ref-8). No numeric gap is drawn: corpus, metric and class counts differ.

The authors' predecessor [[4]](#ref-4), cited by the target as earlier work, ran Jeffers, Neti, Hazen and Bozkurt through the same tracker, labels and HTK models (PCA, Table 2: Jeffers 60.1%, Hazen 46.1%, Neti 46.3%, Bozkurt 41.8%); ICPRAM 2012 adds Lee, DCT, accuracy and a speaker-disjoint 297/113 split. Xue et al. compared phoneme and two viseme units for consonant classification from facial markers (one talker) [[2]](#ref-2); Saenko et al. compared articulatory-feature with viseme classifiers [[3]](#ref-3). Later studies pair vowel and consonant maps: Lee vowels with Jeffers consonants score best on AVLetters2 [[5]](#ref-5); on RMAV Jeffers vowels rank second and coarser sets do better [[6]](#ref-6), which agrees with the authors' class-count explanation. Verdict: standard; as the authors note (Sec. 5.2), class count explains the ranking.

### M03 Training: selection data for mixture counts

**Usual approach:** most prior decoders name no selection set (7 of 95 do; Appendix); the target selects per-class mixture counts by Viterbi recognition "to monitor system performance" (Sec. 4.2) without naming the data.

**State of the art:** Thangthai et al. (2017) use TCD-TIMIT's fixed training and test lists [[7]](#ref-7).

Feature parameters were searched on Jeffers (Sec. 4.2; PCA and optical flow in [[4]](#ref-4)); the authors state that other maps gave similar results but do not show them (Sec. 4.2). Verdict: not reported; the selection data are unstated.

### M12 Evaluation: scoring maps of different sizes

**Usual approach:** of 95 prior decoders (Appendix), 41 name speaker-independent evaluation, 23 speaker-dependent, 44 neither, 24 a spread or significance test, 4 a chance or guessing rate. The target's disjoint-speaker split without spread is common practice.

**State of the art:** Thangthai et al. (2017) [[7]](#ref-7): 44.61% speaker-independent viseme accuracy on TCD-TIMIT (Neti visemes, CD-GMM + SAT, Eigenlips), against 34.77% for the corpus's mono-viseme DCT HMM baseline as reported there. Bear et al. (2014) [[5]](#ref-5) call viseme recognition "not a fair test since each viseme set has a different number of visemes" and score words.

The same 113 test sentences give T = 3523 reference labels under Jeffers and T = 3662 under Neti (Figs. 5-6), hence 61.0% versus 51.0% correctness for 3-state optical flow<!--calc-->. Jeffers /I and /J cover 31.46% and 21.10% of spoken English (Table 1), 52.56% together<!--calc-->. The 2011 guessing rate, the reciprocal of class count (8.33% to 6.25%) [[4]](#ref-4), ignores such skew. Verdict: standard; with class counts differing, this yardstick does not rank maps [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read TIMIT sentences | Read speech | – | standard |
| M02 Training-only supervision | Forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Selection data not stated | No named selection set | – | not reported |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | VidTIMIT camera, mouth ROI | Camera mouth ROI | – | standard |
| M06 Processing and decoding | PCA, DCT or optical flow; HMMs | Hand-crafted features, HMMs | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Five maps, 11-15 visemes + silence | Viseme units named, 95 prior decoders (14) | [[7]](#ref-7) (2017): 42.97% vs 19.15% word accuracy, phonemes vs visemes | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Map-specific viseme transcriptions | Corpus references | – | standard |
| M12 Evaluation | Corr, Acc; disjoint speakers; no spread | Speaker-independent named, 95 prior decoders (41) | [[7]](#ref-7) (2017): 44.61% SI viseme accuracy | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract's "linguistically motivated viseme set" invites a causal reading that the authors' own analysis does not support (Sec. 5.2, Sec. 6); Lee is linguistic only by assumption (Sec. 2).
- The 2011 predecessor is cited only for settings (Sec. 1, 3, 4.2), not as a four-map comparison with the same ranking. Table 6 says Jeffers clusters 43 phonemes, but Table 1 lists 50 with /ao/ in two classes<!--calc-->.
- One split of 113 test sentences, no spread reported, bar plots only (Figs. 3-4), "significant" without a test (Sec. 5.1), and "little better than a guess rate" (Sec. 5.2) with the rate only implied by class counts (Fig. 4 caption).

## What the field needs next

- M08 and M12: score every map on a common output (words through a lexicon, or phonemes), with chance from each map's class priors.
- M03: tune features and mixture counts per map on held-out speakers before ranking maps.
- M12: rerun the maps on TCD-TIMIT's speaker-independent lists with per-speaker spread.

## Questions for the authors

- Were mixture counts per viseme class selected on the 113 test sentences or on held-out training data?
- What are the numeric correctness and accuracy values behind Figs. 3-4?
- Can the parameter searches for the other maps, reported as similar in Sec. 4.2, be shown?
- How are adjacent identical visemes merged in the reference transcriptions?

## Appendix: literature search

Population for all topics: one filtered lip-reading decoder population (camera input with lip reading, VSR or AVSR in the ledger or title; perception, neuroimaging, synthesis, enhancement and survey items removed; versions merged by ledger key and real title). Target first public 2012-02 (ICPRAM 2012, 6-8 February 2012): prior before 2011-08, [concurrent] 2011-08 to 2012-08, [later] after 2012-08. Population: 95 prior, 6 [concurrent], 768 [later]. All design counts are full-text pattern matches (mention counts, upper bounds); a study counts under every design its text names.

**M08 viseme-map-recognition-units.** Inclusion rule: decoders of the population classified by the recognition unit their text names (viseme units, phoneme units, continuous speech, data-driven viseme derivation, comparison of two or more viseme sets as recognition units). Ledger: slot-filled 3,268 unique studies; pattern match 139 unique studies. Prior (95): viseme named 31, viseme units 14, phoneme units 14, both 6, neither 73, data-driven viseme derivation 7; continuous speech 49, of which viseme units 6, phoneme units 7, neither 40; comparison of unit inventories 2: [[2]](#ref-2) (marker-based consonant classification for synthesis, one talker; in the population through its ledger entry) and [[3]](#ref-3) (articulatory-feature versus viseme classifiers). [Concurrent] (6): viseme units 1, comparison 0; the authors' predecessor [[4]](#ref-4) (first public 2011-08-29) is [concurrent] by date and cited by the target as earlier work. Other works in the target's reference list compare viseme definitions outside recognition (Hilder et al. 2010; Bozkurt et al. 2007) or use one inventory (Hazen et al. 2004; Neti et al. 2000; Goldschen et al. 1994). [Later] (768): viseme units 93, phoneme units 95, viseme-set comparison by pattern 8. Usual design: viseme units named (14 of 95, pattern match). Read in full: [[4]](#ref-4). Read in the passages holding the design or value: [[2]](#ref-2), [[3]](#ref-3) (priors); [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) ([later], state of the art); [[9]](#ref-9) (data-driven Spanish visemes, about 58% viseme recognition with 20 visemes), [[8]](#ref-8). Known-item recall 1.0 (4 seeds).

**M12 lipreading-speaker-dependence-protocol** (published table, appended). Inclusion rule: the same population, classified by evaluation partition, reported spread or significance test, named selection set and stated chance or guessing rate. Ledger: slot-filled 6,960; pattern match 975 unique studies. Prior (95): speaker-independent 41, speaker-dependent 23, both 13, neither 44, spread or significance 24, validation or development set 7, chance or guessing rate 4. [Concurrent] (6): speaker-independent 2, speaker-dependent 1, spread 2, selection set 0, chance 0. [Later] (768): speaker-independent 254, speaker-dependent 203, spread 288, selection set 240, chance 32. Usual design: speaker-independent evaluation named (41 of 95, pattern match). State of the art read: [[7]](#ref-7).

M03 has no topic audit; its selection-set count is the M12 count above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Target. [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
2. <a id="ref-2"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant Confusion Structure Based on Machine Classification of Visual Features in Continuous Speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; unit-inventory comparison (marker-based consonant classification). [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
3. <a id="ref-3"></a>Saenko, K., Livescu, K., Glass, J., Darrell, T. “Multistream Articulatory Feature-Based Models for Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2009, 31(9), 1700-1707. doi:[10.1109/TPAMI.2008.303](https://doi.org/10.1109/TPAMI.2008.303). Prior; articulatory-feature versus viseme units; journal form of Saenko 2004, cited by the target. [wiki: rs-19574628-saenko](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-19574628-saenko/article.md)
4. <a id="ref-4"></a>Cappelletta, L., Harte, N. “Viseme Definitions Comparison for Visual-Only Speech Recognition.” *19th European Signal Processing Conference (EUSIPCO 2011)*, 2011, 2109-2113. doi:[10.5281/zenodo.42653](https://doi.org/10.5281/zenodo.42653). The authors' predecessor with the same pipeline and four maps; cited by the target as earlier work. [concurrent]
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014), Lecture Notes in Computer Science*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Later map comparison on a word-level yardstick. [later] [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
6. <a id="ref-6"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Later map comparison including continuous speech (RMAV). [later] [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
7. <a id="ref-7"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing phonemes and visemes with DNN-based lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). State of the art for M08 and M12. [later] [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Sub-word output units today (USR 2.0). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISAPP 2017)*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Later data-driven viseme vocabulary for Spanish continuous speech. [later] [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)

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
- [`components/M08/viseme-map-recognition-units.csv`](../../components/M08/viseme-map-recognition-units.csv): M08 topic "viseme-map-recognition-units", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect](../audio-visual-speech-recognition-incorporating-facial-depth-information-captured-by-the-kinect/) (2012). First audio-visual recogniser fed by an active depth sensor, with the group's concurrent PETRA paper; on its own digit corpus depth added under a point over video, too little to show it helps.
- [Articulatory Synthesis of French Connected Speech from EMA Data](../articulatory-synthesis-of-french-connected-speech-from-ema-data/) (2013). No shared measure at publication: listeners rated its physics-based resynthesis of 10 French sentences 2.58 of 5 for intelligibility, with no baseline and timing taken from transcripts and audio.
- [Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA](../speech-synthesis-parameter-generation-for-the-assistive-silent-speech-interface-mvoca/) (2011). No shared parameter set: linear prediction of two formants from magnet sensors, r 0.56 and 0.71 for one speaker, no audio; earlier work mostly used non-linear mappings and output speech.
- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
