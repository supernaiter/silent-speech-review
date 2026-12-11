# Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces

Jun Wang, Ashok Samal, Jordan R. Green, Frank Rudzicz. Proc. Interspeech 2012, 1327-1330, 2012. [doi:10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318)

## Verdict

At publication the headline had no shared measure: the paper misses 1.93 of 25 words per unsegmented EMA sequence, with 8.08 false positives, for ten speakers (§4) [[1]](#ref-1), while the one readable earlier articulator-sensor word recognizer scored endpointed words, 98.7% on 57 words for one speaker with the best of four feature sets [[2]](#ref-2) (Appendix), above the paper's 93.71% on pre-segmented words; today the group's 2013 follow-up on the same word lists, 11 speakers, misses 1.96 words with 3.04 false positives per 25 and reaches 80.00% online accuracy, against 60.00% for this paper's algorithm [[3]](#ref-3) [later]. Window-based word spotting (M06) is standard: articulatory recordings were decoded unsegmented from 2000 [[4]](#ref-4), [[5]](#ref-5), silent ultrasound sentences at 86.07% word accuracy in 2011 [[6]](#ref-6), and the group had already recognized vowels from continuous EMA streams [[7]](#ref-7). The evaluation (M12) does not support the "high accuracy" conclusion (§4): the authors' own follow-up puts the algorithm at 60.00% once false positives count, and blames them for a "relatively low overall accuracy" [[3]](#ref-3). The speaking mode is never stated, so the data do not show silent speech recognition (§3.1).

## Against the field, component by component

### M06 Processing and decoding: word spotting over unsegmented articulator streams

**Usual approach:** HMM recognizers lead the 8 earlier articulator-sensor recognizers with 3 [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2); 2 magnet recognizers matched templates by DTW [[8]](#ref-8), [[9]](#ref-9), and 2 of the group's own classified fixed-width vectors of sensor paths [[10]](#ref-10), [[7]](#ref-7) (Appendix). Of the 4 readable ones, 2 decode unsegmented sentences [[4]](#ref-4), [[5]](#ref-5) and 2 classify given segments [[11]](#ref-11), [[2]](#ref-2). The paper instead slides a variable-width window over per-word SVM probabilities, with one threshold of 0.20 for all words and a one-word-per-370-ms rule (§2.2).

**State of the art:** The group's 2013 spotter on the same 25-word lists, 11 speakers: 1.96 missed words and 3.04 false positives per sequence, 80.00% online accuracy, 302 ms latency [[3]](#ref-3).

Whole-word HMMs on magnet signals already reached 98.7% on 57 endpointed words [[2]](#ref-2), and Viterbi decoding segmented and recognized jointly in [[4]](#ref-4) and [[5]](#ref-5). The window algorithm comes from [[12]](#ref-12) (§1). New here is the step from vowels [[7]](#ref-7) and known sentences [[12]](#ref-12) to a 25-word list with no grammar, at a cost of 8.08 false positives per 25 words (§4), which the authors name as the item to reduce (§5). Probabilities are baseline-corrected with the first 600 ms of each test sequence, and the threshold is "obtained empirically from training data" (§2.2); the authors list automated threshold selection as future work (§5). On pre-segmented words the SVM matched DTW, 93.71% against 92.69%, at 0.5 ms against 1287.5 ms (§4), a DTW the authors plan to replace with faster variants (§5). Verdict: standard.

### M12 Evaluation: detections scored without insertions

**Usual approach:** All 3 earlier articulator-sensor word recognizers scored recorded data offline within one speaker; the readable one scored endpointed items as forced choices, where a false alarm cannot occur [[2]](#ref-2) (Appendix). The paper scores unsegmented sequences, leave-one-sequence-out within each of 10 speakers, with a 100 ms tolerance (§2.2, §4).

**State of the art:** The 2013 follow-up counts false positives and reports 80.00% online accuracy for 11 speakers [[3]](#ref-3).

The named conclusion that fails is "The high accuracy shows the effectiveness of our proposed algorithm" (§4). Misses alone are 7.7% of words<!--calc-->; the authors' 2013 paper credits the algorithm with 60.00% online accuracy once false positives count [[3]](#ref-3), about one spurious word per three correct ones<!--calc-->. §4 reports both numbers honestly. Ten speakers is broader than the one of [[2]](#ref-2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted repetitions of one 25-word phonetically balanced list, one session | Prompted read words or sentences | – | standard |
| M02 Training-only supervision | Word labels from manual segmentation | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent SVM per speaker | Speaker-dependent training | – | standard |
| M04 Use-time action | Speaking mode not stated | Spoken aloud or mouthed, stated | – | not reported |
| M05 Sensors | AG500 EMA, 4 tongue and 2 lip sensors, y and z only | EMA coil tracking | – | standard |
| M06 Processing and decoding | Sliding variable-width window over SVM word probabilities, one threshold | HMM recognizer; DTW in 2 magnet recognizers; fixed-width vector classifiers in 2 of the group's (3) | 1.96 missed and 3.04 false positives per 25 words, 80.00% online accuracy, 11 speakers, same lists, 2013 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Closed 25-word vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | Word labels and prerecorded audio playback | Text or stored audio | – | standard |
| M09 Confirmation | None; offline simulation | None in offline recognizers | – | not applicable |
| M10 Correction | None; offline simulation | None in offline recognizers | – | not applicable |
| M11 Reference construction | Manual word segmentation as reference, 100 ms tolerance | Prompt labels with manual endpoints | – | standard |
| M12 Evaluation | Leave-one-sequence-out within each of 10 speakers; misses and false positives reported apart | Offline within-speaker scoring of recorded data (3) | 80.00% online accuracy with false positives counted, 11 speakers, same lists, 2013 [[3]](#ref-3) | standard |
| M13 Device and cost | 786 ms CPU time per word on a 3.1 GHz PC, recorded data | Offline scoring of recorded data | – | standard |

## Where the claims outrun the evidence

- The title and Abstract describe silently produced movements, but §3.1 records movements "when a subject was talking" and §3.2 appeals to "normal speech production"; the group's follow-up on the same lists asked for habitual loudness [[3]](#ref-3), so the data were most likely voiced.
- The Abstract reports the 1.93 missed words, not the 8.08 false positives (§4).
- "Can be applied generally" (§4) rests on speaker-dependent models for ten healthy female speakers.

## What the field needs next

1. M12: word error rate with insertions, or precision and recall, for every recognizer run on unsegmented articulator streams.
2. M06: the window spotter against an HMM word loop with a silence model on the same sequences [[5]](#ref-5).
3. M04: the same speakers recorded both aloud and mouthed, scored with one protocol.

## Questions for the authors

- Were the 25-word sequences spoken aloud, whispered or mouthed?
- Beyond the automated selection planned in §5, on which training data was the 0.20 threshold set?
- Is the first 600 ms of every test sequence free of speech, as the baseline correction requires?
- Is the 786 ms latency measured from the end of the word or from its onset?

## Appendix: literature search

Setting for both topics: recognizers that output phones, words or phrases (as text or played-back speech) from sensors that track or touch the articulators (EMA coils, magnets read by magnetometers, palatal contact or optical distance); acoustic input at test, acoustic-to-articulatory inversion, synthesis without recognition, displays, corpora, tools and reviews excluded; versions merged by title. Unsegmented word recognition is also checked across ultrasound and lip imaging and EMG. Prior = first public before 2012-03 (target first public 2012-09, Interspeech 2012); [concurrent] 2012-03 to 2013-03; [later] after 2013-03. Prior population: 8 unique studies; readable: [[4]](#ref-4), [[11]](#ref-11), [[5]](#ref-5), [[2]](#ref-2); from the target's reference list, with designs from their abstracts: [[8]](#ref-8), [[9]](#ref-9); the group's earlier work, from abstracts: [[10]](#ref-10) (pre-segmented EMA vowels, neural network, SVM, decision tree) and [[7]](#ref-7) (vowels from continuous EMA streams with playback). [[12]](#ref-12) (2012-03, same group) is [concurrent]; Hofe et al. 2013 and [[3]](#ref-3) are [later]. Not counted: Zlokarnik 1995 and Frankel and King 2001 (unresolved), Heracleous and Hagita 2011 (sensor unresolved), and articulatory-feature recognizers with acoustic input cited in §1.

- **M06 / articulatory-signal-speech-recognizer.** Inclusion rule: recognizers in the setting, by recognizer family and by whether test items were pre-segmented. Counts: 7345 slot-filled, 118 unique studies by keyword matches in the main text. At the target time, of 8: HMM 3, DTW 2, fixed-width vector classifiers 2, linear dynamic models 1; unsegmented decoding 3 (2 readable, 1 from its abstract), pre-segmented items 3, unresolved 2. Across signals: [[6]](#ref-6), unsegmented silent word decoding. Read: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[11]](#ref-11), [[3]](#ref-3). Known-item recall 0.75 (3 of 4 readable prior recognizers in the candidate list; 0.5 for the topic's original seeds).
- **M12 / articulator-sensor-recognizer-test-protocol.** Inclusion rule: word or phrase recognizers in the setting, by test protocol and scoring of unsegmented input. Counts: 6960 slot-filled, 92 unique studies by keyword matches in the main text. At the target time, of 3: offline scoring of recorded data 3, endpointed forced choice 1 (the readable one), scoring unresolved 2. Read: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (1 of 1; 0.8 for the topic's original seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). Target. [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior; whole-word HMM on endpointed magnet signals; best earlier articulator-sensor word result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
3. <a id="ref-3"></a>Wang, J., Balasubramanian, A., Mojica de la Vega, L., Green, J. R., Samal, A., Prabhakaran, B. “Word Recognition from Continuous Articulatory Movement Time-Series Data using Symbolic Representations.” *Proc. 4th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT 2013)*, 2013, 119-127. <https://aclanthology.org/W13-3919/> Later; same group; same word lists and protocol; reports the target's algorithm at 60.00% online accuracy. [later]
4. <a id="ref-4"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; continuous HMM decoding of articulatory recordings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
5. <a id="ref-5"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; cited by the target; continuous HMM decoding of articulatory recordings. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
6. <a id="ref-6"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Prior; cited by the target; unsegmented silent word decoding from ultrasound and lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
7. <a id="ref-7"></a>Wang, J., Green, J. R., Samal, A., Carrell, T. D. “Vowel recognition from continuous articulatory movements for speaker-dependent applications.” *Proc. 4th International Conference on Signal Processing and Communication Systems (ICSPCS 2010)*, 2010, 1-7. doi:[10.1109/ICSPCS.2010.5709716](https://doi.org/10.1109/ICSPCS.2010.5709716). Prior; same group; vowels from continuous EMA streams with playback (abstract).
8. <a id="ref-8"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003). Prior; cited by the target; magnet recognizer with DTW (abstract).
9. <a id="ref-9"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011). Prior; cited by the target; magnet recognizer with DTW templates (abstract).
10. <a id="ref-10"></a>Wang, J., Samal, A., Green, J. R., Carrell, T. D. “Vowel recognition from articulatory position time-series data.” *Proc. 3rd International Conference on Signal Processing and Communication Systems (ICSPCS 2009)*, 2009, 1-6. doi:[10.1109/ICSPCS.2009.5306418](https://doi.org/10.1109/ICSPCS.2009.5306418). Prior; same group; pre-segmented vowels from fixed-width vectors (abstract).
11. <a id="ref-11"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *Proc. ICSLP 2000*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Prior; classification of given phone segments from EMA. [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
12. <a id="ref-12"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Sentence recognition from articulatory movements for silent speech interfaces.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2012)*, 2012, 4985-4988. doi:[10.1109/ICASSP.2012.6289039](https://doi.org/10.1109/ICASSP.2012.6289039). Concurrent; same group; source of the target's recognition algorithm. [concurrent]
