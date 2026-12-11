# Phoneme-to-viseme mappings: the good, the bad, and the ugly

Helen L. Bear, Richard Harvey. Speech Communication 95, pp. 40-67, 2017. [doi:10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001) · [arXiv:1805.02934](https://arxiv.org/abs/1805.02934)

## Verdict

At publication the paper [[1]](#ref-1) stood level with the best on its headline task, speaker-dependent word classification of the AVLetters2 alphabet: its confusion-derived maps beat the Lee benchmark for Speakers 2 and 4 only (Sec. 4.3), as Bear et al. 2014 had already reported with the same algorithm, talkers and benchmark (Lee consonants 31.55% mean word correctness) [[2]](#ref-2); no later work reports this task. Both changed components are standard: the per-speaker viseme derivation (M03) is the 2014 algorithm, though Sec. 4.1 calls it new, and the map comparison (M08) adds only a ranking of 120 pairings on continuous RMAV speech. The abstract's claim that the new visemes "perform better than previously known units" fails on RMAV, where all four variants lose to the benchmark for 3 of 12 speakers and win for 3 (Sec. 4.3). The continuous-speech ranking favours the coarsest maps (Sec. 3.4), so class count, not map origin, is the plainest explanation, and the recognition network behind the word scores is unstated (Sec. 3.2). The recommendation of speaker-dependent visemes (Sec. 6) also passes over the same group's earlier RMAV finding that phoneme classifiers often beat viseme classifiers [[3]](#ref-3).

## Against the field, component by component

### M03 Training and adaptation: per-speaker visemes from recognizer confusions

**Usual approach:** lip-reading decoders take a published speaker-independent map; of 155 prior decoders, 5 name speaker-dependent visemes and 3 derive them from recognizer confusions, all three by the target's authors [[2]](#ref-2), [[4]](#ref-4) (Appendix).
**State of the art:** Bear and Harvey (2019) [[5]](#ref-5) cluster RMAV confusions into sets of 2 to 45 classes and retrain phoneme classifiers from them, raising all-speaker mean word correctness under a word network from 0.059 (phoneme HMMs, Sec. 10) to 0.09-0.10 (Table 9); no figure shares a protocol with this paper's RMAV scores.

Bear et al. 2014 built "tightly" and "loosely confused" maps, vowels and consonants mixed or split, on the same four AVLetters2 talkers, with significant gains over Lee for Talkers 2 and 4 and none for Talker 1 (Sec. 5) [[2]](#ref-2). The 2015 cross-speaker study calls this idea already presented [[4]](#ref-4) (Sec. 1). The target cites the 2014 paper for keeping vowels and consonants apart (Sec. 3.4) yet calls the algorithm new (Sec. 4.1). What it adds is the RMAV run, after which the authors warn that maps must be "exactly right for the individual" (Sec. 4.3). Verdict: standard.

### M08 Output: published viseme maps as recognition units

**Usual approach:** of 155 prior lip-reading decoders, 34 name viseme units and 28 phoneme units; 5 compare published viseme sets as recognition units, 3 of them on continuous speech, among them Cappelletta and Harte's five maps on VidTIMIT [[6]](#ref-6) (Appendix).
**State of the art:** on RMAV the same group found phoneme classifiers often better than viseme classifiers and intermediate units better still (2015) [[3]](#ref-3), and confirmed intermediate units in 2019 [[5]](#ref-5). On this corpus the best units are not visemes.

The isolated-word half repeats the 2014 study of the same 120 pairings and talkers; Lee ranks first again, but Hazen, Nichie and Neti lie within Lee's critical difference (Table 8), and in 2014 Hazen consonants averaged 32.33% against Lee's 31.55% (Table 3) [[2]](#ref-2). The continuous half is new: Woodward consonants (4 visemes for 24 phonemes, Table 5) and Disney vowels rank best, and coarse maps win generally (Sec. 3.4, Fig. 6). The authors invoke co-articulation; fewer classes also mean more samples per class, Cappelletta and Harte's account of their coarse winner [[6]](#ref-6), and the paper does not separate the two. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Alphabet letters, RM sentences | Read speech | – | standard |
| M02 Training-only supervision | Forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Per-speaker confusion maps, four variants | Published maps; per-speaker confusion maps 3 of 155 prior (3) | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Lip AAM shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK HMM classifiers | HMM on hand-crafted features | – | standard |
| M07 Lexicon and LM | Test-time network not stated | Word network or grammar stated | – | not reported |
| M08 Output | 120 published map pairings; per-speaker maps | Viseme units named, 155 prior (34) | [[5]](#ref-5) (2019): intermediate units beat visemes, RMAV | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | BEEP transcriptions mapped per map | Corpus transcripts | – | standard |
| M12 Evaluation | Within-speaker CV, standard errors | Cross-validation with spread | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Our algorithm is" presented as new (Sec. 4.1); Sec. 5 and Tables 4-5 of Bear et al. 2014 give the same maps [[2]](#ref-2).
- On AVLetters2 no new map significantly improves on Lee for Speakers 1 and 3; on RMAV 3 speakers lose with every variant, 3 gain and 6 are mixed (Sec. 4.3, Fig. 7). The authors concede this in Sec. 4.3; the abstract does not.
- Sec. 6 says that "not mixing vowel and consonant phonemes significantly improves" results for all viseme sets; Sec. 4.3 calls the RMAV reduction from mixing not significant.
- The RMAV benchmark is Disney vowels with Montgomery consonants in Sec. 4.3 but Woodward and Disney in the Fig. 7 caption.
- Compression factor is visemes over phonemes (Table 5), yet Sec. 3.4 credits both "high compression factor" sets and "decreasing compression factor".
- RMAV word correctness spans 26.67-41.53% (Sec. 4.3), while the same authors' later RMAV phoneme HMMs score 0.059 with a word network [[5]](#ref-5); we infer the unstated test-time network decides the level of these scores.
- "Speaker-independent visemes are unlikely to perform well" (Sec. 6) is untested: no held-out speaker (Sec. 3.2).

## What the field needs next

- M03: per-speaker confusion maps against phoneme and intermediate units on the same RMAV folds and network.
- M08: map rankings at a fixed class count, separating map origin from granularity, with chance level per map.
- M07: the comparison with and without a stated word network, on a second continuous corpus.

## Questions for the authors

- Which grammar, word list or language model produced the word correctness on AVLetters2 and RMAV?
- Which benchmark is plotted in Fig. 7 (bottom)?
- How were RMAV utterances assigned to folds?
- What is chance-level word correctness for each map on each corpus?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2017-07 (Speech Communication, online 29 July 2017): 155 prior (before 2017-01), 33 [concurrent] (2017-01 to 2018-01), 664 [later], 13 date unresolved; keyword matches over the main text, related-work mentions included (upper bounds).

- M08 viseme-map-recognition-units (topic table, appended). Inclusion rule: decoders classified by the recognition unit, by comparison of published viseme sets, and by per-speaker viseme derivation from recognizer confusions; the 120-map study [[2]](#ref-2) added as a known item from the target's reference list. Collection counts: slot-filled 3268, keyword matches 139 unique studies. Prior (of 155): viseme units 34, phoneme units 28, continuous speech 82, viseme-set comparison 5 (continuous 3), data-driven viseme derivation 20, speaker-dependent visemes 5, speaker-dependent visemes from recognizer confusions 3 (all same group), chance level 9. [Concurrent] (of 33): viseme-set comparison 1, speaker-dependent visemes from confusions 1 (same group). [Later] (of 664): viseme-set comparison 3, speaker-dependent visemes from confusions 1. Same-group prior studies 5. Usual design: viseme units, 34 of 155 (keyword matches). Read: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3) (prior), [[5]](#ref-5) (state of the art). Known-item recall 1.0 (7 of 7 cited lip-reading decoders held in the collection).
- M03 uses the same topic and counts.

## References

Numbered by first citation. BibTeX in the same order and keys: [phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly.bib](phoneme-to-viseme-mappings-the-good-the-bad-and-the-ugly.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Target. [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
2. <a id="ref-2"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014)*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; same group; deciding prior for M03 and M08. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
3. <a id="ref-3"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; same group; deciding prior for M08. [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
4. <a id="ref-4"></a>Bear, H. L., Cox, S. J., Harvey, R. W. “Speaker-independent machine lip-reading with speaker-dependent viseme classifiers.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 190-195. arXiv:[1710.01122](https://arxiv.org/abs/1710.01122). Prior; same group; deciding prior for M03. [wiki: arxiv-1710.01122](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01122/article.md) [wiki: isca-bear15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15b_avsp/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Later; state of the art for M03 and M08. [later] [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
6. <a id="ref-6"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; viseme-map comparison on continuous speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
