# Large-scale training data enhances silent speech decoding with around-ear EEG

Inoue, Hatakeyama, Kita, Sasai. Journal of Neural Engineering 23(2):026027, 2026. [doi:10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Paced silent or attempted Japanese words | Cued prompted words |  | ● Standard (Same task as the group's earlier work.) |
| M02 Teacher signal | Audio embedding, mora CTC and labels | Class labels |  | ● Standard (Taken from the group's earlier decoder.) |
| M03 Train / calibrate | 282.4 h over people, devices, tasks | Cross-device pooling with a patient; 1 prior decoder | 1 of 1 | ● Standard (Cross-device pooling with a patient has a prior; the heterogeneous step is a trend for healthy users.) |
| M04 Use-time act | Silent or attempted articulation | Silent articulation |  | ● Standard (Same as the group's earlier work.) |
| M05 Sensing | cEEGrid, 16 channels, bedridden user | Unimpaired users only; 10 prior decoders | 10 of 10 | ▲ Ahead (First ear-worn decoder used online by a person with a severe motor impairment; off-the-shelf array; signal mixes jaw EMG and EEG.) |
| M06 Decoding | Per-layout input layers, conformer | Neural classifier |  | ● Standard (Taken from the group's earlier decoder.) |
| M07 Runtime aids | None, 64 words | None |  | ● Standard (Closed set.) |
| M08 Output | Word label; top-5 online | Class label |  | ● Standard (Same as the group's earlier work.) |
| M09 Confirmation | Pick from top-5 | Candidate selection |  | ● Standard (Online interface.) |
| M10 Correction | Retry | Retry |  | ● Standard (Online interface.) |
| M11 Eval reference | Prompted labels | Prompted labels |  | ● Standard (Same as the group's earlier work.) |
| M12 Evaluation | One held-out run; no repeated runs | Held-out runs |  | ● Standard (Run spread unknown; small steps inside participant intervals.) |
| M13 Hardware & limits | OpenBCI, laptop; 9.71 s per word | Laboratory hardware |  | ● Standard (Inference time given as 0.56 s and 0.62 s.) |

</details>

## Verdict

At publication this was the first decoder of a 64-word silent vocabulary from around-ear electrodes (Appendix), at 56.6% for 24 healthy users and 47.3% for one user with incomplete locked-in syndrome (chance about 1.6%<!--calc-->) [[1]](#ref-1); as a different-sensor reference, the same group reached 95.3% (eight healthy users) and 54.5% (one patient) on the same words with cap EEG plus facial EMG on the articulators [[2]](#ref-2). No later around-ear result on this vocabulary exists (Appendix); reimplemented on a [concurrent] 25-sentence cEEGrid task, the paper's decoder scored 30.87% [[3]](#ref-3). Around-ear sensing (M05) is ahead as the first ear-worn silent-speech decoder used online by a person with a severe motor impairment (Appendix); pooling participants, devices and tasks (M03) is standard, because the same group had pooled electrode configurations with a patient in the pool [[2]](#ref-2). The heterogeneous 226 h<!--calc--> add 3.5 points for healthy users (p < 0.1), 4.3 for the patient (p < 0.05) and 5.0 on a new vocabulary (p < 0.01, nine users)<!--calc--> (Sec. 3.1, 3.5), but the authors' own matched-volume control shows the gain is not volume alone (Sec. 3.1.2, 4.1). The signal is not shown to be EEG: healthy decoding rests on the electrodes near the jaw (Sec. 3.4.2).

## Against the field, component by component

### M05 Sensors: electrodes around the ear

**Usual approach:** All ten earlier ear-worn decoders of soundless or imagined speech (Appendix) tested only unimpaired users, and eight sense acoustics, jaw motion or magnetic fields, as in-ear acoustics on 32 word commands [[4]](#ref-4); only ear-EEG on four imagined commands plus rest (38.2%, chance 20%) [[5]](#ref-5) and earmuff EMG on 10 words (96%) [[6]](#ref-6) are bioelectric. The array itself is off the shelf (Sec. 2.1.2).

**State of the art:** MuteIt (2022), an earable jaw IMU, 94.8% mean word accuracy on 100 unvoiced command words over 20 subjects, noise-free [[7]](#ref-7); ReHEarSSE (2024), 89.3% on 100 unseen spelled words from earbuds [[8]](#ref-8). [concurrent] work reaches 92.24% on 25 sentences with the same array type [[3]](#ref-3).

The advance is who used the device. A bedridden, ventilated participant used the array in three online sessions on separate days through an assistive switch, at 26.5% top-1 and 49.1% top-5 (Sec. 3.6), with offline results on 17 day-separated test subsets (Sec. 3.1.2); one patient is a limitation the authors state (Sec. 4.7). The array measures a mixture: on 11 healthy participants EMG plus cEEGrid gives 36.5%, EMG alone 26.9%, cEEGrid alone 28.1%, cEEGrid with right-side EMG removed 24.5% (Sec. 3.3). Verdict: ahead.

### M03 Training: pooling participants, devices and tasks

**Usual approach:** Across recording devices, the one earlier non-invasive speech-production decoder (Appendix) is the same group's EEG plus EMG system, which already pooled a patient with healthy users and lifted own-data models from 70.1% and 13.2% [[2]](#ref-2). The paper moves this to a low-density target device.

**State of the art:** 95.3% for healthy users on the same 64 words with cap EEG and facial EMG, a different sensor (2025) [[2]](#ref-2); within one participant, 175 h of EEG gave 48% top-1 among 512 test samples, zero-shot (2024) [[9]](#ref-9).

The authors report a clear data-performance scaling relationship for around-ear EEG (Sec. 4.1), and the within-cEEGrid steps support it: adding 381 vocalized runs, 247 more silent runs and the patient's 136 attempted runs lifts healthy accuracy from 40.6% to 53.1% (Table 1, Sec. 3.1.1). The 2.2% own-data baseline trains the full conformer on 512 trials<!--calc-->, and no compact per-user baseline is reported, which suggests part of the rise reflects this decoder's data needs. The factorial slopes, 0.041 for patient and 0.012 for healthy data (Sec. 3.2.3), are a first estimate from one person. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Paced silent or attempted Japanese words | Cued prompted words | – | standard |
| M02 Training-only supervision | Audio embedding, mora CTC and labels | Class labels | – | standard |
| M03 Training and adaptation | 282.4 h over people, devices, tasks | Cross-device pooling with a patient; 1 prior decoder (1) | 95.3%, cap EEG plus EMG, different sensor [[2]](#ref-2) | standard |
| M04 Use-time action | Silent or attempted articulation | Silent articulation | – | standard |
| M05 Sensors | cEEGrid, 16 channels, bedridden user | Unimpaired users only; 10 prior decoders (10) | 94.8%, 100 words, jaw IMU [[7]](#ref-7) | ahead |
| M06 Processing and decoding | Per-layout input layers, conformer | Neural classifier | – | standard |
| M07 Lexicon and LM | None, 64 words | None | – | standard |
| M08 Output | Word label; top-5 online | Class label | – | standard |
| M09 Confirmation | Pick from top-5 | Candidate selection | – | standard |
| M10 Correction | Retry | Retry | – | standard |
| M11 Reference construction | Prompted labels | Prompted labels | – | standard |
| M12 Evaluation | One held-out run; no repeated runs | Held-out runs | – | standard |
| M13 Device and cost | OpenBCI, laptop; 9.71 s per word | Laboratory hardware | – | standard |

## Where the claims outrun the evidence

- **"Healthy-participant data" for the patient.** The Cross-Device set holds 16 attempted-speech runs from a participant with incomplete locked-in syndrome (Sec. 2.2.3, Table 1), yet the patient's gain is credited to healthy data (Sec. 3.1.2).
- **EEG.** EMG is regressed out from the right side only (Sec. 2.6), and the authors allow that the residual may be muscle activity (Sec. 4.6).
- **Healthy heterogeneity step.** The 1.0-point Cross-Device step is untested and the 3.5-point Cross-Task gain is a trend (Sec. 3.1.1); with no repeated training runs (Sec. 2.5), seed variance is not excluded.
- **Online test.** Users gave 10 calibration runs on the test day (Sec. 3.6.1), and the 14.6- and 16.9-point online drops are left unexplained, as the authors note (Sec. 4.5).
- **Inconsistency.** Inference takes 0.56 s (Sec. 3.6.2) or 0.62 s (Sec. 4.5).

## What the field needs next

- M03: a matched-hours ablation (cEEGrid against cap EEG, EMG and open-vocabulary data) over several seeds, with no impaired participant in the auxiliary sets.
- M05: bilateral masseter and temporalis EMG recorded with the array, or imagined speech, to separate cortical from muscle sources (Sec. 4.7).
- M05: several impaired participants, including some without residual articulation.
- M12: online use without test-day calibration, as in [concurrent] around-ear work [[3]](#ref-3).

## Questions for the authors

- Is the eego-recorded patient the same person as in the Core dataset?
- How many training seeds stand behind each condition in Fig. 3?
- What does a compact per-user classifier reach on the 8 own runs?
- Why were online models fine-tuned from the Cross-Device model?
- Which inference time, 0.56 s or 0.62 s, is correct?

## Appendix: literature search

- M05, topic "ear-worn-sensor-speech-production-decoding". Inclusion rule: decoders of silently articulated, attempted, imagined, whispered or murmured speech whose sensors are worn at, in or around the ear, any signal; perception and attention decoding, enhancement, non-speech interfaces, reviews and mentions excluded; versions once; first public within six months of 2026-04 is concurrent. Counts: slot-filled 7,329 unique studies; pattern match 123 unique studies plus 1,267 main-text keyword matches; each of the 1,400 candidates decided, plus earlier ear-worn decoders cited by the papers read. Filtered population: 10 prior decoders of soundless or imagined speech [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[10]](#ref-10), [[11]](#ref-11), [[8]](#ref-8), [[12]](#ref-12), [[13]](#ref-13), [[6]](#ref-6), [[14]](#ref-14); impaired participant in 0 of 10 (confirmed); bioelectric sensing in 2 of 10; classes 21 or fewer in 5, more than 21 in 3, not stated in 2; whispered and murmured speech excluded; 2 concurrent [[15]](#ref-15), [[3]](#ref-3). Read at the matching passage: nine priors. Known-item recall 1.0 (2 known items).
- M03, topic "noninvasive-speech-production-cross-device-pooled-training". Inclusion rule: non-invasive EEG or surface-EMG decoders of produced speech trained on data from more than one person or recording device; perception-only, invasive, reviews and datasets without a decoder excluded; versions once. Counts: slot-filled 1,526 unique studies; pattern match 22 unique studies; filtered population 1 prior decoder pooling across devices (confirmed) [[2]](#ref-2); cited by the target and excluded: [[9]](#ref-9) (one participant, one device), typing and perception decoders; 1 concurrent dataset paper. Read: [[2]](#ref-2), [[9]](#ref-9). Known-item recall 1.0 (1 known item).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
2. <a id="ref-2"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md)
3. <a id="ref-3"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
4. <a id="ref-4"></a>Jin, Y., Gao, Y., Xu, X., Choi, S., Li, J., Liu, F., et al. “EarCommand: "Hearing" Your Silent Speech Commands In Ear.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(2), 57. doi:[10.1145/3534613](https://doi.org/10.1145/3534613). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/earcommand-hearing-your-silent-speech-commands-in-ear)
5. <a id="ref-5"></a>Kaongoen, N., Choi, J., Jo, S. “Speech-imagery-based brain-computer interface system using ear-EEG.” *Journal of Neural Engineering*, 2021, 18(1), 016023. doi:[10.1088/1741-2552/abd10e](https://doi.org/10.1088/1741-2552/abd10e).
6. <a id="ref-6"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *arXiv preprint*, 2025. arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
7. <a id="ref-7"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3), 1-26. doi:[10.1145/3550281](https://doi.org/10.1145/3550281).
8. <a id="ref-8"></a>Dong, X., Chen, Y., Nishiyama, Y., Sezaki, K., Wang, Y., Christofferson, K., et al. “ReHEarSSE: Recognizing Hidden-in-the-Ear Silently Spelled Expressions.” *Proceedings of the CHI Conference on Human Factors in Computing Systems*, 2024. doi:[10.1145/3613904.3642095](https://doi.org/10.1145/3613904.3642095).
9. <a id="ref-9"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
10. <a id="ref-10"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 International Symposium on Wearable Computers*, 2023, 60-65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)
11. <a id="ref-11"></a>Sun, X., Xiong, J., Feng, C., Li, H., Wu, Y., Fang, D., et al. “EarSSR: Silent Speech Recognition via Earphones.” *IEEE Transactions on Mobile Computing*, 2024, 23(8), 8493-8507. doi:[10.1109/TMC.2024.3356719](https://doi.org/10.1109/TMC.2024.3356719).
12. <a id="ref-12"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables.” *Proceedings of the 22nd ACM Conference on Embedded Networked Sensor Systems (SenSys 2024)*, 2024. doi:[10.1145/3666025.3699374](https://doi.org/10.1145/3666025.3699374). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables)
13. <a id="ref-13"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi) [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md)
14. <a id="ref-14"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-with-wearable-magnetometers) [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
15. <a id="ref-15"></a>Dong, X., Xu, L., He, L., Han, Z., Christofferson, K., Chen, Y., et al. “Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning.” *Adjunct Proceedings of UbiComp/ISWC 2025 (UbiComp Companion '25), poster*, 2025. doi:[10.1145/3714394.3754429](https://doi.org/10.1145/3714394.3754429). arXiv:[2512.16518](https://arxiv.org/abs/2512.16518). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult) [wiki: arxiv-2512.16518](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.16518/article.md)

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
- [`components/M03/noninvasive-speech-production-cross-device-pooled-training.csv`](../../components/M03/noninvasive-speech-production-cross-device-pooled-training.csv): M03 topic "noninvasive-speech-production-cross-device-pooled-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M05/ear-worn-sensor-speech-production-decoding.csv`](../../components/M05/ear-worn-sensor-speech-production-decoding.csv): M05 topic "ear-worn-sensor-speech-production-decoding", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
