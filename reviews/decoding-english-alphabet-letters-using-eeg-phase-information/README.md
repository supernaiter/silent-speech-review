# Decoding English Alphabet Letters Using EEG Phase Information

YiYan Wang, Pingxiao Wang, Yuguo Yu. Frontiers in Neuroscience 12:62, 2018. DOI: [10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Viewing letters, per-subject recordings | Presented items, per-subject recordings |  | ● Standard (–) |
| M02 Teacher signal | Letter labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | One SVM per subject and electrode | Per-participant training |  | ● Standard (Kernel width tuned on accuracy.) |
| M04 Use-time act | Offline; five letters read silently | Offline presentation of a closed item set |  | ● Standard (Silent reading may add covert articulation.) |
| M05 Sensing | 64-channel EEG; 17 posterior electrodes, one at a time | Scalp EEG or MEG, channels combined |  | ● Standard (Single-electrode classifiers; PO8 beats only 4 sites.) |
| M06 Decoding | Hilbert phase or amplitude, 200 ms, Gaussian SVM | Of 11 prior: amplitude time course | 7 of 11 | ● Standard (Phase input known on heard items since 2007.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of five letters | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Identity of the displayed letter | Cue identity |  | ● Standard (–) |
| M12 Evaluation | 30-fold CV; band, window, kernel width and subjects chosen on scored results | Of 11 prior: settings fixed in advance or inside training data (3 of 5 classified) | 3 of 11 | ▼ Behind (Band, window and subjects chosen on scored results.) |
| M13 Hardware & limits | Offline analysis; no code | Offline analysis |  | ● Standard (Authors state it is offline.) |

</details>

## Verdict

At first public in February 2018 the paper's 36.70% five-letter accuracy from theta-band phase (12 retained subjects, chance 20%) [[1]](#ref-1) had no shared measure: none of the 11 earlier classifiers of presented language items is a single-trial classifier of displayed letters (Appendix); the closest, Chan et al., decoded five seen words at a mean 60% (chance 20%) from 5-trial averages of combined EEG and MEG [[2]](#ref-2), and the later letter decoding of Winsler and Luck reports time courses, not a matched accuracy [[3]](#ref-3) [later]. The changed component, phase sequences as classifier input, is standard: 3 of the 11 earlier classifiers used phase patterns (Appendix), from Luo and Poeppel on MEG [[4]](#ref-4) to Wang et al. on EEG [[5]](#ref-5). Phase beats power for the wide-band signal (28.42% against 22.89%) and in alpha, but not in theta, the band the paper recommends, where its own test gives P = 0.89. Evaluation is behind: band, time window, kernel width and retained subjects were chosen on the scored results (Methods, Results), where 3 of 5 classified earlier classifiers fixed such settings in advance (Appendix), so the accuracies are upper bounds. The design does not separate letter identity from letter shape (Methods) or from the covert pronunciation the authors raise (Discussion).

## Against the field, component by component

### M06 Processing: phase sequences as classifier input

**Usual approach:** Of 11 earlier classifiers of presented language items from scalp EEG or MEG (Appendix), 7 use amplitude time courses, among them all 4 on seen items [[6]](#ref-6) [[7]](#ref-7) [[2]](#ref-2), 3 use phase patterns [[4]](#ref-4) [[8]](#ref-8) [[5]](#ref-5) and 1 spectral features [[9]](#ref-9). The paper feeds 200 ms of Hilbert phase or amplitude from one electrode into a Gaussian-kernel SVM.

**State of the art:** No study in the population reports a single-trial accuracy on displayed letters (Appendix); Winsler and Luck (2026) decode displayed-letter identity from scalp voltage over time without a matched five-letter accuracy [[3]](#ref-3) [later].

Phase with seen letters is new in the population (Appendix), but the design is not: standard. The paper's bands narrow what phase adds: in theta, phase gives 36.70% and power 35.08%, a 1.62-point gap<!--calc--> the authors find not significant (P = 0.89); only alpha shows a significant advantage, 35.40% against 31.67%, 3.73 points<!--calc--> (P = 0.0341). The wide-band power mean of 22.89% lies below the shuffled-label mean of 23.81%, so by the paper's own null wide-band power carries no information and is a weak baseline. Filtering runs over the whole −500 to 1,000 ms epoch before the windows are cut (Methods), so each window's phase carries signal from outside it.

### M12 Evaluation: settings chosen on the scored data

**Usual approach:** Of the 11 earlier classifiers, 3 fix settings in advance or inside training data: Chan et al. took time windows from the N400 literature and set the SVM parameter to 1 [[2]](#ref-2), Brandmeyer et al. used double-nested cross-validation [[10]](#ref-10) and Yi et al. derived features from other speakers [[9]](#ref-9); 2 choose sensor and filter by recognition rate [[6]](#ref-6) [[11]](#ref-11); 6 are unclassified (Appendix).

**State of the art:** –; nested selection was in use on presented items by 2013 [[10]](#ref-10).

Sigma is adjusted "to ensure that it can be maximized" on classification accuracy (Methods), each band keeps its best time block (Results), and 2 of 14 subjects are set aside after testing (Results); the significance maps also take the best of 17 electrodes (Fig. 3 legend). With all 14 subjects theta phase falls to 35.50%. The shuffled-label null averages 23.81%, not 20%, and its 29.09% threshold comes from the best electrode of one random subject, a yardstick matched to neither the 46.61% maximum over 204 subject-electrode pairs<!--calc--> nor the electrode means (Fig. 2A). The verdict is behind against the best comparable work: three earlier classifiers meet the condition, Chan et al. read in full, and the gap undoes the accuracy claims of the Abstract and Conclusion, whose 36.70% is an upper bound.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing letters, per-subject recordings | Presented items, per-subject recordings | – | standard |
| M02 Training-only supervision | Letter labels only | Class labels only | – | standard |
| M03 Training and adaptation | One SVM per subject and electrode | Per-participant training | – | standard |
| M04 Use-time action | Offline; five letters read silently | Offline presentation of a closed item set | – | standard |
| M05 Sensors | 64-channel EEG; 17 posterior electrodes, one at a time | Scalp EEG or MEG, channels combined | – | standard |
| M06 Processing and decoding | Hilbert phase or amplitude, 200 ms, Gaussian SVM | Of 11 prior: amplitude time course (7) | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of five letters | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Identity of the displayed letter | Cue identity | – | standard |
| M12 Evaluation | 30-fold CV; band, window, kernel width and subjects chosen on scored results | Of 11 prior: settings fixed in advance or inside training data (3 of 5 classified) (3) | – | behind |
| M13 Device and cost | Offline analysis; no code | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The Conclusion says phase "brings higher discrimination accuracy values" than power, while the theta test gives P = 0.89 (Results) and the same Conclusion calls theta power only "slightly lower" [[1]](#ref-1).
- The Abstract singles out PO7 and PO8, but PO8 beats only P1, P2, P5 and Pz, the remaining pairs do not differ, and PO7 has no advantage (Results); 180 to 380 ms is the alpha window, theta peaks at 220 to 420 ms [[1]](#ref-1).
- The letters differ in shape, and "t" was added for pronunciation reasons (Methods); no second font tests identity against shape [[1]](#ref-1).
- The authors concede an "imaginary spoken process", offline use and less generality than P300 and SSVEP spellers (Discussion) [[1]](#ref-1).
- Folds are 30 parts of 15 trials from 450, yet 351 ± 55 trials survive (Methods); the Introduction credits Wang et al. with 53% on eight phonemes, whose abstract gives 66.7% for eight initial consonants and 48.7% from phase patterns [[5]](#ref-5).

## What the field needs next

- M12: choose sigma, band and window inside training folds and report all 14 subjects.
- M06: compare phase with same-band power in one classifier over all 17 electrodes.
- M04: train on one font, test on another; add passive viewing to gauge covert pronunciation.

## Questions for the authors

- Was the kernel width tuned on training folds only?
- Is the 36.70% a best-electrode value or an electrode mean?
- Which feature defined the 12 retained subjects?
- How were 30 folds of 15 trials formed from 351 ± 55 trials?

## Appendix: literature search

Window: prior = first public before 2017-08; [concurrent] 2017-08 to 2018-08; [later] after 2018-08 (target first public 2018-02-07, version of record).

- M06, noninvasive-perceived-language-item-classifier-input. Inclusion rule: classifiers that assign scalp EEG or MEG responses to one of a closed set of perceived (heard or seen) or silently read language items (letters, phonemes, vowels, words, sentences); imagined or produced speech and imagined characters without a presented item (for example Kumar et al. 2017 [concurrent]), auditory attention and envelope tracking, ERP or entrainment analyses without a classifier, semantic-category or zero-shot feature decoding, invasive and animal recordings, reviews and tools excluded; versions count once; decoders cited by the target or named in checking added. Slot-filled: 7,345 unique studies; keyword match: 136 unique studies plus 283 main-text matches for phase terms; every candidate included or excluded (11 included). Prior designs (of 11, labelled study by study): amplitude time course 7 ([[6]](#ref-6), [[12]](#ref-12), [[11]](#ref-11), [[7]](#ref-7), [[2]](#ref-2), [[10]](#ref-10), [[13]](#ref-13)); phase pattern 3 ([[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5)); spectral features 1 ([[9]](#ref-9)). Seen items: 4 of 11, all amplitude time courses; single-trial among them: 1, MEG words [[7]](#ref-7). Intracranial letter decoding [[14]](#ref-14), cited by the target, is outside the scalp boundary. Recall sample: 30 phase-term matches drawn (seed 1); none adds a prior. Later: [[3]](#ref-3), no matched accuracy. Read at the deciding passage: [[6]](#ref-6), [[11]](#ref-11), [[10]](#ref-10), [[13]](#ref-13), [[9]](#ref-9), [[2]](#ref-2); abstracts: [[4]](#ref-4), [[5]](#ref-5). Known-item recall of the keyword search 0.4 (2 of 5 in-collection priors); the 3 missed were added.
- M12, perceived-language-item-decoder-selection-data. Inclusion rule: the population above; design compared: whether channel, filter, window, hyperparameters or subjects are chosen on the evaluated data or fixed in advance or inside training data. Slot-filled: 6,960 unique studies; keyword match: 136 unique studies. Prior designs (of 11): fixed in advance or inside training data 3 ([[2]](#ref-2), [[10]](#ref-10), [[9]](#ref-9)); chosen on the evaluated samples 2 ([[6]](#ref-6), [[11]](#ref-11)); unclassified 6. Read at the deciding passage: the five classified priors. Known-item recall 0.4 (same seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Y., Wang, P., Yu, Y. “Decoding English Alphabet Letters Using EEG Phase Information.” *Frontiers in Neuroscience*, 2018, 12, 62. doi:[10.3389/fnins.2018.00062](https://doi.org/10.3389/fnins.2018.00062). Target; version of record 7 February 2018. [wiki: pmc-5808334-alphaegg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5808334-alphaegg/article.md)
2. <a id="ref-2"></a>Chan, A. M., Halgren, E., Marinkovic, K., Cash, S. S. “Decoding word and category-specific spatiotemporal representations from MEG and EEG.” *NeuroImage*, 2011, 54(4), 3028-3039. doi:[10.1016/j.neuroimage.2010.10.073](https://doi.org/10.1016/j.neuroimage.2010.10.073). Prior; five seen or heard words, amplitude in six fixed windows, 5-trial averages, EEG plus MEG.
3. <a id="ref-3"></a>Winsler, K., Luck, S. J. “Experience-dependent Changes in the Visual Processing of Letters: Evidence from Electroencephalography Decoding.” *Journal of Cognitive Neuroscience*, 2026, 38(2), 226-241. doi:[10.1162/jocn.a.99](https://doi.org/10.1162/jocn.a.99). Later; displayed-letter identity decoded from scalp voltage over time, no matched five-letter accuracy. [later]
4. <a id="ref-4"></a>Luo, H., Poeppel, D. “Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex.” *Neuron*, 2007, 54(6), 1001-1010. doi:[10.1016/j.neuron.2007.06.004](https://doi.org/10.1016/j.neuron.2007.06.004). Prior; MEG phase patterns, heard sentences; cited by the target.
5. <a id="ref-5"></a>Wang, R., Perreau-Guimaraes, M., Carvalhaes, C., Suppes, P. “Using phase to recognize English phonemes and their distinctive features in the brain.” *Proceedings of the National Academy of Sciences*, 2012, 109(50), 20685-20690. doi:[10.1073/pnas.1217500109](https://doi.org/10.1073/pnas.1217500109). Prior; EEG phase, eight heard phonemes, 53% as cited by the target.
6. <a id="ref-6"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; seven words seen and silently said or heard, 10-trial averages, best sensor and filter per subject. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
7. <a id="ref-7"></a>Guimaraes, M. P., Wong, D. K., Uy, E. T., Grosenick, L., Suppes, P. “Single-trial classification of MEG recordings.” *IEEE Transactions on Biomedical Engineering*, 2007, 54(3), 436-443. doi:[10.1109/TBME.2006.888824](https://doi.org/10.1109/TBME.2006.888824). Prior; single-trial MEG classification of seven to nine seen or heard words.
8. <a id="ref-8"></a>Howard, M. F., Poeppel, D. “Discrimination of speech stimuli based on neuronal response phase patterns depends on acoustics but not comprehension.” *Journal of Neurophysiology*, 2010, 104(5), 2500-2511. doi:[10.1152/jn.00251.2010](https://doi.org/10.1152/jn.00251.2010). Prior; MEG phase patterns, heard sentences; cited by the target.
9. <a id="ref-9"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7, e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; spectral features fixed from 40 other speakers, heard vowels. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
10. <a id="ref-10"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; single-trial EEG time course, heard phoneme contrasts; double-nested cross-validation for cross-participant classifiers. [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
11. <a id="ref-11"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). Prior; seen and heard sentences, averaged trials, filter chosen for best recognition rate. [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
12. <a id="ref-12"></a>Suppes, P., Han, B., Lu, Z. “Brain-wave recognition of sentences.” *Proceedings of the National Academy of Sciences*, 1998, 95(26), 15861-15866. doi:[10.1073/pnas.95.26.15861](https://doi.org/10.1073/pnas.95.26.15861). Prior; heard sentences and words, filtered trial averages and single trials.
13. <a id="ref-13"></a>Correia, J. M., Jansma, B., Hausfeld, L., Kikkert, S., Bonte, M. “EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations.” *Frontiers in Psychology*, 2015, 6, 71. doi:[10.3389/fpsyg.2015.00071](https://doi.org/10.3389/fpsyg.2015.00071). Prior; epoched EEG time course, heard words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-decoding-of-spoken-words-in-bilingual-listeners) [wiki: pmc-4319403-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4319403-bilingual/article.md)
14. <a id="ref-14"></a>van Gerven, M. A. J., Maris, E., Sperling, M., Sharan, A., Litt, B., Anderson, C., et al. “Decoding the memorization of individual stimuli with direct human brain recordings.” *NeuroImage*, 2013, 70, 223-232. doi:[10.1016/j.neuroimage.2012.12.059](https://doi.org/10.1016/j.neuroimage.2012.12.059). Prior; intracranial decoding of viewed letters, cited by the target; outside the scalp boundary.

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
- [`components/M06/noninvasive-perceived-language-item-classifier-input.csv`](../../components/M06/noninvasive-perceived-language-item-classifier-input.csv): M06 topic "noninvasive-perceived-language-item-classifier-input", every candidate paper with its decision (7345 slot-filled, 136 pattern match, usual design in 7, 8 read in full)
- [`components/M12/perceived-language-item-decoder-selection-data.csv`](../../components/M12/perceived-language-item-decoder-selection-data.csv): M12 topic "perceived-language-item-decoder-selection-data", every candidate paper with its decision (6960 slot-filled, 136 pattern match, usual design in 3, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/) (2018). Hybrid unit/LFP/ECoG array and fused decoder are new among intracranial speech decoders but standard: whole-data selection (evaluation, behind); paired tests show no gain.
- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals, standard across signals; template and phone-scoring decoders standard; tests only re-identify ten training recordings.
- [Speech Recognition via fNIRS Based Brain Signals](../speech-recognition-via-fnirs-based-brain-signals/) (2018). Sensor, per-listener alignment and time-segment output are standard, the latter two following an earlier fMRI model; evaluation is behind: one hearing makes classes equal time.
- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
