# Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor

Sijia Xu, Jie-Xiang Yu, Hongshuang Guo, Shu Tian, You Long, Jing Yang, Lei Zhang. Nature Communications 14, 219, 2023. [doi:10.1038/s41467-023-35893-7](https://doi.org/10.1038/s41467-023-35893-7)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | No model training | Same task in training and test |  | – Not applicable (Rule-based recognizer; no training data are collected.) |
| M02 Teacher signal | None | Class labels |  | – Not applicable (No training targets.) |
| M03 Train / calibrate | Per-user threshold | Per-user calibration |  | ● Standard (Calibration time and data not stated (Fig. 6a).) |
| M04 Use-time act | Morse-coded tongue movement | Evoked potentials (11 of 27) | 11 of 27 | ● Standard (No switch-based system among the 27; Morse switch input is established augmentative-communication practice; the throat site is new. No entry rate reported.) |
| M05 Sensing | One hydrogel pressure channel, throat | Several channels | 19 of 26 | ● Standard (Single throat channel as in 4 of 26 earlier studies; ionic hydrogel new to the setting (0 of 26), benefit for decoding untested.) |
| M06 Decoding | Pulse-width rule, Morse lookup | Learned classifier |  | ● Standard (A duration rule suffices for a two-symbol code; no learned model.) |
| M07 Runtime aids | None (Morse table) | None (closed set) |  | – Not applicable (No language prior.) |
| M08 Output | Letters | Word or command class |  | ● Standard (26 letters; words only by spelling.) |
| M09 Confirmation | On-screen display | Output display |  | ● Standard (Real-time display of the translated instruction (Fig. 6a).) |
| M10 Correction | None described | Correction step |  | ✕ Not reported (No correction step for a wrong letter is described.) |
| M11 Eval reference | Prompted instruction | Prompted label |  | ● Standard (Prompt is the reference.) |
| M12 Evaluation | 26 letters × 90, speakers unstated | Participants and split named |  | ✕ Not reported (Universality test has no number; motion and noise tests use 5 instructions x 10 repeats. No ethics approval stated.) |
| M13 Hardware & limits | Wireless throat device | Lab prototype |  | ● Standard (No power, latency or wear-time figures.) |

</details>

## Verdict

No earlier study measured letters entered as Morse code at the throat, so the 95% average over 26 such letters [[1]](#ref-1) has no matched prior: earlier single-channel throat recognizers sensed voiced vibration [[2]](#ref-2), [[3]](#ref-3) or, with a graphene strain gauge, reached 54.6% on 15 words from one subject [[4]](#ref-4), and today a neck-worn strain interface reaches 85.8% on the 26 NATO alphabet words over six participants, subject-independent [[5]](#ref-5) [later], all voicing or articulation tasks (Appendix). The changed use-time action (M04), Morse-timed tongue movements, and sensor (M05), one hydrogel pressure channel on the throat, are standard: switch-driven Morse entry is established augmentative-communication practice [[6]](#ref-6), tongue-tip Morse was proposed for silent-speech sensors [[7]](#ref-7), and 4 of 26 earlier wearable classifiers already used one mechanical channel on the throat (Appendix). The hydrogel's fivefold bench sensitivity (Fig. 3c) is not carried into any recognition test (Figs. 5-6), so the claim that sensitivity makes the system work is untested. The strongest overreach is the comparison with speech, voice and gesture systems (Fig. 6e), which decode by other means, while this system detects two pulse durations. The evaluation (M12) does not say who produced the 95%, gives no number for the 12-volunteer test, and rests noise and motion claims on five instructions repeated ten times (Methods).

## Against the field, component by component

### M04 Use-time action: Morse-coded tongue movement

**Usual approach:** Of 27 earlier letter-entry systems in the collection, 11 use evoked potentials and 8 articulate the letters, up to silently mouthed letters read by electropalatography [[8]](#ref-8); none of the 27 is a switch-based system, so none uses a binary or Morse code (Appendix).

**State of the art:** No later study reports Morse letter accuracy (Appendix); a breath-driven Morse mask shows example signals only (2025) [[9]](#ref-9) [later].

Morse input is old: a 2011 survey cites built Morse systems driven by sip-and-puff, EMG and EOG [[6]](#ref-6), and Holzrichter suggested "a Morse code language of dot-dashes using the tongue tip" [[7]](#ref-7). Each letter costs up to four timed pulses<!--calc-->, yet no characters per minute or time per letter is reported (Results; Methods). Verdict: standard, a known code at a new site.

### M05 Sensors: one ionic hydrogel pressure channel on the throat

**Usual approach:** Of 26 earlier wearable classifiers on the face or neck, 20 used surface EMG and 19 several channels; four used one mechanical channel on the throat, among them a graphene strain gauge at 54.6% on 15 words [[4]](#ref-4) (Appendix). New is the transducer, a PCBMA hydrogel in which pressure generates ions; none of the 26 used an ionic hydrogel (Appendix).

**State of the art:** The best 26-item result from a neck-worn mechanical sensor is 85.8%, subject-independent, 2026 [[5]](#ref-5) [later]; the task differs.

On the bench, in one electrode configuration, PCBMA reaches 5.92 ± 0.45 kPa−1 against 1.15 ± 0.29 for nonionic hydrogels below 0.8 kPa (Fig. 3c, N ≥ 3). That compares the authors' own hydrogels, not earlier speech sensors. The recognizer only separates short from long pulses above a user-set threshold (Sec. Results, TW-SSRS), and no recognition run uses another transducer (Figs. 5-6). Verdict: standard; the material is new, its benefit for decoding unmeasured.

### M12 Evaluation: who produced the 95%

**Usual approach:** The reporting minimum is participants and session, stated even as one subject in one sitting [[4]](#ref-4); the 26-letter test (90 repetitions per letter) states neither (Fig. 6b).

**State of the art:** Subject-independent five-fold testing over six participants and 5,186 samples, 2026 [[5]](#ref-5) [later].

"Superior recognition accuracy (95%)" over EMG and EEG interfaces (Introduction) comes from a test with unstated speakers, sessions and threshold data. "Universality" and "gender indifference" come from 12 volunteers spelling six emotion words, reported only as recognized "from all volunteers" (Fig. 6c). Robustness while walking and running (up to 92%) and at about 90 dB of noise (above 95%) rests on 50 trials per condition<!--calc-->, speakers unstated (Methods). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No model training | Same task in training and test | – | not applicable |
| M02 Training-only supervision | None | Class labels | – | not applicable |
| M03 Training and adaptation | Per-user threshold | Per-user calibration | – | standard |
| M04 Use-time action | Morse-coded tongue movement | Evoked potentials (11 of 27) (11) | – | standard |
| M05 Sensors | One hydrogel pressure channel, throat | Several channels (19) | – | standard |
| M06 Processing and decoding | Pulse-width rule, Morse lookup | Learned classifier | – | standard |
| M07 Lexicon and LM | None (Morse table) | None (closed set) | – | not applicable |
| M08 Output | Letters | Word or command class | – | standard |
| M09 Confirmation | On-screen display | Output display | – | standard |
| M10 Correction | None described | Correction step | – | not reported |
| M11 Reference construction | Prompted instruction | Prompted label | – | standard |
| M12 Evaluation | 26 letters × 90, speakers unstated | Participants and split named | – | not reported |
| M13 Device and cost | Wireless throat device | Lab prototype | – | standard |

## Where the claims outrun the evidence

- "Silent speech" names a Morse code of short and long vibrations (Sec. Results, Throat-worn silent-speech sensor); comparing its accuracy with articulated-word decoders (Fig. 6e) mixes tasks.
- "No complex training processes" (Sec. Results, TW-SSRS) sits beside "after simple training" and user-set thresholds (Fig. 6a), with neither quantified.
- That sensitivity enables recognition (Discussion) has no ablation: sensitivity is compared on the bench (Fig. 3c), recognition only with PCBMA (Figs. 5-6).
- The text cites Fig. 5b for the 95% result; the rates are in Fig. 6b.

## What the field needs next

- M04: entry and error rate of throat Morse against silent letter articulation on the same users, in characters per minute [[8]](#ref-8).
- M05: the same recognizer with the nonionic hydrogel or a commercial strain gauge.
- M12: participants per test, held-out sessions, false letters in idle wear (swallowing), and per-condition confidence intervals.

## Questions for the authors

- How many people produced the 26 × 90 trials, in how many sessions, and were thresholds fixed before the test?
- What is the accuracy per volunteer, with trial counts, in the 12-volunteer test?
- How long does one letter take, and how many characters per minute does a trained user reach?
- Which ethics committee approved the recognition and skin tests? Consent is stated only for publishing images (Ethics statement).

## Appendix: literature search

Target published online 2023-01-13 (Nature Communications 14:219; received 2022-09-06; no preprint found). Prior: first public before 2022-07-13; [concurrent]: 2022-07-13 to 2023-07-13; [later]: after.

- M05, topic skin-strain-sensor-channel-count. Inclusion rule: closed-set classifiers of words, letters, phrases, commands or vocal events from wearable non-acoustic sensors on the face or neck (surface EMG, skin-mounted strain, pressure, vibration, piezoelectric or triboelectric sensors, accelerometers, ionic hydrogels), silent or voiced; continuous recognizers, synthesis, implanted or intraoral sensors, imaging probes, free-standing acoustic sensors, contactless radar, non-decoders and reviews excluded; versions merged by title; studies without source text decided on their abstracts. Counts: slot-filled 7,329 unique studies; pattern match 27 unique studies. Dated prior population 26 unique studies: surface EMG 20 (18 on several channels), accelerometer or vibration e-skin 2, strain gauge 2, triboelectric 1, laser-induced graphene vibration sensor 1; several channels 19, one channel 6, unresolved 1; single mechanical channel on the throat 4 [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2); ionic hydrogel or pressure transduction 0. Main-text search for hydrogel among speech-recognition studies: 17 records, none with a hydrogel as the sensing element apart from the target. [concurrent]: eight-channel silicon strain gauges (2022-10) and two surface-EMG studies. [later]: textile strain choker, neck multiaxial strain [[5]](#ref-5), triboelectric and throat strain systems. Target references: AlterEgo, two tattoo-like EMG patches, triboelectric lip sensors, the vibration e-skin [[3]](#ref-3) and the graphene throat [[2]](#ref-2) are members (three without source text); the free-standing piezoelectric acoustic sensor, the suprasternal-notch device (talking time and vital signs, no classifier), ultrasound imaging, implanted magnets, ECoG, hand gestures, EEG and reviews are excluded. Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall: 6 of 6 decoders in the setting that the target cites are in the population (1.0); the topic's keyword step alone found 2 of 4 seeds (0.5).
- M04, topic speech-or-motor-spelling-action. Inclusion rule: text entry by spelling in any signal type, classified by the user action that selects each letter. Counts: slot-filled 5,595 unique studies; 633 matching records (pattern match). Prior population 27 unique studies (the table's 22 curated prior systems, two from 2022-03 and 2022-04, and three earlier evoked-potential speller studies left undecided in the table), classified by design: evoked-potential speller 11, letters produced by articulation 8, motor or cursor selection 4, handwriting or imagined characters 2, other neural selection 1, eye movement 1, binary or Morse code switch 0; the 27 contain no switch-based system, while the 2011 survey cites built Morse systems driven by sip-and-puff, EMG and EOG [[6]](#ref-6). Whole-collection main-text search for Morse code: 26 records, 21 unique studies, 11 prior besides the target, each read at the matching passage: one proposal of tongue-tip Morse [[7]](#ref-7), three surveys describing switch, breath or EOG Morse [[6]](#ref-6), and historical or unrelated mentions; none builds Morse input from speech-organ movement. [later]: a breath-humidity Morse mask with example signals only [[9]](#ref-9). Read: [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8). Known-item recall of the topic's keyword step 1.0 (6 of 6 seeds); the target cites no speller.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xu, S., Yu, J., Guo, H., Tian, S., Long, Y., Yang, J., et al. “Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor.” *Nature Communications*, 2023, 14, 219. doi:[10.1038/s41467-023-35893-7](https://doi.org/10.1038/s41467-023-35893-7). Target. Received 2022-09-06, published online 2023-01-13. [wiki: doi-10.1038-s41467-023-35893-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-023-35893-7/article.md) [wiki: pmc-9839672-silentsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9839672-silentsensor/article.md)
2. <a id="ref-2"></a>Tao, L., Tian, H., Liu, Y., Ju, Z., Pang, Y., Chen, Y., et al. “An intelligent artificial throat with sound-sensing ability based on laser induced graphene.” *Nature Communications*, 2017, 8, 14579. doi:[10.1038/ncomms14579](https://doi.org/10.1038/ncomms14579). Prior; cited by the target (ref. 40); no source text in the collection.
3. <a id="ref-3"></a>Lee, S., Kim, J., Yun, I., Bae, G. Y., Kim, D., Park, S., et al. “An ultrathin conformable vibration-responsive electronic skin for quantitative vocal recognition.” *Nature Communications*, 2019, 10, 2468. doi:[10.1038/s41467-019-10465-w](https://doi.org/10.1038/s41467-019-10465-w). Prior; cited by the target (ref. 39); no source text in the collection.
4. <a id="ref-4"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). Prior. Published online 2021-12-31. [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)
5. <a id="ref-5"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). Later; published online 2026-03-23. [later] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
6. <a id="ref-6"></a>Pinheiro, C. G., Naves, E. L. M., Pino, P., Losson, E., Andrade, A. O., Bourhis, G. “Alternative communication systems for people with severe motor disabilities: a survey.” *BioMedical Engineering OnLine*, 2011, 10, 31. doi:[10.1186/1475-925X-10-31](https://doi.org/10.1186/1475-925X-10-31). Prior; survey. [wiki: doi-10.1186-1475-925x-10-31](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-1475-925x-10-31/article.md)
7. <a id="ref-7"></a>Holzrichter, J. F. “Characterizing Silent and Pseudo-Silent Speech using Radar-like Sensors.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-223](https://doi.org/10.21437/Interspeech.2009-223). Prior. [wiki: isca-holzrichter09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09_interspeech/article.md) [wiki: isca-holzrichter09-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09-radar/article.md) [wiki: isca-holzrichter09_radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-holzrichter09_radar/article.md)
8. <a id="ref-8"></a>Kimura, N., Gemicioglu, T., Womack, J., Li, R., Zhao, Y., Bedri, A., et al. “SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography.” *CHI Conference on Human Factors in Computing Systems*, 2022, 1–19. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). Prior; published 2022-04-29. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
9. <a id="ref-9"></a>Wang, J., Zhang, H., Wu, X., Gao, M., Wen, H., Zhang, Z., et al. “A Wearable AI-Driven Mask with Humidity-Sensing Respiratory Microphone for Non-Vocal Communication.” *Advanced Science*, 2025, 12(33), e04343. doi:[10.1002/advs.202504343](https://doi.org/10.1002/advs.202504343). Later. [later] [wiki: pmc-12412612-hsrm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12412612-hsrm/article.md)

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
- [`components/M04/speech-or-motor-spelling-action.csv`](../../components/M04/speech-or-motor-spelling-action.csv): M04 topic "speech-or-motor-spelling-action", every candidate paper with its decision (5595 slot-filled, 0 pattern match, usual design in 8, 7 read in full)
- [`components/M05/skin-strain-sensor-channel-count.csv`](../../components/M05/skin-strain-sensor-channel-count.csv): M05 topic "skin-strain-sensor-channel-count", every candidate paper with its decision (7329 slot-filled, 27 pattern match, usual design in 18, 3 read in full)


## More reviews in Other sensors

- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
