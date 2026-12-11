# A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device

Sen O, Soni R, Virmani D, Parekh A, Lehman P, Jena S, Katikhaneni A, Khalifa A, Chatterjee B. Scientific Reports, 2025. [doi:10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y) · [arXiv:2510.19832](https://arxiv.org/abs/2510.19832)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Paced imagined writing | Cued imagery trials |  | ● Standard (Unchanged.) |
| M02 Teacher signal | None | None |  | ● Standard (Cue is the label.) |
| M03 Train / calibrate | One model, 15 participants pooled | Supervised training |  | ● Standard (Chance across participants.) |
| M04 Use-time act | Imagined writing, 26 letters plus rest | Imagined speech or characters |  | ● Standard (Not separated from block (M12).) |
| M05 Sensing | 32-channel saline EEG | Scalp EEG |  | ● Standard (Unchanged.) |
| M06 Decoding | 85 features; TCN-MLP | Transformed features into a classifier, 2 of 3 read | 2 of 4 | ● Standard (Lead only on a confounded split.) |
| M07 Runtime aids | None | None |  | ● Standard (No language model.) |
| M08 Output | 1 of 27 labels per window | Single label |  | ● Standard (No text output.) |
| M09 Confirmation | No online session | None |  | – Not applicable (Offline.) |
| M10 Correction | No online session | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cued letter of the block | Cue as label |  | ● Standard (Unchanged.) |
| M12 Evaluation | One block per letter; split undisclosed | Randomized class order stated, of 81 | 24 of 81 | ▼ Behind (Undoes the benchmark claim.) |
| M13 Hardware & limits | Jetson TX2, 202.62 ms per letter | Off-device decoding, of 81 | 81 of 81 | ▲ Ahead (First for language; window time excluded.) |

</details>

## Verdict

At first public (October 2025) its 89.83% over 26 imagined letters plus rest from scalp EEG [[1]](#ref-1) had no earlier result on imagined handwriting; the nearest were 95.2% for visual imagery of 26 letters [[2]](#ref-2) and 33.10% Top-1 for 26 written letters in randomized order [[3]](#ref-3). Today no later within-participant figure exists; the group's [later] study reaches 81.80% only after calibrating on held-out participants [[4]](#ref-4), and a [concurrent] study with randomized letter order peaks near 20% [[5]](#ref-5). On-device inference (M13) is ahead as a first for language decoding: none of 81 earlier EEG decoders of imagined speech or characters measures it (Appendix), though motor-imagery decoders already ran on microcontrollers [[6]](#ref-6). The feature front end and TCN-MLP (M06) are standard. The accuracy is not shown to come from handwriting imagery: each letter is one recording block, the split is undisclosed and errors fall on neighbouring letters (Fig. 6), so the evaluation (M12) is behind studies that interleave classes (Appendix). "Real time" is replay of stored test windows; no participant received output (Local machine-based inference).

## Against the field, component by component

### M13 Device and cost: inference on an edge board

**Usual approach:** Decoding on a PC or offline: of 81 earlier EEG decoders of imagined speech or characters, one names embedded hardware, as a next step [[7]](#ref-7) (Appendix). Here it runs on a Jetson TX2 (Table 4).

**State of the art:** No later full-pipeline figure on a device; the group's [later] study (2026) adds a word-decoding stage at 5.80 ms and 22.68 mJ per word [[4]](#ref-4).

Ten correlation-pruned features cut latency from 914.18 ms to 202.62 ms per character at 88.84% (Introduction, contributions), and energy from 5406.84 mJ to 1052.42 mJ (Table 4). Ahead as a first for a language decoder only: a motor-imagery EEGNet already ran on a Cortex-M4F at 101 ms and 4.28 mJ per inference [[6]](#ref-6), about 246 times less energy than here per letter<!--calc-->. The latency excludes the 1.5-s window recorded before each decision, and one letter per beat of a 40 BPM metronome caps output at 40 characters per minute<!--calc-->, against 90 online with implanted arrays [[8]](#ref-8).

### M06 Processing and decoding: handcrafted features and a TCN-MLP

**Usual approach:** Transformed features into a classifier, 2 of 3 earlier character decoders read: ICA features into a CNN [[9]](#ref-9), Morlet band powers into a deep CNN [[2]](#ref-2); Neural Spelling feeds raw EEG to a convolutional encoder [[3]](#ref-3) (Appendix).

**State of the art:** Same recordings, [later] (2026): 81.80% for held-out participants after 20 labelled windows per class [[4]](#ref-4).

On the same 85 features and split, EEdGeNet reaches 89.83% against 76.95% for TCNet and 43.63% on raw EEG (Table 5). The first features kept (Hjorth mobility, RMS, Hjorth complexity, delta power; Impact of feature selection) are amplitude and slow-spectrum statistics that could also track drift between blocks. Standard: the usual design, with a lead measured on a split that does not separate letter from block.

### M12 Evaluation: class order and split

**Usual approach:** 24 of 81 earlier decoders state a randomized or pseudo-randomized class order (the rest do not state it), and the three read interleave classes [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12) (Appendix). Here each letter is recorded continuously until the 144th metronome beat, 6 to 8 letters per session (Participants and EEG recording).

**State of the art:** In randomized order, 33.10% Top-1 for written letters [[3]](#ref-3); [concurrent] (2025), about 20% for imagined ones, chance 3.85% [[5]](#ref-5).

Split ratio, unit (window, block or session), letter order and validation source are not stated (Materials and methods). If the split is by window, adjacent seconds of one block fall in training and test, and the classifier could recognize the block rather than the letter. Errors on neighbouring letters (Fig. 6), read by the authors as overlapping representations (Discussion), also fit letters recorded in one session. Leave-one-subject-out accuracy is 3.55% (Discussion), and chance for 27 classes is 3.70%<!--calc-->. Behind against the closest comparable work read [[3]](#ref-3): it undoes the claim of "a new benchmark for EEG-based imagined handwriting recognition" (Results).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paced imagined writing | Cued imagery trials | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | One model, 15 participants pooled | Supervised training | – | standard |
| M04 Use-time action | Imagined writing, 26 letters plus rest | Imagined speech or characters | – | standard |
| M05 Sensors | 32-channel saline EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | 85 features; TCN-MLP | Transformed features into a classifier, 2 of 3 read (2) | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 1 of 27 labels per window | Single label | – | standard |
| M09 Confirmation | No online session | None | – | not applicable |
| M10 Correction | No online session | None | – | not applicable |
| M11 Reference construction | Cued letter of the block | Cue as label | – | standard |
| M12 Evaluation | One block per letter; split undisclosed | Randomized class order stated, of 81 (24) | – | behind |
| M13 Device and cost | Jetson TX2, 202.62 ms per letter | Off-device decoding, of 81 (81) | – | ahead |

## Where the claims outrun the evidence

- "For the first time, a real-time EEG decoding pipeline fully deployed on a portable hardware platform" (Introduction): the paper's reference 49 is a network for embedded motor-imagery interfaces [[13]](#ref-13), and a motor-imagery decoder ran on a microcontroller in 2020 [[6]](#ref-6); the claim holds for language decoding only (Appendix).
- Setting 202.62 ms against about 1000 ms in invasive systems (Comparison section) compares compute per stored window with online output delay [[8]](#ref-8).
- Inconsistencies: TCN on 85 features is 72.62% in the text and 76.95% in Table 2; the energy saving is 5.41× in Feature selection and 5.14× in the Results, which Table 4 supports<!--calc-->; the Table 2 caption credits EEdGeNet with the lowest latency, yet lists 41.25 ms against 6.70 ms for the raw-data MLP; its raw-data EEdGeNet row gives 43.63% accuracy with an interval of [43.19, 50.08] centred on the 46.63% recall.

## What the field needs next

- M12: interleave letters in random order across sessions, split by session, report each participant [[5]](#ref-5).
- M13 with M09: a closed-loop test on the board in characters per minute, counting window acquisition.

## Questions for the authors

- In what order were the letters recorded, and was the split drawn by window, block or session, in what ratio?
- Over what are the ± values computed, and what is the accuracy per participant and across sessions?
- Does the Jetson latency include filtering and feature extraction?

## Appendix: literature search

Dating: target first public 2025-10 (arXiv 2510.19832 v1); prior before 2025-04, [concurrent] 2025-04 to 2026-04, [later] after 2026-04.

**M13, eeg-language-decoder-embedded-inference.** Inclusion rule: scalp EEG decoders of imagined, inner or covert speech, imagined handwriting or imagined characters, first public before 2025-04; design compared: inference on an embedded or edge processor with on-device latency or energy, versus a PC, server or offline. Hardware terms used for trigger synchronization, in related work or as future work count as keyword matches only. Excluded: reviews, dataset descriptions, studies without a decoding result, perception, listening, reading and overt-speech decoders, and decoders of non-language tasks; records dated 2025 without a month or without a year are date unresolved; versions count once, including versions under changed titles. Counts: 6,075 slot-filled (unique studies); 453 keyword matches (unique studies) plus 28 records found only by a main-text search for EEG, imagined speech or handwriting and embedded-hardware terms together, each with a decision; 81 prior decoders, the rest [concurrent], [later], date unresolved or excluded. Usual design: PC, server or offline decoding, 81 of 81 (keyword matches over the main text of all 81); embedded-hardware matches among them: 1 [[7]](#ref-7), deployment named as a next step. The 28 extra records hold no earlier embedded language decoder; one is a 2021 P300 detector validated on a microcontroller. Boundary: embedded motor-imagery decoders predate the target [[6]](#ref-6), [[13]](#ref-13); a 2021 thought-to-text system [[14]](#ref-14) used cloud inference, as tabulated in [[15]](#ref-15). Read: [[7]](#ref-7) Sec. 4 (prior). Known-item recall: 1.0 (1 of 1 seed).

**M06, eeg-character-handwriting-decoder.** Inclusion rule: decoders that classify written characters from scalp EEG during imagined, attempted or executed handwriting or character imagery, first public before 2025-04; design compared: handcrafted or transformed features versus raw EEG into the classifier. Intracortical handwriting decoders, speech-imagery decoders of letters, perception of displayed letters, paradigm comparisons without a character set, datasets without a decoder and reviews are excluded; versions count once. Counts: 7,345 slot-filled (unique studies); 32 keyword matches plus 53 further records whose main text names handwriting or letter imagery, each with a decision; 3 decoders added by citation search ([[2]](#ref-2) from the target's reference list, [[9]](#ref-9), [[16]](#ref-16)) and a [concurrent] speller [[17]](#ref-17). Population: 4 prior decoders [[9]](#ref-9), [[2]](#ref-2), [[16]](#ref-16), [[3]](#ref-3) (arXiv v1 2025-01), none of imagined handwriting; excluded as a binary paradigm comparison: [[18]](#ref-18); [concurrent] [[5]](#ref-5); [later] [[4]](#ref-4) and four other 2026 studies. Usual design: transformed or handcrafted features into a classifier, 2 of 3 read (confirmed, [[9]](#ref-9) and [[2]](#ref-2) from abstracts); raw EEG, 1 of 3 [[3]](#ref-3). Read: [[9]](#ref-9) and [[2]](#ref-2) abstracts, [[3]](#ref-3) Method (prior); [[4]](#ref-4) Results (state of the art, [later]). Known-item recall: 1.0 (3 of 3 seeds).

**M12, eeg-language-decoder-trial-order.** Inclusion rule: the M13 population; design compared: classes interleaved in randomized or pseudo-randomized order during recording, versus each class recorded as one block. Randomization named only for data splits or stimulus timing is not counted. Counts: the same 81 prior decoders; randomized or pseudo-randomized class order named in the main text: 24 of 81 (keyword matches; the other 57 do not state the order<!--calc-->, which is not a count of blocked designs); read and confirmed: [[10]](#ref-10) Sec. 2, [[11]](#ref-11) Experimental protocol, [[12]](#ref-12) Experimental paradigm (prior). Closest earlier letter decoder with a randomized sequence, executed writing: [[3]](#ref-3) Experimental protocol (prior, read).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sen, O., Soni, R., Virmani, D., Parekh, A., Lehman, P., Jena, S., et al. “A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device.” *Scientific Reports*, 2025, 15, 41040. doi:[10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y). arXiv:[2510.19832](https://arxiv.org/abs/2510.19832). First public as arXiv 2510.19832 v1 (2025-10-07) [wiki: doi-10.1038-s41598-025-24972-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-24972-y/article.md) [wiki: arxiv-2510.19832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.19832/article.md) [wiki: pmc-12635066-eeg-handwrite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeg-handwrite/article.md) [wiki: pmc-12635066-eeghandw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeghandw/article.md) [wiki: pmc-12635066-lowlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-lowlat/article.md)
2. <a id="ref-2"></a>Ullah, S., Halim, Z. “Imagined character recognition through EEG signals using deep convolutional neural network.” *Medical & Biological Engineering & Computing*, 2021, 59(5), 1167-1183. doi:[10.1007/s11517-021-02368-0](https://doi.org/10.1007/s11517-021-02368-0).
3. <a id="ref-3"></a>Jiang, X., Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Do, T., et al. “Neural Spelling: A Spell-Based BCI System for Language Neural Decoding.” *IEEE Transactions on Biomedical Engineering*, 2026. doi:[10.1109/TBME.2026.3691322](https://doi.org/10.1109/TBME.2026.3691322). arXiv:[2501.17489](https://arxiv.org/abs/2501.17489). First public as arXiv 2501.17489 v1 (2025-01-29) [wiki: doi-10.1109-tbme.2026.3691322](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2026.3691322/article.md)
4. <a id="ref-4"></a>Soni, R., Sen, O., Chatterjee, B. “Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10911750/v1](https://doi.org/10.21203/rs.3.rs-10911750/v1). [later] [wiki: rs-10911750-xsadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-xsadapt/article.md) [wiki: rs-10911750-eeg-handwriting-trie](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-eeg-handwriting-trie/article.md) [wiki: rs-10911750-handwrieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-handwrieeg/article.md)
5. <a id="ref-5"></a>Yang, H., Ouyang, G. “Handwriting Imagery EEG Classification based on Convolutional Neural Networks.” *arXiv preprint*, 2025. arXiv:[2509.03111](https://arxiv.org/abs/2509.03111). [concurrent] [wiki: arxiv-2509.03111](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.03111/article.md)
6. <a id="ref-6"></a>Wang, X., Hersche, M., Tömekce, B., Kaya, B., Magno, M., Benini, L. “An Accurate EEGNet-based Motor-Imagery Brain-Computer Interface for Low-Power Edge Computing.” *2020 IEEE International Symposium on Medical Measurements and Applications (MeMeA)*, 2020. doi:[10.1109/MeMeA49120.2020.9137134](https://doi.org/10.1109/MeMeA49120.2020.9137134). arXiv:[2004.00077](https://arxiv.org/abs/2004.00077).
7. <a id="ref-7"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “Imagined Speech Classification Using EEG and Deep Learning.” *Bioengineering*, 2023, 10(6), 649. doi:[10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-classification-using-eeg-and-deep-learning) [wiki: doi-10.3390-bioengineering10060649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-bioengineering10060649/article.md) [wiki: bioeng-10-00649-imagined-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bioeng-10-00649-imagined-eeg/article.md) [wiki: pmc-10295790-eegwst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-eegwst/article.md) [wiki: pmc-10295790-imagedl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-imagedl/article.md)
8. <a id="ref-8"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
9. <a id="ref-9"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18, 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
10. <a id="ref-10"></a>Varshney, Y. V., Khan, A. “Imagined Speech Classification Using Six Phonetically Distributed Words.” *Frontiers in Signal Processing*, 2022, 2, 760643. doi:[10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643). [wiki: doi-10.3389-frsip.2022.760643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frsip.2022.760643/article.md)
11. <a id="ref-11"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10, 217-226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multiclass-covert-speech-classification-using-extreme-learning-machine) [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md)
12. <a id="ref-12"></a>Pan, H., Li, Z., Tian, C., Wang, L., Fu, Y., Qin, X., et al. “The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system.” *Cognitive Neurodynamics*, 2023, 17, 373-384. doi:[10.1007/s11571-022-09819-w](https://doi.org/10.1007/s11571-022-09819-w). [wiki: doi-10.1007-s11571-022-09819-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-022-09819-w/article.md)
13. <a id="ref-13"></a>Ingolfsson, T. M., Hersche, M., Wang, X., Kobayashi, N., Cavigelli, L., Benini, L. “EEG-TCNet: An Accurate Temporal Convolutional Network for Embedded Motor-Imagery Brain-Machine Interfaces.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2958-2965. doi:[10.1109/SMC42975.2020.9283028](https://doi.org/10.1109/SMC42975.2020.9283028).
14. <a id="ref-14"></a>Jafferson, A. J., Ponnusamy, V., Jovic, J., Trajanovic, M. “An IoT based Cloud EEG Signal Analytic Framework for Thought to Text Mapping.” *IEIE Transactions on Smart Processing & Computing*, 2021, 10(3), 183-188. doi:[10.5573/ieiespc.2021.10.3.183](https://doi.org/10.5573/ieiespc.2021.10.3.183).
15. <a id="ref-15"></a>Rahman, N., Khan, D. M., Masroor, K., Arshad, M., Rafiq, A., Fahim, S. M. “Advances in brain-computer interface for decoding speech imagery from EEG signals: a systematic review.” *Cognitive Neurodynamics*, 2024, 18, 3565-3583. doi:[10.1007/s11571-024-10167-0](https://doi.org/10.1007/s11571-024-10167-0). [wiki: doi-10.1007-s11571-024-10167-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-024-10167-0/article.md) [wiki: pmc-11655741-eeg-imagery-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11655741-eeg-imagery-review/article.md)
16. <a id="ref-16"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). bioRxiv 10.1101/2024.04.26.591369
17. <a id="ref-17"></a>Wu, L., Jung, T., Li, X., Zhou, Y., Wan, X., Jiao, W., et al. “Mind-pinyin speller: A non-invasive brain-computer interface for efficient Chinese character input using EEG-based imagined handwriting.” *Expert Systems with Applications*, 2026, 299, 129999. doi:[10.1016/j.eswa.2025.129999](https://doi.org/10.1016/j.eswa.2025.129999). DOI registered 2025-10; issue 2026-03 [concurrent]
18. <a id="ref-18"></a>Tong, J., Xing, Z., Wei, X., Yue, C., Dong, E., Du, S., et al. “Towards Improving Motor Imagery Brain-Computer Interface Using Multimodal Speech Imagery.” *Journal of Medical and Biological Engineering*, 2023, 43, 216-226. doi:[10.1007/s40846-023-00798-9](https://doi.org/10.1007/s40846-023-00798-9). [wiki: doi-10.1007-s40846-023-00798-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40846-023-00798-9/article.md)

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
- [`components/M06/eeg-character-handwriting-decoder.csv`](../../components/M06/eeg-character-handwriting-decoder.csv): M06 topic "eeg-character-handwriting-decoder", every candidate paper with its decision (7345 slot-filled, 32 pattern match, usual design in 2, 4 read in full)
- [`components/M12/eeg-language-decoder-trial-order.csv`](../../components/M12/eeg-language-decoder-trial-order.csv): M12 topic "eeg-language-decoder-trial-order", every candidate paper with its decision (6960 slot-filled, 453 pattern match, usual design in 24, 4 read in full)
- [`components/M13/eeg-language-decoder-embedded-inference.csv`](../../components/M13/eeg-language-decoder-embedded-inference.csv): M13 topic "eeg-language-decoder-embedded-inference", every candidate paper with its decision (6075 slot-filled, 453 pattern match, usual design in 81, 1 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication](../decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication/) (2025). First decoder of attempted Chinese handwriting into text (91.1% in a closed 1000-character library, offline); open-vocabulary output reaches 52.2%; code selects checkpoints on the test character.
- [Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined](../distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined/) (2025). Exploratory comparison of EEG theta-band functional connectivity across perceived, spoken, whispered and imagined speech in ten healthy subjects; no recognition performance is measured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
