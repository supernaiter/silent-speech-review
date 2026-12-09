# Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition

Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., Miyake, Y., Kuribayashi, K., Ota, H. · Advanced Intelligent Systems 8(9), e70440 · 2026 · [doi:10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440) · [arXiv:2608.27048](https://arxiv.org/abs/2608.27048)

## Verdict

At first release (November 2025) the result was level with the best earlier soft electrodes, not ahead: 97.2% on 30 silent words (chance 3.3%) for three users, per-user models on random trial splits (94.3% in that version) [[1]](#ref-1), against 92.64% on 110 silent words (chance 0.9%) with tenfold cross-validation [[2]](#ref-2)<!--calc-->; today a cross-day system reaches 92.24% on 25 sentences on held-out recordings [[3]](#ref-3) [later], a test this paper never runs. The one changed component, the sensor (M05), is standard: electrodes on the fingers pressed to the face only while speaking date to 2003 [[4]](#ref-4). The evaluation (M12) is behind the best comparable work: all accuracies come from trials of the same recordings, while EMG accuracy on ten digits fell from 97.3% to 76.2% once electrodes were repositioned [[5]](#ref-5). That undoes the claim that the network learned to accommodate fingertip placement variability (§ Discussion).

## Against the field, component by component

### M05 Sensors: finger-pressed electrodes

**Usual approach:** 21 of 22 surface-EMG word or command classifiers first public before May 2025 keep electrodes attached or worn for the whole recording; one presses finger-mounted electrodes to the lip, cheek and jaw only during input [[4]](#ref-4) (Appendix), the design this paper rebuilds.

**State of the art:** 92.64% on 110 silent words, tattoo-like facial electrodes, tenfold cross-validation [[2]](#ref-2) (2021); 96% on 10 silent words from dry headphone electrodes [[6]](#ref-6) (2025). Finger-pressed: above 95% on five static Japanese vowels, three users [[4]](#ref-4) (2003).

Manabe et al. captured EMG "by pressing electrodes mounted on subject's fingers to his face" [[4]](#ref-4). The paper cites that work (ref. 56) only for approaches "that do not require continuous facial attachment" and presents user-controlled onset as new (Introduction). Its additions are engineering: liquid-metal interconnects (under ±0.5% resistance change at 10 to 50% strain, Supplementary Fig. 7) and an on-hand amplifier (31.0 to 35.5 dB SNR, one session of one participant, Supplementary Fig. 12). Neither is compared with attached or rigid finger electrodes on accuracy, so the gain over [[4]](#ref-4) is not the sensor's: vocabulary, classifier and protocol all changed. Verdict: standard.

### M12 Evaluation: test separation

**Usual approach:** Of the same 22 classifiers, 14 test on trials from the training recordings, 7 do not say and 1 tests on a session after the electrodes were moved (Appendix); the paper follows the majority.

**State of the art:** 92.24% on 25 sentences (chance 4.00%) on held-out final recordings without calibration, and 98.0% online at least 21 days later, around-ear electrodes [[3]](#ref-3) [later] (2026).

Maier-Hein et al. reached 97.3% on ten digits with unchanged electrode positions, 76.2% after repositioning [[5]](#ref-5): 21.1 points lost from a start equal to this paper's<!--calc-->. A concurrent dry neckband lost 14 points on silent words under leave-one-session-out [[7]](#ref-7) [concurrent]. The split unit is the trial, with no session grouping, and the pooled 92.1% model mixes the same participants (Supplementary Table 3). The authors list placement variability as future work (§ Discussion) yet conclude the network learned to accommodate it, which a split sharing placements between train and test does not test. Verdict: behind the best comparable work, as three earlier EMG recognizers test after re-attachment [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9); random splits stay common (14 of 22, Appendix), so not behind typical practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent words | Cued articulation | – | standard |
| M02 Training-only supervision | Cue labels | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Per-participant; one pooled model | Per-user training | – | standard |
| M04 Use-time action | Silent, fingertips on the face | Silent or overt articulation | – | standard |
| M05 Sensors | Fingertip electrodes pressed during input | Electrodes attached or worn throughout (21) | 92.64% on 110 silent words [[2]](#ref-2) (2021) | standard |
| M06 Processing and decoding | MFCC into a dense network | Windowed features into a classifier | – | standard |
| M07 Lexicon and LM | None (30-class closed set) | Closed set, no language model | – | standard |
| M08 Output | Word label; 4 drone commands | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | standard |
| M10 Correction | None | No correction step | – | standard |
| M11 Reference construction | Prompt labels | Prompt labels | – | standard |
| M12 Evaluation | Random trial split per participant | Test trials from training recordings (14) | 92.24% on 25 sentences, held-out days [[3]](#ref-3) (2026) | behind |
| M13 Device and cost | PC decoding; drone demo unquantified | Off-body decoding, no power figure | – | standard |

## Where the claims outrun the evidence

- Test accuracy above the CV score is read as no overfitting (§ Discussion); with training accuracy 1.000 (Supplementary Fig. 9) and one fixed split, it only shows an easier split.
- The first public version reports 94.3% and a Conformer at 90.6% from a 1,500/300 split of 1,800 samples [[1]](#ref-1); the journal reports 97.5% for S01 on the same split sizes and 91.1% for the Conformer (Supplementary Table 3). With no new data described and no statement that the test split stayed outside the tuner search, the 3.2-point rise<!--calc--> cannot be told apart from selection on it.
- 12 test samples per class is 360<!--calc-->, not the stated N = 300; for S02 and S03 (900 raw trials) a split after augmentation would put jittered copies of test trials in training (§ Methods).
- Noise robustness, privacy and the drone demonstration (§ Results) come with no noise level, trigger test, success rate or latency.

## What the field needs next

- M12: re-press the device between sessions on different days, test on later sessions, and hold out participants, as in [[5]](#ref-5).
- M05: the same sites and words with adhesive and with rigid finger electrodes as in [[4]](#ref-4).
- M13: command success, false-trigger rate and latency over a fixed number of drone commands.

## Questions for the authors

- Was the S02 and S03 split made before augmentation, why is N = 300 rather than 360<!--calc-->, and was the test set outside the tuner search?
- Did the fingers leave the face between trials, and was each participant recorded in one session?
- Are S01's 1,800 samples those of the first public version, and what raised 94.3% to 97.5%?

## Appendix: literature search

- **M05, wearable-integrated-dry-emg-speech-sensing.** Inclusion rule of the topic table: surface-EMG speech or silent-speech decoding with dry, textile or printed electrodes mounted on a worn object or garment; tattoo-like dry patches count as dry but not integrated; wet adhesive arrays and non-EMG wearables excluded; versions once. Ledger counts, all years: slot-filled 7,329 unique studies; pattern match 21 unique studies. Inclusion rule for this review: surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands (silent or voiced), first public before 2025-05 (the target was first public on 2025-11-07 as a preprint; [concurrent] 2025-05 to 2026-05); continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids and reviews excluded; versions once. Population 22 unique studies (pattern match, passages read): electrodes attached or worn for the whole recording 21; finger-mounted electrodes pressed to the face during input 1 [[4]](#ref-4). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6). Known-item recall: 0.5 for the topic table's seeds; 0.33 for this review's three deciding priors (the finger-pressed and tattoo-like designs fall outside the topic pattern, hence the population above).
- **M12, wearable-sensor-word-test-split.** Inclusion rule of the topic table: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; a paper counts under every split it reports. Ledger counts, all years: slot-filled 6,960 unique studies; pattern match 143 unique studies. For this review: the same 22 earlier classifiers as for M05 (pattern match, passages read): test trials drawn from the training recordings 14, held-out recording session 1, not resolved 7. For the held-out-session condition the population is widened to surface-EMG speech recognizers of any output, because the session effect belongs to the electrodes, not the decoder: three earlier recognizers test after electrode re-attachment [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9). Read in full: [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3), [[7]](#ref-7). Known-item recall for this review's four deciding works: 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition.bib](soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Target. Read as arXiv v1 (accepted manuscript); first public as Research Square preprint rs-7777281/v1 (2025-11-07). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
2. <a id="ref-2"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; soft tattoo-like facial EMG, best earlier comparable result for the standing. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
3. <a id="ref-3"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). State of the art for M12 (held-out days without calibration). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
4. <a id="ref-4"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech recognition using EMG; mime speech recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). Prior; deciding prior for M05 (finger-mounted electrodes pressed to the face). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; deciding prior for M12 (electrode repositioning between sessions). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Prior; worn-object dry textile electrodes for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
7. <a id="ref-7"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). Concurrent; shuffled versus leave-one-session-out accuracy for M12. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
8. <a id="ref-8"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). Prior; session-independent EMG recognizer for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
9. <a id="ref-9"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). Prior; session-independent EMG recognizer for M12. [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
