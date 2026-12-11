# Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition

Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., Miyake, Y., Kuribayashi, K., Ota, H. · Advanced Intelligent Systems 8(9), e70440 · 2026 · [doi:10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440) · [arXiv:2608.27048](https://arxiv.org/abs/2608.27048)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent words | Cued articulation |  | ● Standard (Same as the usual approach.) |
| M02 Teacher signal | Cue labels | Cue labels, no audio or text |  | ● Standard (No audio or text supervision.) |
| M03 Train / calibrate | Per-participant; one pooled model | Per-user training |  | ● Standard (Calibration advised, protocol not given.) |
| M04 Use-time act | Silent, fingertips on the face | Silent or overt articulation |  | ● Standard (Fingertips pressed only during input.) |
| M05 Sensing | Fingertip electrodes pressed during input | Electrodes attached or worn throughout | 21 of 23 | ● Standard (Finger-pressed design shown in 2003 and 2004; soft package untested against it.) |
| M06 Decoding | MFCC into a dense network | Windowed features into a classifier |  | ● Standard (Conformer comparison not tuning-matched.) |
| M07 Runtime aids | None (30-class closed set) | Closed set, no language model |  | ● Standard (Closed vocabulary.) |
| M08 Output | Word label; 4 drone commands | Class label |  | ● Standard (Same as the usual approach.) |
| M09 Confirmation | None | No confirmation step |  | ● Standard (No confirmation before drone commands.) |
| M10 Correction | None | No correction step |  | ● Standard (No undo for a wrong command.) |
| M11 Eval reference | Prompt labels | Prompt labels |  | ● Standard (Full 30-word list not given.) |
| M12 Evaluation | Random trial split per participant | Test trials from training recordings | 14 of 23 | ▼ Behind (Behind the best comparable work (held-out sessions).) |
| M13 Hardware & limits | PC decoding; drone demo unquantified | Off-body decoding, no power figure |  | ● Standard (Drone demo unquantified.) |

</details>

## Verdict

At first release (November 2025) the result was below the best earlier one: 94.3% on 30 silent words from one random split, participant count not stated [[1]](#ref-1), against 95.13% on 65 mouthed words for nine speakers with per-speaker models [[2]](#ref-2); the 2026 version's 97.2% for three users is level with that at under half the vocabulary<!--calc-->, and no concurrent or later EMG word classifier in the collection reports more (Appendix). The one changed component, the sensor (M05), is standard: electrodes on the fingers pressed to the face only while speaking date to 2003 [[3]](#ref-3), [[4]](#ref-4). The evaluation (M12) is behind the best comparable work: every accuracy comes from trials of the same recordings, while EMG accuracy on ten digits fell from 97.3% to 76.2% once electrodes were repositioned [[5]](#ref-5). The claim that the network learned to accommodate placement variability is therefore untested (§ Discussion).

## Against the field, component by component

### M05 Sensors: finger-pressed electrodes

**Usual approach:** 21 of 23 surface-EMG word or command classifiers first public before May 2025 keep electrodes attached or worn for the whole recording; two, both from one group, press finger-mounted electrodes to the face only during input [[4]](#ref-4), [[6]](#ref-6) (Appendix).

**State of the art:** Among soft electrodes, 92.64% on 110 silent words from tattoo-like facial electrodes with tenfold cross-validation [[7]](#ref-7) (2021). Finger-pressed: above 95% on five static vowels [[4]](#ref-4) (2003) and 64% on ten Japanese digits [[6]](#ref-6) (2004), as reported in [[5]](#ref-5). No later EMG sensor is comparable; the best later textile, 98.7% on five phrases, senses radio-frequency phase [[8]](#ref-8) [later] (2026).

The paper cites the CHI 2003 report of this design (ref. 56) only for approaches "that do not require continuous facial attachment" and presents user-controlled onset as new (Introduction). Its liquid-metal package and on-hand amplifier (Supplementary Fig. 12) are not compared with attached or rigid finger electrodes, and vocabulary, classifier and protocol all differ from [[6]](#ref-6), so no matched condition credits the sensor. Verdict: standard.

### M12 Evaluation: test separation

**Usual approach:** Of the same 23 classifiers, 14 test on trials from the training recordings, 8 do not say and 1 tests on a session after the electrodes were moved (Appendix); the paper follows the majority.

**State of the art:** 92.24% on 25 sentences (chance 4.00%) on held-out final recordings without calibration, and 98.0% online at least 21 days later, from around-ear mixed electrophysiology [[9]](#ref-9) [later] (2026).

Maier-Hein et al. report 97.3% within session on ten digits with seven channels, 76.2% after repositioning and 87.1% with adaptation [[5]](#ref-5): a loss of 21.1 points, 21.7% relative, from a similar starting accuracy on a smaller vocabulary<!--calc-->. A concurrent dry neckband lost 14 points on silent words across sessions [[10]](#ref-10) [concurrent]. The split unit is the trial, recorded in cycles of "1 s of rest followed by 1 s of silent speech" (§ Results), and nothing groups the split by press or session (Supplementary Table 3). The authors list placement variability as future work, yet state: "Because the training data were collected under these natural, non-standardized contact conditions, the DNN implicitly learned to accommodate variability associated with fingertip-based electrode placement." (§ Discussion). No test uses placements absent from training, so the claim is untested. Verdict: behind the best comparable work, a line continued in [[11]](#ref-11), [[12]](#ref-12); random splits are typical (14 of 23).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent words | Cued articulation | – | standard |
| M02 Training-only supervision | Cue labels | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Per-participant; one pooled model | Per-user training | – | standard |
| M04 Use-time action | Silent, fingertips on the face | Silent or overt articulation | – | standard |
| M05 Sensors | Fingertip electrodes pressed during input | Electrodes attached or worn throughout (21) | 92.64% on 110 silent words, soft electrodes [[7]](#ref-7) (2021) | standard |
| M06 Processing and decoding | MFCC into a dense network | Windowed features into a classifier | – | standard |
| M07 Lexicon and LM | None (30-class closed set) | Closed set, no language model | – | standard |
| M08 Output | Word label; 4 drone commands | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | standard |
| M10 Correction | None | No correction step | – | standard |
| M11 Reference construction | Prompt labels | Prompt labels | – | standard |
| M12 Evaluation | Random trial split per participant | Test trials from training recordings (14) | 92.24% on 25 sentences, held-out days [[9]](#ref-9) (2026) | behind |
| M13 Device and cost | PC decoding; drone demo unquantified | Off-body decoding, no power figure | – | standard |

## Where the claims outrun the evidence

- Test accuracy above the CV score, with training accuracy 1.000 (Supplementary Fig. 9), shows an easier split, not absent overfitting (§ Discussion).
- The first version reports 94.3% and a Conformer at 90.6% from a 1,500/300 split of 1,800 samples [[1]](#ref-1); the journal reports 97.5% for S01 on the same split sizes (Supplementary Table 3) and 91.1% for the Conformer (Supplementary Fig. 14). No new data are described and the tuner search is not stated to exclude the test split, so the 3.2-point rise<!--calc--> may reflect selection on it.
- The authors state that test sets were unaugmented (§ Methods), but 12 test trials per class is 360<!--calc-->, not the stated N = 300, and for S02 and S03 a 20% split of 900 raw trials gives 6 per class<!--calc-->, so the split cannot be reconstructed.
- Noise robustness, privacy and the drone demonstration (§ Results) come with no noise level, trigger test, success rate or latency.

## What the field needs next

- M12: re-press the device between sessions on different days, test on later sessions, and hold out participants, as in [[5]](#ref-5).
- M05: the same sites and words with adhesive and rigid finger electrodes.
- M13: command success, false-trigger rate and latency over a fixed number of drone commands.

## Questions for the authors

- How were S02 and S03 split, why is N = 300 rather than 360<!--calc-->, and was the test set outside the tuner search?
- Did the fingers leave the face between trials, and was each participant recorded in one session?
- Are S01's 1,800 samples those of the first version, and what raised 94.3% to 97.5%?

## Appendix: literature search

- **M05, wearable-integrated-dry-emg-speech-sensing.** Inclusion rule of the topic table: surface-EMG speech or silent-speech decoding with dry, textile or printed electrodes mounted on a worn object or garment; tattoo-like dry patches count as dry but not integrated; wet adhesive arrays and non-EMG wearables excluded; versions once. Ledger counts, all years: slot-filled 7,329 unique studies; pattern match 21 unique studies. Inclusion rule for this review: surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands (silent or voiced), first public before 2025-05 (target first public 2025-11-07; [concurrent] 2025-05 to 2026-05); continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids and reviews excluded; versions once (the CHI and Eurospeech 2003 reports count as one study). Population, 23 unique studies (confirmed): the 16 members of the topic table conformal-facial-emg-electrodes-for-silent-speech (cutoff 2021-02), six classifiers from 2021-02 to 2025-04 checked against their source texts, and Manabe and Zhang 2004 [[6]](#ref-6), which has no source text in the collection and is counted from [[5]](#ref-5). Electrodes attached or worn for the whole recording 21; finger-mounted and pressed during input 2. Read in full: [[4]](#ref-4), [[7]](#ref-7), [[13]](#ref-13). Known-item recall: 0.5 for the topic table's seeds; 0.33 for this review's three deciding priors.
- **M12, wearable-sensor-word-test-split.** Inclusion rule of the topic table: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; a paper counts under every split it reports. Ledger counts, all years: slot-filled 6,960 unique studies; pattern match 143 unique studies. For this review: the same 23 earlier classifiers as for M05 (confirmed): test trials drawn from the training recordings 14, held-out recording session 1, not resolved 8. Deciding prior for the held-out-session condition: [[5]](#ref-5); cited examples of the same line: [[11]](#ref-11), [[12]](#ref-12). Standing comparison: [[2]](#ref-2). Read in full: [[5]](#ref-5), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10). Known-item recall: 0.75. Concurrent and later EMG word classifiers in the collection: five, the highest at 95.3% (EEG and EMG, held-out sessions).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Target. First public as Research Square preprint rs-7777281/v1 (2025-11-07); arXiv:2608.27048 (2026-08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
2. <a id="ref-2"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; best earlier comparable result for the standing (65 mouthed words, nine speakers). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
3. <a id="ref-3"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Unvoiced speech recognition using EMG - mime speech recognition.” *CHI '03 Extended Abstracts on Human Factors in Computing Systems*, 2003, 794-795. doi:[10.1145/765891.765996](https://doi.org/10.1145/765891.765996). Prior; the target cites it as ref. 56. Finger-ring electrodes pressed to the face, as reported by Maier-Hein et al. 2005.
4. <a id="ref-4"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech recognition using EMG; mime speech recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). Prior; deciding prior for M05 (finger-mounted electrodes pressed to the face). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
5. <a id="ref-5"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; deciding prior for M12 (electrode repositioning between sessions). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
6. <a id="ref-6"></a>Manabe, H., Zhang, Z. “Multi-stream HMM for EMG-based speech recognition.” *Proc. 26th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2004. doi:[10.1109/IEMBS.2004.1404221](https://doi.org/10.1109/IEMBS.2004.1404221). Prior; same group, finger-ring electrodes, ten Japanese digits (64%), as reported by Maier-Hein et al. 2005.
7. <a id="ref-7"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). Prior; soft tattoo-like facial EMG, best earlier result among soft electrodes (M05 state of the art). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
8. <a id="ref-8"></a>Lin, Y., Yu, S., Liu, L., Wang, H., Wang, Y., Jiang, M., et al. “An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech communication.” *Nature Communications*, 2026. doi:[10.1038/s41467-026-74035-7](https://doi.org/10.1038/s41467-026-74035-7). Later; best later textile silent-speech sensor (radio-frequency phase, not EMG) for M05. [later] [wiki: pmc-13396449-insensortextile](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13396449-insensortextile/article.md) [wiki: pmc-13396449-etextile](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13396449-etextile/article.md)
9. <a id="ref-9"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). State of the art for M12 (held-out days without calibration). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
10. <a id="ref-10"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). Concurrent; shuffled versus leave-one-session-out accuracy for M12. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
11. <a id="ref-11"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). Prior; session-independent EMG recognizer, cited example for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
12. <a id="ref-12"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). Prior; session-independent EMG recognizer, cited example for M12. [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
13. <a id="ref-13"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Prior; worn-object dry textile electrodes for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)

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

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors](../a-silent-speech-interface-with-machine-learning-recognition-model-using-microneedle-array-electrodes/) (2026). 8.5% word error on 1,396 silent words is a validation figure on words seen in training, with no matched precedent; the needle electrodes are new to speech but untested against wet electrodes.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
