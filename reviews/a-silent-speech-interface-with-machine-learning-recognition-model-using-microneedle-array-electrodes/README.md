# A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors

Lin, Lee, Tsai, Chen, Zhang, Kuo, Yang. Sensors and Actuators Reports 11:100407, 2026 (online 2025). [doi:10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent articulation of 1,396 prompted words | Prompted words or sentences |  | ● Standard (Word list drawn from earlier EMG datasets.) |
| M02 Teacher signal | Character labels | Text labels |  | ● Standard (No audio or articulatory targets.) |
| M03 Train / calibrate | Five subjects pooled, random split | Per-user or pooled training |  | ● Standard (Cross-subject test only as leave-one-subject-out (24.4% WER).) |
| M04 Use-time act | Silent articulation | Silent articulation |  | ● Standard (Instruction worded as imagined speaking.) |
| M05 Sensing | Five microneedle EMG electrodes plus a strain channel | Non-penetrating electrodes in all prior decoders | 11 of 11 | ▲ Ahead (Authors claim first microneedle use in a silent speech interface; none of 11 prior decoders contradicts it; recognition benefit untested; strain fusion has a prior.) |
| M06 Decoding | CNN, transformer encoder, CTC | Convolution plus transformer [@gaddy2021improved] |  | ● Standard (Same architecture family as earlier EMG decoders.) |
| M07 Runtime aids | Not stated | Closed vocabulary or language model |  | ✕ Not reported (No lexicon or language model stated for the CTC output.) |
| M08 Output | Character sequence | Text |  | ● Standard (Scored as WER on single words.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word labels | Prompt labels |  | ● Standard (Prompt taken as ground truth.) |
| M12 Evaluation | Validation WER read during training | Held-out test score |  | ✕ Not reported (No test-split WER; the 8.5% headline is a validation value on words and speakers seen in training; 24.4% with one subject held out.) |
| M13 Hardware & limits | Head band, OpenBCI Cyton, motion test | Lab bench device |  | ● Standard (Motion test on 16 words, one user.) |

</details>

## Verdict

At publication the headline, 8.5% WER on 1,396 silently articulated words from five pooled subjects [[1]](#ref-1), had no matched comparison, and the nearest reference is still 8.9% WER on a 2,200-word vocabulary of mouthed phrases [[2]](#ref-2): Meltzner tests on words unseen in training, while every word in the target's validation set also occurs in its training set<!--calc-->. The electrodes (M05) are ahead by design: none of the 11 earlier speech decoders in the Appendix records EMG through skin-penetrating needles, but the paper never compares recognition against wet electrodes. The strain channel is standard, because a fused EMG and jaw-side piezoelectric recognizer for silent speech was already reported [[3]](#ref-3). The strain gain, 12.9% to 8.5% WER, comes from a sensor on the arm that presses the electrodes to the face, so electrode contact force is not separated from jaw motion. No score on the 20% test split is reported; the 8.5% headline is a validation value, and the only held-out figure is 24.4% WER with one subject left out (M12).

## Against the field, component by component

### M05 Sensors: microneedle EMG electrodes and a strain channel

**Usual approach:** All 11 earlier speech decoders in the Appendix record through non-penetrating contacts, from dry sensors on face and neck [[2]](#ref-2) to tattoo-like patches [[4]](#ref-4), [[5]](#ref-5); intracortical microneedles exist [[6]](#ref-6), but in cortex, not skin. Of the two earlier silent recognizers that record EMG with a mechanical channel, one fuses it into the classifier [[3]](#ref-3) and one uses an IMU only to detect speech onset [[7]](#ref-7); the target also cites an EMG plus mechanical sensor system on 71 words whose speaking mode its table does not state [[8]](#ref-8).

**State of the art:** With non-penetrating face and neck sensors, the largest-vocabulary result is 8.9% WER on 2,200 words of mouthed phrases (2018) [[2]](#ref-2). For fusion, a chin EMG plus piezoelectric sensor reaches 95.63% on eight silently spoken letters, against 88.13% for raw EMG alone with the same network (2025) [[3]](#ref-3).

The authors claim the first use of microneedle electrodes in a silent speech interface (Highlights), and none of the 11 earlier speech decoders in the Appendix contradicts it. Against wet Ag/AgCl electrodes, though, the paper compares RMS amplitude alone, from one participant silently saying six Mandarin numbers 20 times (Sec. 3.1, Table 1): 0.04005 against 0.00716 for the first number, about 5.6 times higher<!--calc-->. Amplitude is not signal-to-noise ratio, and no impedance or recognition accuracy is given per electrode type. The paper calls the needles painless from their 40 µm height (Sec. 2.2, 3.1) without a skin or comfort assessment, and [concurrent] work rejects microneedle electrodes as invasive for repeated daily use [[9]](#ref-9). Verdict: ahead by design, with the recognition benefit untested.

The authors call the strain channel's mandible account a conjecture (Sec. 3.2); the paper itself says the sensor "estimates the average force of the extension arm exerted on target regions around the face" (Sec. 2.1): contact force on the electrodes is the confound left open, and no strain-only result is given.

### M12 Evaluation: the headline is a validation value

**Usual approach:** Large-vocabulary silent EMG recognizers report WER on material held out from training, per subject; Meltzner gives 8.9% mean and 1.4% for the best subject on phrases with unseen words [[2]](#ref-2).

**State of the art:** That 2018 figure for closed large-vocabulary mouthed speech; open-vocabulary silent EMG sentences from one speaker reach 12.2% WER [[10]](#ref-10), a different task.

The paper's headline, "a solid word error rate (WER) (8.5%) for a dataset of 1,396 words" (Abstract), is "the validation word error rate" read during training (Sec. 3.2, Fig. 5), although the data were split 7:1:2 into training, validation and test sets; whether it is the final or the best epoch is not stated, and no test-split WER appears. The split is random over five pooled subjects with five sets per word (Sec. 3.2), so the task is classification of words and speakers seen in training. With one subject held out, WER is 24.4% (Table 2), as the authors report.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation of 1,396 prompted words | Prompted words or sentences | – | standard |
| M02 Training-only supervision | Character labels | Text labels | – | standard |
| M03 Training and adaptation | Five subjects pooled, random split | Per-user or pooled training | – | standard |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | Five microneedle EMG electrodes plus a strain channel | Non-penetrating electrodes in all prior decoders (11) | – | ahead |
| M06 Processing and decoding | CNN, transformer encoder, CTC | Convolution plus transformer [[11]](#ref-11) | – | standard |
| M07 Lexicon and LM | Not stated | Closed vocabulary or language model | – | not reported |
| M08 Output | Character sequence | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompt labels | – | standard |
| M12 Evaluation | Validation WER read during training | Held-out test score | 8.9% WER, 2,200 words, unseen words [[2]](#ref-2) | not reported |
| M13 Device and cost | Head band, OpenBCI Cyton, motion test | Lab bench device | – | standard |

## Where the claims outrun the evidence

- **Robustness to motion.** Head shaking gives 93.1% and elbow waving 95% (one user, 16 words, ten repetitions each, Fig. 9) against 95.3% at rest from a separate test (Fig. 7(a)); the larger gap is about four of 160 trials<!--calc-->.
- **Silent or imagined.** Subjects "were trained to imagine speaking the words" (Sec. 3.2), yet the device records articulator EMG.

## What the field needs next

- M05: recognition accuracy with microneedle and wet electrodes on the same users, words and sessions, with impedance, noise floor and skin assessment after repeated wear.
- M05: a strain-only decoder and a control that fixes electrode contact force, to separate jaw motion from electrode pressure.
- M12: test-set WER on held-out sessions and speakers, with repeated training runs for the 5- and 6-channel models.

## Questions for the authors

- What is the WER on the 20% test set for both channel configurations, and is the 8.5% the final-epoch or the minimum validation WER?
- Is the CTC output restricted to the 1,396 words or to any lexicon or language model?
- Are repetitions of the same word by the same subject split across training and test?

## Appendix: literature search

- **M05, microneedle-emg-electrodes-for-speech-decoding.** Inclusion rule: speech decoders whose source text mentions microneedles, plus the surface-EMG speech decoders the target cites, classified by whether EMG is recorded through skin-penetrating needles; intracortical needles, mention-only works, reviews and probes excluded; versions once. Counts: slot-filled 7,329 unique studies scanned; pattern match 3 unique studies in the slot entries plus 46 further source-text folders. Filtered population: 11 prior decoders, 1 [concurrent], none prior with skin-penetrating EMG (confirmed, unique studies); the absence rests on the microneedle keyword search over every source text in the collection. Recall sample of 30 source-text hits: no same design. Known-item recall 1.0 (2 of 2). Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).
- **M05, emg-with-mechanical-sensor-fusion-for-silent-speech.** Inclusion rule: silent-speech recognizers recording surface EMG plus strain, pressure, piezoelectric or inertial signals, classified by whether the mechanical channel enters the recognizer; single-modality wearables, reviews and datasets excluded; target-cited works included. Counts: pattern match 22 unique studies in the slot entries; filtered population 2 prior silent recognizers, 1 fusing the mechanical channel (confirmed); 1 target-cited system left unclassified, speaking mode not stated [[8]](#ref-8). Known-item recall 0.5 (1 of 2). Read: [[3]](#ref-3), [[7]](#ref-7).
- **M12.** Comparators read: [[2]](#ref-2), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lin, S., Lee, J., Tsai, H., Chen, Y., Zhang, M., Kuo, W., et al. “A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors.” *Sensors and Actuators Reports*, 2026, 11, 100407. doi:[10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407). [wiki: doi-10.1016-j.snr.2025.100407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.snr.2025.100407/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
3. <a id="ref-3"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
4. <a id="ref-4"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice) [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
5. <a id="ref-5"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
6. <a id="ref-6"></a>Ibayashi, K., Kunii, N., Matsuo, T., Ishishita, Y., Shimada, S., Kawai, K., et al. “Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex.” *Frontiers in Neuroscience*, 2018, 12, 221. doi:[10.3389/fnins.2018.00221](https://doi.org/10.3389/fnins.2018.00221). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human) [wiki: doi-10.3389-fnins.2018.00221](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00221/article.md) [wiki: pmc-5895763-hybridsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridsig/article.md) [wiki: pmc-5895763-hybridvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridvsmc/article.md)
7. <a id="ref-7"></a>Shafiq, U., Waris, A., Iqbal, J., Gilani, S. O. “A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System.” *IEEE Access*, 2024, 12, 14027-14039. doi:[10.1109/ACCESS.2024.3356597](https://doi.org/10.1109/ACCESS.2024.3356597). [wiki: doi-10.1109-access.2024.3356597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2024.3356597/article.md)
8. <a id="ref-8"></a>Tian, H., Li, X., Wei, Y., Ji, S., Yang, Q., Gou, G., et al. “Bioinspired dual-channel speech recognition using graphene-based electromyographic and mechanical sensors.” *Cell Reports Physical Science*, 2022, 3(10), 101075. doi:[10.1016/j.xcrp.2022.101075](https://doi.org/10.1016/j.xcrp.2022.101075).
9. <a id="ref-9"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active EMG Interface for Machine Learning-Enabled Silent Speech Recognition.” *Research Square preprint*, 2025. doi:[10.21203/rs.3.rs-7777281/v1](https://doi.org/10.21203/rs.3.rs-7777281/v1). [concurrent] [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md)
10. <a id="ref-10"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
11. <a id="ref-11"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *ACL-IJCNLP 2021 (Volume 2: Short Papers)*, 2021, 175-181. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)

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
- [`components/M05/emg-with-mechanical-sensor-fusion-for-silent-speech.csv`](../../components/M05/emg-with-mechanical-sensor-fusion-for-silent-speech.csv): M05 topic "emg-with-mechanical-sensor-fusion-for-silent-speech", every candidate paper with its decision (7329 slot-filled, 22 pattern match, usual design in 2, 2 read in full)
- [`components/M05/microneedle-emg-electrodes-for-speech-decoding.csv`](../../components/M05/microneedle-emg-electrodes-for-speech-decoding.csv): M05 topic "microneedle-emg-electrodes-for-speech-decoding", every candidate paper with its decision (7329 slot-filled, 3 pattern match, usual design in 11, 3 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.
- [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/) (2026). Speech synthesis from fused sEMG and lip video is without precedent (sensing, ahead); span masking adds a non-significant clean gain; seen speakers only (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
