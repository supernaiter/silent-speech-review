# A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device

Sen O, Soni R, Virmani D, Parekh A, Lehman P, Jena S, Katikhaneni A, Khalifa A, Chatterjee B. Scientific Reports, 2025. [doi:10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y) · [arXiv:2510.19832](https://arxiv.org/abs/2510.19832)

## Verdict

At first public (October 2025) its 89.83% over 26 imagined letters plus rest from scalp EEG [[1]](#ref-1) had no earlier result on the same task, the nearest being 95.2% for visual imagery of 26 letters on other data [[2]](#ref-2); today no later within-participant figure exists, the group's [later] study reaches 81.80% only after calibrating on held-out participants [[3]](#ref-3), and a [concurrent] study with randomized letter order peaks near 20% [[4]](#ref-4). On-device inference (M13) is ahead: none of 159 earlier scalp EEG language decoders measures latency or energy on embedded hardware (Appendix). The feature front end and TCN-MLP (M06) are standard. The accuracy is not shown to come from handwriting imagery: each letter is one recording block, the split is undisclosed and errors fall on neighbouring letters (Fig. 6), so the evaluation (M12) is behind studies that interleave classes (Appendix). "Real time" is replay of stored test windows; no participant received output (Local machine-based inference).

## Against the field, component by component

### M13 Device and cost: inference on an edge board

**Usual approach:** Decoding on a PC or offline: of 159 earlier scalp EEG language decoders, one names embedded hardware, and only as a next step [[5]](#ref-5) (Appendix). Here the whole pipeline runs on a Jetson TX2, with latency and energy per character (Table 4).

**State of the art:** No later full-pipeline figure on a device; the group's [later] study (2026) adds a word-decoding stage at 5.80 ms and 22.68 mJ per word [[3]](#ref-3).

Ten correlation-pruned features cut latency from 914.18 ms to 202.62 ms per character at 88.84% (Introduction, contributions), and energy from 5406.84 mJ to 1052.42 mJ (Table 4). Ahead by design: none of the 159 earlier studies or the deciding prior has these measurements (Appendix), and they hold whatever the labels mean. The latency excludes the 1.5-s window recorded before each decision, and one letter per beat of a 40 BPM metronome caps output at 40 characters per minute<!--calc-->, against 90 online with implanted arrays [[6]](#ref-6).

### M06 Processing and decoding: handcrafted features and a TCN-MLP

**Usual approach:** Transformed features into a classifier: ICA features into a CNN [[7]](#ref-7), Morlet band powers into a deep CNN [[2]](#ref-2), CSP features into an SVM [[8]](#ref-8); none of the three earlier character decoders read classifies raw EEG (Appendix).

**State of the art:** On the same recordings the group's [later] work (2026) reaches 81.80% for held-out participants after 20 labelled windows per class [[3]](#ref-3).

On the same 85 features and split, EEdGeNet reaches 89.83% against 76.95% for TCNet and 43.63% on raw EEG (Table 5). The first features kept, Hjorth mobility, RMS, Hjorth complexity and delta power (Impact of feature selection), are amplitude and slow-spectrum statistics that also drift between recording blocks<!--calc-->. Standard: the design is the usual one, and its lead is measured on a split that does not separate letter from block.

### M12 Evaluation: class order and split

**Usual approach:** 46 of 159 earlier scalp EEG language decoders state a randomized or pseudo-randomized class order, and the three read interleave classes [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11) (Appendix). Here each letter is recorded continuously until the 144th metronome beat, 6 to 8 letters per session (Participants and EEG recording).

**State of the art:** The [concurrent] study (2025) with 26 letters in random order over 10 days reaches about 20%, chance 3.85% [[4]](#ref-4), more than four times below 89.83%<!--calc-->.

The split ratio, its unit (window, block or session), the letter order and the validation source are not stated (Materials and methods). With one block per class, a window-level split puts adjacent seconds of a block in training and test, so the classifier can recognize the block<!--calc-->. Errors on neighbouring letters (Fig. 6), which the authors read as overlapping neural representations (Discussion), also fit letters recorded in the same session. Leave-one-subject-out accuracy is 3.55%, a limit the authors concede (Discussion), and chance for 27 classes is 3.70% [[3]](#ref-3). Behind against the best comparable work read [[9]](#ref-9): it undoes the claim of "a new benchmark for EEG-based imagined handwriting recognition" (Results).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paced imagined writing | Cued imagery trials | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | One model, 15 participants pooled | Supervised training | – | standard |
| M04 Use-time action | Imagined writing, 26 letters plus rest | Imagined speech or characters | – | standard |
| M05 Sensors | 32-channel saline EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | 85 features; TCN-MLP | Transformed features into a classifier, of 3 read (3) | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 1 of 27 labels per window | Single label | – | standard |
| M09 Confirmation | No online session | None | – | not applicable |
| M10 Correction | No online session | None | – | not applicable |
| M11 Reference construction | Cued letter of the block | Cue as label | – | standard |
| M12 Evaluation | One block per letter; split undisclosed | Randomized class order, of 159 (46) | About 20%, random order ([concurrent]) [[4]](#ref-4) | behind |
| M13 Device and cost | Jetson TX2, 202.62 ms per letter | Off-device decoding, of 159 (159) | – | ahead |

## Where the claims outrun the evidence

- "For the first time, a real-time EEG decoding pipeline fully deployed on a portable hardware platform" (Introduction): the paper's own reference 49 is a network for embedded motor-imagery interfaces [[12]](#ref-12); the claim holds for language decoding only (Appendix).
- Setting 202.62 ms against about 1000 ms in invasive systems (Comparison section) compares compute per pre-cut window with the output delay of continuous online typing [[6]](#ref-6).
- Inconsistencies: TCN on 85 features is 72.62% in the text and 76.95% in Table 2; the energy saving is 5.41× in Feature selection and 5.14× in the Results, which Table 4 supports<!--calc-->; the Table 2 caption credits EEdGeNet with the lowest latency, yet lists 41.25 ms against 6.70 ms for the raw-data MLP.

## What the field needs next

- M12: record letters interleaved in random order across sessions, split by session, report each participant [[4]](#ref-4).
- M13 with M09: a closed-loop test on the board, counting window acquisition, in characters per minute.

## Questions for the authors

- In what order were the letters recorded, and was the split drawn by window, block or session, in what ratio?
- Over what are the ± values computed, and what is the accuracy per participant and across sessions?
- Does the Jetson latency include filtering and feature extraction?

## Appendix: literature search

Dating: target first public 2025-10 (arXiv 2510.19832 v1); prior before 2025-04, [concurrent] 2025-04 to 2026-04, [later] after 2026-04.

**M13, eeg-language-decoder-embedded-inference.** Inclusion rule: scalp EEG decoders of imagined, inner or covert speech, imagined handwriting or imagined characters, first public before 2025-04; design compared: inference on an embedded or edge processor with on-device latency or energy, versus a PC, server or offline. Hardware terms used for trigger synchronization, in related work or as future work count as keyword matches only; reviews, dataset descriptions and studies without a decoding result are excluded; records dated 2025 without a month or without a year are date unresolved; versions count once. Counts: 6,075 slot-filled (unique studies); 453 keyword matches in the main text (unique studies), each with a decision; 159 prior decoders, the rest [concurrent], [later], date unresolved or excluded. Usual design: PC, server or offline decoding, 159 of 159 (keyword matches); embedded-hardware keyword matches among the 159: 1 [[5]](#ref-5), deployment named as a next step. Boundary case outside the collection: [[13]](#ref-13), cloud inference, as tabulated in [[14]](#ref-14). Read: [[5]](#ref-5) Sec. 4 (prior). Known-item recall: 1.0 (1 of 1 seed).

**M06, eeg-character-handwriting-decoder.** Inclusion rule: decoders that classify written characters from scalp EEG during imagined, attempted or executed handwriting or character imagery, first public before 2025-04; design compared: handcrafted or transformed features versus raw EEG into the classifier. Intracortical handwriting decoders, speech-imagery decoders of letters, perception of displayed letters, datasets without a decoder and reviews are excluded; versions count once. Counts: 7,345 slot-filled (unique studies); 32 keyword matches in the main text plus 53 further records whose main text names handwriting or letter imagery, each with a decision; 4 decoders added by citation search ([[2]](#ref-2) from the target's reference list, [[7]](#ref-7), [[15]](#ref-15), and a [concurrent] speller). Population: 4 prior decoders [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[15]](#ref-15); [concurrent] [[4]](#ref-4); [later] [[3]](#ref-3) and four other 2026 studies. Usual design: transformed or handcrafted features into a classifier, 3 of 3 read (confirmed); raw EEG into the classifier, 0 of 3. Read: [[7]](#ref-7) and [[2]](#ref-2) abstracts, [[8]](#ref-8) Sec. 2 (prior); [[3]](#ref-3) Results (state of the art, [later]). Known-item recall: 1.0 (3 of 3 seeds).

**M12, eeg-language-decoder-trial-order.** Inclusion rule: the M13 population; design compared: classes interleaved in randomized or pseudo-randomized order during recording, versus each class recorded as one block. Randomization named only for data splits or stimulus timing is not counted. Counts: the same 159 prior decoders; randomized or pseudo-randomized class order named in the main text: 46 of 159 (keyword matches); read and confirmed: [[9]](#ref-9) Sec. 2, [[10]](#ref-10) Experimental protocol, [[11]](#ref-11) Experimental paradigm (prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-low-latency-neural-inference-framework-for-real-time-handwriting-recognition-from-eeg-signals-on-a.bib](a-low-latency-neural-inference-framework-for-real-time-handwriting-recognition-from-eeg-signals-on-a.bib).

1. <a id="ref-1"></a>Sen, O., Soni, R., Virmani, D., Parekh, A., Lehman, P., Jena, S., et al. “A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device.” *Scientific Reports*, 2025, 15, 41040. doi:[10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y). arXiv:[2510.19832](https://arxiv.org/abs/2510.19832). First public as arXiv 2510.19832 v1 (2025-10-07) [wiki: doi-10.1038-s41598-025-24972-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-24972-y/article.md) [wiki: arxiv-2510.19832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.19832/article.md) [wiki: pmc-12635066-eeg-handwrite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeg-handwrite/article.md) [wiki: pmc-12635066-eeghandw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeghandw/article.md) [wiki: pmc-12635066-lowlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-lowlat/article.md)
2. <a id="ref-2"></a>Ullah, S., Halim, Z. “Imagined character recognition through EEG signals using deep convolutional neural network.” *Medical & Biological Engineering & Computing*, 2021, 59(5), 1167-1183. doi:[10.1007/s11517-021-02368-0](https://doi.org/10.1007/s11517-021-02368-0).
3. <a id="ref-3"></a>Soni, R., Sen, O., Chatterjee, B. “Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10911750/v1](https://doi.org/10.21203/rs.3.rs-10911750/v1). [later] [wiki: rs-10911750-xsadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-xsadapt/article.md) [wiki: rs-10911750-eeg-handwriting-trie](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-eeg-handwriting-trie/article.md) [wiki: rs-10911750-handwrieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-handwrieeg/article.md)
4. <a id="ref-4"></a>Yang, H., Ouyang, G. “Handwriting Imagery EEG Classification based on Convolutional Neural Networks.” *arXiv preprint*, 2025. arXiv:[2509.03111](https://arxiv.org/abs/2509.03111). [concurrent] [wiki: arxiv-2509.03111](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.03111/article.md)
5. <a id="ref-5"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “Imagined Speech Classification Using EEG and Deep Learning.” *Bioengineering*, 2023, 10(6), 649. doi:[10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-classification-using-eeg-and-deep-learning) [wiki: doi-10.3390-bioengineering10060649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-bioengineering10060649/article.md) [wiki: bioeng-10-00649-imagined-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bioeng-10-00649-imagined-eeg/article.md) [wiki: pmc-10295790-eegwst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-eegwst/article.md) [wiki: pmc-10295790-imagedl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-imagedl/article.md)
6. <a id="ref-6"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
7. <a id="ref-7"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18, 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
8. <a id="ref-8"></a>Tong, J., Xing, Z., Wei, X., Yue, C., Dong, E., Du, S., et al. “Towards Improving Motor Imagery Brain-Computer Interface Using Multimodal Speech Imagery.” *Journal of Medical and Biological Engineering*, 2023, 43, 216-226. doi:[10.1007/s40846-023-00798-9](https://doi.org/10.1007/s40846-023-00798-9). [wiki: doi-10.1007-s40846-023-00798-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40846-023-00798-9/article.md)
9. <a id="ref-9"></a>Varshney, Y. V., Khan, A. “Imagined Speech Classification Using Six Phonetically Distributed Words.” *Frontiers in Signal Processing*, 2022, 2, 760643. doi:[10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643). [wiki: doi-10.3389-frsip.2022.760643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frsip.2022.760643/article.md)
10. <a id="ref-10"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10, 217-226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multiclass-covert-speech-classification-using-extreme-learning-machine) [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md)
11. <a id="ref-11"></a>Pan, H., Li, Z., Tian, C., Wang, L., Fu, Y., Qin, X., et al. “The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system.” *Cognitive Neurodynamics*, 2022, 17, 373-384. doi:[10.1007/s11571-022-09819-w](https://doi.org/10.1007/s11571-022-09819-w). [wiki: doi-10.1007-s11571-022-09819-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-022-09819-w/article.md)
12. <a id="ref-12"></a>Ingolfsson, T. M., Hersche, M., Wang, X., Kobayashi, N., Cavigelli, L., Benini, L. “EEG-TCNet: An Accurate Temporal Convolutional Network for Embedded Motor-Imagery Brain-Machine Interfaces.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2958-2965. doi:[10.1109/SMC42975.2020.9283028](https://doi.org/10.1109/SMC42975.2020.9283028).
13. <a id="ref-13"></a>Jafferson, A. J., Ponnusamy, V., Jovic, J., Trajanovic, M. “An IoT based Cloud EEG Signal Analytic Framework for Thought to Text Mapping.” *IEIE Transactions on Smart Processing & Computing*, 2021, 10(3), 183-188. doi:[10.5573/ieiespc.2021.10.3.183](https://doi.org/10.5573/ieiespc.2021.10.3.183).
14. <a id="ref-14"></a>Rahman, N., Khan, D. M., Masroor, K., Arshad, M., Rafiq, A., Fahim, S. M. “Advances in brain-computer interface for decoding speech imagery from EEG signals: a systematic review.” *Cognitive Neurodynamics*, 2024, 18, 3565-3583. doi:[10.1007/s11571-024-10167-0](https://doi.org/10.1007/s11571-024-10167-0). [wiki: doi-10.1007-s11571-024-10167-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-024-10167-0/article.md) [wiki: pmc-11655741-eeg-imagery-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11655741-eeg-imagery-review/article.md)
15. <a id="ref-15"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). bioRxiv 10.1101/2024.04.26.591369
