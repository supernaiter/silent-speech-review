# Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces

Jun Wang, Ashok Samal, Jordan R. Green, Frank Rudzicz. Proc. Interspeech 2012, 1327-1330, 2012. [doi:10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318)

## Verdict

At publication the headline had no shared measure: the paper misses 1.93 of 25 words per unsegmented EMA sequence, with 8.08 false positives, for ten speakers (§4) [[1]](#ref-1), while the one readable earlier articulator-sensor word recognizer scored endpointed words, 98.7% on 57 words for one speaker [[2]](#ref-2) (Appendix), above the paper's 93.71% on pre-segmented words; no later study reports the measure, and the group's 2014 live test reached 96.67% to 100% on mouthed phrases [[3]](#ref-3). Word spotting by a sliding window over SVM probabilities (M06) is standard: articulatory recordings were decoded unsegmented from 2000 [[4]](#ref-4), [[5]](#ref-5), silent ultrasound sentences at 86.07% word accuracy in 2011 [[6]](#ref-6), and the authors credit the algorithm to their ICASSP paper [[7]](#ref-7). The evaluation (M12) does not support the "high accuracy" conclusion (§4): with false positives counted as insertions, the paper's numbers give 40% word errors<!--calc-->. The speaking mode is never stated, so the data do not show silent speech recognition (§3.1).

## Against the field, component by component

### M06 Processing and decoding: word spotting over unsegmented articulator streams

**Usual approach:** HMM recognizers lead the 7 earlier articulator-sensor recognizers with 3 [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), and 2 magnet recognizers matched templates by DTW [[8]](#ref-8), [[9]](#ref-9) (Appendix). Of the 4 readable ones, 2 decode unsegmented sentences [[4]](#ref-4), [[5]](#ref-5) and 2 classify given segments [[10]](#ref-10), [[2]](#ref-2). The paper instead slides a variable-width window over per-word SVM probabilities, with one threshold of 0.20 for all words and a one-word-per-370-ms rule (§2.2).

**State of the art:** – on this task (Appendix). Across signals, the strongest earlier unsegmented word decoder (2011) used ultrasound, lip video, triphone HMMs and a 20k-word trigram: 86.07% word accuracy on silent sentences, one speaker, real-time factor 0.58 [[6]](#ref-6); the target cites it only as future work (§5).

That whole-word recognition "has rarely been investigated in articulatory data" (§1) is fair, but whole-word HMMs on magnet signals already reached 98.7% on 57 endpointed words [[2]](#ref-2), and Viterbi decoding segmented and recognized jointly in [[4]](#ref-4) and [[5]](#ref-5). The window algorithm comes from the same group's sentence recognizer [[7]](#ref-7), which the authors name as its source (§1). New here is its use on isolated words with no grammar, at a cost of 8.08 false positives per 25 words (§4), which the authors name as the item to reduce (§5). Probabilities are baseline-corrected with the first 600 ms of each test sequence, and the threshold is "obtained empirically from training data" with no stated procedure (§2.2). On pre-segmented words the SVM matched DTW, 93.71% against 92.69%, at 0.5 ms against 1287.5 ms (§4), a DTW the authors plan to replace with faster variants (§5). Verdict: standard.

### M12 Evaluation: detections scored without insertions

**Usual approach:** All 3 earlier articulator-sensor word recognizers scored recorded data offline within one speaker; the readable one scored endpointed items as forced choices, where a false alarm cannot occur [[2]](#ref-2) (Appendix). The paper scores unsegmented sequences, leave-one-sequence-out within each of 10 speakers, with a 100 ms tolerance (§2.2, §4).

**State of the art:** – on this measure; the group's 2014 live test reached 96.67% to 100% on mouthed phrases for three speakers [[3]](#ref-3), also with no false-alarm term.

The named conclusion that fails is "The high accuracy shows the effectiveness of our proposed algorithm" (§4). Misses alone are 7.7% of words<!--calc-->; with the false positives added as insertions, errors reach 40%<!--calc-->, about one spurious word per three correct ones<!--calc-->. §4 reports both numbers honestly. Testing ten speakers is broader than the one speaker of [[2]](#ref-2) and [[6]](#ref-6). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted repetitions of one 25-word phonetically balanced list, one session | Prompted read words or sentences | – | standard |
| M02 Training-only supervision | Word labels from manual segmentation | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent SVM per speaker | Speaker-dependent training | – | standard |
| M04 Use-time action | Speaking mode not stated | Spoken aloud or mouthed, stated | – | not reported |
| M05 Sensors | AG500 EMA, 4 tongue and 2 lip sensors, y and z only | EMA coil tracking | – | standard |
| M06 Processing and decoding | Sliding variable-width window over SVM word probabilities, one threshold | HMM recognizer; DTW in 2 magnet recognizers (3) | – | standard |
| M07 Lexicon and LM | Closed 25-word vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | Word labels and prerecorded audio playback | Text or stored audio | – | standard |
| M09 Confirmation | None; offline simulation | None in offline recognizers | – | not applicable |
| M10 Correction | None; offline simulation | None in offline recognizers | – | not applicable |
| M11 Reference construction | Manual word segmentation as reference, 100 ms tolerance | Prompt labels with manual endpoints | – | standard |
| M12 Evaluation | Leave-one-sequence-out within each of 10 speakers; misses and false positives reported apart | Offline within-speaker scoring of recorded data (3) | – | standard |
| M13 Device and cost | 786 ms CPU time per word on a 3.1 GHz PC, recorded data | Offline scoring of recorded data | – | standard |

## Where the claims outrun the evidence

- The title and Abstract describe silently produced movements, but §3.1 records movements "when a subject was talking" and never says whether words were voiced or mouthed; [[2]](#ref-2) and [[6]](#ref-6) state their mode.
- The Abstract reports the 1.93 missed words, not the 8.08 false positives (§4).
- "Can be applied generally with multiple subjects" (§4) rests on low spread across ten healthy female speakers with speaker-dependent models; no unseen speaker is tested.
- The 786 ms latency (§4) is CPU time on recorded sequences, not a live test.

## What the field needs next

1. M12: word error rate with insertions, or precision and recall, for every recognizer run on unsegmented articulator streams.
2. M06: the window spotter against an HMM word loop with a silence model on the same sequences [[5]](#ref-5).
3. M04: the same speakers recorded both aloud and mouthed, scored with one protocol.

## Questions for the authors

- Were the 25-word sequences spoken aloud, whispered or mouthed?
- How was the 0.20 threshold chosen, and on which speakers' training data?
- Is the first 600 ms of every test sequence free of speech, as the baseline correction requires?
- Is the 786 ms latency measured from the end of the word or from its onset?

## Appendix: literature search

Setting for both topics: recognizers that output phones, words or phrases (as text or played-back speech) from sensors that track or touch the articulators (EMA coils, magnets read by magnetometers, palatal contact or optical distance); acoustic input at test, acoustic-to-articulatory inversion, synthesis without recognition, displays, corpora, tools and reviews excluded; versions merged by title. Unsegmented word recognition is also checked across ultrasound and lip imaging and EMG. Prior = first public before 2012-03 (target first public 2012-09, Interspeech 2012); [concurrent] 2012-03 to 2013-03; [later] after 2013-03. Prior population: 7 unique studies; readable: [[4]](#ref-4), [[10]](#ref-10), [[5]](#ref-5), [[2]](#ref-2); from the target's reference list, with designs from their abstracts: [[8]](#ref-8), [[9]](#ref-9), and Wang et al. 2009 (EMA vowels, recognizer unresolved). [[7]](#ref-7) (2012-03, same group) is [concurrent]; Hofe et al. 2013 and later group papers are [later]. Not counted: Zlokarnik 1995 and Frankel and King 2001 (unresolved), Heracleous and Hagita 2011 (sensor unresolved), and articulatory-feature recognizers with acoustic input cited in §1.

- **M06 / articulatory-signal-speech-recognizer.** Inclusion rule: recognizers in the setting, by recognizer family and by whether test items were pre-segmented. Counts: 7345 slot-filled, 118 unique studies by keyword matches in the main text. At the target time, of 7: HMM 3, DTW 2, linear dynamic models 1, unresolved 1; of the 4 readable, unsegmented decoding 2, pre-segmented items 2. Across signals: [[6]](#ref-6), unsegmented silent word decoding. Read: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[10]](#ref-10). Known-item recall 0.75 (3 of 4 readable prior recognizers in the candidate list; 0.5 for the topic's original seeds).
- **M12 / articulator-sensor-recognizer-test-protocol.** Inclusion rule: word or phrase recognizers in the setting, by test protocol and scoring of unsegmented input. Counts: 6960 slot-filled, 92 unique studies by keyword matches in the main text. At the target time, of 3: offline scoring of recorded data 3, endpointed forced choice 1 (the readable one), scoring unresolved 2. Read: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (1 of 1; 0.8 for the topic's original seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces.bib](whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). Target. [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md) [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Prior; whole-word HMM on endpointed magnet signals; best earlier articulator-sensor word result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Later; same group; live test on mouthed phrases. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
4. <a id="ref-4"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). Prior; continuous HMM decoding of articulatory recordings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
5. <a id="ref-5"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). Prior; continuous HMM decoding of articulatory recordings. [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
6. <a id="ref-6"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Prior; cited by the target; unsegmented silent word decoding from ultrasound and lip video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
7. <a id="ref-7"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Sentence recognition from articulatory movements for silent speech interfaces.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2012)*, 2012, 4985-4988. doi:[10.1109/ICASSP.2012.6289039](https://doi.org/10.1109/ICASSP.2012.6289039). Concurrent; same group; source of the target's recognition algorithm. [concurrent]
8. <a id="ref-8"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003). Prior; cited by the target; magnet recognizer with DTW (abstract).
9. <a id="ref-9"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011). Prior; cited by the target; magnet recognizer with DTW templates (abstract).
10. <a id="ref-10"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *Proc. ICSLP 2000*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). Prior; classification of given phone segments from EMA. [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
