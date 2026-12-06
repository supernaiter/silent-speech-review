# Speech Recognition via fNIRS Based Brain Signals

Liu, Y., Ayaz, H. · Frontiers in Neuroscience · 2018 · [doi:10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695)

## Verdict

Liu and Ayaz [[1]](#ref-1) decode heard speech: 19 listeners heard two English stories once under prefrontal and parietal fNIRS, and a classifier trained on other listeners names which 50 s half or 25 s quarter of a 100 s segment was playing; audio is only the stimulus. The changed sensor (M05), cross-listener spatial filters (M03) and slice-position output (M08) are standard against 12 earlier non-invasive heard-speech decoders, and the evaluation (M12) is behind (Appendix). GCCA lifts binary accuracy from 63.2% to 74.7%, but the four-class gain (38.0% to 43.6%) is not significant and SRM matches it (43.8%), so the Discussion's gain on both tasks outruns the Results. "First evidence" fails: heard English and non-English speech were classified from fNIRS in 2016 [[2]](#ref-2). The strongest confound: each story was heard once and classes are consecutive slices, so any listener-shared slow signal, scalp blood flow or arousal included, scores as speech content. Hemodynamic decoding now reaches 26.7% among 32 slices of 15 s (chance 3.13%), within participants on a repeated viewing [[3]](#ref-3).

## Against the field, component by component

### M05 Sensors: fNIRS for heard speech

**Usual approach:** Of 12 earlier heard-speech decoders from non-invasive recordings (pattern match, each study decided, Appendix), 8 use scalp EEG, 2 fMRI, 1 MEG and 1 fNIRS [[2]](#ref-2). The paper reuses the authors' earlier listening data: 37 of 40 prefrontal and parietal locations, no temporal cortex.

**State of the art:** [later] (2025) high-density diffuse optical tomography: 26.7 ± 4.5% among 32 slices of 15 s (chance 3.13%), 51.0 ± 6.5% among 16 of 45 s, three participants, templates and test from separate viewings of audiovisual clips [[3]](#ref-3). The paper's 43.6% over four 25 s classes is 1.7 times chance against 8.5 (inference), but cross-listener single hearing against within-participant repetition is no like-for-like gap.

Hong and Santosa classified English, non-English and two non-speech sound categories from fNIRS in 18 listeners [[2]](#ref-2); the [concurrent] fNIRS study of Dai et al. predicts the attended speaker at 87% [[4]](#ref-4). Verdict: standard, since fNIRS decoding of heard speech predates it.

### M03 Calibration: cross-listener spatial filters

**Usual approach:** 10 of the 12 earlier decoders fit each listener's own labels or do not state training on others; 2 train on others, by averaging disjoint subject groups (48 sentences, 27% heard) [[5]](#ref-5) or leave-one-subject-out [[6]](#ref-6). None of the 12 learns a per-listener alignment (Appendix); GCCA and SRM come from fMRI, where SRM reached 72% over 4% chance for movie scenes (§Introduction).

**State of the art:** the [later] (2025) optical decoder avoids transfer with templates inside each participant [[3]](#ref-3) (inference: cross-listener fNIRS stands here).

The binary gain of 11.5 points, 18% relative (inference), is significant; the four-class gain is not, and no GCCA-SRM difference is significant (§Results). For a "new subject not in the pool" (§Abstract) the filters are fit on that listener's own data for the other eight segments of the same stories (Fig. 2), so only the classifier is cross-listener. Verdict: standard.

### M08 Output: slice position in a known story

**Usual approach:** 6 of the 12 output a content class, 5 the attended talker or location, 1 a sound category; none a slice position within one story (Appendix).

**State of the art:** the [later] (2025) optical decoder scores sub-clip slices, 51.0% among 16 of 45 s [[3]](#ref-3).

The title promises recognition, yet a slice label names only parts of stories the training listeners heard; seven heard words [[7]](#ref-7) and 48 sentences across subject groups [[5]](#ref-5) were content classes. Verdict: standard.

### M12 Evaluation: class definition and test partition

**Usual approach:** 7 of the 12 present content-defined classes as repeated trials: 100 per word [[7]](#ref-7), 70 per syllable class [[8]](#ref-8), randomized sentence blocks [[5]](#ref-5); none defines classes by time position in one presentation (Appendix).

**State of the art:** [later] (2025) optical decoding with test trials from a separate viewing of the same clips [[3]](#ref-3).

With one hearing, class equals time. Physiological interference meets a 0.01 to 0.1 Hz band-pass alone, with no short-separation regression or non-speech condition (§Methods). The binary task has 38 samples over 10 folds and K = 74 is the best value on the test folds (Fig. 7). Verdict: behind the best comparable work: at least three earlier decoders use repeated content-defined trials, best Suppes et al. [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening | No training-time action | – | standard |
| M02 Training-only supervision | Slice-position labels | Class labels | – | standard |
| M03 Training and adaptation | GCCA or SRM filters | Own-listener training (pattern match 10) | – | standard |
| M04 Use-time action | Listening, stories heard once | Listening | – | standard |
| M05 Sensors | fNIRS, 37 prefrontal and parietal locations | Scalp EEG (pattern match 8) | [[3]](#ref-3) (2025): 26.7%, 32 slices of 15 s (chance 3.13%) | standard |
| M06 Processing and decoding | PCA and logistic regression | Closed-set classifier | – | standard |
| M07 Lexicon and LM | None (closed class set) | – | – | not applicable |
| M08 Output | Which 50 s half or 25 s quarter | Content class (pattern match 6) | [[3]](#ref-3) (2025): 51.0%, 16 slices of 45 s | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Playback timing | Stimulus timing | – | standard |
| M12 Evaluation | One hearing; slices as classes | Repeated content trials (pattern match 7) | [[3]](#ref-3) (2025): separate test viewing | behind |
| M13 Device and cost | Two laboratory fNIRS systems, offline | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- "The first evidence that perceived speech can be identified" from fNIRS (§Abstract): see M05 [[2]](#ref-2).
- "A new subject not in the pool" (§Abstract) needs that listener's data on the same stories (Fig. 2).
- GCCA is "better than" no filtering (§Discussion) on both tasks; see M03 and §Results.
- Channels are 34 × 2 = 74 (§Methods) and 37 × 2 = 74 (§Results).
- The authors note single hearing, 900 s from one day, and that 25 to 50 s windows do not suit most prostheses (§Discussion).

## What the field needs next

- M12: repeated hearings tested on a held-out repetition and an unheard story, with a reversed-speech control and short-separation channels.
- M05: high-density optodes over temporal cortex with simultaneous EEG on the same slices.
- M03: alignment fit on a separate calibration stimulus, with spread over fold splits.

## Questions for the authors

- Which data gave the normalization mean and standard deviation?
- How many random 10-fold partitions were run, with what spread?
- Was K chosen outside the test folds?

## Appendix: literature search

One population serves all four topics. Window: prior before 2018-04; [concurrent] 2018-04 to 2019-04 (target first public 2018-10); [later] after.

- M05, perceived-speech-noninvasive-decoding-sensor (new). Inclusion rule: decoders that classify or identify heard speech (words, syllables, sentences, stories, speech categories, or the attended talker or stream) from scalp EEG, MEG, fMRI or fNIRS, scored on single trials or segments; production, imagery, reading and lip-reading tasks, analyses without a decoder, envelope tracking used only to predict intelligibility, non-speech sounds and reviews excluded; versions count once. Counts: 7,329 unique studies slot-filled for M05; 581 unique studies pattern match; every study first public up to 2019-04 decided on its title and recorded description, plus two studies added from an abstract and the target's reference list: 12 prior unique studies, 3 [concurrent]. Sensors: scalp EEG 8 (among them the attended-story decoder of [[9]](#ref-9)), fMRI 2, MEG 1, fNIRS 1 [[2]](#ref-2). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4).
- M03, perceived-speech-noninvasive-cross-listener-training (new). Inclusion rule: as for M05. Counts: 1,526 unique studies slot-filled for M03; 581 pattern match; 12 prior. Own-listener training or not stated 10; training on other listeners 2; learned per-listener alignment 0. Read: [[5]](#ref-5), [[6]](#ref-6).
- M08, perceived-speech-noninvasive-decoder-output (new). Inclusion rule: as for M05. Counts: 3,268 unique studies slot-filled for M08; 581 pattern match; 12 prior. Content class 6; attended talker, stream or location 5; sound category 1; slice position in a story 0. Read: [[7]](#ref-7), [[3]](#ref-3).
- M12, perceived-speech-noninvasive-class-definition-and-test-partition (new). Inclusion rule: as for M05. Counts: 6,960 unique studies slot-filled for M12; 581 pattern match; 12 prior. Repeated content-defined trials 7 (3 read); attended-stream labels 5; classes defined by time position 0. Read: [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-recognition-via-fnirs-based-brain-signals.bib](speech-recognition-via-fnirs-based-brain-signals.bib).

1. <a id="ref-1"></a>Liu, Y., Ayaz, H. “Speech Recognition via fNIRS Based Brain Signals.” *Frontiers in Neuroscience*, 2018, 12, 695. doi:[10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695). Target. [wiki: pmc-6189799-fnirsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirsspeech/article.md) [wiki: pmc-6189799-fnirs-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirs-speech/article.md) [wiki: doi-10.3389-fnins.2018.00695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00695/article.md)
2. <a id="ref-2"></a>Hong, K., Santosa, H. “Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy.” *Hearing Research*, 2016, 333, 157-166. doi:[10.1016/j.heares.2016.01.009](https://doi.org/10.1016/j.heares.2016.01.009). Prior; fNIRS classification of heard speech categories (M05).
3. <a id="ref-3"></a>Tripathy, K., Markow, Z. E., Fogarty, M., Schroeder, M. L., Svoboda, A. M., Eggebrecht, A. T., et al. “Multisensory naturalistic decoding with high-density diffuse optical tomography.” *Neurophotonics*, 2025, 12(1), 015002. doi:[10.1117/1.NPh.12.1.015002](https://doi.org/10.1117/1.NPh.12.1.015002). Later; state of the art for hemodynamic segment identification (M05, M08, M12). [later] [wiki: pmc-11755382-hddot](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11755382-hddot/article.md)
4. <a id="ref-4"></a>Dai, B., Chen, C., Long, Y., Zheng, L., Zhao, H., Bai, X., et al. “Neural mechanisms for selectively tuning in to the target speaker in a naturalistic noisy situation.” *Nature Communications*, 2018, 9, 2405. doi:[10.1038/s41467-018-04819-z](https://doi.org/10.1038/s41467-018-04819-z). Concurrent; fNIRS attended-speaker prediction (M05). [concurrent] [wiki: doi-10.1038-s41467-018-04819-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-018-04819-z/article.md)
5. <a id="ref-5"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). Prior; deciding prior for M03, M08 and M12. [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
6. <a id="ref-6"></a>Haghighi, M., Moghadamfalahi, M., Akcakaya, M., Shinn-Cunningham, B. G., Erdogmus, D. “A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(11), 1970-1977. doi:[10.1109/TNSRE.2017.2712419](https://doi.org/10.1109/TNSRE.2017.2712419). Prior; leave-one-subject-out attended-talker classifier (M03). [wiki: pmc-5681401-attnmodel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5681401-attnmodel/article.md)
7. <a id="ref-7"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; heard-word classes with repeated trials (M08, M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
8. <a id="ref-8"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; heard-syllable classes with repeated trials (M12). [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
9. <a id="ref-9"></a>O'Sullivan, J. A., Power, A. J., Mesgarani, N., Rajaram, S., Foxe, J. J., Shinn-Cunningham, B. G., et al. “Attentional Selection in a Cocktail Party Environment Can Be Decoded from Single-Trial EEG.” *Cerebral Cortex*, 2015, 25(7), 1697-1706. doi:[10.1093/cercor/bht355](https://doi.org/10.1093/cercor/bht355). Prior; cited by the target for 89% attended-story identification (M05).
