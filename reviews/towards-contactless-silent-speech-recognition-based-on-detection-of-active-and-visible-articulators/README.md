# Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar

Young Hoon Shin, Jiwon Seo. Sensors, 2016, 16(11), 1812. [DOI](https://doi.org/10.3390/s16111812)


**Section:** [Radar, RF & Wi-Fi](../../README.md#radar-rf--wi-fi)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 20 prompted silent repetitions per item, one session | Prompted repetitions |  | ● Standard (One session per speaker.) |
| M02 Teacher signal | Prompt labels, no audio | Prompt labels |  | ● Standard (No audio channel.) |
| M03 Train / calibrate | Per-speaker template sets, no training | Speaker-dependent templates or models |  | ● Standard (Every test item matched within its own speaker.) |
| M04 Use-time act | Silent articulation, head kept still | Silent articulation |  | ● Standard (Speakers told to keep heads still.) |
| M05 Sensing | Commercial IR-UWB radar chip at 10-16 cm, silent words | RF sensing of voiced speech | 3 of 3 | ▲ Ahead (First RF recognizer tested on silent articulation; accuracy between the two voiced digit results.) |
| M06 Decoding | Nearest echo by truncated-template CLEAN, two features, MD-DTW | No range-gated echo; whole response or spatial beam | 3 of 3 | ▲ Ahead (Range-gated nearest echo, 0 of 3 earlier; same-data gain of 23.1 points on 10 digits; 43.15% on 25 words in later replication.) |
| M07 Runtime aids | None | No lexicon or language model |  | – Not applicable (Closed-set matching.) |
| M08 Output | 10 isolated digits; 5 vowels from one speaker | Closed-set word labels |  | ● Standard (Chance level not stated.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted item | Prompted labels |  | ● Standard (Labels from the prompt.) |
| M12 Evaluation | Per-speaker jackknife within one session | Within speaker, one session |  | ● Standard (No per-speaker table, spread or later session; robustness claim rests on two speakers.) |
| M13 Hardware & limits | Commercial radar chip, offline processing | Bench prototype |  | ● Standard (Hand-held use asserted, not measured.) |

</details>

## Verdict

On ten silently mouthed digits from five speakers the system reaches 84.5% mean accuracy (Table 4) [[1]](#ref-1), the first radio-frequency result on silent speech: the earlier radio digit results, about 93% with a UWB antenna 1–2 cm from the mouth [[2]](#ref-2) and 77% with throat-aimed GEMS radar over 4 speakers [[3]](#ref-3), were on spoken digits<!--calc-->; today the same group's contactless IR-UWB system reaches 88.95% on a larger task, 25 silent words from 4 speakers with leave-one-out over 20 repetitions, and reproduces this method at 88% on the original 10 digits [[4]](#ref-4). Both changed components are ahead: the sensor (M05), a commercial impulse-radar chip at 10–16 cm on silent articulation, and the front end (M06), which keeps only the nearest articulator echo in range and gains 23.1 points over conventional CLEAN on the same recordings<!--calc-->, a gain that held on 10 digits only. The head-movement claim rests on two speakers, one an author, with head motion not measured (§3.2). The related work omits a contactless Wi-Fi word recognizer on commercial hardware with word segmentation [[5]](#ref-5), and every number comes from one session per speaker.

## Against the field, component by component

### M05 Sensors: radar on silent articulation

**Usual approach:** All 3 earlier radio-frequency speech recognizers tested voiced speech (Appendix): GEMS radar at the throat with digits read aloud [[3]](#ref-3), a UWB monopole in a headset 1–2 cm from the mouth [[2]](#ref-2), and Wi-Fi sensing of talking people [[5]](#ref-5). The paper records silent words with a radar 10–16 cm away (§3.1, §3.2).

**State of the art:** [later] (2023) the same group's contactless IR-UWB system reaches 88.95% on 25 silent words from 4 speakers within speaker [[4]](#ref-4); [later] worn antennas reach 99.17% multi-session and 88.87% inter-session on vocalized words [[6]](#ref-6).

Verdict: ahead, as a first demonstration: none of the 3 earlier recognizers (Appendix) recognized silent speech, Eid and Wallace name it only as something the method "may allow" [[2]](#ref-2), and radar signatures of silent articulation had been characterized without a recognizer [[7]](#ref-7). The accuracy is not a lead: 84.5% on silent digits sits between the two voiced digit results<!--calc-->. Commodity hardware is not new: WiHear ran on "commercial Wi-Fi infrastructure" [[5]](#ref-5), against the paper's "special radar hardware" contrast (§1). In [later] work, contactless FMCW gives 81.80% on held-out speakers [[8]](#ref-8); worn options include a headset (76.50% across sessions, mode not stated) [[9]](#ref-9), textiles (95.25%, 20 words) [[10]](#ref-10) and an RFID mask [[11]](#ref-11).

### M06 Processing: nearest-echo features

**Usual approach:** None of the 3 earlier recognizers isolates the nearest echo in range (Appendix); WiHear comes closest, beam-steering onto the mouth [[5]](#ref-5); the others use the whole response. The paper locates the first echo with a template cut to its front 25% and keeps distance and correlation amplitude per scan, matched by MD-DTW (§2.2.3, §2.4).

**State of the art:** [later] (2023) on 25 silent words from 4 speakers, this paper's front end with MD-DTW gives 43.15% against 88.95% for envelope features with a DNN–HMM (Table 2) [[4]](#ref-4); a single-participant network reaches 91.1% on 50 words [[12]](#ref-12).

Verdict: ahead by design: range gating per scan differs from WiHear's spatial beam, which keeps the whole multipath profile of the mouth. The authors' own comparison on the same recordings gives 84.5% (Table 4) against 61.4% for conventional CLEAN (Table 3), 23.1 points or 38% relative<!--calc-->. Template length and stopping rule change together, so no row says which carries the gain (§3.2). The [later] reimplementation reproduces it at 88% on 10 digits but falls 45.8 points behind envelope features on 25 words<!--calc--> [[4]](#ref-4): two features do not scale.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 20 prompted silent repetitions per item, one session | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels, no audio | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker template sets, no training | Speaker-dependent templates or models | – | standard |
| M04 Use-time action | Silent articulation, head kept still | Silent articulation | – | standard |
| M05 Sensors | Commercial IR-UWB radar chip at 10-16 cm, silent words | RF sensing of voiced speech (3) | 88.95%, 25 silent words, 4 speakers, within speaker [[4]](#ref-4) (2023) | ahead |
| M06 Processing and decoding | Nearest echo by truncated-template CLEAN, two features, MD-DTW | No range-gated echo; whole response or spatial beam (3) | 25 silent words, 4 speakers: 88.95% (envelope features) vs 43.15% for this front end [[4]](#ref-4) (2023) | ahead |
| M07 Lexicon and LM | None | No lexicon or language model | – | not applicable |
| M08 Output | 10 isolated digits; 5 vowels from one speaker | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted item | Prompted labels | – | standard |
| M12 Evaluation | Per-speaker jackknife within one session | Within speaker, one session | – | standard |
| M13 Device and cost | Commercial radar chip, offline processing | Bench prototype | – | standard |

## Where the claims outrun the evidence

- Head movement (§3.2). The claim rests on speaker 2 against speaker 5 (precision 0.785 against 0.966; 0.505 against 0.894 with conventional CLEAN). Speaker 5 is an author practised at keeping still, and head motion was not measured (§2.3, §3).
- Comparison with other interfaces (§4). About 85% on 10 digits is called "comparable" to ultrasound and video at about 75% on 2500 words, a vocabulary 250 times larger<!--calc-->, and below EMA (80–97%, 25 words) and NAM (93.5%, 24 utterances).
- Missing priors (§1, §2.3). Eid and Wallace's roughly 93% on spoken digits goes unreported<!--calc-->, and speech activity detection is new only for IR-UWB: WiHear segmented words from radio reflections and measured its segmentation accuracy [[5]](#ref-5).
- Speech activity detection is not evaluated (§2.3). Its thresholds are checked only on the five test speakers; no miss or false-alarm rate is given, and the authors concede that non-speech articulator movements pass.
- Protocol (§3.2). Each test word is matched against the other 199 recordings of its speaker from the same sitting, 19 of them the same word<!--calc-->.

## What the field needs next

- M12: a later session and held-out speakers, with per-speaker accuracy.
- M06: an ablation that separates the truncated template from the stop-after-first-echo rule.
- M05: head motion measured and accuracy reported against it.

## Questions for the authors

- Were the 20 repetitions of a word recorded consecutively?
- How was the 25% template length chosen, and on which data?
- What is each speaker's word accuracy?

## Appendix: literature search

**M05, contactless-radar-word-recognition-sensor.** Inclusion rule: recognition of speech items from radar or other RF sensing of the face, neck or articulators; acoustic sonar, ultrasonic Doppler, throat microphones, characterization without recognition, audio recovery without recognition, datasets without a recognizer and reviews excluded; versions merged by title; prior = first public before 2016-04, [concurrent] 2016-04 to 2017-04. Counts: slot-filled 7,329 unique studies; pattern match 35 unique studies. Population: 80 candidate records, 28 included (17 studies: 3 prior, 0 concurrent, 14 later), 52 excluded, including every RF work the target cites (vocal vibration and 94 GHz speech acquisition without recognition). Usual design at the target's time: voiced speech 3 of 3 (confirmed); silent articulation 0 of 3; UWB reflection near the mouth 1 of 3. Known-item recall 1.0 (5 seeds). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3); state of the art read at the matching passage: [[4]](#ref-4), [[12]](#ref-12); silent-speech radar characterization: [[7]](#ref-7).

**M06, radar-word-recognition-features-and-classifier.** Inclusion rule: the same population; design compared is what is taken from the RF response (whole-response features versus a located articulator echo) and the matcher. Counts: slot-filled 7,345 unique studies; pattern match 35 unique studies. Usual design at the target's time: range-gated nearest echo 0 of 3 (confirmed); articulator isolated spatially 1 of 3 (WiHear beam focusing); whole-response features 2 of 3; template or DTW matching 2 of 3. Known-item recall 1.0 (5 seeds). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
2. <a id="ref-2"></a>Eid, A. M., Wallace, J. W. “Ultrawideband Speech Sensing.” *IEEE Antennas and Wireless Propagation Letters*, 2009, 8, 1414–1417. doi:[10.1109/LAWP.2010.2040574](https://doi.org/10.1109/LAWP.2010.2040574).
3. <a id="ref-3"></a>Jellyman, K. A., Liu, W. M., Mason, J. S. D., Evans, N. W. D. “An assessment of speech related information contained in GEMS signals.” *Proc. 16th European Signal Processing Conference (EUSIPCO 2008)*, 2008. <https://www.eurecom.edu/publication/2535/download/mm-evanni-080825.pdf>
4. <a id="ref-4"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844–144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
5. <a id="ref-5"></a>Wang, G., Zou, Y., Zhou, Z., Wu, K., Ni, L. M. “We Can Hear You with Wi-Fi!.” *IEEE Transactions on Mobile Computing*, 2016, 15(11), 2907–2920. doi:[10.1109/TMC.2016.2517630](https://doi.org/10.1109/TMC.2016.2517630).
6. <a id="ref-6"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
7. <a id="ref-7"></a>Holzrichter, J. F. “Characterizing Silent and Pseudo-Silent Speech using Radar-like Sensors.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-223](https://doi.org/10.21437/Interspeech.2009-223). [wiki: isca-holzrichter09-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09-radar/article.md) [wiki: isca-holzrichter09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09_interspeech/article.md) [wiki: isca-holzrichter09_radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09_radar/article.md)
8. <a id="ref-8"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [later] [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md) [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md)
9. <a id="ref-9"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835–4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [later] [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
10. <a id="ref-10"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive textile strain sensors redefine wearable silent speech interfaces with high machine learning efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
11. <a id="ref-11"></a>Hameed, H., Lubna, Usman, M., Kazim, J. U. R., Assaleh, K., Arshad, K., et al. “Artificial intelligence enabled smart mask for speech recognition for future hearing devices.” *Scientific Reports*, 2024, 14, 30112. doi:[10.1038/s41598-024-81904-y](https://doi.org/10.1038/s41598-024-81904-y). [later] [wiki: pmc-11614889-rfid-smart-mask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11614889-rfid-smart-mask/article.md) [wiki: doi-10.1038-s41598-024-81904-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-81904-y/article.md)
12. <a id="ref-12"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)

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
- [`components/M06/radar-word-recognition-features-and-classifier.csv`](../../components/M06/radar-word-recognition-features-and-classifier.csv): M06 topic "radar-word-recognition-features-and-classifier", every candidate paper with its decision (7345 slot-filled, 35 pattern match, usual design in 2, 4 read in full)


## More reviews in Radar, RF & Wi-Fi

- [RaSSpeR: Radar-based Silent Speech Recognition](../rassper-radar-based-silent-speech-recognition/) (2021). First FMCW radar word recognizer: 82.6% on 13 words, near the earlier 85% on 10 words with IR-UWB; tested within one session, and the paper never says whether words were mouthed or voiced.
- [Movement Detection of Tongue and Related Body Parts Using IR-UWB Radar](../movement-detection-of-tongue-and-related-body-parts-using-ir-uwb-radar/) (2022). Chin-aimed radar and an envelope + GMM-HMM front end are standard; the binary rest-vs-touch task shows some closed-mouth movement, not tongue-specific sensing.
- [IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases](../ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases/) (2023). FERASEC is a standard engineered radar front end with a large gain over 2016 features; phoneme novelty holds only for consonant syllables, and evaluation is within-speaker.
- [IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks](../ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol/) (2025). Level with the best 50-word radar result (91.1%, one person, held-out sessions); learning beats the group's hand-crafted features, but whether words were mouthed or voiced is unstated.
- [Multimodal Silent Recognition of Phonemes Using Radar and Optopalatographic Silent Speech Interfaces](../multimodal-silent-recognition-of-phonemes-using-radar-and-optopalatographic-silent-speech-interf/) (2025). Level with the best earlier radar phoneme result (90.06% vs 89%); adding a palate sensor to radar buys about one point, as palate data did for EMA in 2006, and silent speech is not shown.
- [Articulatory movements influence electromagnetic wave transmission through the vocal tract](../articulatory-movements-influence-electromagnetic-wave-transmission-through-the-vocal-tract/) (2026). Physical modeling and measurement of contact RF transmission through the vocal tract for three sustained vowels in two participants; simulations qualitatively agree with measurements below about 3 GHz.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
