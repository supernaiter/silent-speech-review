# Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces

Taemin Kim, Yejee Shin, Kyowon Kang, Kiho Kim, Gwanho Kim, Yunsu Byeon, Hwayeon Kim, Yuyan Gao, Jeong Ryong Lee, Geonhui Son, Taeseong Kim, Yohan Jun, Jihyun Kim, Jinyoung Lee, Seyun Um, Yoohwan Kwon, Byung Gwan Son, Myeongki Cho, Mingyu Sang, Jongwoon Shin, Kyubeen Kim, Jungmin Suh, Heekyeong Choi, Seokjun Hong, Huanyu Cheng, Hong-Goo Kang, Dosik Hwang, Ki Jun Yu. Nature Communications 13, 5815, 2022. [doi:10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted silent repetitions | Prompted repetitions |  | ● Standard (100 repetitions per word, two subjects.) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Pooled over two subjects; transfer tests | Per-speaker or pooled |  | ● Standard (88% after two adaptation sets (Suppl. Table 8).) |
| M04 Use-time act | Silent articulation | Stated production mode |  | ● Standard (Prompted single words.) |
| M05 Sensing | 8 silicon strain-gauge channels | Surface EMG; prior n = 24 | 20 of 24 | ● Standard (18 of 20 sEMG priors multi-channel; 4 mechanical priors, E-MASK with eight strain sensors.) |
| M06 Decoding | 3D CNN, 2 x 4 channel grid | No single rule; prior n = 24 |  | ● Standard (Head adds 1.26 points over CONV + SVM, 4 of 5 folds (Suppl. Table 5).) |
| M07 Runtime aids | None, 100-way closed set | None (closed set) |  | – Not applicable (Closed-set classification.) |
| M08 Output | Word class | Word class |  | ● Standard (Phoneme units claimed, not tested.) |
| M09 Confirmation | None offline | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Prompted LRW words, cited as LRW-1000 | Prompted labels |  | ● Standard (Data availability names LRW.) |
| M12 Evaluation | Random five folds; held-out set A6 | Three or more speakers; prior n = 24 | 15 of 24 | ▼ Behind (Two speakers, no seeds; held-out A6 56% before adaptation.) |
| M13 Hardware & limits | Skin gauges, bench DAQ | Laboratory prototype |  | ● Standard (No latency or power reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), eight channels of biaxial silicon strain gauges near the mouth, and the decoder (M06), a 3D CNN over the 2 × 4 channel layout; both are standard. Its channel ablation (49.87% with 2 channels, 87.53% with 8, on 100 words; Fig. 3d) is its strongest evidence; the sEMG control has the gauges' contact area and half the channels, and conventional-size electrodes are not run on the words (Fig. 5). The end-to-end head adds 1.26 points over an SVM on convolutional features, winning 4 of 5 folds (Supplementary Table 5) (inference). The test (M12) pools two subjects' recording sets at random and reports no seeds, behind the 15 of 24 priors that test three or more speakers (Appendix); a held-out set reaches 56% before adaptation (Supplementary Table 8).

## Against the field, component by component

### M05 Sensors: strain channel count

**Usual approach:** 20 of 24 prior word classifiers in the setting used surface EMG, 18 on several channels; of 4 mechanical priors, a throat accelerometer [[2]](#ref-2), a throat graphene gauge, 54.6% on 15 classes [[3]](#ref-3), and two triboelectric films in series [[4]](#ref-4) give one output channel each, while E-MASK put eight strain sensors on a mask, 84.4% on 21 commands [[5]](#ref-5) (pattern match, Appendix).

**State of the art:** in 2026 a neck-worn strain choker reaches 85.8% on 26 words under subject-independent folds over 6 participants [[6]](#ref-6) [later], a triboelectric sensor 95.83% on 30 words at its best window overlap [[7]](#ref-7) [later]; neither tests 100 words or the target's mixed folds of two subjects, so the accuracies do not compare.

Eight strain channels predate it: besides E-MASK, the authors list an 18-channel gold-nanomesh facial gauge on 3 vowels (Supplementary Table 1), and accuracy against electrode number was mapped on high-density sEMG [[8]](#ref-8); new is the average over all channel combinations (Fig. 3d). The sEMG control matches the gauges' contact area by design, "To make a fair comparison" (Results), but has 4 channels against 8 (Fig. 5g) and SNR from jaw clenching (Fig. 5d–f); even 2 strain channels (49.87%) beat its 42.60%, leaving open what the shrunken electrodes cost. The Abstract limits its 100-word claim to strain data, and the authors name the 110-word sEMG system [[9]](#ref-9) as the sEMG state of the art (Introduction). Verdict: standard.

### M06 Decoder: 3D CNN over the channel grid

**Usual approach:** no single rule among 24 priors: HMM in 6 (2001–2010), LDA or SVM in 5, neural networks in 6, several compared in 6, nearest stored example in 1 (pattern match, Appendix).

**State of the art:** in 2026 a CNN-LSTM on a triboelectric sensor reaches 95.83% on 30 words [[7]](#ref-7) [later].

The text claims "at least 15% higher" than a plain SVM (Fig. 3c), but CONV + SVM reaches 86.27% against 87.53%, with per-fold differences of +0.15, +3.05, +1.35, −0.05 and +1.8 points (Supplementary Table 5) (inference). If CONV + SVM uses the paper's own features (undefined in the table), they carry the gain over the plain SVM (69.23%). Verdict: standard.

### M12 Evaluation: speakers and test split

**Usual approach:** a random or cross-validated split within recordings, 13 of 24 priors; 15 of 24 test three or more speakers and 2 of 24 hold out a session (pattern match, Appendix), among them [[10]](#ref-10).

**State of the art:** in 2026 subject-independent 5-fold tests over 6 participants give 85.8% on 26 words [[6]](#ref-6) [later].

Random folds can split one recording group, such as the A6 sets, across training and test (Fig. 3b, Supplementary Table 8). With B and A1–A5 in training, A6 reaches 56% from scratch, 83% and 88% after one and two A6 sets are added (Supplementary Table 8), 31.53 points below the pooled mean on a subject-A-only test (inference), as in the 80.77% to 38.85% session drop on 65 sEMG words from nine speakers [[10]](#ref-10). The authors call two adaptation sets "manageable customization" (Supplementary Table 8). Verdict: behind, typical of the field: two speakers against three or more in 15 of 24 priors and no seeds (Appendix), as for [[4]](#ref-4); the held-out test, run by 2 of 24 priors, is its strength.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted silent repetitions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Pooled over two subjects; transfer tests | Per-speaker or pooled | – | standard |
| M04 Use-time action | Silent articulation | Stated production mode | – | standard |
| M05 Sensors | 8 silicon strain-gauge channels | Surface EMG; prior n = 24 (pattern match 20) | 85.8%, 26 words, 2026 [[6]](#ref-6) | standard |
| M06 Processing and decoding | 3D CNN, 2 x 4 channel grid | No single rule; prior n = 24 | 95.83%, 30 words, best window overlap, 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | None, 100-way closed set | None (closed set) | – | not applicable |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted LRW words, cited as LRW-1000 | Prompted labels | – | standard |
| M12 Evaluation | Random five folds; held-out set A6 | Three or more speakers; prior n = 24 (pattern match 15) | 85.8%, subject-independent, 2026 [[6]](#ref-6) | behind |
| M13 Device and cost | Skin gauges, bench DAQ | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- Silicon's "more accurate system for SSI" (Results) rests on sensitivity and one word's waveforms against metal (Fig. 2g–i); no metal or organic gauge is classified.
- The data are "100 LRW words" (Data availability), English as in LRW (Fig. 4b), but the Fig. 1 caption and ref. 48 name LRW-1000, a Mandarin benchmark (inference).
- Fig. 3e gives 87.53% as the 3D-convolution average, the text 91.55% for the same Fold 3 matrix (Results).
- The summary's "eight EMG electrodes" form four channels (Fig. 5g).
- "Phoneme unit recognition" (Conclusion) rests on word classification only (Fig. 3).
- The authors note accuracy "may drop due to the mismatch of sensor location and subject dependency" (Results, Fig. 3) and attribute the A1-only result to "the shortage of training datasets and the slight mismatch of sensor locations" (Supplementary Table 8).

## What the field needs next

- M12: tests on a re-attached session and an unseen wearer, as in [[6]](#ref-6).
- M05: conventional-size sEMG and strain at equal channel counts on the same 100 words.
- M06: CONV + SVM against the 3D CNN on held-out sessions, over seeds.

## Questions for the authors

- How were the 58 and 42 sets of A and B spread over folds, and did folds share recording days?
- How large is the A6 test set, and is it a separate attachment?
- What features does CONV + SVM use, and why does Supplementary Table 10 list eight convolution blocks, the text seven?

## Appendix: literature search

Setting for M05, M06 and M12: closed-set classifiers of words, phrases or commands from wearable non-acoustic sensors on the face or neck (surface EMG, skin- or mask-mounted strain, piezoelectric or triboelectric sensors, accelerometers), silent or voiced; continuous recognizers, synthesis, intraoral plates, contactless radar and reviews excluded; versions merged by title. Prior = first public before 2022-04 (target first public 2022-10-03; conference papers dated by presentation); [concurrent] 2022-04 to 2023-04; [later] after 2023-04. Dated population: 24 unique studies first public 2001 to 2022-03 (20 surface EMG, 1 accelerometer, 2 strain, 1 triboelectric): the 21 studies first public before 2021-09 plus [[3]](#ref-3), [[4]](#ref-4) and [[5]](#ref-5) (2022-03). [Concurrent]: a six-channel sEMG classifier of 100 phrase classes from 28 subjects, 90.76% [[11]](#ref-11) (2022-09), and one sternocleidomastoid sEMG word classifier (2022-07). The target's strain-sensor references: ref. 39, the throat-gauge group's 2021 conference paper with the same single gauge as [[3]](#ref-3), counted with it; ref. 13, a gold-nanomesh facial gauge on 3 vowels (Supplementary Table 1); refs. 38 and 40, strain-sensor materials for body motion; earlier word-classifier designs by the same authors: 0.

- **M05 / skin-strain-sensor-channel-count.** Inclusion rule: speech decoding studies that name a skin-mounted mechanical sensor; design compared: channel count and placement; dated here by principle and channels. Counts: 7,329 slot-filled; 27 unique studies pattern match. At 2022-04: surface EMG 20 of 24 (several channels 18, one 1, not resolved 1); accelerometer 1, strain 1 and triboelectric 1 with one output channel each; mask-mounted strain 1 with eight. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[11]](#ref-11), [[6]](#ref-6), [[7]](#ref-7). Known-item recall 0.5.
- **M06 / closed-vocabulary-word-classification.** Inclusion rule: studies that classify words or utterances from non-acoustic signals into a closed set; design compared: decision rule. Counts: 7,345 slot-filled; 360 unique studies pattern match. At 2022-04, one rule per study: HMM 6, LDA or SVM 5, neural network 6, nearest stored example 1, several compared 6; unclassified 0. Read in full: [[9]](#ref-9), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 0.5.
- **M12 / wearable-sensor-word-test-split.** Inclusion rule: word or command classifiers from wearable non-acoustic sensors on the face or neck; design compared: how test samples are separated from training samples, with speaker count. Counts: 6,960 slot-filled; 143 unique studies pattern match. At 2022-04: three or more speakers 15 of 24, two 2, one 5, not stated 2; split within recordings 13, held-out session 2, live test after a training phase 1, not resolved 8. Read in full: [[10]](#ref-10), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[11]](#ref-11). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). Target. [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
2. <a id="ref-2"></a>Liu, Y., Norton, J. J. S., Qazi, R., Zou, Z., Ammann, K. R., Liu, H., et al. “Epidermal mechano-acoustic sensing electronics for cardiovascular diagnostics and human-machine interfaces.” *Science Advances*, 2016, 2(11), e1601185. doi:[10.1126/sciadv.1601185](https://doi.org/10.1126/sciadv.1601185).
3. <a id="ref-3"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)
4. <a id="ref-4"></a>Lu, Y., Tian, H., Cheng, J., Zhu, F., Liu, B., Wei, S., et al. “Decoding lip language using triboelectric sensors with deep learning.” *Nature Communications*, 2022, 13, 1401. doi:[10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning) [wiki: pmc-8931018-tribo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8931018-tribo/article.md) [wiki: doi-10.1038-s41467-022-29083-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-29083-0/article.md)
5. <a id="ref-5"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Proc. Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26-34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
6. <a id="ref-6"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). [later] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
7. <a id="ref-7"></a>Lin, S., Guo, Y., Zeng, X., Zhou, X., Zhang, Y., Li, C., et al. “TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction.” *Nano-Micro Letters*, 2026, 18, 143. doi:[10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z). [later] [wiki: doi-10.1007-s40820-025-01982-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40820-025-01982-z/article.md) [wiki: pmc-12791100-teng](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng/article.md) [wiki: pmc-12791100-teng-ssrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng-ssrs/article.md)
8. <a id="ref-8"></a>Zhu, M., Zhang, H., Wang, X., Wang, X., Yang, Z., Wang, C., et al. “Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography.” *Journal of Neural Engineering*, 2021, 18(1), 016005. doi:[10.1088/1741-2552/abca14](https://doi.org/10.1088/1741-2552/abca14). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-optimizing-electrode-configurations-for-silent-speech-recognition-based-on-high-density-surf) [wiki: doi-10.1088-1741-2552-abca14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abca14/article.md)
9. <a id="ref-9"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
10. <a id="ref-10"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
11. <a id="ref-11"></a>Wu, J., Zhang, Y., Xie, L., Yan, Y., Zhang, X., Liu, S., et al. “A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient.” *Frontiers in Neurorobotics*, 2022, 16, 971446. doi:[10.3389/fnbot.2022.971446](https://doi.org/10.3389/fnbot.2022.971446). [concurrent] [wiki: doi-10.3389-fnbot.2022.971446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnbot.2022.971446/article.md)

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
- [`components/M05/skin-strain-sensor-channel-count.csv`](../../components/M05/skin-strain-sensor-channel-count.csv): M05 topic "skin-strain-sensor-channel-count", every candidate paper with its decision (7329 slot-filled, 27 pattern match, usual design in 18, 3 read in full)
- [`components/M06/closed-vocabulary-word-classification.csv`](../../components/M06/closed-vocabulary-word-classification.csv): M06 topic "closed-vocabulary-word-classification", every candidate paper with its decision (7345 slot-filled, 360 pattern match, usual design in 82, 2 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER trains a whisper-to-normal converter with no paired data (M02, ahead); its unit route (M06) is untested against baselines, and its ASR gain trails a recognizer fine-tuned on labelled whisper.
- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor (M05) and decoder (M06): one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables](../unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables/) (2024). Twin-IMU earable captures jaw motion during unvoiced speech; spectrograms are transcribed by Whisper and gaps filled by GPT-4, giving 93-99% task completion and 0.07-0.14 WER across 19 users.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
