# Decoding lip language using triboelectric sensors with deep learning

Yijia Lu, Han Tian, Jia Cheng, Fei Zhu, Bin Liu, Shanshan Wei, Linhong Ji, Zhong Lin Wang. Nature Communications 13, 1401, 2022. [doi:10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0)

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), two triboelectric films at the mouth corners wired into one signal, and the decision rule (M06), learned class prototypes instead of softmax; both are standard. The principle had no word classifier among the 17 prior wearable studies of the setting, all surface EMG (Appendix), but is shown for one described participant on 20 words: a demonstration, not a measured advance. The prototype gain, 94.50% against 91.75%, has no spread, and the gap at 20% of the training data is measured against a softmax model with no reported tuning (Supplementary Fig. 9d-f). The test (M12) shuffles grouped repetitions (Supplementary notes 8-9), a protocol that hides session effects. Equal silent and voiced lip motion rests on one phrase (Fig. 3c); the classified words' voicing is not stated (M04).

## Against the field, component by component

### M05 Sensors: sensing principle and channel count

**Usual approach:** all 17 prior wearable word classifiers in the setting used surface EMG (pattern match, unique studies; Appendix); the only mechanical-sensor word classifier near that date, one graphene strain gauge on the throat [[2]](#ref-2), is [concurrent]. The paper uses two contact-separation triboelectric films over the orbicularis oris, in series (Methods).

**State of the art:** in 2026 a triboelectric sensor on the face and chin reaches 95.83% on 30 words within individuals and 91.13% across three individuals on 10 phrases [[3]](#ref-3) [later].

Series wiring discards the left-right difference to raise amplitude; the two are never classified separately (Figure 2j, Methods). Channel count decides accuracy at scale: 49.87% with 2 channels against 87.53% with 8 on 100 words [[4]](#ref-4) [later]; on 20 words one throat textile channel reached 95.25% under the same 80/20 protocol [[5]](#ref-5) [later]. "Self-powered" holds for the transducer only; the readout was an electrometer (Methods). Verdict: standard; new in the setting (Appendix), shown once.

### M06 Decoder: learned prototypes instead of softmax

**Usual approach:** of the 17 prior classifiers, HMMs are named in 11, LDA or SVM in 10, neural networks in 10, the nearest stored training example in 4, learned class prototypes in none (pattern match, upper bounds; Appendix). The paper replaces the softmax layer of a dilated GRU with prototypes learned with the features plus a compactness term (Supplementary note 7), from convolutional prototype learning [[6]](#ref-6).

**State of the art:** in 2026 a prototypical network pretrained on 20 participants classifies 20 silently articulated EMG words at 82.85% from one example and 90.17% from three [[7]](#ref-7) [later].

Nearest-sample decisions are old in the setting, as in DTW classification [[8]](#ref-8); new is learning class centres with the encoder. The full-data gain is 2.75 points, about 11 of 400 test samples (inference), with no spread, yet is called "significantly higher" (Fig. 4e). The 85.23% against 31.46% at 20% of the data (Fig. 4g) does not isolate the head: the hyperparameter sweeps cover the prototype model only and read test accuracy (Supplementary Fig. 9d-f), while softmax models on other triboelectric words keep 60.00% (CNN) and 83.06% (CNN-LSTM) at that fraction [[3]](#ref-3) [later] (inference). Verdict: standard.

### M12 Evaluation: test split

**Usual approach:** at 2021-09, 14 of 17 prior classifiers test two or more speakers; 8 split within recordings and 2 hold out a session (pattern match; Appendix). The paper shuffles 2,000 samples recorded in groups of 15 and trains on the first 1,600 (Supplementary notes 8-9), so each test repetition has neighbours in training.

**State of the art:** in 2026, subject-independent folds give 85.8% on 26 words from 6 participants [[9]](#ref-9) [later].

On 65 sEMG words a held-out session cut accuracy from 80.77% to 38.85% [[10]](#ref-10); the same 80/20 per-word protocol recurs in [[5]](#ref-5) [later]. The speaker count is not stated; no spread or chance level is given (5%, inference). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted, counter-paced repetitions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Trained on one described participant | Per-speaker training | – | standard |
| M04 Use-time action | Spoken words, voicing not stated | Stated production mode | – | not reported |
| M05 Sensors | 2 triboelectric films, in series | Surface EMG; prior n = 17 (pattern match 17) | 95.83%, 30 words, 2026 [[3]](#ref-3) | standard |
| M06 Processing and decoding | Dilated GRU, learned prototypes | HMM named; prior n = 17 (pattern match 11) | 82.85%, 20-way one-shot, 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | None, 20-way closed set | None (closed set) | – | not applicable |
| M08 Output | Word class; sound or text in demos | Word class | – | standard |
| M09 Confirmation | None offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted fruit names | Prompted labels | – | standard |
| M12 Evaluation | Shuffled 80/20; speakers not stated | 2+ speakers; prior n = 17 (pattern match 14) | 85.8%, 26 words, subject-independent, 2026 [[9]](#ref-9) | not reported |
| M13 Device and cost | Mask-held sensors, bench electrometer | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- "Proving that the lip motion for silent speech equals that of voiced speech" (Discussion) rests on one phrase (Fig. 3c); the classified words are "spoken" (Fig. 4h), so 94.50% may be voiced.
- Supplementary note 8 records 150 repetitions per word, the main text 100 per category (Fig. 4e); which 100 were kept is not stated.
- Standardization precedes the split behind Fig. 4e (Supplementary note 9); if computed on all 2,000 samples, test data set the input scale (inference).
- Identity verification rests on two people's waveforms, with no error rate (Fig. 5a-c).
- The authors note that deep models are "data hungry", that some words share waveforms (Fig. 4h), that signals differ across people (Fig. 3e) and that muscle size bounds sensor area (Fig. 2f-g).

## What the field needs next

- M12: held-out sessions and wearers, chance level and repeated runs, as in [[9]](#ref-9).
- M05: left and right sensors as separate channels, against series wiring and EMG on the same words.
- M06: one validation-set search for both heads, then new-word enrollment from one to three examples, as in [[7]](#ref-7).
- M04: mouthed and voiced recordings of the same words.

## Questions for the authors

- How many people produced the 2,000 samples, and did test samples share a group of 15 repetitions with training samples?
- Which 100 of 150 repetitions per word were used?
- Were the 20 words voiced or mouthed?
- Was the softmax model tuned, and on which data?
- How many training runs underlie Fig. 4e?

## Appendix: literature search

Setting for M05, M06 and M12: closed-set classifiers of words, phrases or commands from wearable non-acoustic sensors on the face or neck (surface EMG, skin-mounted strain, piezoelectric or triboelectric sensors, accelerometers), silent or voiced; continuous recognizers, synthesis, intraoral plates, contactless radar and reviews excluded; versions merged by title. Prior = first public before 2021-09 (target first public 2022-03-17); [concurrent] 2021-09 to 2022-09; [later] after 2022-09. Dated population: 17 prior unique studies (16 first public before 2021-02, plus one from 2021-08). The target's speech-interface references (refs. 8-18) are reviews and magnetic, video, ultrasound, acoustic and EMG systems; none uses a mechanical skin sensor.

- **M05 / skin-strain-sensor-channel-count.** Inclusion rule: speech decoding studies that name a skin-mounted mechanical sensor; design compared: channel count and placement; dated here by sensing principle. Counts: 7,329 slot-filled; 27 unique studies pattern match. At 2021-09: surface EMG 17 of 17, skin-mounted mechanical 0, accelerometer 0, unclassified 0; a text pattern for mechanical sensor terms over all studies first public up to 2021 found 14, none a word classifier from a skin-mounted mechanical sensor; [concurrent] 1 ([[2]](#ref-2)). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9). Known-item recall 0.5.
- **M06 / closed-vocabulary-word-classification.** Inclusion rule: studies that classify words or utterances from non-acoustic signals into a closed set; design compared: decision rule. Counts: 7,345 slot-filled; 360 unique studies pattern match. At 2021-09, named in the text of the 17 (a study counts under each): HMM 11, LDA or SVM 10, neural network 10, nearest stored example (kNN or DTW) 4, learned class prototypes 0; unclassified 0. Read in full: [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 0.5.
- **M12 / wearable-sensor-word-test-split.** Inclusion rule: word or command classifiers from wearable non-acoustic sensors on the face or neck; design compared: how test samples are separated from training samples. Counts: 6,960 slot-filled; 143 unique studies pattern match. At 2021-09: two or more speakers 14 of 17, one speaker 2, not stated 1; random, pooled or cross-validated split within recordings 8, held-out session 2, not resolved 7. Read in full: [[10]](#ref-10), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-lip-language-using-triboelectric-sensors-with-deep-learning.bib](decoding-lip-language-using-triboelectric-sensors-with-deep-learning.bib).

1. <a id="ref-1"></a>Lu, Y., Tian, H., Cheng, J., Zhu, F., Liu, B., Wei, S., et al. “Decoding lip language using triboelectric sensors with deep learning.” *Nature Communications*, 2022, 13, 1401. doi:[10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0). Target. [wiki: pmc-8931018-tribo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8931018-tribo/article.md) [wiki: doi-10.1038-s41467-022-29083-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-29083-0/article.md)
2. <a id="ref-2"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). [concurrent] [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)
3. <a id="ref-3"></a>Lin, S., Guo, Y., Zeng, X., Zhou, X., Zhang, Y., Li, C., et al. “TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction.” *Nano-Micro Letters*, 2026, 18, 143. doi:[10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z). [later] [wiki: doi-10.1007-s40820-025-01982-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40820-025-01982-z/article.md) [wiki: pmc-12791100-teng](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng/article.md) [wiki: pmc-12791100-teng-ssrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng-ssrs/article.md)
4. <a id="ref-4"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). [later] [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
5. <a id="ref-5"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
6. <a id="ref-6"></a>Yang, H., Zhang, X., Yin, F., Liu, C. “Robust Classification with Convolutional Prototype Learning.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2018, 3474-3482. doi:[10.1109/CVPR.2018.00366](https://doi.org/10.1109/CVPR.2018.00366). Cited by the target as ref. 50.
7. <a id="ref-7"></a>Jeon, H., Sohn, J., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). [later] [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
8. <a id="ref-8"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Proc. Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). [wiki: isca-freitas14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14_interspeech/article.md)
9. <a id="ref-9"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). [later] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
10. <a id="ref-10"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
