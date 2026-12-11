# Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones

Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., Mishra, B., Mehta, S., Occhipinti, L. G. · IEEE Transactions on Instrumentation and Measurement · 2025 · [doi:10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386) · [arXiv:2504.13921](https://arxiv.org/abs/2504.13921)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent command words | Cued articulation |  | ● Standard (Shift, noise and scaling augmentation.) |
| M02 Teacher signal | Word class labels only | Cue labels, no audio or text |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Pooled model, four subjects | Supervised training |  | ● Standard (No calibration or adaptation step.) |
| M04 Use-time act | Silent, 3-s window per word | Silent or overt articulation |  | ● Standard (Window alignment to each word not stated.) |
| M05 Sensing | Dry textile electrodes in an earmuff | Electrodes attached to the skin | 24 of 28 | ▲ Ahead (First silent-word results from dry sensing electrodes in a worn object; reference material not stated.) |
| M06 Decoding | 1D SE-ResNet, 10-way softmax | No majority model family |  | ● Standard (Contact-quality adaptation shown on one recording (Fig. 5).) |
| M07 Runtime aids | None (10-class closed set) | Closed set, no language model |  | – Not applicable (Closed set.) |
| M08 Output | One of ten command labels | Class label |  | ● Standard (Discrete commands only.) |
| M09 Confirmation | None | No confirmation step |  | – Not applicable (Offline evaluation.) |
| M10 Correction | None | No correction step |  | – Not applicable (Offline evaluation.) |
| M11 Eval reference | Own ten-word set, cued labels | Own corpus, prompt labels |  | ● Standard (Per-subject counts unclear (Sec. III.A).) |
| M12 Evaluation | Random 80/20 split, pooled | Trials from training recordings | 15 of 28 | ● Standard (No re-donning test; speaker overlap not stated.) |
| M13 Hardware & limits | Wi-Fi to an external PC or phone | Host-side decoding |  | ✕ Not reported (Latency estimated from FLOPs; no power figure.) |

</details>

## Verdict

At first release (April 2025) the headline, 96% on ten silent words pooled over four people [[1]](#ref-1), was level with the best earlier ten-word surface-EMG results, 97.3% on ten non-audible digits within session [[2]](#ref-2) and 96.7% on ten mouthed digits [[3]](#ref-3), and weaker than 95.13% on a 6.5 times larger vocabulary [[4]](#ref-4)<!--calc-->; today it is below 97.2% on 30 silent words [[5]](#ref-5) [later]. The sensor (M05) is ahead as a first demonstration: earlier worn devices reported results with conductive paste [[6]](#ref-6) or on voiced words [[7]](#ref-7), and none of 28 earlier surface-EMG word classifiers reports silent-word results from dry sensing electrodes built into a worn object (Appendix). The decoder (M06), a 1D SE-ResNet, is standard, and its adaptation to contact quality rests on one illustrated recording (Fig. 8). The evaluation (M12) uses the field's usual design, test trials drawn from the training recordings, which leaves the paper's conclusion of reliable decoding despite contact variation (Sec. IV) untested.

## Against the field, component by component

### M05 Sensors: electrodes built into a headphone earmuff

**Usual approach:** 24 of 28 earlier surface-EMG closed-set word classifiers attach electrodes to the skin with gel, adhesive, tattoo-like patches or grids; 2 press finger-mounted electrodes to the face [[8]](#ref-8) and 2 build electrodes into a worn device (Appendix). The paper puts four dry textile channels into an earmuff.

**State of the art:** across electrode types the best later word result is 97.2% on 30 silent words for three users (2026) [[5]](#ref-5) [later]; the fully dry neckband of 2026 reports 77.5% silent balanced accuracy on eight commands plus rest over three recording days [[9]](#ref-9) [later], a harder protocol than one pooled random split.

AlterEgo reported 92.01% on ten silent digits for ten users with conductive paste; its dry version has no reported results [[6]](#ref-6). The necklace used dry neck electrodes against a wet mastoid reference and classified 11 voiced words [[7]](#ref-7). Dry electrodes appear earlier on adhesive skin patches [[10]](#ref-10), [[11]](#ref-11) (Appendix). The earmuff is thus the first worn object to report silent-word results from dry sensing electrodes (Appendix), for four subjects. Fig. 1 draws reference and ground on the earmuff, but their material is not stated (Sec. II.A.2), so a fully gel-free system is an inference. Five months earlier, QuietSync put dry electrodes on headphones and glasses and, fused with an inertial sensor, recognized 12 silent commands for nine people [[12]](#ref-12) [concurrent]. No accuracy is reported against attached electrodes on the same words. Verdict: ahead (first demonstration).

### M06 Decoder: channel attention for contact quality

**Usual approach:** among 355 closed-vocabulary word classifiers across signals, no model family holds a majority (Appendix). The paper adds squeeze-and-excitation weighting to a 1D ResNet.

**State of the art:** 97.2% on 30 silent words with a deep network on four EMG channels, per-user models (2026) [[5]](#ref-5) [later].

SE favouring well-coupled channels is shown on one recording (Fig. 8), with contact judged from the traces, not measured; the gain over ResNet (Fig. 9) carries error bars of unstated origin on one 80/20 split, and baseline settings are not reported (Sec. III.D.1). Verdict: standard.

### M12 Evaluation: no test after re-donning

**Usual approach:** 15 of 28 earlier classifiers test on trials drawn from the training recordings; one tests after electrode repositioning [[2]](#ref-2) and one under electrode shift [[13]](#ref-13) (Appendix). The paper's random 80/20 split of pooled samples (Sec. III.A) is that usual design.

**State of the art:** across days without test-day calibration, 92.24% on 25 sentence classes from around-ear electrodes, mean of three seeds (2026) [[14]](#ref-14) [later], another task.

The paper concludes that its electrodes and SE weighting ensure reliable decoding despite variations in contact quality (Sec. IV). The journal version measures the signal side of this, SNR falling from 18.9 dB at rest to 12.7 dB with head movement (Sec. II.B.1), but reports no accuracy under movement or after re-donning. The authors themselves state that cross-user generalization and inter-session variability remain to be assessed in a protocol with over 20 participants (Sec. IV). The size of the untested effect is known: 97.3% fell to 76.2% after repositioning, 21.1 points or 21.7% relative [[2]](#ref-2)<!--calc-->. Fig. 5 moves in 5% steps, consistent with about 200 test samples, so the 96% carries a 95% interval of roughly ±2.7 points<!--calc-->, wide enough to hold 97.3%. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent command words | Cued articulation | – | standard |
| M02 Training-only supervision | Word class labels only | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Pooled model, four subjects | Supervised training | – | standard |
| M04 Use-time action | Silent, 3-s window per word | Silent or overt articulation | – | standard |
| M05 Sensors | Dry textile electrodes in an earmuff | Electrodes attached to the skin (24) | – | ahead |
| M06 Processing and decoding | 1D SE-ResNet, 10-way softmax | No majority model family | 97.2%, 30 silent words [[5]](#ref-5) [later] (2026) | standard |
| M07 Lexicon and LM | None (10-class closed set) | Closed set, no language model | – | not applicable |
| M08 Output | One of ten command labels | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Own ten-word set, cued labels | Own corpus, prompt labels | – | standard |
| M12 Evaluation | Random 80/20 split, pooled | Trials from training recordings (15) | – | standard |
| M13 Device and cost | Wi-Fi to an external PC or phone | Host-side decoding | – | not reported |

## Where the claims outrun the evidence

- Superiority over single-channel and non-adaptive baselines (Abstract) rests on one split with unreported baseline settings (Fig. 9, § III.D.1).
- The "best-performing single channel" is chosen without stated selection data (§ III.D.1).
- "Real-time" decoding runs on an external PC or phone, latency is a FLOPs estimate, and no power figure backs "low-power" (§ II.A.2).

## What the field needs next

- M05: the same words recorded with the earmuff and with attached facial electrodes from the same people.
- M12: training on one wearing and testing after re-donning and during head movement, with speakers held out.

## Questions for the authors

- Is "100 times among the 4 subjects" a total per word or a count per subject?
- What material are the reference and ground in Fig. 1, and where do they rest?
- What do the error bars in Fig. 9 represent?
- Algorithm 1 and the loss curves (Fig. 6) use a validation set that Sec. III.A does not define; was it taken from the 80% or the 20% split?

## Appendix: literature search

- Population for M05 and M12 (one population, design labels assigned per study): surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands, silent or voiced, first public before 2024-10-11 (target first public 2025-04-11, arXiv v1; journal version 2025-06). Continuous or syllable-sequence recognizers (doi:10.1109/TNSRE.2023.3266299 among them), EMG-to-speech synthesis, non-EMG sensors, EEG-led hybrids and reviews excluded; versions merged by title; same-group papers counted separately. 28 unique studies: the 23 earlier members of the population built for the topic wearable-integrated-dry-emg-speech-sensing, each checked against its source; three classifiers the target cites (its refs. 8, 18 and 20 [[15]](#ref-15), online 2024-10-01), judged from their abstracts; and two further collection studies, [[16]](#ref-16) (subvocal words, taped electrodes; its 98.6% on 70 words is the highest subject and classifier, not a mean) and [[17]](#ref-17) (facial EMG, Aceh words). Electrodes: attached to the skin 24, finger-mounted 2, built into a worn device 2 (AlterEgo [[6]](#ref-6); necklace [[7]](#ref-7)). Test separation: trials from the training recordings 15, held-out session after repositioning 1, electrode shift and across users 1, not resolved 11. Excluded as [concurrent] or [later]: [[12]](#ref-12) (dry electrodes on headphones and glasses fused with an inertial sensor), [[18]](#ref-18), [[9]](#ref-9), [[5]](#ref-5), [[14]](#ref-14) and three others; the target's refs. 9 and 19 (EMG-to-speech) and its strain-sensor and electrode-only references.
- M05 wearable-integrated-dry-emg-speech-sensing. Inclusion rule: surface-EMG speech or silent-speech decoding studies whose electrodes are dry, textile or printed and mounted on a worn object or garment rather than adhesive gel electrodes placed one by one; tattoo-like or adhesive dry patches count as dry but not as integrated; non-EMG wearables excluded when read; versions count once. Slot-filled 7,329 unique studies; keyword matches 21 unique studies. Usual design at the target's time: attached to the skin, 24 of 28 (confirmed, unique studies). State of the art: [[9]](#ref-9) [later]. Deciding priors read: [[7]](#ref-7), [[6]](#ref-6), [[10]](#ref-10), [[11]](#ref-11), [[8]](#ref-8), [[3]](#ref-3); also read: [[9]](#ref-9), [[18]](#ref-18) [concurrent]. Keyword search of the whole collection for fully dry, gel-free or headphone-mounted EMG wording: 88 studies, none earlier than 2024-10-11 with silent-word results from dry sensing electrodes in a worn object. Known-item recall 0.5 (2 of 4).
- M06 closed-vocabulary-word-classification. Inclusion rule: studies that decode words or utterances from non-acoustic signals by classifying each segment into a closed set of at most a few hundred words or utterances; the design compared is the model family. Slot-filled 7,345 unique studies; keyword matches 360 unique studies; model family among 355 classifiers: other 82, CNN 35 (slot-filled). State of the art for this review's task: [[5]](#ref-5) [later]. Known-item recall 0.5.
- M12 wearable-sensor-word-test-split. Inclusion rule: word or command classification studies with a wearable non-acoustic sensor on the face or neck; the design compared is how test samples are separated from training. Slot-filled 6,960 unique studies; keyword matches 143 unique studies. Usual design at the target's time in the population above: trials from the training recordings, 15 of 28 (confirmed, unique studies). State of the art: [[14]](#ref-14) [later]. Read for this topic: [[2]](#ref-2), [[4]](#ref-4), [[14]](#ref-14). Known-item recall 0.75 (3 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025, 74, 1-10. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Target. First public as arXiv:2504.13921 v1 (2025-04-11); accepted manuscript TIM-25-01227 read. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; best earlier ten-word result and deciding prior for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). Prior; ten mouthed digits, standing comparison. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md)
4. <a id="ref-4"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; best earlier silent EMG word result on a larger vocabulary. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
5. <a id="ref-5"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Later; first public as Research Square preprint (2025-11-07). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
6. <a id="ref-6"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). Prior; worn silent-speech EMG device with conductive paste; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
7. <a id="ref-7"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with a Necklace Form Factor.” *Proc. Interspeech 2024*, 2024, 402-406. doi:[10.21437/Interspeech.2024-1568](https://doi.org/10.21437/Interspeech.2024-1568). arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). Prior; deciding prior for M05. [wiki: isca-wu24k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu24k_interspeech/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md) [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md)
8. <a id="ref-8"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech recognition using EMG; mime speech recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). Prior; finger-mounted electrodes pressed to the face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-using-emg-mime-speech-recognition) [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
9. <a id="ref-9"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). Later; worn-object EMG state of the art for M05. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
10. <a id="ref-10"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). Prior; dry adhesive patch; deciding prior for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice) [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
11. <a id="ref-11"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; tattoo-like facial EMG, 110 silent words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
12. <a id="ref-12"></a>Srivastava, T., Winters, R. M., Gable, T., Wang, Y., LaScala, T., Tashev, I. J. “Whispering Wearables: Multimodal Approach to Silent Speech Recognition with Head-Worn Devices.” *Proc. 26th International Conference on Multimodal Interaction (ICMI 2024)*, 2024, 214-223. doi:[10.1145/3678957.3685720](https://doi.org/10.1145/3678957.3685720). Concurrent; dry electrodes on headphones and glasses with an inertial sensor. [concurrent]
13. <a id="ref-13"></a>Deng, Z., Zhang, X., Chen, X., Chen, X., Chen, X., Yin, E. “Silent Speech Recognition Based on Surface Electromyography Using a Few Electrode Sites Under the Guidance From High-Density Electrode Arrays.” *IEEE Transactions on Instrumentation and Measurement*, 2023, 72, 1-11. doi:[10.1109/TIM.2023.3244849](https://doi.org/10.1109/TIM.2023.3244849). Prior; cited by the target as ref. 8.
14. <a id="ref-14"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). Later; across-day state of the art for M12 on another task. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
15. <a id="ref-15"></a>Dong, P., Tian, S., Chen, S., Li, Y., Li, S., Zheng, M., et al. “Decoding Silent Speech Cues From Muscular Biopotential Signals for Efficient Human-Robot Collaborations.” *Advanced Materials Technologies*, 2025, 10, 2400990. doi:[10.1002/admt.202400990](https://doi.org/10.1002/admt.202400990). Prior; online 2024-10-01; cited by the target as ref. 20. [concurrent]
16. <a id="ref-16"></a>Shafiq, U., Waris, A., Iqbal, J., Gilani, S. O. “A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System.” *IEEE Access*, 2024, 12, 14027-14039. doi:[10.1109/ACCESS.2024.3356597](https://doi.org/10.1109/ACCESS.2024.3356597). Prior; subvocal words, taped electrodes. [wiki: doi-10.1109-access.2024.3356597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2024.3356597/article.md)
17. <a id="ref-17"></a>Putra, D. S., Weru, Y. U. W., Fardiansyah, Fitriady, Fakhruddin, Yahya, Z. “Pattern Recognition of Facial Electromyography (FEMG) Signal for Aceh Language Speech using Naive Bayes and Learning Vector Quantization (LVQ).” *IOP Conference Series: Materials Science and Engineering*, 2021, 1062, 012055. doi:[10.1088/1757-899X/1062/1/012055](https://doi.org/10.1088/1757-899X/1062/1/012055). Prior; attached facial EMG. [wiki: doi-10.1088-1757-899x-1062-1-012055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1757-899x-1062-1-012055/article.md)
18. <a id="ref-18"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025, 1-4. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). Concurrent; fully dry neckband. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)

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
- [`components/M05/wearable-integrated-dry-emg-speech-sensing.csv`](../../components/M05/wearable-integrated-dry-emg-speech-sensing.csv): M05 topic "wearable-integrated-dry-emg-speech-sensing", every candidate paper with its decision (7329 slot-filled, 21 pattern match, usual design in 16, 2 read in full)
- [`components/M06/closed-vocabulary-word-classification.csv`](../../components/M06/closed-vocabulary-word-classification.csv): M06 topic "closed-vocabulary-word-classification", every candidate paper with its decision (7345 slot-filled, 360 pattern match, usual design in 82, 2 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). Below earlier silent EMG results (68% on 8 commands, one volunteer); the first worn EMG band dry throughout with reported results, but accuracy fell to 54% after re-donning.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors](../a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors/) (2025). 95.6% on eight silently mouthed letters had no matched precedent; the fusion-over-PZT and model gains are one to three test trials, and the wearer count is not stated.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
