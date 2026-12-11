# A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband

Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. · 2025 IEEE SENSORS · 2025 · [doi:10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464) · [arXiv:2509.21964](https://arxiv.org/abs/2509.21964)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued vocalized and silent commands | Cued articulation |  | ● Standard (Separate sessions per mode.) |
| M02 Teacher signal | Prompt-derived class labels | Cue labels, no audio or text |  | ● Standard (No audio or text.) |
| M03 Train / calibrate | Per-condition models, one volunteer | Per-user training |  | ● Standard (No cross-session adaptation.) |
| M04 Use-time act | Vocalized or silent, 8 commands | Silent or overt articulation |  | ● Standard (Usual.) |
| M05 Sensing | Fully dry textile neckband, 14 channels | Electrodes attached to the skin | 20 of 24 | ▲ Ahead (First worn object dry throughout with results.) |
| M06 Decoding | Windowed features into a Random Forest | Windowed features into a classifier |  | ● Standard (Default parameters.) |
| M07 Runtime aids | None (8-class closed set) | Closed set, no language model |  | ● Standard (Closed set.) |
| M08 Output | Command label | Class label |  | ● Standard (Usual.) |
| M09 Confirmation | Offline | No confirmation step |  | – Not applicable (Offline.) |
| M10 Correction | Offline | No correction step |  | – Not applicable (Offline.) |
| M11 Eval reference | Prompt-synchronized labels | Prompt labels |  | ● Standard (Prompt script.) |
| M12 Evaluation | Shuffled 5-fold; leave-one-session-out | Test trials from training recordings | 15 of 24 | ● Standard (Repositioning test dates from 2005.) |
| M13 Hardware & limits | 22.2 mW streaming; offline decoding | No system power figure | 22 of 24 | ● Standard (Excludes decoding.) |

</details>

## Verdict

At first release (September 2025) the headline was below the best earlier results: 68% on eight silent commands (chance 12.5%) for one volunteer, sessions shuffled together [[1]](#ref-1), against 92.64% on 110 silent words from dry tattoo-like electrodes [[2]](#ref-2), 92.01% on ten silent digits with the worn AlterEgo [[3]](#ref-3) and 89.04% on five silent commands [[4]](#ref-4); today the same band reaches 77.5% silent balanced accuracy for four subjects [[5]](#ref-5) [concurrent], still below 96% on 10 words from paste-electrode headphones [[6]](#ref-6) [concurrent]. The sensor (M05) is ahead as a first demonstration: dry electrodes on adhesive patches came earlier [[4]](#ref-4), [[2]](#ref-2), but none of 24 earlier surface-EMG word or command classifiers reports results from a worn object dry throughout, reference included (Appendix). The evaluation (M12) is standard: testing after the electrodes were moved dates from 2005 [[7]](#ref-7), and the paper's own 54% silent on a held-out session does not support its robustness claim. The 22.2 mW (M13) is standard: it covers acquisition and streaming, and classification is offline.

## Against the field, component by component

### M05 Sensors: fully dry textile neckband

**Usual approach:** 20 of 24 earlier surface-EMG word or command classifiers attach electrodes to the skin, two of them on dry patches with a dry reference [[4]](#ref-4), [[2]](#ref-2); two press finger-mounted electrodes to the face [[8]](#ref-8); two are worn devices, AlterEgo with conductive paste [[3]](#ref-3) and a dry necklace with a wet mastoid reference [[9]](#ref-9) (Appendix). The paper puts 14 channels and a four-electrode ground, all dry, in a textile band (§ II-A).

**State of the art:** The same band, 77.5% silent balanced accuracy on eight commands plus rest [[5]](#ref-5) [concurrent] (2026). Worn with silver paste: 96% on 10 words [[6]](#ref-6) [concurrent] (2025).

The step beyond the necklace is removing its wet reference (§ I). AlterEgo describes a dry-electrode version of its device but reports every result with paste electrodes [[3]](#ref-3); the authors themselves note that epidermal patches' integration with readout electronics "is still not demonstrated" (§ I). It holds over three re-donned sessions, one volunteer (§ II-C). Verdict: ahead, as the first reported results from a worn object dry throughout (Appendix). Its accuracy cost is unmeasured: 87% vocalized on eight words against the necklace's 92.7% on 11 words [[9]](#ref-9), with vocabulary, speakers and split all different<!--calc-->.

### M12 Evaluation: shuffled sessions versus a held-out session

**Usual approach:** 15 of the same 24 classifiers test on trials from the training recordings; one tests after electrode repositioning [[7]](#ref-7), one holds out speakers, seven do not say (Appendix). The headline 68% follows the majority: all sessions shuffled into 5-fold cross-validation (§ II-E).

**State of the art:** The same band on a held-out session, 59.3% silent for four subjects [[5]](#ref-5) [concurrent] (2026); across days on another task, 92.24% on 25 sentences without calibration, around-ear electrodes [[10]](#ref-10) [later] (2026).

The authors say the shuffled split is "hence accounting for the repositioning of the sensors" (§ II-E); it does not test repositioning, since every test placement also appears in training. They also say the leave-one-session-out drop "highlights the challenges introduced by repositioning the device" (§ III-A): silent 68% to 54%, 21% relative; vocalized 87% to 64%, 26% relative, standard deviation 18 points over three folds<!--calc-->. In 2005, ten digits fell from 97.3% to 76.2% after repositioning, 21.7% relative, and adaptation recovered 87.1% [[7]](#ref-7)<!--calc-->; the paper tries none. Verdict: standard. This undoes the contribution "Demonstration of robustness to real-world variability" (§ I): a relative loss the size of 2005's, with different sensors and words, is the known problem measured again<!--calc-->.

### M13 Device and cost: power figure

**Usual approach:** 22 of the 24 earlier classifiers give no power figure (Appendix); the necklace's recording board is specified at 46 mW, with 13 of 64 channels used and EMG sampled at 1000 Hz [[9]](#ref-9).

**State of the art:** 20.5 mW with on-device inference, same band [[5]](#ref-5) [concurrent] (2026).

The 22.2 mW covers acquisition and streaming (§ IV) at 500 samples per second (§ II-B), so the figures are not matched; classification is offline in scikit-learn (§ II-E), not on the band's GAP9. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued vocalized and silent commands | Cued articulation | – | standard |
| M02 Training-only supervision | Prompt-derived class labels | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Per-condition models, one volunteer | Per-user training | – | standard |
| M04 Use-time action | Vocalized or silent, 8 commands | Silent or overt articulation | – | standard |
| M05 Sensors | Fully dry textile neckband, 14 channels | Electrodes attached to the skin (20) | 77.5% silent, same band, 4 subjects [[5]](#ref-5) [concurrent] (2026) | ahead |
| M06 Processing and decoding | Windowed features into a Random Forest | Windowed features into a classifier | – | standard |
| M07 Lexicon and LM | None (8-class closed set) | Closed set, no language model | – | standard |
| M08 Output | Command label | Class label | – | standard |
| M09 Confirmation | Offline | No confirmation step | – | not applicable |
| M10 Correction | Offline | No correction step | – | not applicable |
| M11 Reference construction | Prompt-synchronized labels | Prompt labels | – | standard |
| M12 Evaluation | Shuffled 5-fold; leave-one-session-out | Test trials from training recordings (15) | 59.3% silent, held-out session, same band [[5]](#ref-5) [concurrent] (2026) | standard |
| M13 Device and cost | 22.2 mW streaming; offline decoding | No system power figure (22) | 20.5 mW with on-device inference [[5]](#ref-5) [concurrent] (2026) | standard |

## Where the claims outrun the evidence

- The conclusion claims feasibility of fully dry SSIs "at ultra-low power consumption" (§ IV), yet no decoder runs on the device.
- Its ref. 8 is cited as "the 89.6% accuracy" of "a non-wearable system" (§ IV); that study reports 89.04% on five silent commands (chance 20%<!--calc-->) from a skin-adhered patch [[4]](#ref-4).

## What the field needs next

- M05: the same band and sessions with and without a wet reference.
- M12: several volunteers re-donning the band on different days, with normalization against a few calibration trials [[7]](#ref-7).
- M13: the classifier on the GAP9, with accuracy, latency and power together.

## Questions for the authors

- What is the accuracy of each held-out session in the leave-one-session-out test, and does the 18-point spread come from the first session?
- Were the trials of one batch kept together in the 5-fold split, or spread over folds?

## Appendix: literature search

- **M05, wearable-integrated-dry-emg-speech-sensing.** Inclusion rule of the topic table: surface-EMG speech or silent-speech decoding with dry, textile or printed electrodes on a worn object or garment; tattoo-like dry patches count as dry but not integrated; wet adhesive arrays and non-EMG wearables excluded; versions once. Counts, all years: slot-filled 7,329 unique studies; pattern match 21 unique studies. Inclusion rule for this review: surface-EMG closed-set classifiers of isolated words, phrases, sentences or commands (silent or voiced), first public before 2025-03 (target first public 2025-09-26; [concurrent] 2025-03 to 2026-03), classified by electrode mounting and by whether every electrode including reference and ground is dry; continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids, non-EMG sensors and reviews excluded; versions once. Population, 24 unique studies (confirmed): 21 members of the population built for the topic table conformal-facial-emg-electrodes-for-silent-speech and its extension to 2025-04, AVE Speech from this topic's candidates, Kapur et al. 2020 [[11]](#ref-11), and AlterEgo [[3]](#ref-3), cited by the target. Attached 20, of which dry throughout on adhesive patches 2; finger-mounted 2; worn 2; worn object dry throughout with reported results 0. Keyword matches across the collection for fully dry or gel-free wording with EMG and speech: 5 studies, none an earlier decoder; dry-electrode wording with EMG and speech: 50 studies, of which 5 are EMG speech decoders, none an earlier worn object dry throughout. Deciding priors read in full: [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2); also read: [[8]](#ref-8), [[6]](#ref-6). Known-item recall: 0.5 for the topic table's seeds; 0.75 for this review's four seeds (the target's cited EMG decoders in the collection).
- **M12, wearable-sensor-word-test-split.** Inclusion rule of the topic table: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; a paper counts under every split it reports. Counts, all years: slot-filled 6,960 unique studies; pattern match 143 unique studies. For this review: the same 24 earlier classifiers (confirmed): test trials from the training recordings 15, held-out session after repositioning 1, held-out speakers 1, not resolved 7; session-independent continuous recognizers (Wand and Schultz 2011 onward) are excluded by the closed-set rule. Deciding prior: [[7]](#ref-7). Standing comparisons: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12); state of the art: [[5]](#ref-5), [[10]](#ref-10). Known-item recall: 0.75 for the topic table's seeds; 1.0 for this review's four seeds.
- **M13, wearable-speech-sensor-on-device-inference.** Inclusion rule of the topic table: non-acoustic silent-speech or speech-recognition wearables whose decoder runs on an embedded processor on or near the body; design compared: whether latency, energy per inference and system power are measured. Counts, all years: slot-filled 6,075 unique studies; pattern match 30 unique studies. For this review: the same 24 earlier classifiers checked for a system power figure in mW: none 22, one figure 1 [[9]](#ref-9), no source text 1. Known-item recall: 1.0 for the topic table's seeds; 0.5 for this review's four seeds.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025, 1-4. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). Target. First public as arXiv:2509.21964 v1 (2025-09-26). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
2. <a id="ref-2"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; best earlier result with adhesive soft electrodes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
3. <a id="ref-3"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). Prior; worn silent-speech EMG device with conductive paste; deciding prior for M05 and standing comparison. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
4. <a id="ref-4"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). Prior; five silent direction commands from an adhesive patch; standing comparison. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice) [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
5. <a id="ref-5"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). Same group and neckband; state of the art for M05, M12 and M13. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
6. <a id="ref-6"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Worn textile EMG with silver-paste electrodes. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
7. <a id="ref-7"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; deciding prior for M12 (electrode repositioning between sessions). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
8. <a id="ref-8"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech recognition using EMG; mime speech recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). Prior; finger-mounted electrodes pressed to the face. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-using-emg-mime-speech-recognition) [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
9. <a id="ref-9"></a>Wu, P., Kaveh, R., Nautiyal, R., Zhang, C., Guo, A., Kachinthaya, A., et al. “Towards EMG-to-Speech with a Necklace Form Factor.” *Proc. Interspeech 2024*, 2024, 402-406. doi:[10.21437/Interspeech.2024-1568](https://doi.org/10.21437/Interspeech.2024-1568). arXiv:[2407.21345](https://arxiv.org/abs/2407.21345). Prior; dry neck electrodes with a wet mastoid reference; deciding prior for M05 and M13. [wiki: isca-wu24k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu24k_interspeech/article.md) [wiki: arxiv-2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.21345/article.md) [wiki: doi-10.48550-arxiv.2407.21345](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.48550-arxiv.2407.21345/article.md)
10. <a id="ref-10"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). Across-day state of the art for M12 on another task. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
11. <a id="ref-11"></a>Kapur, A., Sarawgi, U., Wadkins, E., Wu, M., Hollenstein, N., Maes, P. “Non-Invasive Silent Speech Recognition in Multiple Sclerosis with Dysphonia.” *Proceedings of the Machine Learning for Health NeurIPS Workshop, PMLR 116*, 2020, 25-38. <https://proceedings.mlr.press/v116/kapur20a.html> Prior; silent-sentence classifier with pre-gelled electrodes, member of the M05 population.
12. <a id="ref-12"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; best earlier silent EMG word result (65 mouthed words, nine speakers). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)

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
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)
- [`components/M13/wearable-speech-sensor-on-device-inference.csv`](../../components/M13/wearable-speech-sensor-on-device-inference.csv): M13 topic "wearable-speech-sensor-on-device-inference", every candidate paper with its decision (6075 slot-filled, 30 pattern match, usual design in 24, 5 read in full)


## More reviews in Surface EMG

- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors](../a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors/) (2025). 95.6% on eight silently mouthed letters had no matched precedent; the fusion-over-PZT and model gains are one to three test trials, and the wearer count is not stated.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/) (2025). First multi-voice silent-EMG synthesis trained on text-to-speech targets: .842 similarity to unseen voices vs .809 for the authors' SU-E2S run; intelligibility unchanged (45.8% CER), one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
