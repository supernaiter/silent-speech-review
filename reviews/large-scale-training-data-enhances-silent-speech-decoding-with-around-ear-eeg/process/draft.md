# Large-scale training data enhances silent speech decoding with around-ear EEG

Inoue, Hatakeyama, Kita, Sasai. Journal of Neural Engineering 23(2):026027, 2026. [doi:10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0)

## Verdict

At publication this was the first decoder of a 64-word silent vocabulary from around-ear electrodes (Appendix), at 56.6% for 24 healthy users and 47.3% for one user with incomplete locked-in syndrome (chance about 1.6%<!--calc-->) [[1]](#ref-1), far below the same group's 95.3% on the same words with cap EEG plus facial EMG [[2]](#ref-2); no later around-ear result on this vocabulary exists (Appendix). Around-ear sensing (M05) is ahead as the first ear-worn silent-speech decoder used online by a person with a severe motor impairment (Appendix); pooling participants, devices and tasks (M03) is standard, because the same group had pooled electrode configurations with a patient in the pool [[2]](#ref-2). The title claim is the weakest part: the 226 h of cap EEG, EMG and open-vocabulary speech added to the around-ear data raise healthy accuracy by 3.5 points at p < 0.1<!--calc-->. The signal is not shown to be EEG: healthy decoding rests on the electrodes near the jaw (Sec. 3.4.2), and removing one-sided facial EMG leaves 24.5% against 28.1% (Sec. 3.3).

## Against the field, component by component

### M05 Sensors: electrodes around the ear

**Usual approach:** Five of the six earlier ear-worn decoders of soundless or imagined speech (Appendix) use 21 classes or fewer, none with an impaired participant, from ear-EEG on four imagined commands plus rest (38.2%, chance 20%) [[3]](#ref-3) to earmuff EMG on 10 words (96%) [[4]](#ref-4) and eyewear with an ear microphone on 21 commands (0.76) [[5]](#ref-5); headphone acoustics [[6]](#ref-6) and magnetometers [[7]](#ref-7) use 8 and 12. The paper takes a 16-channel array to 64 words (Sec. 2.1.2).

**State of the art:** MuteIt (2022), an earable jaw IMU, 94.8% mean word accuracy on 100 unvoiced command words over 20 subjects, noise-free [[8]](#ref-8). [concurrent] work reaches 92.24% on 25 sentences with the same array type [[9]](#ref-9).

None of the six earlier ear-worn decoders (Appendix) was used by a person with a motor-speech impairment. Here a bedridden, ventilated participant used the array in three online sessions through an assistive switch, at 26.5% top-1 and 49.1% top-5 (Sec. 3.6.2). That first demonstration makes M05 ahead; one patient is a limitation the authors state (Sec. 4.7). The array measures a mixture: on 11 healthy participants EMG plus cEEGrid gives 36.5%, EMG alone 26.9%, cEEGrid alone 28.1% (Sec. 3.3). Verdict: ahead.

### M03 Training: pooling participants, devices and tasks

**Usual approach:** Across recording devices, the one earlier non-invasive speech-production decoder (Appendix) is the same group's EEG plus EMG system, which already pooled a patient with healthy users and lifted own-data models from 70.1% and 13.2% [[2]](#ref-2). The paper moves this to a low-density target device.

**State of the art:** 95.3% for healthy users on the same 64 words with cap EEG and facial EMG (2025) [[2]](#ref-2); within one participant, 175 h of EEG gave 48% top-1 on open-vocabulary segments (2024) [[10]](#ref-10).

The headline sides are not label-matched. The 2.2% baseline is the full conformer trained on one person's 8 runs, about 512 trials<!--calc-->, while an earlier own-data model reached 70.1% with cap sensors [[2]](#ref-2), so the rise measures this decoder's data needs more than the value of pooling. Adding the same people's vocalized runs and 247 more silent runs lifts healthy accuracy from 40.6% to 53.1%; the next 226 h<!--calc--> add 1.0 and then 2.5 points (Sec. 3.1.1). The factorial slopes, 0.041 for patient and 0.012 for healthy data (Sec. 3.2.3), are a first estimate from one person. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paced silent or attempted Japanese words | Cued prompted words | – | standard |
| M02 Training-only supervision | Audio embedding, mora CTC and labels | Class labels | – | standard |
| M03 Training and adaptation | 282.4 h over people, devices, tasks | Cross-device pooling with a patient; 1 prior decoder (1) | 95.3%, same words, cap EEG plus EMG [[2]](#ref-2) | standard |
| M04 Use-time action | Silent or attempted articulation | Silent articulation | – | standard |
| M05 Sensors | cEEGrid, 16 channels, bedridden user | 21 classes or fewer; 6 prior decoders (5) | 94.8%, 100 words, jaw IMU [[8]](#ref-8) | ahead |
| M06 Processing and decoding | Per-layout input layers, conformer | Neural classifier | – | standard |
| M07 Lexicon and LM | None, 64 words | None | – | standard |
| M08 Output | Word label; top-5 online | Class label | – | standard |
| M09 Confirmation | Pick from top-5 | Candidate selection | – | standard |
| M10 Correction | Retry | Retry | – | standard |
| M11 Reference construction | Prompted labels | Prompted labels | – | standard |
| M12 Evaluation | One held-out run; no repeated runs | Held-out runs | – | standard |
| M13 Device and cost | OpenBCI, laptop; 9.71 s per word | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- **"Large-scale."** The authors' matched-volume control finds that added cap recordings do not help healthy users while added cEEGrid recordings do (Sec. 3.1.2), and they concede the effect is not volume alone (Sec. 4.1); the title still credits the 282.4 h.
- **"Healthy-participant data" for the patient.** The Cross-Device set holds 16 attempted-speech runs from a participant with incomplete locked-in syndrome (Sec. 2.2.3, Table 1), yet the patient's gain is credited to healthy data (Sec. 3.1.2).
- **EEG.** EMG is regressed out from the right side only (Sec. 2.6), and the authors allow that the residual may be muscle activity (Sec. 4.6).
- **Run spread.** No repeated training runs are reported (Sec. 2.5); the 1.0- and 3.5-point steps sit inside participant 95% intervals of ±14.4 (Sec. 3.1.1), so the heterogeneity benefit for healthy users is not established.
- **Online test.** Users gave 10 calibration runs on the test day (Sec. 3.6.1), and the 14.6- and 16.9-point online drops are left unexplained, as the authors note (Sec. 4.5).
- **Inconsistency.** Inference takes 0.56 s (Sec. 3.6.2) or 0.62 s (Sec. 4.5).

## What the field needs next

- M03: a matched-hours ablation (cEEGrid against cap EEG, EMG and open-vocabulary data) over several seeds, with no impaired participant in the auxiliary sets.
- M05: bilateral masseter and temporalis EMG recorded with the array, or imagined speech, to separate cortical from muscle sources (Sec. 4.7).
- M05: several impaired participants, including some without residual articulation.
- M12: online use without test-day calibration, as in [concurrent] around-ear work [[9]](#ref-9).

## Questions for the authors

- Is the eego-recorded patient the same person as in the Core dataset?
- How many training seeds stand behind each condition in Fig. 3?
- What does a compact per-user classifier reach on the 8 own runs?
- Why were online models fine-tuned from the Cross-Device model?
- Which inference time, 0.56 s or 0.62 s, is correct?

## Appendix: literature search

- M05, topic "ear-worn-sensor-speech-production-decoding". Inclusion rule: decoders of silently articulated, attempted, imagined, whispered or murmured speech whose sensors are worn at, in or around the ear, any signal; perception and attention decoding, enhancement, non-speech interfaces, reviews and mentions excluded; versions once; first public within six months of 2026-04 is concurrent. Counts: slot-filled 7,329 unique studies; pattern match 123 unique studies plus 1,267 main-text keyword matches; each of the 1,400 candidates decided. Filtered population: 6 prior decoders of soundless or imagined speech [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7); 21 classes or fewer in 5 of 6 (confirmed); impaired participant in 0 of 6; whispered and murmured speech excluded; 2 concurrent [[11]](#ref-11), [[9]](#ref-9). Read at the matching passage: the six priors. Known-item recall 1.0 (2 known items).
- M03, topic "noninvasive-speech-production-cross-device-pooled-training". Inclusion rule: non-invasive EEG or surface-EMG decoders of produced speech trained on data from more than one person or recording device; perception-only, invasive, reviews and datasets without a decoder excluded; versions once. Counts: slot-filled 1,526 unique studies; pattern match 22 unique studies; filtered population 1 prior decoder pooling across devices (confirmed) [[2]](#ref-2); cited by the target and excluded: [[10]](#ref-10) (one participant, one device), typing and perception decoders; 1 concurrent dataset paper. Read: [[2]](#ref-2), [[10]](#ref-10). Known-item recall 1.0 (1 known item).

## References

Numbered by first citation. BibTeX in the same order and keys: [large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg.bib](large-scale-training-data-enhances-silent-speech-decoding-with-around-ear-eeg.bib).

1. <a id="ref-1"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
2. <a id="ref-2"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md)
3. <a id="ref-3"></a>Kaongoen, N., Choi, J., Jo, S. “Speech-imagery-based brain-computer interface system using ear-EEG.” *Journal of Neural Engineering*, 2021, 18(1), 016023. doi:[10.1088/1741-2552/abd10e](https://doi.org/10.1088/1741-2552/abd10e).
4. <a id="ref-4"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *arXiv preprint*, 2025. arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
5. <a id="ref-5"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi) [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md)
6. <a id="ref-6"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 International Symposium on Wearable Computers*, 2023, 60-65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)
7. <a id="ref-7"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
8. <a id="ref-8"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3), 1-26. doi:[10.1145/3550281](https://doi.org/10.1145/3550281).
9. <a id="ref-9"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
10. <a id="ref-10"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
11. <a id="ref-11"></a>Dong, X., Xu, L., He, L., Han, Z., Christofferson, K., Chen, Y., et al. “Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning.” *arXiv preprint*, 2025. arXiv:[2512.16518](https://arxiv.org/abs/2512.16518). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult) [wiki: arxiv-2512.16518](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.16518/article.md)
