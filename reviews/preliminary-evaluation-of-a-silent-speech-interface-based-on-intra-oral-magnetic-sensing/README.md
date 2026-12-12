# Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing

Lam A. Cheah, Jie Bai, Jose A. Gonzalez, James M. Gilbert, Stephen R. Ell, Phil D. Green, Roger K. Moore. BIOSTEC 2016, Vol. 1: BIODEVICES, 108-116, 2016. [doi:10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read digit strings, parallel audio | Overt speech with parallel audio |  | ● Standard (Randomised prompts every 5 s (§4.1).) |
| M02 Teacher signal | Prompt labels, corrected from audio | Prompt or transcript labels |  | ● Standard (Mislabelled utterances corrected (§4.3).) |
| M03 Train / calibrate | Speaker-dependent HMMs per session | Speaker-dependent training |  | ● Standard (Sessions not merged (§4.4).) |
| M04 Use-time act | Overt articulation | Overt articulation |  | ● Standard (Audio recorded alongside (§4.1).) |
| M05 Sensing | 3 tri-axial magnetometers in a palatal retainer, 6 glued magnets | Sensing outside the mouth (EMA coils or magnetometers on a frame) | 17 of 17 | ● Standard (New for magnets; palatal sensor plates preceded [@birkholz2012advances].) |
| M06 Decoding | Whole-word HMMs on field values plus deltas | HMM recogniser on articulator signals |  | ● Standard (Settings from earlier work, not optimised (§4.3).) |
| M07 Runtime aids | 11-digit vocabulary, connected strings | Closed vocabulary |  | ● Standard (TIDigits prompts (§4.2).) |
| M08 Output | Digit strings, text-to-speech playback | Text labels |  | ● Standard (Playback described, not evaluated (§3.3).) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline scoring.) |
| M10 Correction | None, offline | None |  | – Not applicable (Offline scoring.) |
| M11 Eval reference | Prompt labels, endpoints corrected from audio | Prompt labels |  | ● Standard (Manual endpoint correction (§4.3).) |
| M12 Evaluation | One speaker, two sessions, rotated folds within session | Rotated folds within one speaker |  | ● Standard (Headset results of unstated origin (§4.4).) |
| M13 Hardware & limits | Sealed retainer: microcontroller, 40 mAh battery, Bluetooth | Sensor plate read by equipment outside the mouth | 3 of 3 | ▲ Ahead (About 1 h active; 16.5 h estimated (§3.4, §4.5).) |

</details>

## Verdict

