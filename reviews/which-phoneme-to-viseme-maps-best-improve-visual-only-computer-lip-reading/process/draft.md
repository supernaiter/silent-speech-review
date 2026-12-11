# Which phoneme-to-viseme maps best improve visual-only computer lip-reading?

Helen L. Bear, Richard W. Harvey, Barry-John Theobald, Yuxuan Lan. Advances in Visual Computing (ISVC 2014), LNCS 8888, pp. 230-239, 2014. [doi:10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22) · [arXiv:1710.01093](https://arxiv.org/abs/1710.01093)

## Verdict

At publication the paper [[1]](#ref-1) stood below the best on speaker-dependent visual-only recognition of the AVLetters2 alphabet: its best published-map average is 32.35% word correctness (Lee vowels, Table 3), whereas whole-word HMMs with the same corpus, features and split reached about 0.83-0.92 accuracy per speaker in 2008 (Fig. 3a) [[2]](#ref-2); no later viseme-unit result is higher, the same per-talker maps scoring 11.87-42.08% in 2018 [[3]](#ref-3). The per-talker maps built from a phoneme recogniser's confusions (M03) are ahead by design: no earlier decoder used such classes as recognition units (Appendix), but they beat the Lee map significantly for only 2 of 4 talkers. The 120-pairing map comparison (M08) is standard; its headline, that Lee is the best published map, conflicts with Table 3 for consonants and did not survive the group's move to continuous speech [[4]](#ref-4). The strongest confound is the unit itself: on 26 letters a map that merges /p/ and /b/ loses the B-P contrast that the 2008 whole-word classifier kept [[2]](#ref-2), so map rankings partly measure homophene ceilings<!--calc-->. With the data behind the confusion matrices unstated (Sec. 5), those gains are not separated from selection on the test folds.

## Against the field, component by component

### M03 Training and adaptation: per-talker visemes from recogniser confusions

**Usual approach:** a decoder takes a published, speaker-independent map as given; of 112 earlier decoders none derives per-talker viseme classes from a recogniser's confusions and recognises with them (Appendix). The closest are Xue et al., who grouped one talker's consonants from machine confusions for talking-face synthesis, not as recognition units [[5]](#ref-5), and the Hazen map, clustered from visual phone models and the only data-driven map of the five Cappelletta and Harte compared [[6]](#ref-6).
**State of the art:** the line continued only in this group (Appendix): on 12 RMAV speakers phoneme classifiers were "often better" than viseme classifiers (2015) [[7]](#ref-7), and the same per-talker maps scored 11.87-42.08% on AVLetters2 in 2018 [[3]](#ref-3).

The design deserves credit: talker-specific maps covering vowels and consonants, tested as the recogniser's own units, which neither deciding prior did. Its support is thin: Fig. 4 shows all four variants below the Lee benchmark for Talker 1 (about 16-23% against about 25%) and the two mixed variants about 15 points below it for Talker 3 (about 42-44% against 59%)<!--calc-->; significant gains are for Talkers 2 and 4 only (Sec. 5). The authors concede the dataset is "rather small" (Sec. 6). Verdict: ahead by design (no earlier decoder with it, both deciding priors read), with a weak, talker-dependent result.

### M08 Output: published viseme maps compared as recognition units

**Usual approach:** 17 of 110 earlier decoders name viseme units, and 2 of 112 compare viseme sets as recognition or representation units: Xue et al. for one talker [[5]](#ref-5) and Cappelletta and Harte with five maps on continuous VidTIMIT speech [[6]](#ref-6) (Appendix).
**State of the art:** on continuous RMAV speech the same group found Woodward consonants with Disney vowels best in 2017 [[4]](#ref-4), both of which rank last in their class here (Table 3: 27.52% and 23.71%), and phoneme units often better than visemes in 2015 [[7]](#ref-7).

The ranking is the weakest part. Table 3 gives Hazen consonants 32.33% against Lee's 31.55%, yet Sec. 4 names Lee best "for both consonants and vowels", and the best pairing uses Jeffers consonants (29.28%). One-point gaps sit inside one-standard-error bars, with no named test. Cappelletta and Harte had tied better recognition to fewer classes [[6]](#ref-6); here the coarsest consonant map does worst, as homophenous letter pairs predict<!--calc-->. Recommending Lee's map for "immediate use" (Sec. 6) rests on one 26-word task. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Alphabet letters, four talkers | Read words or sentences | – | standard |
| M02 Training-only supervision | Flat-start, forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Per-talker maps from phoneme-recogniser confusions | Published speaker-independent maps; per-talker confusion maps 0 of 112 prior (0) | – | ahead |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Face AAM shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK viseme HMMs, five states | HMM on hand-crafted features | – | standard |
| M07 Lexicon and LM | Word network not stated | Word network or grammar stated | – | not reported |
| M08 Output | 120 published map pairings; per-talker maps | Published viseme units; viseme sets compared in 2 of 112 prior (2) | Whole-word HMMs, about 0.83-0.92 per speaker, same corpus and split [[2]](#ref-2) | standard |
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
- Table 4 places the same phoneme in two classes (Talker 3, mixed: /A/ and /dZ/ twice), breaking the many-to-one definition of Sec. 1.
- Unmapped phonemes fall into a garbage viseme (Sec. 2), so coverage, not only grouping, moves each map's score.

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

- M08 viseme-map-recognition-units (topic table, appended). Inclusion rule: decoders classified by the recognition unit their main text names, by comparison of two or more viseme sets as recognition or representation units, and by derivation of viseme classes from a machine recogniser's confusions, per talker or pooled; related-work mentions count in the keyword tier only. Collection counts: slot-filled 3268, keyword matches 139 unique studies. Prior keyword matches (main text, of 110): viseme units 17, phoneme units 16, viseme-set comparison 2, data-driven viseme derivation 10, speaker-dependent visemes 0, recogniser-confusion visemes 0, isolated words 41, AVLetters2 2. Checked design counts (of 112): viseme sets compared as units 2 [[5]](#ref-5), [[6]](#ref-6); viseme clusters from machine confusions 1 (one talker, not used as units) [[5]](#ref-5); per-talker classes from recogniser confusions used as recognition units 0. Recall sample: all 12 prior or [concurrent] decoders matching the data-driven or comparison keywords, each given a design label; same design found in 0. [Concurrent] (of 13): none derives confusion visemes. [Later]: per-talker confusion maps only in the same group's work, among them [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3). Usual design: published viseme units, 17 of 110 (keyword matches). Read: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6) (prior), [[7]](#ref-7), [[4]](#ref-4), [[3]](#ref-3) (later). Known-item recall 0.6 (3 of 5 cited lip-reading decoders held in the collection).
- M03 per-talker-confusion-visemes. Inclusion rule: the same population and keyword matches (slot-filled 3268, keyword matches 139 unique studies); a decoder counts when its own experiment derives viseme classes from a machine recogniser's confusions and recognises with them. Checked: 0 of 112 prior do both; closest designs [[5]](#ref-5) (confusion clusters, one talker, no recognition with them) and the clustered Hazen map tested by [[6]](#ref-6) (speaker-independent). Read: [[5]](#ref-5), [[6]](#ref-6) (prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading.bib](which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014), Lecture Notes in Computer Science 8888*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Target. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
2. <a id="ref-2"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; same group; AVLetters2 whole-word baseline. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
3. <a id="ref-3"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Later; same group; reuses the per-talker maps. [later] [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Later; same group; extends the 120-map comparison to continuous speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly) [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
5. <a id="ref-5"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant confusion structure based on machine classification of visual features in continuous speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; deciding prior for M03 and M08. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
6. <a id="ref-6"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; deciding prior for M03 and M08. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
7. <a id="ref-7"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Later; same group. [later] [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
