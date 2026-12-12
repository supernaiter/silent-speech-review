# Decoding English Alphabet Letters Using EEG Phase Information

YiYan Wang, Pingxiao Wang, Yuguo Yu. Frontiers in Neuroscience 12:62, 2018. DOI: [10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062)

## Verdict

At first public in February 2018 the paper's 36.70% five-letter accuracy from theta-band phase (12 retained subjects, chance 20%) and its 46.61% best-electrode peak [[1]](#ref-1) had no shared measure: none of the 8 earlier classifiers of presented language items classifies seen letters (Appendix), the closest, Suppes et al., recognized one of seven seen or heard words from 10-trial averages at 34% to 97% across subjects and conditions [[2]](#ref-2), and no later study in that population reports a single-trial result on displayed letters. The changed component, phase sequences as classifier input, is standard: 3 of the 8 earlier classifiers already used phase patterns (Appendix), among them Wang et al. on EEG at 53% for eight heard phonemes, as the paper itself reports [[3]](#ref-3). The conclusion that phase beats power holds for the wide-band signal (28.42% against 22.89%) and the alpha band, but not for theta, the band the paper recommends, where its own test gives P = 0.89. The absolute accuracies are upper bounds, because kernel width, electrode, band, time window and retained subjects were chosen on the scored data (Methods, Fig. 3 legend). The design does not separate letter identity from the shape differences of four vowels and a "t" (Methods), or from the covert pronunciation the authors themselves raise (Discussion).

## Against the field, component by component

### M06 Processing: phase sequences as classifier input

