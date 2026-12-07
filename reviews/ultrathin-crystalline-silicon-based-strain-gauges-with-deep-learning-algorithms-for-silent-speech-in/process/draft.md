# Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces

Taemin Kim, Yejee Shin, Kyowon Kang, Kiho Kim, Gwanho Kim, Yunsu Byeon, Hwayeon Kim, Yuyan Gao, Jeong Ryong Lee, Geonhui Son, Taeseong Kim, Yohan Jun, Jihyun Kim, Jinyoung Lee, Seyun Um, Yoohwan Kwon, Byung Gwan Son, Myeongki Cho, Mingyu Sang, Jongwoon Shin, Kyubeen Kim, Jungmin Suh, Heekyeong Choi, Seokjun Hong, Huanyu Cheng, Hong-Goo Kang, Dosik Hwang, Ki Jun Yu. Nature Communications 13, 5815, 2022. [doi:10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9)

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), eight channels of biaxial silicon strain gauges near the mouth, and the decoder (M06), a 3D CNN over the 2 × 4 channel layout; both are standard. Its channel ablation (49.87% with 2 channels, 87.53% with 8, on 100 words; Fig. 3d) is its strongest evidence; the advantage over sEMG is not shown, because the control has 4 channels of 0.1 mm² electrodes and conventional-size electrodes are not run on the words (Fig. 5). The decoder adds little: convolutional features with an SVM reach 86.27% (Supplementary Table 5). The test (M12) mixes recording sets of two subjects at random, the usual split, and the paper's own held-out set falls to 56% before adaptation (Supplementary Table 8), so 87.53% does not measure a new wearing.

## Against the field, component by component

### M05 Sensors: strain channel count

