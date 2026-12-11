# Which phoneme-to-viseme maps best improve visual-only computer lip-reading?

Helen L. Bear, Richard W. Harvey, Barry-John Theobald, Yuxuan Lan. Advances in Visual Computing (ISVC 2014), LNCS 8888, pp. 230-239, 2014. [doi:10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22) · [arXiv:1710.01093](https://arxiv.org/abs/1710.01093)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Alphabet letters, four talkers | Read words or sentences |  | ● Standard (AVLetters2, seven recitations of the alphabet per talker.) |
| M02 Teacher signal | Flat-start, forced-aligned viseme labels | Forced-alignment labels |  | ● Standard (Phonetic transcripts rewritten per map.) |
| M03 Train / calibrate | Per-talker maps from phoneme-recogniser confusions | Published speaker-independent maps; per-talker confusion maps 0 of 112 prior | 0 of 112 | ● Standard (Narrows Goldschen's talker-specific phone-model clustering; significant gains for 2 of 4 talkers.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (Isolated letters.) |
| M05 Sensing | Face AAM shape and appearance | Camera mouth region |  | ● Standard (Same features as the group's AVLetters2 work.) |
| M06 Decoding | HTK viseme HMMs, five states | HMM on hand-crafted features |  | ● Standard (Five mixtures per state.) |
| M07 Runtime aids | Word network not stated | Word network or grammar stated |  | ✕ Not reported (Viseme-to-letter decoding unstated.) |
| M08 Output | 120 published map pairings; per-talker maps | Published viseme units; viseme sets compared in 2 of 112 prior | 2 of 112 | ● Standard (Lee named best; Table 3 ranks Hazen consonants higher.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Viseme transcripts per map, garbage class | Corpus transcripts |  | ● Standard (Unmapped phonemes go to /gar/.) |
| M12 Evaluation | Seven-fold CV, one standard error | Cross-validation with spread |  | ● Standard (No named significance test.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device constraints.) |

</details>

## Verdict

At publication the paper [[1]](#ref-1) stood below the best on speaker-dependent visual-only recognition of the AVLetters2 alphabet: its best map pairing reaches about 42% word correctness (Fig. 3), whereas whole-word HMMs on the same corpus and seven-fold split, with mouth-only AAM features and an HMM topology chosen per speaker from 40 configurations, reached about 0.83-0.92 accuracy (Fig. 3a) [[2]](#ref-2), and random-forest manifold alignment reached 91.8% on a different split [[3]](#ref-3); no later speaker-dependent result on this task is higher (Appendix). Both changed components are standard. The per-talker maps built from a phoneme recogniser's confusions (M03) refine Goldschen's talker-specific clustering of recogniser phone models [[4]](#ref-4), and beat the Lee map significantly for only 2 of 4 talkers. The 120-pairing map comparison (M08) names Lee best, which Table 3 contradicts for consonants and which did not survive the group's move to continuous speech [[5]](#ref-5). The strongest confound is the unit itself: on 26 letters a map that merges /p/ and /b/ loses the B-P contrast that the 2008 whole-word classifier kept [[2]](#ref-2), so map rankings partly measure homophene ceilings<!--calc-->. With the data behind the confusion matrices unstated (Sec. 5), those gains are not separated from selection on the test folds.

## Against the field, component by component

### M03 Training and adaptation: per-talker visemes from recogniser confusions

**Usual approach:** a decoder takes a published, speaker-independent map as given; none of the 112 earlier decoders in the Appendix derives per-talker classes from a recogniser's confusion matrix and recognises with them. Outside that set, Goldschen et al. clustered one talker's 56 phone HMMs into 35 visemes [[4]](#ref-4) using an HMM similarity metric [[6]](#ref-6). Xue et al. grouped one talker's consonants from machine confusions, for synthesis rather than recognition [[7]](#ref-7), and the Hazen map came from speaker-independent clustering of phone models [[8]](#ref-8).
**State of the art:** per-talker confusion maps continued only in this group (Appendix), which found phoneme classifiers "often better" than viseme classifiers on 12 RMAV speakers in 2015 [[9]](#ref-9); pooled confusion-derived vocabularies appeared in 2017 [[4]](#ref-4).

What the paper adds is narrow: grouping by mutual confusions in each of four talkers' phoneme recognisers, against Goldschen's one-talker model clustering. Its support is thin: Fig. 4 shows all four variants below the Lee benchmark for Talker 1 (about 16-23% against about 25%) and the two mixed variants about 15 points below it for Talker 3 (about 42-44% against 59%)<!--calc-->; significant gains are for Talkers 2 and 4 only (Sec. 5). The authors concede the dataset is "rather small" (Sec. 6). Verdict: standard.

### M08 Output: published viseme maps compared as recognition units

**Usual approach:** 17 of 110 earlier decoders name viseme units in their main text, and 2 of 112 compare viseme sets as recognition or representation units: Xue et al. for one talker [[7]](#ref-7) and Cappelletta and Harte with five maps on continuous VidTIMIT speech [[8]](#ref-8) (Appendix).
**State of the art:** on continuous RMAV speech the same group found Woodward consonants with Disney vowels best in 2017 [[5]](#ref-5), both of which rank last in their class here (Table 3: 27.52% and 23.71%), and phoneme units often better than visemes in 2015 [[9]](#ref-9).

Table 3 gives Hazen consonants 32.33% against Lee's 31.55%, yet Sec. 4 names Lee best "for both consonants and vowels", although the same section pairs Hazen with Lee as the best consonants, and the best pairing uses Jeffers consonants (29.28% on average). One-point gaps sit inside one-standard-error bars, with no named test. Cappelletta and Harte had tied better recognition to fewer classes [[8]](#ref-8); here the coarsest consonant map does worst, as homophenous letter pairs predict<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Alphabet letters, four talkers | Read words or sentences | – | standard |
| M02 Training-only supervision | Flat-start, forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Per-talker maps from phoneme-recogniser confusions | Published speaker-independent maps; per-talker confusion maps 0 of 112 prior (0) | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Face AAM shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK viseme HMMs, five states | HMM on hand-crafted features | – | standard |
| M07 Lexicon and LM | Word network not stated | Word network or grammar stated | – | not reported |
| M08 Output | 120 published map pairings; per-talker maps | Published viseme units; viseme sets compared in 2 of 112 prior (2) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Viseme transcripts per map, garbage class | Corpus transcripts | – | standard |
| M12 Evaluation | Seven-fold CV, one standard error | Cross-validation with spread | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract calls visemes an assumption of "all current visual speech recognition systems"; the group's own AVLetters2 baseline models "complete words" [[2]](#ref-2).
- "The automatic method need do no worse than the Lee visemes" (Sec. 6) fails in Fig. 4 for Talker 1, where every variant is below Lee, and for the mixed variants of Talker 3.
- The confusion factor is visemes over phonemes (4/24 = 0.167 in Section 2), so the best values of 0.41-0.44 mean about 2.3-2.4 phonemes per viseme<!--calc-->, not "<∼ 2" as Section 4 says.
- Sec. 2 gives the Jeffers vowel map 23 phonemes in eight visemes; Table 3 gives 3:19.
- Tables 4 and 5 place the same phoneme in two classes in 6 of the 16 per-talker maps, breaking the many-to-one definition of Sec. 1.

## What the field needs next

- M03: build each talker's map from training-fold confusions only and test it against phoneme and whole-word units on the same held-out folds.
- M08: rank maps at a fixed class count, with each map's homophene ceiling and chance level.
- M07: state the word network that turns viseme strings into words.

## Questions for the authors


- Which data produced the phoneme confusion matrices: training folds only, or all seven repetitions including the test folds?
- What word network, dictionary or grammar maps viseme strings to letters?
- Which four of the five AVLetters2 talkers were used?
- Which test supports "significant" in Sec. 4-5?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2014-12 (ISVC 2014, 8-10 December 2014): 110 prior (before 2014-06) plus two decoders the target cites with no source text in the collection (Hazen et al. 2004, Finn and Montgomery 1988), 112 prior in all; 13 [concurrent] (2014-06 to 2015-06), 740 [later], 1 date unresolved.

- M08 viseme-map-recognition-units (topic table, appended). Inclusion rule: decoders classified by the recognition unit their main text names, by comparison of two or more viseme sets as recognition or representation units, and by derivation of viseme classes from a machine recogniser's confusions, per talker or pooled; related-work mentions count in the keyword tier only. Collection counts: slot-filled 3268, keyword matches 139 unique studies. Prior keyword matches (main text, of 110): viseme units 17, phoneme units 16, viseme-set comparison 2, data-driven viseme derivation 10, speaker-dependent visemes 0, recogniser-confusion visemes 0, isolated words 41, AVLetters2 2. Checked design counts (of 112): viseme sets compared as units 2 [[7]](#ref-7), [[8]](#ref-8); viseme clusters from machine confusions 1 (one talker, not used as units) [[7]](#ref-7); per-talker classes from recogniser confusions used as recognition units 0. Recall sample: all 12 prior or [concurrent] decoders matching the data-driven or comparison keywords, each given a design label; same design found in 0. [Concurrent] (of 13): none derives confusion visemes. [Later]: per-talker confusion maps only in the same group's work, among them [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10); a pooled confusion-derived vocabulary in [[4]](#ref-4). AVLetters2: 2 prior and 13 later decoders name it (keyword matches); the later ones report speaker-independent, viseme-unit or survey figures, none above 91.8% speaker-dependent [[3]](#ref-3) (prior, different split, outside the collection). Usual design: published viseme units, 17 of 110 (keyword matches). Read: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3) (prior), [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), [[4]](#ref-4) (later). Known-item recall 0.6 (3 of 5 cited lip-reading decoders held in the collection).
- M03 per-talker-confusion-visemes. Inclusion rule: the same population and keyword matches (slot-filled 3268, keyword matches 139 unique studies); a decoder counts when its own experiment derives viseme classes from a machine recogniser's confusions and recognises with them. Checked: 0 of 112 prior do both; closest designs [[7]](#ref-7) (confusion clusters, one talker, no recognition with them), the clustered Hazen map tested by [[8]](#ref-8) (speaker-independent), and Goldschen et al. 1994, outside the collection (one talker's phone HMMs clustered into 35 visemes by model similarity), described in [[6]](#ref-6) and [[4]](#ref-4). Read: [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6) (prior), [[4]](#ref-4) (later).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014), Lecture Notes in Computer Science 8888*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Target. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
2. <a id="ref-2"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; same group; AVLetters2 whole-word baseline. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
3. <a id="ref-3"></a>Pei, Y., Kim, T., Zha, H. “Unsupervised Random Forest Manifold Alignment for Lipreading.” *IEEE International Conference on Computer Vision (ICCV 2013)*, 2013, 129-136. doi:[10.1109/ICCV.2013.23](https://doi.org/10.1109/ICCV.2013.23). Prior; AVLetters2 speaker-dependent accuracy, different split.
4. <a id="ref-4"></a>Fernandez-Lopez, A., Sukno, F. M. “Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading.” *Proceedings of the 12th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications (VISAPP 2017)*, 2017, 52-63. doi:[10.5220/0006102100520063](https://doi.org/10.5220/0006102100520063). arXiv:[1704.08035](https://arxiv.org/abs/1704.08035). Later; pooled confusion-derived viseme vocabulary. [later] [wiki: arxiv-1704.08035](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.08035/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Later; same group; extends the 120-map comparison to continuous speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly) [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
6. <a id="ref-6"></a>Werda, S., Mahdi, W., Ben Hamadou, A. “Lip Localization and Viseme Classification for Visual Speech Recognition.” *International Journal of Computing & Information Sciences*, 2007, 5(1). arXiv:[1301.4558](https://arxiv.org/abs/1301.4558). Prior; describes Goldschen's model-similarity viseme clustering. [wiki: arxiv-1301.4558](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1301.4558/article.md)
7. <a id="ref-7"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant confusion structure based on machine classification of visual features in continuous speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; deciding prior for M03 and M08. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
8. <a id="ref-8"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; deciding prior for M03 and M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
9. <a id="ref-9"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Later; same group. [later] [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
10. <a id="ref-10"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Later; same group; reuses the per-talker maps. [later] [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)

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
- [`components/M03/per-talker-confusion-visemes.csv`](../../components/M03/per-talker-confusion-visemes.csv): M03 topic "per-talker-confusion-visemes", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 0, 6 read in full)
- [`components/M08/viseme-map-recognition-units.csv`](../../components/M08/viseme-map-recognition-units.csv): M08 topic "viseme-map-recognition-units", every candidate paper with its decision (3268 slot-filled, 139 pattern match, usual design in 14, 7 read in full)


## More reviews in Lip & face video

- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.
- [Resolution limits on visual speech recognition](../resolution-limits-on-visual-speech-recognition/) (2014). Resolution sweep is standard: block sizes compared before, resilience replicated, but tracking stays at full resolution and Table 4 barely backs the 4-pixel threshold for T2.
- [Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions](../robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions/) (2014). No shared benchmark: only this group used its XM2VTS isolated-digit test. The stream weighting repeats the authors' 2007 method, and its 'significant' edge over another dynamic method is untested.
- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