**Usual approach:** Of 8 earlier classifiers that assign scalp EEG or MEG responses to presented language items (Appendix), 4 use the amplitude time course [[2]](#ref-2) [[4]](#ref-4) [[5]](#ref-5) [[6]](#ref-6), 3 phase patterns [[7]](#ref-7) [[8]](#ref-8) [[3]](#ref-3) and 1 spectral features [[9]](#ref-9). The paper feeds the Hilbert phase, or amplitude, of a 200 ms window from one electrode at a time into a Gaussian-kernel SVM.

**State of the art:** No study in the population, earlier or later up to 2026, reports a single-trial accuracy on displayed letters (Appendix), so the paper's 36.70% has no matched comparison.

The authors frame the contribution as a stimulus change (Introduction). Both earlier studies on seen items used amplitude time courses on averaged trials [[2]](#ref-2) [[4]](#ref-4), so the pairing is new in the population (Appendix), but the design is not, and the verdict is standard. The paper's own bands narrow what phase adds: in theta, phase gives 36.70% and power 35.08%, a 1.62-point gap<!--calc--> the authors find not significant (P = 0.89); only alpha shows a significant advantage, 35.40% against 31.67%, 3.73 points<!--calc--> (P = 0.0341). The wide-band comparison uses the power of a 0.5 to 220 Hz signal, a weak baseline when the information sits below 14 Hz. Filtering runs over the whole −500 to 1,000 ms epoch before the windows are cut (Methods), so each window's phase carries signal from outside it.

### M12 Evaluation: settings chosen on the scored data

**Usual approach:** Of the 8 earlier classifiers, 2 choose sensor and filter by recognition rate on the evaluated samples [[2]](#ref-2) [[4]](#ref-4), 2 fix settings in advance or inside training data [[5]](#ref-5) [[9]](#ref-9), and 4 are unclassified (Appendix). The paper follows the first practice.

**State of the art:** –; nested selection was in use on presented speech items in 2013 [[5]](#ref-5).

Sigma is adjusted "to ensure that it can be maximized" on classification accuracy (Methods), each band and window takes the highest of 17 electrodes (Fig. 3 legend), each band its best time block (Results), and 2 of 14 subjects are set aside after testing (Results). With all 14 subjects theta phase falls to 35.50%. The shuffled-label null averages 23.81%, not 20%, and its three-sigma level of 29.09% comes from the best electrode of one random subject: a yardstick for the 46.61% peak, not for the 17-electrode means drawn against it (Fig. 2A). This undoes the Abstract's conclusion that decoding was best from 180 to 380 ms at PO7 and PO8: these are maxima of the selection that produced them, with no held-out estimate. The verdict is not reported, since the paper does not state on which data the settings were chosen.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing letters, per-subject recordings | Presented items, per-subject recordings | – | standard |
| M02 Training-only supervision | Letter labels only | Class labels only | – | standard |
| M03 Training and adaptation | One SVM per subject and electrode | Per-participant training | – | standard |
| M04 Use-time action | Offline; five letters read silently | Offline presentation of a closed item set | – | standard |
| M05 Sensors | 64-channel EEG; 17 posterior electrodes, one at a time | Scalp EEG or MEG, channels combined | – | standard |
| M06 Processing and decoding | Hilbert phase or amplitude, 200 ms, Gaussian SVM | Of 8 prior: amplitude time course (4) | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of five letters | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Identity of the displayed letter | Cue identity | – | standard |
| M12 Evaluation | 30-fold CV; electrode, band, window, kernel and subjects chosen on scored data | Of 8 prior: settings chosen on the evaluated samples (2 of 4 classified) (2) | – | not reported |
| M13 Device and cost | Offline analysis; no code | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The Conclusion says phase "brings higher discrimination accuracy values" than power, while the theta test gives P = 0.89 (Results) and the same Conclusion calls theta power only "slightly lower" [[1]](#ref-1).
- The letters differ in shape, and "t" was added for pronunciation reasons (Methods); no second font or case tests identity against shape [[1]](#ref-1).
- The authors state that part of the information may come from "an imaginary spoken process", and that the method is offline, subject-dependent and "not as general as" P300 and SSVEP spellers (Discussion) [[1]](#ref-1).
- Folds are defined as 30 parts of 15 trials from 450, yet 351 ± 55 trials per subject survive rejection (Methods) [[1]](#ref-1).
- "Strong evidences to confirm" (Conclusion) rests on 12 selected subjects and single-electrode classifiers (Results) [[1]](#ref-1).

## What the field needs next

- M12: choose sigma, electrode, band and window inside training folds and report all 14 subjects.
- M06: compare phase with same-band power in one classifier over all 17 electrodes.
- M04: train on one font and test on another; add passive viewing to measure the covert-pronunciation share.

## Questions for the authors

- Was the kernel width tuned on training folds only?
- Which feature, phase or power, defined the 12 retained subjects?
- How were 30 folds of 15 trials formed when 351 ± 55 trials remained?
- Was the fifth letter lowercase, as stated, or the capital "I" printed?

## Appendix: literature search

Window: prior = first public before 2017-08; [concurrent] 2017-08 to 2018-08; [later] after 2018-08 (target first public 2018-02-07, version of record).

- M06, noninvasive-perceived-language-item-classifier-input. Inclusion rule: classifiers that assign scalp EEG or MEG responses to one of a closed set of perceived (heard or seen) or silently read language items (letters, phonemes, vowels, words, sentences); imagined or produced speech without a presented item, auditory attention and envelope tracking without item classes, ERP or entrainment analyses without a classifier, invasive and animal recordings, reviews and tools excluded; versions count once; decoders cited by the target and absent from the collection added. Slot-filled: 7,345 unique studies; keyword match: 136 unique studies plus 283 main-text matches for phase terms; every candidate included or excluded (8 included<!--calc-->). Prior designs (of 8, labelled study by study): amplitude time course 4 ([[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6)); phase pattern 3 ([[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), from the target's reference list); spectral features 1 ([[9]](#ref-9)). Seen items: 2 of 8, both on averaged trials. Recall sample: 30 phase-term matches drawn (seed 1); none adds a prior classifier of presented language items. Later: no single-trial classifier of displayed letters. Read at the deciding passage: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9). Known-item recall of the keyword search 0.4 (2 of 5 in-collection priors); the 3 missed were added.
- M12, perceived-language-item-decoder-selection-data. Inclusion rule: the population above; design compared: whether channel, filter, window, hyperparameters or subjects are chosen on the evaluated data or fixed in advance or inside training data. Slot-filled: 6,960 unique studies; keyword match: 136 unique studies. Prior designs (of 8): chosen on the evaluated samples 2 ([[2]](#ref-2), [[4]](#ref-4)); fixed in advance or inside training data 2 ([[5]](#ref-5), [[9]](#ref-9)); unclassified 4. Read at the deciding passage: the four classified priors. Known-item recall 0.4 (same seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-english-alphabet-letters-using-eeg-phase-information.bib](decoding-english-alphabet-letters-using-eeg-phase-information.bib).

1. <a id="ref-1"></a>Wang, Y., Wang, P., Yu, Y. “Decoding English Alphabet Letters Using EEG Phase Information.” *Frontiers in Neuroscience*, 2018, 12, 62. doi:[10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062). Target; version of record 7 February 2018. [wiki: pmc-5808334-alphaegg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5808334-alphaegg/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; seven words seen and silently said or heard, 10-trial averages, best sensor and filter per subject. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Wang, R., Perreau-Guimaraes, M., Carvalhaes, C., Suppes, P. “Using phase to recognize English phonemes and their distinctive features in the brain.” *Proceedings of the National Academy of Sciences*, 2012, 109(50), 20685-20690. doi:[10.1073/pnas.1217500109](https://doi.org/10.1073/pnas.1217500109). Prior; EEG phase, eight heard phonemes, 53% as cited by the target.
4. <a id="ref-4"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). Prior; seen and heard sentences, averaged trials, filter chosen for best recognition rate. [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
5. <a id="ref-5"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; single-trial EEG time course, heard phoneme contrasts; double-nested cross-validation for cross-participant classifiers. [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
6. <a id="ref-6"></a>Correia, J. M., Jansma, B., Hausfeld, L., Kikkert, S., Bonte, M. “EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations.” *Frontiers in Psychology*, 2015, 6, 71. doi:[10.3389/fpsyg.2015.00071](https://doi.org/10.3389/fpsyg.2015.00071). Prior; epoched EEG time course, heard words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-decoding-of-spoken-words-in-bilingual-listeners) [wiki: pmc-4319403-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4319403-bilingual/article.md)
7. <a id="ref-7"></a>Luo, H., Poeppel, D. “Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex.” *Neuron*, 2007, 54(6), 1001-1010. doi:[10.1016/j.neuron.2007.06.004](https://doi.org/10.1016/j.neuron.2007.06.004). Prior; MEG phase patterns, heard sentences; cited by the target.
8. <a id="ref-8"></a>Howard, M. F., Poeppel, D. “Discrimination of speech stimuli based on neuronal response phase patterns depends on acoustics but not comprehension.” *Journal of Neurophysiology*, 2010, 104(5), 2500-2511. doi:[10.1152/jn.00251.2010](https://doi.org/10.1152/jn.00251.2010). Prior; MEG phase patterns, heard sentences; cited by the target.
9. <a id="ref-9"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7, e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; spectral features fixed from 40 other speakers, heard vowels. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
