# Silent speech command word recognition using stepped frequency continuous wave radar

Christoph Wagner, Petr Schaffer, Pouriya Amini Digehsara, Michael Bärhold, Dirk Plettemeier, Peter Birkholz. Scientific Reports 12, 4192 (2022). [DOI](https://doi.org/10.1038/s41598-022-07842-9)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten prompted repetitions per word per session, three sessions | Prompted repetitions |  | ● Standard (Two speakers.) |
| M02 Teacher signal | Prompt labels; audio recorded alongside | Prompt labels |  | ● Standard (Audio used only for endpointing.) |
| M03 Train / calibrate | Per-speaker BiLSTM, random search over 20 hyperparameter sets | Speaker-dependent training |  | ● Standard (No cross-speaker model.) |
| M04 Use-time act | Words spoken aloud | Prompted isolated words |  | ● Standard (Title says silent; all recordings vocalized (Methods).) |
| M05 Sensing | Three antennas taped to cheeks and chin; two transmission spectra, 1-6 GHz, 128 points, 100 Hz | Contactless sensing of the face | 4 of 7 | ▲ Ahead (First word recognizer from transmission between skin antennas; none of 7 earlier radio-frequency recognizers did it.) |
| M06 Decoding | Magnitude and phase-delta spectra into one BiLSTM layer | Engineered radar features with template matching or classical classifiers |  | ● Standard (BiLSTM is the authors' 'somewhat standard' sequence classifier, imported from other signal types; departs from radar template matching without a radar comparison.) |
| M07 Runtime aids | Closed 50-word set; word endpoints set manually from the audio, test items included | Closed set with given word boundaries |  | ● Standard (Boundaries unavailable in silent use.) |
| M08 Output | Isolated word label (50 classes) | Closed-set word labels |  | ● Standard |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word | Prompted labels |  | ● Standard |
| M12 Evaluation | Random 70/10/20 split over all sessions, and leave-one-session-out after antenna re-attachment; feature set picked per speaker on test accuracy | Within speaker inside one session |  | ● Standard (Held-out sessions after re-attachment exceed the usual single-session design; feature set chosen on test accuracy (Fig. 6).) |
| M13 Hardware & limits | Custom SFCW board with FPGA, taped antennas; code and data public | Laboratory hardware |  | ● Standard |

</details>

## Verdict

At publication the paper's 99.17% on 50 German words, two speakers modeled separately with sessions mixed in training and test [[1]](#ref-1), was the highest accuracy of any radio-frequency word recognizer: earlier results were 92.8% on 10 vocalized digits as tabulated in Table 3 [[2]](#ref-2), about 86% on the top-100 English words without sound from face-mounted RFID tags [[3]](#ref-3), about 85% on 10 silent words [[4]](#ref-4) and 0.826 on 13 words [[5]](#ref-5) (Appendix), a gain in accuracy, not vocabulary. Today no later radio-frequency recognizer reports more on 50 or more words with sessions mixed (Appendix); a later 91.1% on held-out sessions [[6]](#ref-6) is not matched (M05 below). The one changed component is the sensor (M05), ahead as a first demonstration: the first word recognizer from transmission between antennas on the skin, none of 7 earlier radio-frequency recognizers having done it (Appendix); the group's own 2018 system classified 25 phonemes from such spectra with sweeps of about 2.7 Hz [[7]](#ref-7). Its strongest evidence is that accuracy survives re-attaching the antennas. The title overreaches: every word was spoken aloud (Methods), as the authors concede (Discussion). The headline also takes, per speaker, the feature set with the best test accuracy (Fig. 6 stars; Fig. 7 caption).

## Against the field, component by component

### M05 Sensors: transmission between antennas on the skin at 100 Hz

**Usual approach:** 4 of the 7 earlier radio-frequency speech recognizers sense the face from a distance: UWB reflection 1–2 cm from the mouth [[2]](#ref-2), impulse radar at 10–16 cm [[4]](#ref-4), FMCW radar at about 15 cm [[5]](#ref-5) and Wi-Fi [[8]](#ref-8); one aims radar at the throat [[9]](#ref-9), and one reads RFID tags on the face with a remote reader [[3]](#ref-3) (Appendix). The paper tapes three antennas to the cheeks and chin and records two transmission spectra, 1 to 6 GHz, at 100 Hz (Abstract; Methods).

**State of the art:** with sessions mixed, 99.17% on 50 words is still the highest radio-frequency result at that vocabulary size (Appendix); [later] impulse radar reaches 88.95% on 25 silent words, 4 speakers (2023) [[10]](#ref-10). With sessions held out, [later] contactless radar reaches 91.1% on 50 words (2025) [[6]](#ref-6), with one participant, 16 training sessions and a placement check before each word, against 2 training sessions and re-taped antennas here; neither leads.

Skin antennas were the group's 2018 idea: two antennas on cheek and chin separated 25 phonemes at 93% and 85% for two subjects [[7]](#ref-7), but sweeps of about 2.7 Hz were "too slow to measure speech in real-time" (Introduction); measuring at 100 Hz is what makes a word recognizer of it (Appendix). The stronger result is robustness to placement: with antennas re-taped between sessions, checked only by eye (Methods), accuracy stays at 88.87%, where the [concurrent] contactless FMCW system reaches 81.79% across sessions on 13 words [[11]](#ref-11) and the group's [concurrent] headset 76.50% across sessions [[12]](#ref-12). The cost of a new session is still large: for speaker 2 accuracy falls from 98.67% to 82.60% (Fig. 6), and the error rate over both speakers rises from 0.83% to 11.13%<!--calc-->. The authors report that reflection spectra were too placement-sensitive and head size changes the spectra (Discussion). Verdict: ahead as a first demonstration, repeated over 2 speakers with 3 sessions each.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten prompted repetitions per word per session, three sessions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels; audio recorded alongside | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker BiLSTM, random search over 20 hyperparameter sets | Speaker-dependent training | – | standard |
| M04 Use-time action | Words spoken aloud | Prompted isolated words | – | standard |
| M05 Sensors | Three antennas taped to cheeks and chin; two transmission spectra, 1-6 GHz, 128 points, 100 Hz | Contactless sensing of the face (4) | 99.17%, 50 words, sessions mixed in training and test (this paper; unchanged) | ahead |
| M06 Processing and decoding | Magnitude and phase-delta spectra into one BiLSTM layer | Engineered radar features with template matching or classical classifiers | – | standard |
| M07 Lexicon and LM | Closed 50-word set; word endpoints set manually from the audio, test items included | Closed set with given word boundaries | – | standard |
| M08 Output | Isolated word label (50 classes) | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted word | Prompted labels | – | standard |
| M12 Evaluation | Random 70/10/20 split over all sessions, and leave-one-session-out after antenna re-attachment; feature set picked per speaker on test accuracy | Within speaker inside one session | – | standard |
| M13 Device and cost | Custom SFCW board with FPGA, taped antennas; code and data public | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- **Silent speech is not tested.** Every word was "recorded (vocalized)" (Methods, Study design); the authors say the results "currently apply to vocalized recordings" (Discussion). Silent priors [[4]](#ref-4) are a different task, as the paper's note on vocalized-mouthed discrepancies implies (Discussion).
- **Test-data selection in the headline.** The headline feature set per speaker is the one with "the highest mean inter-session test accuracy" (Fig. 7 caption; Fig. 6 stars). Fixing set 5, speaker 1's best, for both speakers gives 98.50% and 87.70%<!--calc-->; fixing set 6, speaker 2's best, drops the inter-session mean to 62.70%<!--calc-->, so the headline depends on a choice among six sets made with test data. Hyperparameters were chosen on validation data, sub-optimal test values kept (Methods).
- **Audio word boundaries at test.** All utterances, test items included, were endpointed manually from the simultaneous audio (Methods; Fig. 5); a silent user provides no audio.
- **"State of the art" across modalities.** The claim (Discussion) rests on Table 3, mixing 9 to 2500 words, speaking modes and splits; its other inter-session entry (sEMG, 108 words) was tested subvocal.
- Two male speakers, one random multi-session split and no repeated runs (Methods; Fig. 6); chance is 2% for 50 words<!--calc-->.

## What the field needs next

- M04: the same antennas with silent articulation, against voiced speech on the same speakers.
- M05: skin transmission against contactless radar on the same speakers, words and held-out sessions.
- M07: word detection from the radar stream alone, without audio endpoints.
- M12: one feature set fixed in advance, and held-out speakers.

## Questions for the authors

- Which feature set and hyperparameters would have been chosen without looking at test accuracy, and what do they score?

## Appendix: literature search

**M05, contactless-radar-word-recognition-sensor.** Inclusion rule: recognizers of speech items from radar or other radio-frequency sensing of the face, neck or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi, RFID, backscatter), versions merged by title; design compared: where the radio element sits and what is measured (reflection or Doppler from a distance, Wi-Fi channel state, or transmission between antennas on the skin) and at what frame rate. Excluded: articulator characterization or movement detection without speech items, transmission modeling without a recognizer, reviews and datasets without a recognizer. Chronology: prior before 2021-09, concurrent 2021-09 to 2022-09, later after. Whole-collection totals, not design counts: slot-filled 7,329 unique studies; keyword matches 35 unique studies in the topic table. Prior population: 7 unique studies (Jellyman et al. 2008 [[9]](#ref-9); Eid and Wallace 2009 [[2]](#ref-2); Wang et al. 2016 [[8]](#ref-8); Shin and Seo 2016 [[4]](#ref-4); Birkholz et al. 2018 [[7]](#ref-7); Wang et al. 2019 [[3]](#ref-3); Ferreira et al. 2021 [[5]](#ref-5)). Usual design: contactless sensing of the face, 4 of 7 (confirmed); aimed at the throat 1; RF element on the skin 2 (antennas, tags); transmission between skin antennas recognizing words 0 of 7. Earlier word accuracies: 92.8% on 10 vocalized digits (as tabulated by the target), about 86% on 100 words, about 85% on 10 silent words, 0.826 on 13 words. Concurrent: 4 studies, among them [[11]](#ref-11) and [[12]](#ref-12). Main-text keyword run over the whole collection (transmission spectra, transmission through the vocal tract, antennas on the cheeks, chin or facial skin): 28 papers; 10 on radio-frequency speech sensing, all first public in 2022-03 or later (the target, the same group's concurrent and later skin-antenna recognizers, and later contactless or modeling work), 3 reviews, 15 unrelated; earlier radio-frequency recognizers with this design 0. Known-item recall: the three radio-frequency recognizers the target cites, one with a record in the collection, found 1 of 1 (1.0); topic-table seed set 1.0. Read in full: the target, [[5]](#ref-5), [[4]](#ref-4); at the matching passage: [[7]](#ref-7), [[3]](#ref-3), [[6]](#ref-6), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12); other entries of the topic table: a [later] face-mask RFID tag [[13]](#ref-13) and a neck-worn textile strain sensor [[14]](#ref-14) (not RF, excluded).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). Target. [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md) [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md)
2. <a id="ref-2"></a>Eid, A. M., Wallace, J. W. “Ultrawideband Speech Sensing.” *IEEE Antennas and Wireless Propagation Letters*, 2009, 8, 1414–1417. doi:[10.1109/LAWP.2010.2040574](https://doi.org/10.1109/LAWP.2010.2040574).
3. <a id="ref-3"></a>Wang, J., Pan, C., Jin, H., Singh, V., Jain, Y., Hong, J. I., et al. “RFID Tattoo: A Wireless Platform for Speech Recognition.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2019, 3(4), 1-24. doi:[10.1145/3369812](https://doi.org/10.1145/3369812).
4. <a id="ref-4"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-contactless-silent-speech-recognition-based-on-detection-of-active-and-visible-articulators) [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
5. <a id="ref-5"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “RaSSpeR: Radar-based Silent Speech Recognition.” *Proc. Interspeech 2021*, 2021, 646–650. doi:[10.21437/Interspeech.2021-1413](https://doi.org/10.21437/Interspeech.2021-1413). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/rassper-radar-based-silent-speech-recognition) [wiki: isca-ferreira21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21_interspeech/article.md) [wiki: isca-ferreira21-rassper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21-rassper/article.md)
6. <a id="ref-6"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
7. <a id="ref-7"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404-2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
8. <a id="ref-8"></a>Wang, G., Zou, Y., Zhou, Z., Wu, K., Ni, L. M. “We Can Hear You with Wi-Fi!.” *IEEE Transactions on Mobile Computing*, 2016, 15(11), 2907–2920. doi:[10.1109/TMC.2016.2517630](https://doi.org/10.1109/TMC.2016.2517630).
9. <a id="ref-9"></a>Jellyman, K. A., Liu, W. M., Mason, J. S. D., Evans, N. W. D. “An assessment of speech related information contained in GEMS signals.” *Proc. 16th European Signal Processing Conference (EUSIPCO 2008)*, 2008. <https://www.eurecom.edu/publication/2535/download/mm-evanni-080825.pdf>
10. <a id="ref-10"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844-144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
11. <a id="ref-11"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [concurrent] [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md) [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md)
12. <a id="ref-12"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835-4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [concurrent] [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
13. <a id="ref-13"></a>Hameed, H., Lubna, Usman, M., Kazim, J. U. R., Assaleh, K., Arshad, K., et al. “Artificial intelligence enabled smart mask for speech recognition for future hearing devices.” *Scientific Reports*, 2024, 14, 30112. doi:[10.1038/s41598-024-81904-y](https://doi.org/10.1038/s41598-024-81904-y). [later] [wiki: pmc-11614889-rfid-smart-mask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11614889-rfid-smart-mask/article.md) [wiki: doi-10.1038-s41598-024-81904-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-81904-y/article.md)
14. <a id="ref-14"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive textile strain sensors redefine wearable silent speech interfaces with high machine learning efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)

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
- [`components/M05/contactless-radar-word-recognition-sensor.csv`](../../components/M05/contactless-radar-word-recognition-sensor.csv): M05 topic "contactless-radar-word-recognition-sensor", every candidate paper with its decision (7329 slot-filled, 35 pattern match, usual design in 2, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). Decoding standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors). Evaluation standard; four-class trial counts exceed the inner-speech trials.
- [Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques](../neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g/) (2022). Level with, not above, the earlier 51.90% on the same four imagined-speech classes (50.10%); first graph Fourier and learned-graph features, but no ablation shows they add accuracy.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
