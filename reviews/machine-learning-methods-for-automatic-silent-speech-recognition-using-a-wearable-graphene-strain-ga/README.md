# Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor

Dafydd Ravenscroft, Ioannis Prattis, Tharun Kandukuri, Yarjan Abdul Samad, Giorgio Mallia, Luigi G. Occhipinti. Sensors 22(1), 299, 2022 (published online 31 December 2021). [doi:10.3390/s22010299](https://doi.org/10.3390/s22010299)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 15 words and 4 movements, 20 repetitions, one subject | Prompted repetitions |  | ● Standard (Conference version: ten repetitions from two participants.) |
| M02 Teacher signal | Word and movement class labels | Class labels |  | ● Standard |
| M03 Train / calibrate | Trained on the one test subject | Per-speaker training |  | ● Standard |
| M04 Use-time act | Not stated whether voiced or mouthed | Stated production mode |  | ✕ Not reported (Title says silent speech; Abstract says spoken words.) |
| M05 Sensing | Graphene ink on lycra, one throat channel, as in the conference version | One mechanical channel at the throat |  | ● Standard (Same gauge as the authors' 2021 conference paper.) |
| M06 Decoding | Handcrafted features into random forest or k-NN, against a CNN-LSTM | No single rule |  | ● Standard (Network 55% against 50% and 46% on words; parameters set by testing.) |
| M07 Runtime aids | None, 15-way closed set | None (closed set) |  | – Not applicable |
| M08 Output | Word class | Word class |  | ● Standard |
| M09 Confirmation | None, offline | None |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Prompted W-22 word labels | Prompted labels |  | ● Standard |
| M12 Evaluation | One subject, one sitting; leave-one-out per class | Two or more speakers | 16 of 20 | ▼ Behind (16 of 20 earlier studies test two or more speakers; no spread reported.) |
| M13 Hardware & limits | Lycra patch wired to an ohmmeter | Laboratory prototype |  | ● Standard (Data available on request.) |

</details>

## Verdict

At publication the headline, 55% on 15 words from one throat-worn graphene strain gauge and one subject [[1]](#ref-1), was below the best earlier wearable word classifiers: multichannel surface EMG had reached 95.13% on 65 mouthed words over nine speakers, session dependent [[2]](#ref-2), and a single-channel throat strain sensor 76.7% on 6 words [[3]](#ref-3); today the same group's textile choker reaches 95.25% on 20 words from 3 participants [[4]](#ref-4). The changed component, a convolutional-recurrent network set against random forest and k-NN on handcrafted features, is standard; 3 of 20 earlier wearable word classifiers had already compared a neural network with feature-based classifiers (Appendix), and the network's 5-point lead on words (Table 1) rests on parameters "decided through testing" (Sec. 3.3) <!--calc-->. The evaluation is behind the field: one subject, one sitting, sensor not re-attached (Sec. 2.2), where 16 of 20 earlier studies tested two or more speakers (Appendix) and a new session with re-placed electrodes cost 21.1 points on ten EMG digits [[5]](#ref-5) <!--calc-->. That design undoes the claim that the expanded dataset raised accuracy over the conference version (Sec. 1), since the move from 51% [[6]](#ref-6) to 55% also went from two participants to one. The text does not state whether the words were voiced or mouthed (Secs. 2.2, 3.2), although the title promises silent speech.

## Against the field, component by component

### M06 Decoder: feature-based classifiers against a convolutional-recurrent network

**Usual approach:** no single rule among 20 earlier wearable word classifiers: HMM in 6 (2001 to 2010), LDA or SVM in 4, a neural network in 4, a nearest stored example in 1, several compared in 5, of which 3 set a neural network against feature-based classifiers, k-NN among them (Appendix). The paper adds random forests and a one-layer convolutional plus LSTM network on raw 3000 ms windows (Sec. 2.2).

**State of the art:** in 2024 the same group's throat-worn textile choker reached 95.25% on 20 words from 3 participants [[4]](#ref-4) [later], 40.25 points above the target <!--calc-->, on a different vocabulary, speaker set and sensor.

The network leads the random forest by 5 points and k-NN by 9 on words (Table 1) <!--calc-->, on the same folds and labels. The features were borrowed from audio, vibration and EEG work (Sec. 2.3.1), and the authors themselves call them "not the optimal choice" (Sec. 3.3). With every model tuned for optimal accuracy (Sec. 2.3.2), no validation split and no spread over repeats, the lead does not show which rule is better. Verdict: standard.

### M12 Evaluation: one subject, one sitting

**Usual approach:** 16 of 20 earlier wearable word classifiers test two or more speakers, 10 split within each speaker's recordings and 2 hold out a session (Appendix); the conference version used two participants [[6]](#ref-6). The target keeps one subject in one sitting so "that sensor position remained constant" (Sec. 2.2).

**State of the art:** in 2026 a neck-worn strain choker reached 85.8% on 26 words under subject-independent 5-fold testing over 6 participants [[7]](#ref-7) [later]; the target has no unseen-wearer or re-attachment test.

The best comparable earlier test shows what one sitting hides: 97.3% within session and 76.2% after electrode repositioning, three speakers, ten digits [[5]](#ref-5). Sec. 1 credits the expanded dataset with "higher accuracies", but the conference set had ten repetitions from two participants [[6]](#ref-6) and the journal set twenty from one subject (Sec. 2.2), so gains of 4 points on words and 3 on movements <!--calc--> cannot be credited to dataset size. Verdict: behind; yardstick: best comparable work [[5]](#ref-5), with 16 of 20 earlier studies testing more speakers (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 15 words and 4 movements, 20 repetitions, one subject | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word and movement class labels | Class labels | – | standard |
| M03 Training and adaptation | Trained on the one test subject | Per-speaker training | – | standard |
| M04 Use-time action | Not stated whether voiced or mouthed | Stated production mode | – | not reported |
| M05 Sensors | Graphene ink on lycra, one throat channel, as in the conference version | One mechanical channel at the throat | – | standard |
| M06 Processing and decoding | Handcrafted features into random forest or k-NN, against a CNN-LSTM | No single rule; prior n = 20 | 95.25%, 20 words, 3 participants, 2024 [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None, 15-way closed set | None (closed set) | – | not applicable |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted W-22 word labels | Prompted labels | – | standard |
| M12 Evaluation | One subject, one sitting; leave-one-out per class | Two or more speakers; prior n = 20 (16) | 85.8%, 26 words, subject-independent, 2026 [[7]](#ref-7) | behind |
| M13 Device and cost | Lycra patch wired to an ohmmeter | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- The claim of being the first to assess strain sensors by classification for speech fails on the Appendix population: a single-channel throat strain sensor had classified 6 words at 76.7% in 2020 [[3]](#ref-3), and the authors' own ref. 29 the same 15 words with the same gauge at 51% [[6]](#ref-6).
- Production mode is not stated (Secs. 2.2, 3.2, 3.3), but the paper's own wording points to voiced speech: Sec. 4 describes "a dataset of spoken words" and a sensor for "vocal vibrations", and the conference abstract covers someone who "speaks, or attempts to speak" [[6]](#ref-6). Read with Sec. 4, the 55% is a result on spoken words, not a demonstration of silent articulation.
- Table 3's diagonal averages 53.3% against the 54.6% stated <!--calc-->. Cells such as 0.2% in column "up" are not multiples of 1%, as 100 test predictions per word would give <!--calc-->. Its caption reads noise predictions, and Sec. 4 calls the movements "four different words".
- "Highly wearable" (Abstract) is untested in one sitting (Sec. 2.2); the authors concede accuracies "below what would be required for a useable system" (Sec. 4).

## What the field needs next

- M12: re-attach the gauge between sessions and test unseen wearers, as [[7]](#ref-7) [later] does.
- M04: record the same words voiced and mouthed with the same gauge and report both.
- M06: tune all three classifiers inside the training folds and report the spread over repeats.

## Questions for the authors

- Were the 15 words spoken aloud, whispered or mouthed?
- How many test predictions per word does Table 3 hold?
- On which data were the node counts, dropout rate and learning rate chosen?

## Appendix: literature search

Setting for M06 and M12: closed-set classifiers of words, phrases or commands from wearable non-acoustic sensors on the face or neck (surface EMG, skin-mounted strain, piezoelectric or triboelectric sensors, accelerometers), silent or voiced; continuous recognizers, synthesis, intraoral plates, contactless radar, non-decoders, perception studies and reviews excluded; versions merged by title; same-group papers count as separate designs. Prior = first public before 2021-06-30 (target published online 2021-12-31; received 2021-11-30; no preprint); [concurrent] 2021-06-30 to 2022-06-30; [later] after 2022-06-30. Dated population: 20 unique studies first public 2001 to 2021-02 (19 surface EMG in the collection; 1 throat accelerometer study, doi:10.1126/sciadv.1601185, listed in the topic tables), plus two priors outside the collection: the authors' conference version [[6]](#ref-6) (presented 2021-06-20, 194 days before the target; two participants) and a single-channel throat strain classifier [[3]](#ref-3) (2020-07, 6 words, as listed in [[4]](#ref-4), Supplementary Table 1; neural network; speaker count not resolved). With them: two or more speakers 17 of 22; neural network as the decision rule 5 of 22. Target references: video lipreading (refs. 3-5), continuous EMG recognizers (refs. 6-7) and throat or body strain sensors without a classifier (refs. 8-14) are excluded; ref. 29 is the conference version.

- **M06 / closed-vocabulary-word-classification.** Inclusion rule: the setting above; design compared: the decision rule whose results each study reports, one per study. Counts: 7,345 slot-filled; 360 unique studies pattern match; the topic's 413 candidate records decided: 8 included, 5 merged, 400 excluded. At 2021-06-30: HMM 6, LDA or SVM 4, neural network 4, nearest stored example 1, several compared 5 (neural network against feature-based classifiers 3, k-NN among the compared rules 3); unclassified 0. Read: [[1]](#ref-1); [[4]](#ref-4) at the matching passage. Known-item recall of the topic's candidates against the 20 dated priors: 8 of 20 (0.4); earlier seed list of this topic table: 0.5.
- **M12 / wearable-sensor-word-test-split.** Inclusion rule: the setting above; design compared: how test samples are separated from training samples, with the number of speakers tested. Counts: 6,960 slot-filled; 143 unique studies pattern match; the topic's 167 candidate records decided: 14 included, 11 merged, 141 excluded, plus the target. At 2021-06-30: two or more speakers 16 of 20, one 3, not stated 1; split within recordings 10, held-out session 2, live test after a training phase 1, not resolved 7. Read: [[5]](#ref-5), [[2]](#ref-2); [[7]](#ref-7) at the matching passage; [[6]](#ref-6) (abstract). Known-item recall of the topic's candidates against the 20 dated priors: 14 of 20 (0.7); earlier seed list of this topic table: 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). Target. Published online 2021-12-31. [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)
2. <a id="ref-2"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; 65 mouthed words, nine speakers, surface EMG. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md)
3. <a id="ref-3"></a>Jin, Y., Wen, B., Gu, Z., Jiang, X., Shu, X., Zeng, Z., et al. “Deep-Learning-Enabled MXene-Based Artificial Throat: Toward Sound Detection and Speech Recognition.” *Advanced Materials Technologies*, 2020, 5, 2000262. doi:[10.1002/admt.202000262](https://doi.org/10.1002/admt.202000262). Prior; one throat strain channel, 6 words, 76.7% as listed in the Supplementary Table 1 of the Tang et al. paper.
4. <a id="ref-4"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Later; same group; first public as arXiv:2311.15683. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; three speakers, held-out session after electrode repositioning. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Occhipinti, L. G. “A Wearable Graphene Strain Gauge Sensor with Haptic Feedback for Silent Communications.” *2021 IEEE International Conference on Flexible and Printable Sensors and Systems (FLEPS), Manchester*, 2021, 1-4. doi:[10.1109/FLEPS51544.2021.9469728](https://doi.org/10.1109/FLEPS51544.2021.9469728). Prior; the authors' conference version (target ref. 29).
7. <a id="ref-7"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). Later; subject-independent test over 6 participants. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-multiaxial-strain-mapping-interface-with-ai-driven-decoding-for-silent-speech-in-noise) [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)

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
- [`components/M06/closed-vocabulary-word-classification.csv`](../../components/M06/closed-vocabulary-word-classification.csv): M06 topic "closed-vocabulary-word-classification", every candidate paper with its decision (7345 slot-filled, 360 pattern match, usual design in 82, 2 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/) (2022). Eight silicon strain channels and a 3D CNN are standard; two pooled speakers and no seeds put the test behind; a held-out set reaches 56% before adaptation.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER cuts cloud-ASR WER on whisper from 44.7% to 26.7%, with no shared test against earlier converters; pair-free training was not new, and a recognizer fine-tuned on whisper gets 13.8%.
- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