**Usual approach:** 20 of 23 prior word classifiers in the setting used surface EMG, 18 on several channels; the 3 mechanical priors give one output channel each: a throat accelerometer, a throat graphene gauge, 54.6% on 15 classes [[2]](#ref-2), and two triboelectric films in series, 94.50% on 20 words [[3]](#ref-3) (pattern match, Appendix). The paper uses eight channels at four sites.

**State of the art:** in 2026 a neck-worn strain choker reaches 85.8% on 26 words under subject-independent folds [[4]](#ref-4) [later], a triboelectric sensor 95.83% on 30 words [[5]](#ref-5) [later]; neither tests 100 words, so 87.53% on 100 words is the largest vocabulary among these works, not a lower accuracy.

Many-channel strain sensing predates it: the authors' comparison lists an earlier 18-channel gold-nanomesh facial gauge on 3 vowels (Supplementary Table 1), and the concurrent E-MASK put eight strain sensors on a mask for 21 commands, 84.4% sitting [[6]](#ref-6) [concurrent]. What the paper adds is the ablation averaged over all channel combinations (Fig. 3d), though one textile channel later reached 95.25% on 20 words [[7]](#ref-7) [later]. The sEMG control is not matched: 4 channels against 8 (Fig. 5g), SNR from jaw clenching, not speech (Fig. 5d–f), and other datasets (46/54 against 58/42 per subject). With 2 strain channels the paper reports 49.87% (Fig. 3d), close to 42.60% for 4 sEMG channels, so channel count, not sensing principle, is the likelier cause of the 45-point gap (inference). Verdict: standard.

### M06 Decoder: 3D CNN over the channel grid

**Usual approach:** no single rule among 23 priors: HMM in 6 (2001–2010), LDA or SVM in 5, neural networks in 5, several compared in 6 (pattern match, Appendix). The paper stacks seven 3D convolutions over 2 × 4 frames.

**State of the art:** in 2026 a CNN-LSTM on a triboelectric sensor reaches 95.83% on 30 words [[5]](#ref-5) [later].

The main text compares against a plain SVM, "at least 15% higher" (Fig. 3c), but Supplementary Table 5 shows CONV + SVM at 86.27% against 87.53%, a 1.26-point gain (inference) with CONV + SVM ahead on Fold 4 (90.55 against 90.5). Convolutional features, not the end-to-end head, carry the gain over the plain SVM (69.23%), and no spread is reported. Verdict: standard.

### M12 Evaluation: test split

**Usual approach:** a random or cross-validated split within recordings, 12 of 23 priors; 16 of 23 test two or more speakers and 2 of 23 hold out a session (pattern match, Appendix), among them [[8]](#ref-8). The paper mixes 100 sets of two subjects into five random folds.

**State of the art:** in 2026 subject-independent 5-fold tests over 6 participants give 85.8% on 26 words [[4]](#ref-4) [later].

The mixed folds are offered as insight into "an independent dataset" (Results), but sets recorded in one group, such as the several A6 sets, can fall on both sides of a random fold (Fig. 3b, Supplementary Table 8). The paper's own held-out test shows the cost: with B and A1–A5 in training, A6 reaches 56% from scratch, 83% and 88% only after one and two A6 sets are added (Supplementary Table 8). That is 31.53 points, 36% relative, below the headline on a subject-A-only test set (inference), as in the 80.77% to 38.85% session drop on 65 sEMG words from nine speakers [[8]](#ref-8). Verdict: standard: the usual split, with a held-out test reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted silent repetitions | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Pooled over two subjects; transfer tests | Per-speaker or pooled | – | standard |
| M04 Use-time action | Silent articulation | Stated production mode | – | standard |
| M05 Sensors | 8 silicon strain-gauge channels | Surface EMG; prior n = 23 (pattern match 20) | 85.8%, 26 words, 2026 [[4]](#ref-4) | standard |
| M06 Processing and decoding | 3D CNN, 2 x 4 channel grid | No single rule; prior n = 23 | 95.83%, 30 words, 2026 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | None, 100-way closed set | None (closed set) | – | not applicable |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted words, LRW or LRW-1000 | Prompted labels | – | standard |
| M12 Evaluation | Random five folds; held-out set A6 | Within-recording split; prior n = 23 (pattern match 12) | 85.8%, subject-independent, 2026 [[4]](#ref-4) | standard |
| M13 Device and cost | Skin gauges, bench DAQ | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- "Unprecedently large wordsets (100 words)" (Abstract) is contradicted by the target's ref. 12, which recognised 110 words with LDA, 92.64% [[9]](#ref-9); the Introduction bounds the claim to strain gauges, the Abstract does not.
- The 100 words are "randomly selected from LRW-1000" (Fig. 1 caption) and from LRW citing ref. 48 (Introduction); ref. 48 is the FG 2019 LRW-1000 paper, a Mandarin benchmark, while the words shown are English (Fig. 4b) (inference).
- Fig. 3e gives 87.53% as the 3D-convolution average, the text 91.55% for the same Fold 3 matrix (Results).
- "Phoneme unit recognition capability" (Conclusion) rests on 100-word classification only (Fig. 3).
- The authors themselves note accuracy "may drop due to the mismatch of sensor location and subject dependency" (Results, Fig. 3) and attribute the A6 loss to sensor-location mismatch (Supplementary Table 8).

## What the field needs next

- M12: tests on a re-attached session and an unseen wearer, as in [[4]](#ref-4).
- M05: conventional-size sEMG and strain at equal channel counts on the same 100 words.
- M06: CONV + SVM against the 3D CNN on held-out sessions, with spread over seeds.

## Questions for the authors

- How were the 58 and 42 sets of subjects A and B spread over the folds, and did folds share recording days?
- How large is the A6 test set, and is A6 a separate attachment?
- Which data selected epochs and learning rate for the reported folds?

## Appendix: literature search

Setting for M05, M06 and M12: closed-set classifiers of words, phrases or commands from wearable non-acoustic sensors on the face or neck (surface EMG, skin-mounted strain, piezoelectric or triboelectric sensors, accelerometers), silent or voiced; continuous recognizers, synthesis, intraoral plates, contactless radar and reviews excluded; versions merged by title. Prior = first public before 2022-04 (target first public 2022-10-03); [concurrent] 2022-04 to 2023-04; [later] after 2023-04. Dated population: 23 unique studies first public 2001 to 2022-03 (20 surface EMG, 1 accelerometer, 1 strain gauge, 1 triboelectric), the 21 studies first public before 2021-09 plus [[2]](#ref-2) and [[3]](#ref-3). [Concurrent]: E-MASK [[6]](#ref-6) and one sternocleidomastoid sEMG word classifier (2022-07). The target's strain-sensor references: ref. 39, the throat-gauge group's 2021 conference paper with the same single gauge as [[2]](#ref-2), counted with it; ref. 13, a gold-nanomesh facial gauge tested on 3 vowels (Supplementary Table 1); refs. 38 and 40, strain-sensor materials for body motion; earlier word-classifier designs by the same authors: 0.

- **M05 / skin-strain-sensor-channel-count.** Inclusion rule: speech decoding studies that name a skin-mounted mechanical sensor; design compared: channel count and placement; dated here by principle and channels. Counts: 7,329 slot-filled; 27 unique studies pattern match. At 2022-04: surface EMG 20 of 23 (several channels 18, one 1, not resolved 1); accelerometer 1, strain 1, triboelectric 1, each one output channel. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 0.5.
- **M06 / closed-vocabulary-word-classification.** Inclusion rule: studies that classify words or utterances from non-acoustic signals into a closed set; design compared: decision rule. Counts: 7,345 slot-filled; 360 unique studies pattern match. At 2022-04, one rule per study: HMM 6, LDA or SVM 5, neural network 5, nearest stored example 1, several compared 6; unclassified 0. Read in full: [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2). Known-item recall 0.5.
- **M12 / wearable-sensor-word-test-split.** Inclusion rule: word or command classifiers from wearable non-acoustic sensors on the face or neck; design compared: how test samples are separated from training samples. Counts: 6,960 slot-filled; 143 unique studies pattern match. At 2022-04: two or more speakers 16 of 23, one speaker 5, not stated 2; split within recordings 12, held-out session 2, live test after a training phase 1, not resolved 8. Read in full: [[8]](#ref-8), [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in.bib](ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in.bib).

1. <a id="ref-1"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). Target. [wiki: pmc-9530138-straingauges](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straingauges/article.md) [wiki: pmc-9530138-sinm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-sinm/article.md) [wiki: pmc-9530138-straintssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9530138-straintssi/article.md) [wiki: doi-10.1038-s41467-022-33457-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33457-9/article.md)
2. <a id="ref-2"></a>Ravenscroft, D., Prattis, I., Kandukuri, T., Samad, Y. A., Mallia, G., Occhipinti, L. G. “Machine Learning Methods for Automatic Silent Speech Recognition Using a Wearable Graphene Strain Gauge Sensor.” *Sensors*, 2022, 22(1), 299. doi:[10.3390/s22010299](https://doi.org/10.3390/s22010299). [wiki: doi-10.3390-s22010299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010299/article.md) [wiki: pmc-8749657-graphene-throat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8749657-graphene-throat/article.md)
3. <a id="ref-3"></a>Lu, Y., Tian, H., Cheng, J., Zhu, F., Liu, B., Wei, S., et al. “Decoding lip language using triboelectric sensors with deep learning.” *Nature Communications*, 2022, 13, 1401. doi:[10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning) [wiki: pmc-8931018-tribo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8931018-tribo/article.md) [wiki: doi-10.1038-s41467-022-29083-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-29083-0/article.md)
4. <a id="ref-4"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). [later] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
5. <a id="ref-5"></a>Lin, S., Guo, Y., Zeng, X., Zhou, X., Zhang, Y., Li, C., et al. “TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction.” *Nano-Micro Letters*, 2026, 18, 143. doi:[10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z). [later] [wiki: doi-10.1007-s40820-025-01982-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40820-025-01982-z/article.md) [wiki: pmc-12791100-teng](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng/article.md) [wiki: pmc-12791100-teng-ssrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng-ssrs/article.md)
6. <a id="ref-6"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Proc. Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26-34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). [concurrent] [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
7. <a id="ref-7"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
8. <a id="ref-8"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
9. <a id="ref-9"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
