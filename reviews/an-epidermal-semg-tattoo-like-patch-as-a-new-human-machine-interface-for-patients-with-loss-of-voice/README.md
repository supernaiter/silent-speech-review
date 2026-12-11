# An epidermal sEMG tattoo-like patch as a new human–machine interface for patients with loss of voice

Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., Chen, T., Zhang, H., Sun, L., Lee, C. · Microsystems & Nanoengineering 6:16 · 2020 · [doi:10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 30 cued silent repetitions per instruction | Per-user cued repetitions |  | ● Standard (Prompted trials.) |
| M02 Teacher signal | Instruction labels only | Class labels |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Per-tester LDA | Per-user training |  | ● Standard (Features picked on evaluation accuracy.) |
| M04 Use-time act | Silent articulation of 11 instructions | Silent or overt |  | ● Standard (EMG silent-speech norm.) |
| M05 Sensing | Epidermal patch under 10 μm, 3 channels | Conventional electrodes | 12 of 12 | ● Standard (Same-group patch, 2019 [@dong2019superflexible].) |
| M06 Decoding | Wavelet denoising, wavelet and AR features, LDA | Handcrafted features and a classifier |  | ● Standard (Wavelet features as in [@raugas2010multi].) |
| M07 Runtime aids | None (closed 5- or 6-class decision) | Lexicon or LM |  | ● Standard (No use-time language aid.) |
| M08 Output | Car control, speaker playback, avatar | Word label |  | ● Standard (Single-channel matrices 77.6% and 83.6%.) |
| M09 Confirmation | No confirmation step | Mostly absent |  | ● Standard (Live demonstrations only.) |
| M10 Correction | No correction step | Mostly absent |  | ● Standard (No re-entry.) |
| M11 Eval reference | Prompted instruction labels | Prompt labels |  | ● Standard (Segmentation not described.) |
| M12 Evaluation | One described tester; tenfold CV | Two or more speakers tested | 11 of 12 | ▼ Behind (HMI channel chosen on one tester; typical of the field.) |
| M13 Hardware & limits | Patch on one tester; no wear or patient test | Mostly not tested |  | ● Standard (Patient use framed as future.) |

</details>

## Verdict

At publication the paper's 89.04% on five action and 92.33% on six emotion instructions, from a single described tester and three channels [[1]](#ref-1), sat below the best earlier result on the same task, 95.5% with three channels on ten non-audible digits over three speakers, within session, thirty training exemplars per word [[2]](#ref-2): same channel count and training amount, more classes, so the paper's easier task does not explain the gap. Today soft EMG electrodes reach 97.2% on 30 silent words over three subjects [[3]](#ref-3). The sensor (M05) is standard: none of the 12 earlier closed-set sEMG classifiers from other groups in the population uses a conformal skin patch (Appendix), but the group's own 2019 conference paper had already recognized words from an epidermal jaw patch [[4]](#ref-4), and no electrode comparison on recognition is made. The evaluation (M12) is behind typical practice: 11 of 12 earlier classifiers test two or more speakers (Appendix), and here the interface's control channel is chosen on one tester. The strongest overreach is the claim to measure sEMG "from a patient who has lost his/her voice" (Introduction): no such person is tested, although laryngectomy users were recorded with sEMG in 2017 [[5]](#ref-5).

## Against the field, component by component

### M05 Sensors: epidermal patch, three channels

**Usual approach:** all 12 earlier closed-set sEMG speech classifiers in the population use conventional or worn-device electrodes (Appendix), usually more channels: eleven bar sensors [[6]](#ref-6), 7 in a worn device [[7]](#ref-7). The paper uses a patch under 10 μm thick with three channels.

**State of the art:** 97.2% on 30 silent words across three subjects with soft EMG electrodes [[3]](#ref-3) (2026, [later]); in headphones, 96% on ten words with textile EMG, four subjects pooled [[8]](#ref-8) (2025, [later]); for a skin patch, the same group's tattoo-like electrodes reach 92.64% on 110 words under tenfold cross-validation [[9]](#ref-9) (2021, [later]).

The claim that facial and jaw sEMG is "very difficult to acquire" with traditional electrodes (Introduction) does not survive the field: conventional sensors reached 95.13% on 65 subvocal words over nine speakers [[10]](#ref-10). No impedance, SNR or accuracy comparison with gel electrodes on the same tester is reported (Results and discussion), so any recognition gain from the patch is unmeasured. The authors concede that more channels cost comfort; the best single channel gives 80.9% against 89.6% for three on the action set (Fig. 6a), close to the 81.2% and 95.5% of conventional electrodes on ten digits [[2]](#ref-2). Verdict standard: the same group's MEMS 2019 abstract already reports an epidermal sEMG jaw patch with four-layer wavelet decomposition and about 71.7% on three words [[4]](#ref-4); against other groups the construction is new but lacks an electrode control.

### M12 Evaluation: one tester, channel chosen on that tester

**Usual approach:** 11 of 12 earlier classifiers test two or more speakers, each trained and tested on their own recordings (Appendix); Maier-Hein et al. tested three speakers [[2]](#ref-2), AlterEgo 10 [[7]](#ref-7). This paper describes "the tester" throughout and reports no participant count; tenfold cross-validation, no session split.

**State of the art:** – (2026): no later closed-set sEMG study in the population reports per-speaker channel rankings for a single-channel interface (Appendix).

The single tester undoes a named conclusion: the HMI uses only the ABD channel for actions and the ZYG channel for emotions, chosen from a channel ranking the authors themselves attribute to "the individual differences in terms of the muscle group and the pronunciation habit of the tester" (Results and discussion). With one tester, that choice and its accuracies are not general properties of the patch (Results and discussion). Session dependence is a second confound: on 65 silent words, accuracy fell from 80.77% to 38.85% on a held-out session [[10]](#ref-10); no session split is reported here (Results and discussion). Behind, against typical practice; best comparable work read: Maier-Hein et al. [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 30 cued silent repetitions per instruction | Per-user cued repetitions | – | standard |
| M02 Training-only supervision | Instruction labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-tester LDA | Per-user training | – | standard |
| M04 Use-time action | Silent articulation of 11 instructions | Silent or overt | – | standard |
| M05 Sensors | Epidermal patch under 10 μm, 3 channels | Conventional electrodes (12) | 97.2%, 30 words, 3 users [[3]](#ref-3) (2026) | standard |
| M06 Processing and decoding | Wavelet denoising, wavelet and AR features, LDA | Handcrafted features and a classifier | – | standard |
| M07 Lexicon and LM | None (closed 5- or 6-class decision) | Lexicon or LM | – | standard |
| M08 Output | Car control, speaker playback, avatar | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | standard |
| M10 Correction | No correction step | Mostly absent | – | standard |
| M11 Reference construction | Prompted instruction labels | Prompt labels | – | standard |
| M12 Evaluation | One described tester; tenfold CV | Two or more speakers tested (11) | – | behind |
| M13 Device and cost | Patch on one tester; no wear or patient test | Mostly not tested | – | standard |

## Where the claims outrun the evidence

- The Abstract gives 89.04% and 92.33%, the Results 89.6 ± 0.6% and 92.7 ± 0.5% for the combined channels (Fig. 6); what the ± spans is not stated.
- The single-channel confusion matrices used for the interface report 77.6% (actions) and 83.6% (emotions) (Fig. 7a; Fig. 8a), and whether they were scored online is not stated; Front is scored "100% for 50 trials", which does not match the 30 trials per label in the dataset.
- The Conclusion frames patient help as future potential, but the title and Introduction present the patch as measuring patients; mouthed-word accuracy was "much lower" in disordered speakers [[11]](#ref-11).
- Chance is 20% for five classes and 16.7% for six<!--calc-->; neither chance nor a simple baseline is reported (Fig. 6; Fig. 7; Fig. 8).
- Denoising and features are chosen on evaluation accuracy (Fig. 5) with no separate selection set.

## What the field needs next

- M05: the patch against gel electrodes on the same users, words and days, reporting impedance, SNR and accuracy.
- M12: several laryngectomy users with a held-out session, against a healthy group at matched class count.

## Questions for the authors

- How many testers were recorded (the Results once write "testers"), and did any have voice loss?
- Were the 30 trials per instruction from one session, and where do the 50 trials in Fig. 7a come from?
- How does this patch differ from the one in the 2019 MEMS paper?

## Appendix: literature search

Dated population (one setting across slots): surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands, first public before 2019-09 (target first public 2020-03-09; [concurrent] 2019-09 to 2020-09; [later] after 2020-09). Eleven members come from the population of the M05 topic table below; one member is added from outside it, AlterEgo [[7]](#ref-7); 12 unique prior studies after merging versions. Excluded: continuous recognizers (including [[5]](#ref-5), named separately as the laryngectomy precedent), EMG-to-speech synthesis, non-decoders, reviews; [concurrent] 2 (2020-01, 2020-07) and [later] work. Cited by the target, not counted: Morse et al. (10 words, four channels), Jorgensen et al. 2003 (six words), Lee 2008 (60 words); electrodes and speakers unresolved. Same-group prior outside the 12: [[4]](#ref-4) (abstract), not cited by the target.

- **M05, conformal-facial-emg-electrodes-for-silent-speech.** Inclusion rule: sEMG closed-set speech classifiers, classified by electrode construction (thin conformal skin patch against conventional gel, bar, disc, grid or worn-device electrodes); non-EMG wearables excluded. Counts: slot-filled 7,329 unique studies; pattern match 5 unique studies. Dated population 12 (pattern match, passages read): conventional or worn-device electrodes 12, conformal skin patch 0, unclassified 0; same-group patch 1 outside the population. Read: [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2); state of the art [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9).
- **M12, wearable-sensor-word-test-split.** Inclusion rule: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples; here the dated sEMG population above, classified by speakers tested and by speech-impaired users. Counts: slot-filled 6,960 unique studies; pattern match 143 unique studies. Dated population 12: two or more speakers 11, one speaker 1; speech-impaired users 1 [[11]](#ref-11). Read: [[2]](#ref-2), [[10]](#ref-10), [[7]](#ref-7), [[11]](#ref-11), [[5]](#ref-5). Known-item recall, this review's run over the four deciding priors in the collection: 0.5 (2 of 4); the topic's original seed run: 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md)
4. <a id="ref-4"></a>Dong, W., Zhang, H., Liu, H., Chen, T., Sun, L. “A Super-Flexible and High-Sensitive Epidermal sEMG Electrode Patch for Silent Speech Recognition.” *2019 IEEE 32nd International Conference on Micro Electro Mechanical Systems (MEMS)*, 2019, 565-568. doi:[10.1109/MEMSYS.2019.8870672](https://doi.org/10.1109/MEMSYS.2019.8870672).
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
6. <a id="ref-6"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the) [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
7. <a id="ref-7"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proc. 23rd International Conference on Intelligent User Interfaces (IUI 2018)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
8. <a id="ref-8"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
9. <a id="ref-9"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics) [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
10. <a id="ref-10"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
11. <a id="ref-11"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009, 644-647. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md) [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md)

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
- [`components/M05/conformal-facial-emg-electrodes-for-silent-speech.csv`](../../components/M05/conformal-facial-emg-electrodes-for-silent-speech.csv): M05 topic "conformal-facial-emg-electrodes-for-silent-speech", every candidate paper with its decision (7329 slot-filled, 5 pattern match, usual design in 15, 4 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)


## More reviews in Other sensors

- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