At publication the intraoral unit stood below the best comparable result: 75.7% word accuracy on connected digits for one speaker [[1]](#ref-1), against 95.90% for the group's earlier magnet prototype on connected digits [[2]](#ref-2), as reported in [[3]](#ref-3), and about 90.5% for its headset in Fig. 6; today the best intraoral figure is about 85.5% [[4]](#ref-4) [later]. Moving the magnetometers into a palatal retainer (M05) is standard: sensor plates in the mouth already fed recognisers (Appendix), and accuracy fell. Sealing sensors, processor, battery and radio in the mouth (M13) is ahead, a first demonstration; SilentSpeller (2022) reported recognition only with a cabled palate, and its sealed in-mouth prototype has no recognition results (§8.1.1) [[5]](#ref-5) [later]. Sampling rate, sensitivity and background cancellation change with the placement (Table 2), beyond the four causes the authors list (§4.4); everything rests on overt digits from one speaker.

## Against the field, component by component

### M05 Sensors: magnetometers moved into the palate

**Usual approach:** Before 2015-08, all 17 prior magnetically sensed speech decoders sensed from outside the mouth (Appendix), with articulograph coils or with magnetometers on a frame [[6]](#ref-6), [[3]](#ref-3). The paper puts three magnetometers in a palatal retainer (§3.2), with tongue magnets 16 to 25 times smaller (§4.5).

**State of the art:** On the same digits with magnet sensing, the 2017 extended version gives about 92.5% word accuracy for the headset and about 85.5% for an improved retainer (Fig. 9) [[4]](#ref-4) [later]: the gap narrowed from about 15 to about 7 points<!--calc--> but did not close.

Sensor plates inside the mouth were not new for decoding: the 62 electropalatograph contacts fed the MOCHA recognisers [[7]](#ref-7), [[8]](#ref-8), and an electro-optical pseudopalate reached 69.1% vowel recognition in 2012 [[9]](#ref-9). New are magnetometers on the plate. The authors list four possible causes of the 15% loss, among them near-field non-linearity, and leave their weight to further work (§4.4); the extended version moved the front sensor aside to avoid tongue-tip saturation [[4]](#ref-4). Table 2 adds three differences the paper does not discuss: sensitivity from 440 to 230 LSb/gauss, sampling from 100 to 80 Hz, and no cancellation channels. The drop therefore cannot be assigned to sensor position (Table 2; §4.4). Verdict: standard.

### M13 Device: a sealed, battery-powered intraoral unit

**Usual approach:** The 3 prior decoders with sensors in the mouth read the plate with equipment outside it (Appendix), such as a pseudopalate with circuits bent around the incisors (§2) [[9]](#ref-9); the group's predecessor was wireless but head-worn [[10]](#ref-10). The paper seals magnetometers, microcontroller, 40 mAh battery and Bluetooth radio in the retainer (§3.2, §3.3).

**State of the art:** The best later intraoral recogniser, SilentSpeller (2022), reached 93% word accuracy in silent spelling for two users over 1164 words, with its palate cabled to a module outside the mouth (§3.2); its sealed in-mouth prototype reports no recognition results (§8.1.1) [[5]](#ref-5) [later].

Of 3 prior and 4 later intraoral-sensor decoders, only the target's extended version places power, processing and radio in the mouth (Appendix). Wireless intraoral magnetometers existed for tongue-computer control, as the authors credit (§2) [[11]](#ref-11); the step is doing it for speech. The demonstration is thin: about one hour of continuous operation (§3.4), an estimated 16.5-hour day (§4.5), one retainer type (§3.5), two sessions of one speaker. Verdict: ahead, as a first demonstration.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read digit strings, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Prompt labels, corrected from audio | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs per session | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt articulation | Overt articulation | – | standard |
| M05 Sensors | 3 tri-axial magnetometers in a palatal retainer, 6 glued magnets | Sensing outside the mouth (EMA coils or magnetometers on a frame) (17) | about 85.5% word accuracy, intraoral, digits, one speaker, 2017 [[4]](#ref-4) | standard |
| M06 Processing and decoding | Whole-word HMMs on field values plus deltas | HMM recogniser on articulator signals | – | standard |
| M07 Lexicon and LM | 11-digit vocabulary, connected strings | Closed vocabulary | – | standard |
| M08 Output | Digit strings, text-to-speech playback | Text labels | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Prompt labels, endpoints corrected from audio | Prompt labels | – | standard |
| M12 Evaluation | One speaker, two sessions, rotated folds within session | Rotated folds within one speaker | – | standard |
| M13 Device and cost | Sealed retainer: microcontroller, 40 mAh battery, Bluetooth | Sensor plate read by equipment outside the mouth (3) | – | ahead |

## Where the claims outrun the evidence

- Stability is offered as an expectation (abstract; §5) without a test: the speaker avoided large head movements, as the unit has no cancellation (§4.1).
- The higher signal-to-noise ratio is stated as obtained (§4.5) but given no value, while sensitivity halved (Table 2).
- The headset data of Fig. 6 and Fig. 7 have no stated sessions or date, and the same headset appears at about 90.5% here and about 92.5% in the extended version [[4]](#ref-4) without explanation. That version calls the devices "close comparable" while its Fig. 9 still shows about 7 points<!--calc--> [[4]](#ref-4).
- Internal inconsistencies: palatal space of 59.7 mm3 and circuit volume of 36.7 mm3 (§3.1, §3.2) against a 70 × 55 × 25 mm3 prototype (Table 2); active current of 29.5 mA in Table 1 against 30.5 mA in Table 2.
- "a major step towards creating a viable SSI" (§5) rests on digits spoken aloud by one speaker (audio recognised at 99%, §4.4).

## What the field needs next

1. M05: headset and retainer in the same sessions at one sampling rate, both with background cancellation, several speakers.
2. M13: measured battery life over a day, and recognition after reinsertion on other days.
3. M12: recognition under deliberate head and jaw movement, testing §5.
4. M04: silent articulation by laryngectomy users.

## Questions for the authors

- When, and in which sessions, were the headset results of Fig. 6 and Fig. 7 recorded, and with the same magnet placement?
- In which unit are the 59.7 and 36.7 volumes of §3.1 and §3.2 given?
- How was the higher signal-to-noise ratio of §4.5 measured?

## Appendix: literature search

Setting: speech decoders (recognition or synthesis) whose test input comes from sensors on the articulators or inside the mouth. Prior = first public before 2015-08 (target first public 2016-02, BIOSTEC 2016, February); [concurrent] 2015-08 to 2016-08; [later] after 2016-08. Versions merged by title; the group's earlier designs count as separate priors. Same-group priors: [[6]](#ref-6), [[3]](#ref-3) and [[10]](#ref-10); Bai et al. 2015 is a design study of the same unit (palatal space and circuit timing; no recognition reported, per §3.1 and §3.3); [[4]](#ref-4) [later] is the extended version.

- **M05 / magnetometer-speech-sensing.** Inclusion rule: the topic table's rule (speech decoders whose test input is measured with magnetic sensors on or near the face, jaw, tongue or neck), classified by where the sensing elements sit. Counts: 7,329 slot-filled; 352 unique studies with keyword matches; every candidate decided. Prior unique studies: 17; wired EMA coils 13, magnetometers outside the mouth 4, magnetometers inside the mouth 0 (confirmed). [concurrent]: 7 (EMA 5, PMA 2). [later] with magnetometers inside the mouth: 1, the extended version. From the target's reference list, not in the collection: Fagan 2008, Gilbert 2010, [[2]](#ref-2) (95.90% on connected digits, as reported in [[3]](#ref-3)) and [[10]](#ref-10), all with sensors outside the mouth (§1). Read in full: [[6]](#ref-6), [[3]](#ref-3), [[9]](#ref-9), [[4]](#ref-4). Known-item recall 1.0 (5 of 5 seeds).
- **M13 / intraoral-sensing-unit-for-speech-decoding.** Inclusion rule: speech decoders (any signal) that recognise or synthesise speech from sensors on an appliance inside the mouth, classified by whether sensing electronics, power and radio are sealed in the mouth or the plate is read by external equipment; phonetic palatography studies, inversion, feedback displays, corpora, reviews and non-speech intraoral interfaces excluded. Counts: 6,075 slot-filled; 53 records (48 unique studies) with keyword matches plus 129 records with main-text keyword matches only, 182 records in all, each with an include or exclude decision. Prior unique studies: 3, all with the plate read by external equipment, self-contained 0 (confirmed); [concurrent] 0; [later] 4: self-contained 1 (the extended version), cabled 1 ([[5]](#ref-5)), connection not stated 2 (one is [[12]](#ref-12)). Excluded from the target's reference list: [[11]](#ref-11) and two other non-speech intraoral interfaces. Recall sample: 30 main-text keyword matches (seed 1), none an intraoral-sensor speech decoder. Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (4 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Gilbert, J. M., Ell, S. R., Green, P. D., et al. “Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Vol. 1: BIODEVICES*, 2016, 108-116. doi:[10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116). Target. [wiki: doi-10.5220-0005824501080116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005824501080116/article.md)
2. <a id="ref-2"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing.” *Speech Communication*, 2013, 55(1), 22-32. doi:[10.1016/j.specom.2012.02.001](https://doi.org/10.1016/j.specom.2012.02.001).
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Bai, J., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography.” *Proc. Interspeech 2014*, 2014, 1018-1022. doi:[10.21437/Interspeech.2014-266](https://doi.org/10.21437/Interspeech.2014-266). [wiki: isca-gonzalez14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14_interspeech/article.md) [wiki: isca-gonzalez14-pma](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14-pma/article.md)
4. <a id="ref-4"></a>Cheah, L. A., Gilbert, J. M., Gonzalez, J. A., Bai, J., Ell, S. R., Green, P. D., et al. “Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement.” *Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Communications in Computer and Information Science 690*, 2017, 22-38. doi:[10.1007/978-3-319-54717-6_2](https://doi.org/10.1007/978-3-319-54717-6_2). Extended version of the target. [later] [wiki: doi-10.1007-978-3-319-54717-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54717-6/article.md)
5. <a id="ref-5"></a>Kimura, N., Gemicioglu, T., Womack, J., Zhao, Y., Li, R., Bedri, A., et al. “SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography.” *Proc. CHI Conference on Human Factors in Computing Systems (CHI '22)*, 2022. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
6. <a id="ref-6"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md) [wiki: isca-hofe13-mvocaspeakers](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13-mvocaspeakers/article.md)
7. <a id="ref-7"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
8. <a id="ref-8"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
9. <a id="ref-9"></a>Birkholz, P., Dächert, P., Neuschaefer-Rube, C. “Advances in combined electro-optical palatography.” *Proc. Interspeech 2012*, 2012, 703-706. doi:[10.21437/Interspeech.2012-220](https://doi.org/10.21437/Interspeech.2012-220). [wiki: isca-birkholz12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz12_interspeech/article.md)
10. <a id="ref-10"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “A User-centric Design of Permanent Magnetic Articulography based Assistive Speech Technology.” *Proc. 8th International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2015)*, 2015, 109-116. doi:[10.5220/0005354601090116](https://doi.org/10.5220/0005354601090116).
11. <a id="ref-11"></a>Park, H., Kiani, M., Lee, H., Kim, J., Block, J., Gosselin, B., et al. “A Wireless Magnetoresistive Sensing System for an Intraoral Tongue-Computer Interface.” *IEEE Transactions on Biomedical Circuits and Systems*, 2012, 6(6), 571-585. doi:[10.1109/TBCAS.2012.2227962](https://doi.org/10.1109/TBCAS.2012.2227962).
12. <a id="ref-12"></a>Stone, S., Birkholz, P. “Silent-Speech Command Word Recognition using Electro-Optical Stomatography.” *Proc. Interspeech 2016 (Show & Tell)*, 2016. <https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html> [later] [wiki: isca-stone16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16_interspeech/article.md) [wiki: isca-stone16-eos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16-eos/article.md)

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
- [`components/M05/magnetometer-speech-sensing.csv`](../../components/M05/magnetometer-speech-sensing.csv): M05 topic "magnetometer-speech-sensing", every candidate paper with its decision (7329 slot-filled, 352 pattern match, usual design in 32, 4 read in full)
- [`components/M13/intraoral-sensing-unit-for-speech-decoding.csv`](../../components/M13/intraoral-sensing-unit-for-speech-decoding.csv): M13 topic "intraoral-sensing-unit-for-speech-decoding", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- [Towards an Intraoral-Based Silent Speech Restoration System for Post-laryngectomy Voice Replacement](../towards-an-intraoral-based-silent-speech-restoration-system-for-post-laryngectomy-voice-replacement/) (2017). Below the best at publication (about 85.5% vs 92.5% word accuracy on digits for the group's headset, same speaker), yet the best figure with magnets in the mouth; one speaker.
- [A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy](../a-real-time-silent-speech-system-for-voice-restoration-after-total-laryngectomy/) (2018). Adds no new result: its 75% and 92% intelligibility repeat the group's 2017 test, from whispered output its methods never mention; the phone app's real-time claim has no timings or scored output.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [BioKIT - Real-time Decoder for Biosignal Processing](../biokit-real-time-decoder-for-biosignal-processing/) (2014). EMG word error rate of 20.88% came within a point of the group's earlier 19.96% on other sessions; the new decoder runs an old recipe, and real time is never measured on EMG.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Permanent Magnetic Articulograph (PMA) vs Electromagnetic Articulograph (EMA) in Articulation-to-Speech Synthesis for Silent Speech Interface](../permanent-magnetic-articulograph-pma-vs-electromagnetic-articulograph-ema-in-articulation-to-speech/) (2019). First test of a wireless magnet tongue tracker against a commercial coil tracker for speech synthesis; the ranking is confounded by different speakers, labs and audio rates.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
