# Performance of the MVOCA Silent Speech Interface Across Multiple Speakers

Robin Hofe, Jie Bai, Lam A. Cheah, Stephen R. Ell, James M. Gilbert, Roger K. Moore, Phil D. Green. Proc. Interspeech 2013, 1140-1143, 2013. [doi:10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read isolated words, parallel audio | Overt speech with parallel audio |  | ● Standard (Three male speakers (§2.1).) |
| M02 Teacher signal | Audio for endpoints and labels | Parallel audio for labels |  | ● Standard (Audio discarded before training (§2.3).) |
| M03 Train / calibrate | Speaker-dependent HMMs, no adaptation | Speaker-dependent training |  | ● Standard (Two speakers without prior practice (§2.1).) |
| M04 Use-time act | Overt speech | Overt articulation |  | ● Standard (No mouthed condition (§2.3).) |
| M05 Sensing | 5 magnetometers, 15 channels, no voicing sensor | No laryngeal sensor | 4 of 6 | ● Standard (Laryngograph or EGG in 2 of 6 priors.) |
| M06 Decoding | HTK HMMs, 3 segments, 30 features | HMM recognizer |  | ● Standard (Segment models share the /AI/ vowel (§2.5).) |
| M07 Runtime aids | 71 CVC minimal pairs; segment or word grammar | Closed small vocabulary |  | ● Standard (Minimal pairs as in [@hofe2010evaluation].) |
| M08 Output | Words and initial/final segments | Words or phones |  | ● Standard (Pair confusion rates (Table 3).) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Audio-endpointed, errors removed | Parallel audio as reference |  | ● Standard (Boundaries from transcribed data (§2.5).) |
| M12 Evaluation | 3 speakers, 5 jack-knife cycles, pooled pairs | One speaker | 3 of 5 | ● Standard (Ten speakers in [@wang2012whole].) |
| M13 Hardware & limits | Frame fitted to one speaker | Laboratory recording |  | ✕ Not reported (No wear time or latency.) |

</details>

## Verdict

In August 2013 the paper's word accuracies of 90.97%, 82.72% and 84.91% for three speakers on its own 71-word minimal-pair set (Table 2) [[1]](#ref-1) had no matched earlier value: the same sensor had given 98.7% on 57 words for one speaker with its best feature set [[2]](#ref-2), and EMA 93.71% on pre-segmented words, reported as training accuracy, for ten speakers on 25 words [[3]](#ref-3); no later study reports this vocabulary, and the strongest later magnetic-articulator recognizer reaches 40.3% phoneme error speaker-independently over twelve healthy speakers and 56.0% for two laryngectomees [[4]](#ref-4) [later]. The changed component, evaluation across speakers (M12), is standard: one speaker was the usual design (3 of 5 classified earlier magnetic-articulator recognizers), but ten speakers had already been tested [[3]](#ref-3) (Appendix). The voicing claim (§5) is the weakest part: frame-level evidence before and after points the other way, unvoiced f-scores of 0.203 and 0.356 from static EMA against 0.683 and 0.645 from audio [[5]](#ref-5) and a voiced-unvoiced divergence of 0.20 for PMA against 0.90 for audio from the same group [[6]](#ref-6) [later], which calls this an "apparent contradiction" and names HMM modelling of "temporal dynamics and duration" or of coarticulation, neither separable from articulation in this overt-speech design (§2.3). The new speakers' drop is confounded by headset fit and familiarity, as the authors say (§4).

## Against the field, component by component

### M12 Evaluation: speaker count and pair confusions

**Usual approach:** Of 11 earlier recognizers driven by magnetically sensed articulators, 5 can be classified: 3 used one speaker, among them the group's own [[2]](#ref-2), [[7]](#ref-7), and 2 used more, two recorded [[8]](#ref-8) and ten [[3]](#ref-3) (Appendix). The paper's three men, each tested in five jack-knife cycles (§2.5), exceed the usual single speaker; two wore a headset built for the third (§2.1).

**State of the art:** In 2017 EMA recognition went speaker-independent over twelve healthy speakers, eight of them women, at 40.3% phoneme error with leave-two-subjects-out testing, and reached 56.0% for two laryngectomees trained only on the healthy speakers [[4]](#ref-4) [later].

Being first holds only within PMA (§2.1; Appendix): the ten-speaker EMA study appeared eleven months before<!--calc-->. M2 loses 8.25 points and M3 6.06 against M1 under the word grammar<!--calc-->; the authors relate M2's drop partly to 568 utterances against 710 (§3.1) and name M1's experience and the prototype fitted to his anatomy (§4). None is separated, and sessions per speaker are not stated. This undoes "can be successfully used by untrained speakers" (§5) as a general claim: every model was trained on the speaker's own audio-endpointed overt data (§2.3), which laryngectomees cannot supply (§1). Table 3 pools the three speakers and M2's b/p pair fails at p=0.07 (§3.2), yet §5 calls the voicing result "consistent across all speakers". Verdict: standard, with fewer speakers than [[3]](#ref-3) and all of one sex.

### M05 Sensors: voicing without a laryngeal sensor

**Usual approach:** Of the 6 earlier recognizers classifiable for voicing, 4 had no laryngeal sensor: 2, both from this group, inferred voicing from lip and tongue sensing with minimal-pair analysis [[2]](#ref-2), [[7]](#ref-7) (§1) and 2 did not address it; 2 took voicing from a laryngograph [[8]](#ref-8) or EGG [[9]](#ref-9) (Appendix). The paper keeps the group's magnetometer frame, here 15 channels, with no laryngeal or velar marker (§1, §3.2).

**State of the art:** Frame-level tests say lip and tongue sensing carries little voicing: unvoiced f-scores of 0.203 and 0.356 against 0.683 and 0.645 for audio, two MOCHA speakers, phone-level prediction from static EMA positions in 2005 [[5]](#ref-5), and divergence 0.20 against 0.90 on one PMA speaker in 2014 [[6]](#ref-6) [later]. Neither is a minimal-pair test.

The paper's "about 90%" correct voicing (§4) appears to be the complement of the Table 3 voicing-pair rates, whose mean is 12.3%, or 87.7% correct<!--calc-->; those rates discard other errors, so the b/p rate of 15.8% ignores b/m confusions of 20.0% (§3.2). The speakers read aloud (§2.3), so voiced and voiceless words can differ in timing as well as articulation; no duration-only baseline is run. The group's later PMA synthesis scored best without predicted voicing, 74.81% words correct with whispered excitation [[10]](#ref-10) [later]. The proposed velum marker (§4) is not new: an EMA recognizer tracked a velum coil in 2000 [[8]](#ref-8). Verdict: standard, the sensing of [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read isolated words, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Audio for endpoints and labels | Parallel audio for labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs, no adaptation | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech | Overt articulation | – | standard |
| M05 Sensors | 5 magnetometers, 15 channels, no voicing sensor | No laryngeal sensor (4) | – | standard |
| M06 Processing and decoding | HTK HMMs, 3 segments, 30 features | HMM recognizer | – | standard |
| M07 Lexicon and LM | 71 CVC minimal pairs; segment or word grammar | Closed small vocabulary | – | standard |
| M08 Output | Words and initial/final segments | Words or phones | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio-endpointed, errors removed | Parallel audio as reference | – | standard |
| M12 Evaluation | 3 speakers, 5 jack-knife cycles, pooled pairs | One speaker (3) | 40.3% PER, speaker-independent, 12 EMA speakers [[4]](#ref-4) | standard |
| M13 Device and cost | Frame fitted to one speaker | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- "PMA data is to some extent sufficient to reconstruct voicing information from articulatory movements alone" (§5) rests on overt speech with audible voicing (§2.3) and on pooled pair rates that exclude other errors (§3.2, Table 3).
- "can be explained by articulatory similarity" (§4) is asserted from Figs. 2-3, untested against duration.

## What the field needs next

1. M04: the same 71 words mouthed without voice by the same speakers, scored per speaker with the voicing pairs separated.
2. M06: a duration-only classifier on the segment boundaries (§2.5) as a baseline for every voicing pair.
3. M12: held-out sessions with re-attached magnets and a headset fitted to each speaker, so that fit and familiarity separate.

## Questions for the authors

- How many recording sessions did each speaker give, and were jack-knife folds split by session or by token?
- How was the "about 90%" voicing figure (§4) computed, and what are the per-speaker rates for each voicing pair?

## Appendix: literature search

Setting for M12 and M05 (one definition): speech recognizers whose test-time input is articulator movement sensed magnetically, by EMA coils or by permanent magnets and magnetometers; synthesis decoders, recognizers with acoustic input at test (including articulatory features added to MFCCs or articulatory knowledge held in a memory), articulatory analysis and phonetic-feature prediction without a recognizer excluded; versions merged by title; the group's own earlier recognizers counted as separate designs. Prior = first public before 2013-02 (target first public 2013-08); [concurrent] 2013-02 to 2014-02; [later] after 2014-02.

- **M12 / magnetic-articulator-recognizer-speaker-count.** Inclusion rule: as the setting, with the candidate set of the magnetometer speech-sensing topic table and its include decisions, plus the prior articulator-sensor recognizers of the published review of [[3]](#ref-3). Counts: 6,960 slot-filled; 352 unique studies by keyword match (main text, all years), each with an include or exclude decision; 63 records included as magnetic decoders. Prior recognizers: 11 unique, 5 in the collection and 6 without source text ([[11]](#ref-11), [[12]](#ref-12), [[7]](#ref-7), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15)). Excluded for acoustic input at test: Demange and Ouni 2011 and Molina et al. 2011. Speakers: one 3 of 5 classified ([[9]](#ref-9), [[2]](#ref-2), [[7]](#ref-7), the last per the target, §1); two or more 2 of 5 ([[8]](#ref-8) 2 recorded, [[3]](#ref-3) 10); unclassified 6 (Frankel et al. 2000, count not stated, and the 5 others without source text). Sensor: EMA 7, magnets 4 of 11. Voicing source (M05, same population): of 6 classified, laryngeal sensor 2, inferred with minimal-pair analysis 2, not addressed 2; velum coil in [[8]](#ref-8). [[5]](#ref-5) predicts phonetic features without a recognizer and is excluded from the count; it is cited for voicing. The target's other references: an EMA method paper and the HTK manual (excluded), and the group's 2011 formant-prediction study (synthesis, excluded). Read: [[3]](#ref-3), [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[10]](#ref-10), [[4]](#ref-4); checked at the matching passage: [[9]](#ref-9) and the two excluded studies. Known-item recall 1.0 (5 of 5 in-collection prior recognizers from the published review and this review's own keyword search are in the table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). Target. [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md) [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces) [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
4. <a id="ref-4"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
5. <a id="ref-5"></a>Toth, A. R., Black, A. W. “Cross-Speaker Articulatory Position Data for Phonetic Feature Prediction.” *Proc. Interspeech 2005*, 2005, 2973-2976. doi:[10.21437/Interspeech.2005-132](https://doi.org/10.21437/Interspeech.2005-132). [wiki: isca-toth05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth05_interspeech/article.md)
6. <a id="ref-6"></a>Gonzalez, J. A., Cheah, L. A., Bai, J., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography.” *Proc. Interspeech 2014*, 2014, 1018-1022. doi:[10.21437/Interspeech.2014-266](https://doi.org/10.21437/Interspeech.2014-266). [later] [wiki: isca-gonzalez14-pma](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14-pma/article.md) [wiki: isca-gonzalez14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14_interspeech/article.md)
7. <a id="ref-7"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing.” *Speech Communication*, 2013, 55(1), 22-32. doi:[10.1016/j.specom.2012.02.001](https://doi.org/10.1016/j.specom.2012.02.001).
8. <a id="ref-8"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
9. <a id="ref-9"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
10. <a id="ref-10"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
11. <a id="ref-11"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003).
12. <a id="ref-12"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011).
13. <a id="ref-13"></a>Wang, J., Samal, A., Green, J. R., Carrell, T. D. “Vowel recognition from articulatory position time-series data.” *Proc. 3rd International Conference on Signal Processing and Communication Systems (ICSPCS 2009)*, 2009, 1-6. doi:[10.1109/ICSPCS.2009.5306418](https://doi.org/10.1109/ICSPCS.2009.5306418).
14. <a id="ref-14"></a>Wang, J., Green, J. R., Samal, A., Carrell, T. D. “Vowel recognition from continuous articulatory movements for speaker-dependent applications.” *Proc. 4th International Conference on Signal Processing and Communication Systems (ICSPCS 2010)*, 2010, 1-7. doi:[10.1109/ICSPCS.2010.5709716](https://doi.org/10.1109/ICSPCS.2010.5709716).
15. <a id="ref-15"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Sentence recognition from articulatory movements for silent speech interfaces.” *Proc. IEEE ICASSP 2012*, 2012, 4985-4988. doi:[10.1109/ICASSP.2012.6289039](https://doi.org/10.1109/ICASSP.2012.6289039).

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
- [`components/M12/magnetic-articulator-recognizer-speaker-count.csv`](../../components/M12/magnetic-articulator-recognizer-speaker-count.csv): M12 topic "magnetic-articulator-recognizer-speaker-count", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- [BioKIT - Real-time Decoder for Biosignal Processing](../biokit-real-time-decoder-for-biosignal-processing/) (2014). EMG word error rate of 20.88% came within a point of the group's earlier 19.96% on other sessions; the new decoder runs an old recipe, and real time is never measured on EMG.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Toward a Silent Speech Interface Based on Unspoken Speech](../toward-a-silent-speech-interface-based-on-unspoken-speech/) (2012). About 40% on five imagined words with a consumer headset, below an earlier 45.5% from block-ordered recordings; this corpus was also block-recorded, so the result does not isolate imagery.
- [Multimodal Deep Learning](../multimodal-deep-learning/) (2011). Best visual-only AVLetters result when published (64.4% vs 58.85%), now well behind (81.85%); the lead comes from audio used only in training, with extra unlabeled data.
- [Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing](../preliminary-evaluation-of-a-silent-speech-interface-based-on-intra-oral-magnetic-sensing/) (2016). Below the best at publication (75.7% vs 95.90% word accuracy for the group's earlier magnet system on digits), but the first speech recognizer fed by a sealed in-mouth sensor unit; one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
