# Phoneme-to-viseme mappings: the good, the bad, and the ugly

Helen L. Bear, Richard Harvey. Speech Communication 95, pp. 40-67, 2017. [doi:10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001) · [arXiv:1805.02934](https://arxiv.org/abs/1805.02934)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Alphabet letters, RM sentences | Read speech |  | ● Standard (AVLetters2 isolated letters; RMAV sentences.) |
| M02 Teacher signal | Forced-aligned viseme labels | Forced-alignment labels |  | ● Standard (Reference visemes rewritten per map; /gar/ class for unmapped phonemes.) |
| M03 Train / calibrate | Per-speaker confusion maps, four variants | Published maps; per-speaker confusion maps 4 of 155 prior | 4 of 155 | ● Standard (Same algorithm as [@bear2014which]; RMAV per-speaker classes in [@bear2015finding].) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard (No audio at test.) |
| M05 Sensing | Lip AAM shape and appearance | Camera mouth region |  | ● Standard (Same AAM features as the authors' earlier work.) |
| M06 Decoding | HTK HMM classifiers | HMM on hand-crafted features |  | ● Standard (Flat start, 8 + 3 re-estimations.) |
| M07 Runtime aids | Test-time network not stated | Word network or grammar stated |  | ✕ Not reported (Word scores depend on the unstated network.) |
| M08 Output | 120 published map pairings; per-speaker maps | Viseme units named, 155 prior | 34 of 155 | ● Standard (Isolated half repeats the 2014 study; continuous ranking favours coarse maps.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline corpus study.) |
| M10 Correction | None | None |  | – Not applicable (Offline corpus study.) |
| M11 Eval reference | BEEP transcriptions mapped per map | Corpus transcripts |  | ● Standard (Reference label set differs per map.) |
| M12 Evaluation | Within-speaker CV, standard errors | Cross-validation with spread |  | ● Standard (No held-out speaker; folds not described.) |
| M13 Hardware & limits | Offline laboratory | Offline |  | – Not applicable (No device or latency.) |

</details>

## Verdict

At publication the paper [[1]](#ref-1) stood below the best on speaker-dependent word classification of the AVLetters2 alphabet: its viseme-unit classifiers score 20.60-36.53% word correctness (Sec. 4.3), whereas whole-word HMMs on the same data and split came "very close" to audio-only in 2008 [[2]](#ref-2); among viseme units it re-reports the 2014 result (same algorithm, talkers and Lee benchmark) [[3]](#ref-3), and the same maps later scored 11.87-42.08% per speaker [[4]](#ref-4). Both changed components are standard: the per-speaker viseme derivation (M03) is the 2014 algorithm, though Sec. 4.1 calls it new, and the map comparison (M08) adds a ranking of 120 pairings on continuous RMAV speech. The abstract's claim that the new visemes "perform better than previously known units" fails on RMAV: all four variants lose for 3 of 12 speakers and win for 3 (Sec. 4.3). The continuous ranking favours the coarsest maps (Sec. 3.4), so class count is the plainest explanation, and the recognition network behind the word scores is unstated (Sec. 3.2). Recommending speaker-dependent visemes (Sec. 6) ignores the group's earlier RMAV finding that phoneme classifiers often beat them [[5]](#ref-5).

## Against the field, component by component

### M03 Training and adaptation: per-speaker visemes from recognizer confusions

**Usual approach:** lip-reading decoders take a published speaker-independent map; of 155 prior decoders, 4 derive per-speaker visemes from recognizer confusions, all by the target's authors [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7) (Appendix).
**State of the art:** Bear and Harvey (2019) [[8]](#ref-8) retrain phoneme classifiers from clustered RMAV units, raising mean word correctness under a word network from 0.059 (Sec. 10) to 0.09-0.10 (Table 9).

Bear et al. 2014 built "tightly" and "loosely confused" maps, mixed or split, on the same four AVLetters2 talkers, with significant gains over Lee for Talkers 2 and 4 (Sec. 5) [[3]](#ref-3); the 2016 thesis has the target's AVLetters2 sentence nearly verbatim (Ch. 7) [[7]](#ref-7). The target cites the 2014 paper for keeping vowels and consonants apart (Sec. 3.4) yet calls the algorithm new (Sec. 4.1). Per-speaker confusion classes on the same 12 RMAV speakers appeared in 2015 [[5]](#ref-5); what is new is the strict/relaxed variant there, after which the authors warn that maps must be "exactly right for the individual" (Sec. 4.3). Verdict: standard.

### M08 Output: published viseme maps as recognition units

**Usual approach:** of 155 prior lip-reading decoders, 34 mention viseme units and 28 phoneme units; 4 compare published viseme sets as recognition units, 3 on continuous speech, among them Cappelletta and Harte's five maps on VidTIMIT [[9]](#ref-9) (Appendix).
**State of the art:** on RMAV the same group found phoneme classifiers often better than viseme classifiers and intermediate units better still (2015) [[5]](#ref-5), and confirmed intermediate units in 2019 [[8]](#ref-8).

The isolated-word half repeats the 2014 study, where Hazen consonants already averaged 32.33% against Lee's 31.55% (Table 3) [[3]](#ref-3). The continuous 120-map ranking is new: Woodward consonants (4 visemes for 24 phonemes, Table 5) and Disney vowels rank best, and coarse maps win generally (Sec. 3.4, Fig. 6). The authors invoke co-articulation; fewer classes also mean more samples per class, Cappelletta and Harte's account of their coarse winner [[9]](#ref-9), untested here. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Alphabet letters, RM sentences | Read speech | – | standard |
| M02 Training-only supervision | Forced-aligned viseme labels | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Per-speaker confusion maps, four variants | Published maps; per-speaker confusion maps 4 of 155 prior (4) | – | standard |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Lip AAM shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK HMM classifiers | HMM on hand-crafted features | – | standard |
| M07 Lexicon and LM | Test-time network not stated | Word network or grammar stated | – | not reported |
| M08 Output | 120 published map pairings; per-speaker maps | Viseme units named, 155 prior (34) | [[8]](#ref-8) (2019): intermediate units beat visemes, RMAV | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | BEEP transcriptions mapped per map | Corpus transcripts | – | standard |
| M12 Evaluation | Within-speaker CV, standard errors | Cross-validation with spread | – | standard |
| M13 Device and cost | Offline laboratory | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Our algorithm is" presented as new (Sec. 4.1); Sec. 5 and Tables 4-5 of Bear et al. 2014 give the same maps [[3]](#ref-3).
- On AVLetters2 no new map significantly improves on Lee for Speakers 1 and 3; on RMAV 3 speakers lose with every variant, 3 gain and 6 are mixed (Sec. 4.3, Fig. 7). The authors concede this in Sec. 4.3; the abstract does not.
- Sec. 6 says that "not mixing vowel and consonant phonemes significantly improves" results for all viseme sets; Sec. 4.3 calls the RMAV reduction from mixing not significant.
- The RMAV benchmark is Disney with Montgomery in Sec. 4.3 but Woodward and Disney in the Fig. 7 caption; the best continuous variant is B1 in Sec. 4.3 (Fig. 8) but B2 in Sec. 6.
- Compression factor is visemes over phonemes (Table 5), yet Sec. 3.4 credits both "high compression factor" sets and "decreasing compression factor".
- RMAV word correctness spans 26.67-41.53% (Sec. 4.3), while the same per-speaker maps on the same speakers score 4.74-8.04% with a stated bigram word lattice (Table 12) [[4]](#ref-4); we infer the unstated test-time network decides the level of these scores.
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

- M08 viseme-map-recognition-units (topic table, appended). Inclusion rule: decoders classified by the recognition unit, by comparison of published viseme sets, and by per-speaker viseme derivation from recognizer confusions; the 120-map study [[3]](#ref-3) added as a known item from the target's reference list. Collection counts: slot-filled 3268, keyword matches 139 unique studies. Prior (of 155): viseme units 34, phoneme units 28, continuous speech 82, data-driven viseme derivation 20, speaker-dependent visemes 5, chance level 9 (keyword matches); checked design counts: published viseme-set comparison 4 (continuous 3), per-speaker visemes from recognizer confusions 4, all same group (one added after checking). [Concurrent] (of 33): viseme-set comparison 1, speaker-dependent visemes from confusions 1 (same group). [Later] (of 664): viseme-set comparison 3, speaker-dependent visemes from confusions 1. Same-group prior studies 5. [Later] reuse of the same per-speaker maps: [[4]](#ref-4). Usual design: viseme units, 34 of 155 (keyword matches). Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7) (prior), [[4]](#ref-4), [[8]](#ref-8) (later). Known-item recall 1.0 (7 of 7 cited lip-reading decoders held in the collection).
- M03 uses the same topic and counts.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bear, H. L., Harvey, R. “Phoneme-to-viseme mappings: the good, the bad, and the ugly.” *Speech Communication*, 2017, 95, 40-67. doi:[10.1016/j.specom.2017.07.001](https://doi.org/10.1016/j.specom.2017.07.001). arXiv:[1805.02934](https://arxiv.org/abs/1805.02934). Target. [wiki: arxiv-1805.02934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02934/article.md)
2. <a id="ref-2"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; AVLetters2 whole-word baseline. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
3. <a id="ref-3"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014)*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; same group; deciding prior for M03 and M08. [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Later; same group; same per-speaker maps. [later] [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)
5. <a id="ref-5"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Prior; same group; deciding prior for M08. [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
6. <a id="ref-6"></a>Bear, H. L., Cox, S. J., Harvey, R. W. “Speaker-independent machine lip-reading with speaker-dependent viseme classifiers.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 190-195. arXiv:[1710.01122](https://arxiv.org/abs/1710.01122). Prior; same group; deciding prior for M03. [wiki: arxiv-1710.01122](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01122/article.md) [wiki: isca-bear15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15b_avsp/article.md)
7. <a id="ref-7"></a>Bear, H. L. “Decoding visemes: improving machine lip-reading.” *PhD thesis, University of East Anglia*, 2016. arXiv:[1710.01288](https://arxiv.org/abs/1710.01288). Prior; same author. [wiki: arxiv-1710.01288](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01288/article.md)
8. <a id="ref-8"></a>Bear, H. L., Harvey, R. “Alternative Visual Units for an Optimized Phoneme-Based Lipreading System.” *Applied Sciences*, 2019, 9(18), 3870. doi:[10.3390/app9183870](https://doi.org/10.3390/app9183870). arXiv:[1909.07147](https://arxiv.org/abs/1909.07147). Later; state of the art for M03 and M08. [later] [wiki: arxiv-1909.07147](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1909.07147/article.md)
9. <a id="ref-9"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; viseme-map comparison on continuous speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)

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


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
