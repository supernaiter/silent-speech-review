# Speaker-independent machine lip-reading with speaker-dependent viseme classifiers

Helen L. Bear, Stephen J. Cox, Richard W. Harvey. Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015), Vienna, pp. 190-195, 2015. [ISCA archive](https://www.isca-archive.org/avsp_2015/bear15b_avsp.html) · [arXiv:1710.01122](https://arxiv.org/abs/1710.01122)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Alphabet letters, four speakers | Read words or letters |  | ● Standard (AVLetters2.) |
| M02 Teacher signal | Flat-start viseme HMMs with forced alignment | Forced-alignment labels |  | ● Standard (HTK recipe.) |
| M03 Train / calibrate | Own, other, pooled and leave-one-out maps; test-speaker training | Classes from other people; own-versus-other-talker confusion classes | 0 of 125 | ▲ Ahead (Ahead by design: first crossing of map source with training speaker; ranking follows class count.) |
| M04 Use-time act | Offline, video only | Offline |  | ● Standard |
| M05 Sensing | Lip AAM shape and appearance | Camera mouth region |  | ● Standard (Group's AAM lineage.) |
| M06 Decoding | HTK viseme HMMs, three states, five mixtures | HMM on hand-crafted features |  | ● Standard |
| M07 Runtime aids | Network restricted to the 26 letters | Word network or grammar |  | ● Standard |
| M08 Output | Viseme units, 11-17 classes | Published viseme or phoneme units |  | ● Standard (Pooled map leaves 14 of 26 letters distinct.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Transcripts per map, garbage viseme | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Unseen speakers only with one training speaker | Held-out speakers with several training speakers | 29 of 123 | ▼ Behind (No recogniser above chance is speaker-independent.) |
| M13 Hardware & limits | Offline laboratory study | Offline |  | – Not applicable |

</details>

## Verdict

At publication the paper [[1]](#ref-1) stood below the best on AVLetters2 letters from unseen speakers: its only such condition, recognisers trained on one other speaker, averages about 0.045 word correctness over its twelve cells (at most about 0.07), near the 1-in-26 guessing line of about 0.04 (Fig. 2)<!--calc-->, whereas the group's 2008 recognisers trained on four speakers averaged 0.083 accuracy on the held-out speaker (Table 2, listed as 8.3% by [[2]](#ref-2)) [[3]](#ref-3)<!--calc-->; today the best video-only result on that protocol is 36.8% (mean of ten runs, three training speakers) [[2]](#ref-2) ([later]). The changed component, viseme classes borrowed from other speakers with models trained on the test speaker (M03), is ahead by design: none of 125 earlier decoders tests one talker's confusion-derived classes on another talker (Appendix), though the group's 2014 per-talker maps had asked whether any map is "stable across talkers" [[4]](#ref-4). The evaluation (M12) is behind: at least 29 of 123 earlier lip-reading and audio-visual decoders train on several speakers and test on unseen ones (Appendix); the paper never does, so no recogniser in it beats chance on an unseen speaker. The conclusion that retrained models regain much of the performance whatever the map (Sec. 6) overstates Fig. 4: averaged over the four talkers, the pooled map gives about 0.21 and the leave-one-out maps about 0.23 against about 0.30 for each talker's own map<!--calc-->.

## Against the field, component by component

### M03 Training and adaptation: whose speech defines the viseme classes

**Usual approach:** classes fixed from other people, a published map or a pooled one such as Hazen's [[5]](#ref-5) (per [[6]](#ref-6)), with test-talker training; per-talker confusion classes appear in 1 of 125 earlier decoders [[4]](#ref-4) (Appendix).
**State of the art:** the 2018 journal version repeats these maps on a second corpus with signed rank tests [[7]](#ref-7) ([later]); the best held-out-speaker AVLetters2 system (2019) uses no viseme units [[2]](#ref-2) ([later]).

Crossing map source with training speaker is the contribution: retrained on the test speaker, swapped-map cells rise from chance to within about 0.14 of the own map (Fig. 3)<!--calc-->. The map still matters both ways: for Talkers 1 and 2 another map beats their own (about 0.24 against 0.18, 0.26 against 0.17), for Talker 3 two maps cost about 0.14 (0.31 against 0.45) (Fig. 3)<!--calc-->. The authors tie ranking to the number of visemes (Sec. 5) and homophones (Sec. 4.6): the two best speaker maps keep 24 of 26 letters distinct, the pooled map 14 (Table 9), so Fig. 4 does not separate speaker dependence from class count<!--calc-->. The [concurrent] same-group study found cross-talker viseme sets hard to obtain [[8]](#ref-8). Verdict: ahead by design; none of 125 earlier decoders crosses map source with training speaker, the read priors included (Appendix).

### M12 Evaluation: no recogniser trained on several speakers

**Usual approach:** at least 29 of 123 earlier lip-reading and audio-visual decoders train on several speakers and test on absent ones (Appendix), on this corpus with four training speakers [[3]](#ref-3), and in the group's 2010 study on 12 held-out speakers with per-speaker normalised features [[9]](#ref-9).
**State of the art:** on the AVLetters2 held-out-speaker protocol, 36.8% mean accuracy over ten runs with three training speakers (2019) [[2]](#ref-2) ([later]); 75.87% with audio also in training (first public 2018) [[10]](#ref-10) ([later]).

Its one unseen-speaker condition trains each recogniser on one speaker (Sec. 4.2); all others train and test on the same speaker (Table 4, Table 5, Table 7). The 2008 four-speaker recognisers reached 0.044 to 0.132 per held-out speaker (Table 2) [[3]](#ref-3). That undoes the title: no map is tested in a recogniser trained on several speakers, and its one unseen-speaker condition stays at chance, so Sec. 6 shows maps transfer between speaker-dependent recognisers, not speaker-independent recognition. A later table cites the paper for a 15.2% baseline it never reports [[10]](#ref-10) (Table 5). Verdict: behind the best comparable work [[3]](#ref-3); 29 earlier decoders meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Alphabet letters, four speakers | Read words or letters | – | standard |
| M02 Training-only supervision | Flat-start viseme HMMs with forced alignment | Forced-alignment labels | – | standard |
| M03 Training and adaptation | Own, other, pooled and leave-one-out maps; test-speaker training | Classes from other people; own-versus-other-talker confusion classes (0) | – | ahead |
| M04 Use-time action | Offline, video only | Offline | – | standard |
| M05 Sensors | Lip AAM shape and appearance | Camera mouth region | – | standard |
| M06 Processing and decoding | HTK viseme HMMs, three states, five mixtures | HMM on hand-crafted features | – | standard |
| M07 Lexicon and LM | Network restricted to the 26 letters | Word network or grammar | – | standard |
| M08 Output | Viseme units, 11-17 classes | Published viseme or phoneme units | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcripts per map, garbage viseme | Corpus transcripts | – | standard |
| M12 Evaluation | Unseen speakers only with one training speaker | Held-out speakers with several training speakers (29) | 36.8%, AVLetters2 held-out speakers [[2]](#ref-2) | behind |
| M13 Device and cost | Offline laboratory study | Offline | – | not applicable |

## Where the claims outrun the evidence

- The title promises speaker-independent lip-reading; every recogniser above chance is trained on the test speaker (Table 4, Table 5, Table 7).
- Sec. 6 calls speaker differences "not significant", yet Fig. 4 puts Talker 3 at about 0.26 with the pooled map against 0.45 with its own, and Talker 4 at about 0.27 against 0.38; Sec. 5 reports only the Talker 3 drop.
- Sec. 5 gives Speaker 1 15.9% where Fig. 2-4 plot about 0.18; the comparison with 38.4% holds either way.
- Sec. 2 gives AVLetters2 four speakers; the corpus paper reports five [[3]](#ref-3).
- "Significantly" rests on one-standard-error bars over seven folds (Fig. 2-4); no test is named.

## What the field needs next

- M12: leave-one-speaker-out training with per-speaker normalisation [[9]](#ref-9), crossed with own, pooled and leave-one-out maps.
- M03 and M08: compare maps at equal class count, with each map's homophone ceiling (Table 9).
- M08: test viseme targets in a held-out-speaker end-to-end recogniser on the protocol of [[2]](#ref-2).

## Questions for the authors

- Why does Sec. 5 give 15.9% for Speaker 1 when Fig. 2-4 plot about 0.18?
- Which four of the five AVLetters2 speakers were used?
- The pooled map includes the test speaker's confusions (Sec. 3): were they taken from training folds only?
- Which test supports "significantly" in Sec. 5?
- How does each map perform with models trained on the other three speakers?

## Appendix: literature search

Population: one filtered lip-reading decoder population dated against 2015-09 (FAAVSP 2015, 11-13 September 2015): 123 prior (before 2015-03) with source text, plus two cited decoders the collection lacks (Hazen et al. 2004, Finn and Montgomery 1988), 125 prior in all; 14 [concurrent] (2015-03 to 2016-03); 726 [later]; 1 date unresolved. Versions merged by record key, real title and a checked pair list; non-decoders removed by a checked list and a recognizer-term filter; target excluded.

- M03 per-talker-confusion-visemes (topic table, appended). Inclusion rule: a decoder counts when its own experiment fixes viseme classes from people other than the test talker (published map, pooled clustering or other talkers' recogniser confusions) while training on the test talker, and separately when it derives per-talker classes from recogniser confusions; comparing a talker's own classes with other talkers' classes is the crossed design. Collection counts: slot-filled 3268, keyword matches 139 unique studies. Prior keyword matches (main text, of 123): viseme units 24, data-driven viseme 12, speaker-dependent viseme 2, recogniser-confusion viseme 1, cross-speaker viseme 1. Checked design counts (of 125): per-talker confusion classes used as units 1 [[4]](#ref-4); pooled data-driven classes applied to other talkers 1 [[5]](#ref-5) (described in [[6]](#ref-6)); other talkers' confusion classes compared with a talker's own 0; one-talker data-driven classes without a cross-talker test in [[11]](#ref-11) and Goldschen's clustering described in [[12]](#ref-12). Recall sample: all 13 prior decoders matching the data-driven, speaker-dependent, recogniser-confusion or cross-speaker keywords, each given a design label; same design found in 0. [Concurrent]: [[8]](#ref-8). [Later]: [[7]](#ref-7). Usual design: classes fixed from other people with test-talker training. Read: [[4]](#ref-4), [[6]](#ref-6) (prior), [[8]](#ref-8) ([concurrent]), [[7]](#ref-7) ([later]).
- M12 lipreading-speaker-dependence-protocol (topic table, appended). Inclusion rule: every prior decoder whose main text names a speaker-independent, unseen, held-out, leave-one-speaker-out or cross-speaker condition is read at the matching passage and labelled by whether its own experiment trains on several speakers and tests on speakers absent from training. Collection counts: slot-filled 6960, keyword matches 975 unique studies. Prior keyword matches: 54 of 123; checked: held-out speakers with several training speakers 29, mention, reference, future work or seen test speakers 25; one training speaker tested on others 0; the 69 decoders without a keyword match are excluded from the count, so 29 is a lower bound. [Concurrent]: 5 of 14 match. Read: [[3]](#ref-3), [[9]](#ref-9) (prior), [[2]](#ref-2), [[10]](#ref-10), [[7]](#ref-7) ([later]). Known-item recall 1.0 (the one held-out-speaker decoder the target cites, [[3]](#ref-3), is matched).
- M06 avletters2-speaker-independent-letter-recognition (topic table, appended). Inclusion rule: the topic table's AVLetters2 recognizers re-dated against 2015-09 and labelled by whether the test speaker is absent from training. Collection counts: slot-filled 7345, keyword matches 34 unique studies. Prior AVLetters2 recognizers: 4, of which 1 tests held-out speakers [[3]](#ref-3) (0.083 mean in Table 2; 0.21 as the best of a settings sweep); [concurrent]: 1 (25.9, as listed in [[2]](#ref-2)); [later] with held-out speakers: 4, best video-only 36.8 [[2]](#ref-2), 75.87 with audio-visual training [[10]](#ref-10). Known-item recall 1.0 (1 of 1 AVLetters2 decoder the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bear, H. L., Cox, S. J., Harvey, R. W. “Speaker-independent machine lip-reading with speaker-dependent viseme classifiers.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 190-195. arXiv:[1710.01122](https://arxiv.org/abs/1710.01122). Target. [wiki: arxiv-1710.01122](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01122/article.md) [wiki: isca-bear15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15b_avsp/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-end visual speech recognition for small-scale datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Later; 36.8% mean of ten runs on the AVLetters2 held-out-speaker protocol. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> Prior; same group; AVLetters2 corpus and its held-out-speaker protocol. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
4. <a id="ref-4"></a>Bear, H. L., Harvey, R. W., Theobald, B., Lan, Y. “Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?.” *Advances in Visual Computing (ISVC 2014), Lecture Notes in Computer Science 8888*, 2014, 230-239. doi:[10.1007/978-3-319-14364-4_22](https://doi.org/10.1007/978-3-319-14364-4_22). arXiv:[1710.01093](https://arxiv.org/abs/1710.01093). Prior; same group; per-talker confusion maps. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading) [wiki: arxiv-1710.01093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01093/article.md)
5. <a id="ref-5"></a>Hazen, T. J., Saenko, K., La, C., Glass, J. R. “A segment-based audio-visual speech recognizer: data collection, development, and initial experiments.” *Proceedings of the 6th International Conference on Multimodal Interfaces (ICMI 2004)*, 2004, 235-242. doi:[10.1145/1027933.1027972](https://doi.org/10.1145/1027933.1027972). Prior; cited by the target; pooled data-driven viseme map, described by Cappelletta and Harte.
6. <a id="ref-6"></a>Cappelletta, L., Harte, N. “Phoneme-to-Viseme Mapping for Visual Speech Recognition.” *Proceedings of the 1st International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322-329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
7. <a id="ref-7"></a>Bear, H. L., Harvey, R. “Comparing heterogeneous visual gestures for measuring the diversity of visual speech signals.” *Computer Speech & Language*, 2018, 52, 165-190. doi:[10.1016/j.csl.2018.05.001](https://doi.org/10.1016/j.csl.2018.05.001). arXiv:[1805.02948](https://arxiv.org/abs/1805.02948). Later; same group; journal extension with a second corpus. [later] [wiki: arxiv-1805.02948](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02948/article.md)
8. <a id="ref-8"></a>Bear, H. L., Harvey, R. W., Lan, Y. “Finding phonemes: improving machine lip-reading.” *Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 115-120. arXiv:[1710.01142](https://arxiv.org/abs/1710.01142). Concurrent; same group. [concurrent] [wiki: arxiv-1710.01142](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01142/article.md) [wiki: isca-bear15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bear15_avsp/article.md)
9. <a id="ref-9"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; same group; 12-fold held-out-speaker test with per-speaker normalisation. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
10. <a id="ref-10"></a>Hu, D., Wang, C., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2019)*, 2019, 3941-3945. doi:[10.1109/ICASSP.2019.8683898](https://doi.org/10.1109/ICASSP.2019.8683898). arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). Later; first public as arXiv 1810.03414 (2018); 75.87% video-only test on AVLetters2 after audio-visual training, four training speakers. [later] [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
11. <a id="ref-11"></a>Xue, J., Jiang, J., Alwan, A., Bernstein, L. E. “Consonant confusion structure based on machine classification of visual features in continuous speech.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/xue05_avsp.html> Prior; one-talker data-driven viseme classes, not tested across talkers. [wiki: isca-xue05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-xue05_avsp/article.md)
12. <a id="ref-12"></a>Werda, S., Mahdi, W., Ben Hamadou, A. “Lip Localization and Viseme Classification for Visual Speech Recognition.” *International Journal of Computing & Information Sciences*, 2007, 5(1). arXiv:[1301.4558](https://arxiv.org/abs/1301.4558). Prior; one-talker data-driven viseme classes, not tested across talkers. [wiki: arxiv-1301.4558](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1301.4558/article.md)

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
- [`components/M06/avletters2-speaker-independent-letter-recognition.csv`](../../components/M06/avletters2-speaker-independent-letter-recognition.csv): M06 topic "avletters2-speaker-independent-letter-recognition", every candidate paper with its decision (7345 slot-filled, 34 pattern match, usual design in 8, 6 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
