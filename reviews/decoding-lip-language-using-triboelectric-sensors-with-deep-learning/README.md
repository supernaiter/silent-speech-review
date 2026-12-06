# Decoding lip language using triboelectric sensors with deep learning

Yijia Lu, Han Tian, Jia Cheng, Fei Zhu, Bin Liu, Shanshan Wei, Linhong Ji, Zhong Lin Wang. Nature Communications 13, 1401, 2022. [doi:10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted, counter-paced repetitions | Prompted repetitions |  | ● Standard (10 groups of 15 (Suppl. note 8).) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Trained on one described participant | Per-speaker training |  | ● Standard (Hyperparameter effects on test accuracy (Suppl. Fig. 9).) |
| M04 Use-time act | Spoken words, voicing not stated | Stated production mode |  | ✕ Not reported (Fig. 4h; Suppl. note 8.) |
| M05 Sensing | 2 triboelectric films, in series | Surface EMG; prior n = 21 | 20 of 21 | ● Standard (18 of 21 multi-channel; no strain sensor.) |
| M06 Decoding | Dilated GRU, learned prototypes | No single rule; prior n = 21 |  | ● Standard (HMM 6, all 2001-2010.) |
| M07 Runtime aids | None, 20-way closed set | None (closed set) |  | – Not applicable (Closed-set classification.) |
| M08 Output | Word class; sound or text in demos | Word class |  | ● Standard (Demos not scored (Fig. 5).) |
| M09 Confirmation | None offline | None |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | None |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Prompted fruit names | Prompted labels |  | ● Standard (150 vs 100 per word unexplained.) |
| M12 Evaluation | Shuffled 80/20, one described speaker | Within-recording split; prior n = 21 | 10 of 21 | ▼ Behind (1 speaker; 16 of 21 test 2+.) |
| M13 Hardware & limits | Mask-held sensors, bench electrometer | Laboratory prototype |  | ● Standard (Self-powered sensor, powered readout.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), two mouth-corner triboelectric films wired into one signal, and the decision rule (M06), learned class prototypes instead of softmax; both are standard. No prior word classifier in the setting used a strain, piezoelectric or triboelectric sensor (Appendix), but the principle is shown for one described participant on 20 words: a demonstration, not a measured advance. The prototype gain, 94.50% against 91.75%, has no spread, and the gap at 20% of the training data is against a softmax model with no reported tuning (Supplementary Fig. 9d-f). The test (M12) shuffles grouped repetitions, the field's common split, which hides session effects; one described speaker and no spread reported put it behind. Equal silent and voiced lip motion rests on one phrase (Fig. 3c); the classified words' voicing is unstated (M04).

## Against the field, component by component

### M05 Sensors: sensing principle and channel count

**Usual approach:** 20 of 21 prior word classifiers in the setting used surface EMG, 18 on several channels; the one mechanical prior is a throat accelerometer on 4 commands (LDA, 90%) [[2]](#ref-2); none used a strain, piezoelectric or triboelectric sensor (Appendix). The paper uses two contact-separation triboelectric films over the orbicularis oris, in series (Methods).

**State of the art:** in 2026 a triboelectric sensor on the face and chin reaches 95.83% on 30 words within individuals and 91.13% across three individuals on 10 phrases [[3]](#ref-3) [later].

Series wiring discards the left-right difference to raise amplitude; the two are never classified separately (Figure 2j, Methods). Channels matter at scale: 49.87% with 2 channels against 87.53% with 8 on 100 words [[4]](#ref-4) [later]; on 20 words one throat textile channel reached 95.25% under the same 80/20 protocol [[5]](#ref-5) [later]. Verdict: standard; new in the setting, shown once.

### M06 Decoder: learned prototypes instead of softmax

**Usual approach:** no single rule at 2021-09: of 21 prior classifiers, 6 used HMMs (2001-2010); since 2011, LDA or SVM 4, neural networks 3, several rules compared 5; one compared prototypes on wavelet features, none in a deep feature space (Appendix). The paper replaces the softmax layer of a dilated GRU with prototypes learned jointly, plus a compactness term (Supplementary note 7), from convolutional prototype learning [[6]](#ref-6).

**State of the art:** in 2026 a prototypical network pretrained on other participants' vocabulary classifies 20 new user-defined silent EMG words per participant at 82.85% from one example and 90.17% from three [[7]](#ref-7) [later].

Nearest-sample rules are old, as in DTW [[8]](#ref-8); new is learning class centres with the encoder. The full-data gain is 2.75 points, about 11 of 400 test samples (inference), with no spread, yet is called "significantly higher" (Fig. 4e). The 85.23% against 31.46% at 20% of the data (Fig. 4g) does not isolate the head: the hyperparameter sweeps cover only the prototype model, on test accuracy (Supplementary Fig. 9d-f), while softmax models keep 60.00% (CNN) and 83.06% (CNN-LSTM) at that fraction on 30 words, 120 samples per class plus window augmentation, against 20 and 100 here [[3]](#ref-3) [later] (inference). Verdict: standard.

### M12 Evaluation: test split

**Usual approach:** at 2021-09, 16 of 21 prior classifiers test two or more speakers; 10 split within each speaker's recordings, 2 hold out a session (Appendix). AlterEgo used the same random 80/20 split per user over 10 participants and 10 runs, 92.01% [[9]](#ref-9). The paper shuffles 2,000 samples recorded in groups of 15 and trains on the first 1,600 (Supplementary notes 8-9) from one described participant.

**State of the art:** in 2026, subject-independent folds give 85.8% on 26 words from 6 participants [[10]](#ref-10) [later].

The split hides session effects: on 65 mouthed sEMG words from nine speakers (MFCC), 80.77% under a within-session repetition split fell to 38.85% on a held-out session, about 52% relative (inference) [[11]](#ref-11); [[5]](#ref-5) reuses the 80/20 protocol [later]. No spread or chance level is given (5%, inference). Verdict: behind, typical of the field: fewer speakers than most priors, without AlterEgo's repeated runs.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted, counter-paced repetitions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Trained on one described participant | Per-speaker training | – | standard |
| M04 Use-time action | Spoken words, voicing not stated | Stated production mode | – | not reported |
| M05 Sensors | 2 triboelectric films, in series | Surface EMG; prior n = 21 (pattern match 20) | 95.83%, 30 words, 2026 [[3]](#ref-3) | standard |
| M06 Processing and decoding | Dilated GRU, learned prototypes | No single rule; prior n = 21 | 82.85%, 20 new words, one-shot, 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | None, 20-way closed set | None (closed set) | – | not applicable |
| M08 Output | Word class; sound or text in demos | Word class | – | standard |
| M09 Confirmation | None offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted fruit names | Prompted labels | – | standard |
| M12 Evaluation | Shuffled 80/20, one described speaker | Within-recording split; prior n = 21 (pattern match 10) | 85.8%, 26 words, subject-independent, 2026 [[10]](#ref-10) | behind |
| M13 Device and cost | Mask-held sensors, bench electrometer | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- "Proving that the lip motion for silent speech equals that of voiced speech" (Discussion) rests on one phrase (Fig. 3c); the classified words are "spoken" (Fig. 4h), so 94.50% may be voiced.
- Supplementary note 8 records 150 repetitions per word, the main text 100 per category (Fig. 4e); which 100 were kept is not stated.
- Standardization precedes the split behind Fig. 4e (Supplementary note 9); if computed on all 2,000 samples, test data set the input scale (inference).
- Identity verification rests on two people's waveforms, with no error rate (Fig. 5a-c).
- The authors note that deep models are "data hungry" and that signals differ across people (Fig. 3e).

## What the field needs next

- M12: held-out sessions and wearers, chance level and repeated runs, as in [[10]](#ref-10).
- M05: left and right sensors as separate channels against series wiring.
- M06: a validation-set search for both heads, then one- to three-shot new-word enrollment, as in [[7]](#ref-7).
- M04: mouthed and voiced recordings of the same words.

## Questions for the authors

- How many people produced the 2,000 samples, and did test samples share a group of 15 with training samples?
- Were the 20 words voiced or mouthed?
- Was the softmax model tuned, and on which data?
- How many training runs underlie Fig. 4e?

## Appendix: literature search

Setting for M05, M06 and M12: closed-set classifiers of words, phrases or commands from wearable non-acoustic sensors on the face or neck (surface EMG, skin-mounted strain, piezoelectric or triboelectric sensors, accelerometers), silent or voiced; continuous recognizers, synthesis, intraoral plates, contactless radar and reviews excluded; versions merged by title. Prior = first public before 2021-09 (target first public 2022-03-17); [concurrent] 2021-09 to 2022-09; [later] after 2022-09. Dated population: 21 unique studies first public 2001 to 2021-08 (20 surface EMG, 1 accelerometer). The target's speech-interface references (refs. 8-18) are reviews and magnetic, video, ultrasound, acoustic and EMG systems; refs. 42, 44 and 45 are triboelectric sensors for muscle motion, airborne sound and skin-attached communication, none a word classifier from skin motion; earlier word-classifier designs by the same authors: 0.

- **M05 / skin-strain-sensor-channel-count.** Inclusion rule: speech decoding studies that name a skin-mounted mechanical sensor; design compared: channel count and placement; dated here by principle and channels. Counts: 7,329 slot-filled; 27 unique studies pattern match. At 2021-09: surface EMG 20 of 21, accelerometer 1 ([[2]](#ref-2)), strain, piezoelectric or triboelectric 0; several channels 18, one 2, not resolved 1; a pattern for mechanical sensor terms over studies first public up to 2021 found 14, none a word classifier from a strain, piezoelectric or triboelectric sensor; [concurrent] 1 ([[12]](#ref-12)). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[10]](#ref-10), [[2]](#ref-2). Known-item recall 0.5.
- **M06 / closed-vocabulary-word-classification.** Inclusion rule: studies that classify words or utterances from non-acoustic signals into a closed set; design compared: decision rule. Counts: 7,345 slot-filled; 360 unique studies pattern match. At 2021-09, one rule per study (the classifier its results report): HMM 6 (2001-2010), LDA or SVM 5, neural network 4, nearest stored example 1, several compared 5; learned prototypes 1 (vector quantization, among compared rules), none in a deep feature space; unclassified 0. Read in full: [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 0.5.
- **M12 / wearable-sensor-word-test-split.** Inclusion rule: word or command classifiers from wearable non-acoustic sensors on the face or neck; design compared: how test samples are separated from training samples. Counts: 6,960 slot-filled; 143 unique studies pattern match. At 2021-09: two or more speakers 16 of 21, one speaker 3, not stated 2; random, pooled or cross-validated split within recordings 10, held-out session 2, live test after a training phase 1, not resolved 8. Read in full: [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5), [[9]](#ref-9). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lu, Y., Tian, H., Cheng, J., Zhu, F., Liu, B., Wei, S., et al. “Decoding lip language using triboelectric sensors with deep learning.” *Nature Communications*, 2022, 13, 1401. doi:[10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0). Target. [wiki: pmc-8931018-tribo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8931018-tribo/article.md) [wiki: doi-10.1038-s41467-022-29083-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-29083-0/article.md)
2. <a id="ref-2"></a>Liu, Y., Norton, J. J. S., Qazi, R., Zou, Z., Ammann, K. R., Liu, H., et al. “Epidermal mechano-acoustic sensing electronics for cardiovascular diagnostics and human-machine interfaces.” *Science Advances*, 2016, 2(11), e1601185. doi:[10.1126/sciadv.1601185](https://doi.org/10.1126/sciadv.1601185).
3. <a id="ref-3"></a>Lin, S., Guo, Y., Zeng, X., Zhou, X., Zhang, Y., Li, C., et al. “TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction.” *Nano-Micro Letters*, 2026, 18, 143. doi:[10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z). [later] [wiki: doi-10.1007-s40820-025-01982-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40820-025-01982-z/article.md) [wiki: pmc-12791100-teng](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng/article.md) [wiki: pmc-12791100-teng-ssrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng-ssrs/article.md)
4. <a id="ref-4"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). [later] [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
5. <a id="ref-5"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
6. <a id="ref-6"></a>Yang, H., Zhang, X., Yin, F., Liu, C. “Robust Classification with Convolutional Prototype Learning.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2018, 3474-3482. doi:[10.1109/CVPR.2018.00366](https://doi.org/10.1109/CVPR.2018.00366). Cited by the target as ref. 50.
7. <a id="ref-7"></a>Jeon, H., Sohn, J., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). [later] [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
8. <a id="ref-8"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Proc. Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). [wiki: isca-freitas14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14_interspeech/article.md)
9. <a id="ref-9"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
10. <a id="ref-10"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). [later] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
11. <a id="ref-11"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
12. <a id="ref-12"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). [concurrent] [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)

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


## More reviews in Lip & face video

- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end (M06) are standard; 9.14x mel speedup is real, but evaluation (M12) drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). AV-HuBERT's masked audio-visual cluster pre-training (M03) was a large step past distillation, but its LRS3 gains lack repeated runs and later work beats it at matched budgets.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends (M03) were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.
- [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../lipreading-architecture-based-on-multiple-convolutional-neural-networks/) (2022). Stacked 3D CNN, 3D DenseNet and fused head on GRID: standard, as D3D (2018) and branch fusion (2019) came first; no spread, dropout and capacity confounds leave the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
