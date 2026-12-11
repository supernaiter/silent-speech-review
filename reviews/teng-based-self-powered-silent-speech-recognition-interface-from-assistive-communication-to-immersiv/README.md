# TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction

Shuai Lin, Yanmin Guo, Xiangyao Zeng, Xiongtu Zhou, Yongai Zhang, Chengda Li, Chaoxing Wu. Nano-Micro Letters 18, 143, 2026. [doi:10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted repetitions, one word every 2 s | Prompted repetitions |  | ● Standard (30 repetitions in 10 groups per word.) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (No audio or text supervision.) |
| M03 Train / calibrate | Training population not stated; 3-person phrase test | Per-user training |  | ✕ Not reported (Speaker count for the 30 words not given.) |
| M04 Use-time act | Words said; voicing not stated | Stated production mode |  | ✕ Not reported (Signal analysis describes sound emission.) |
| M05 Sensing | One triboelectric pressure sensor on the chin | One mechanical channel; prior n = 16 | 10 of 15 | ● Standard (Triboelectric and chin sensing predate it.) |
| M06 Decoding | CNN-LSTM on 20 Hz low-passed windows | Neural classifier on windows |  | ● Standard (CNN-LSTM used on triboelectric signals in 2024 [@li2024mask].) |
| M07 Runtime aids | None, 30-way closed set | Closed set, no language model |  | – Not applicable (Closed set.) |
| M08 Output | Word class; phone commands, AR display | Class label |  | ● Standard (Three commands in the demonstration.) |
| M09 Confirmation | None | No confirmation step |  | – Not applicable (No confirmation step.) |
| M10 Correction | None | No correction step |  | – Not applicable (No correction step.) |
| M11 Eval reference | Prompted daily words | Prompted labels |  | ● Standard (Usual.) |
| M12 Evaluation | Overlap chosen on test accuracy; split and speakers not stated | Within-recording split |  | ✕ Not reported (Overlap chosen on test accuracy.) |
| M13 Hardware & limits | Self-powered sensor, bench DAQ, PC decoding | Laboratory prototype |  | ● Standard (Only the transducer is self-powered.) |

</details>

## Verdict

At publication (January 2026) the headline, 95.83% on 30 daily words from one chin-worn triboelectric sensor [[1]](#ref-1), was below the best earlier result from a wearable mechanical sensor, 97.4% on 93 words spoken naturally by eight people with three inertial units on lip, chin and head [[2]](#ref-2), and level with the one-channel results of 95.25% on 20 silent words from a throat strain choker [[3]](#ref-3) and 94.5% on 20 words from triboelectric mouth-corner films [[4]](#ref-4); today a [concurrent] neck-worn strain interface reports 85.8% on 26 words for held-out participants [[5]](#ref-5). The sensor (M05) is standard: 3 of 16 earlier mechanical-sensor speech decoders were already triboelectric and one already sensed chin pressure with a piezoelectric element (Appendix), and the porous pyramid film is judged on bench sensitivity, never on recognition. The decoder (M06) is standard: a CNN-LSTM had already classified triboelectric speech signals [[6]](#ref-6). The strongest overreach is in evaluation (M12): the window overlap behind the headline was chosen by test accuracy (Fig. 4c), and neither the number of speakers nor the split behind 95.83% is stated. Whether the words were mouthed or voiced is not stated (M04).

## Against the field, component by component

### M05 Sensors: transduction principle, channel count and placement

**Usual approach:** of 16 earlier speech decoders that read a skin- or mask-mounted mechanical sensor on the face or neck, 10 use one mechanical channel and 8 sit on the throat (Appendix), as in a textile strain choker [[3]](#ref-3). The paper keeps one channel and changes material and site: a contact-separation triboelectric pressure sensor, porous pyramid silicone against nylon, on the chin (Sec. 3.1).

**State of the art:** 97.4% on 93 words from inertial units on lip, chin and head, eight individuals, 30% of samples for training (2024) [[2]](#ref-2), still the strongest vocabulary-accuracy pair in the population (Appendix). The paper is 1.6 points below it on about a third of its vocabulary and states no split to set beside its 30/70 one<!--calc-->. Across held-out participants, a [concurrent] neck-worn strain interface reports 85.8% on 26 words under subject-independent 5-fold validation (2026) [[5]](#ref-5), a test the paper does not run.

Triboelectric speech classification predates the paper (Appendix): two mouth-corner films in series gave 94.5% on 20 words [[4]](#ref-4), and a single-electrode sensor in a mask mouthpiece, driven by whisper airflow, gave 90.6% on 100 words [[6]](#ref-6); the paper cites neither (Appendix). The chin site predates it too: a piezoelectric element measuring "minute vibrations and pressure changes in the chin skin" reached 94.38% on eight silent letters from that signal alone [[7]](#ref-7), and an inertial unit under the chin is one of the three channels of [[2]](#ref-2). What is new is the film: a non-porous pyramid gave 31 V against 8 V for a flat film at 29 N (Fig. 2a), and the porous pyramid raised sensitivity to 1 V/N and 4.6 V/N up to 24 N (Fig. 2d). No recognition result compares the porous film with the flat or non-porous one, so the sensitivity gain is not shown to reach the decoder. Verdict: standard; the principle and the site predate it, and the headline sits below the best earlier per-user figure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted repetitions, one word every 2 s | Prompted repetitions | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Training population not stated; 3-person phrase test | Per-user training | – | not reported |
| M04 Use-time action | Words said; voicing not stated | Stated production mode | – | not reported |
| M05 Sensors | One triboelectric pressure sensor on the chin | One mechanical channel; prior n = 16 (10) | 97.4%, 93 words, 8 people, 2024 [[2]](#ref-2) | standard |
| M06 Processing and decoding | CNN-LSTM on 20 Hz low-passed windows | Neural classifier on windows | – | standard |
| M07 Lexicon and LM | None, 30-way closed set | Closed set, no language model | – | not applicable |
| M08 Output | Word class; phone commands, AR display | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Prompted daily words | Prompted labels | – | standard |
| M12 Evaluation | Overlap chosen on test accuracy; split and speakers not stated | Within-recording split | – | not reported |
| M13 Device and cost | Self-powered sensor, bench DAQ, PC decoding | Laboratory prototype | – | standard |

## Where the claims outrun the evidence

- Test-set selection (M12): the overlap was varied on the training set and the 75% setting kept where test accuracy peaked at 95.83%, against 94.44% at 87.5% (Sec. 3.4, Fig. 4c). At 12 test samples per class, as the per-class values of 100% and 91.7% imply, the 1.39-point gap is five samples<!--calc-->.
- The conclusion calls CNN-LSTM "significantly outperforming the regular CNN model (90.28%)" (Sec. 4) with no repeated runs or spread; 5.55 points is 20 of an implied 360 test samples<!--calc-->. Validation gives 94.17% (Fig. 4d) against 95.83% on test (Fig. 4g).
- Data volume does not add up: 30 repetitions in 10 groups per word is 300 utterances<!--calc-->, against "120 samples for each class" (Sec. 3.3). Windows are cut after preprocessing (Sec. 3.4), and whether windows of one recording group fall on both sides of the split is not stated.
- "Self-powered" (title; Sec. 3.1) holds for the transducer only: signals pass through an NI 1252A to a PC (Sec. 2.3), a card the authors note lowers signal amplitude (Sec. 3.3).
- The authors themselves note that 91.13% on 10 phrases across three individuals "reveals the challenge of generalization" (Sec. 3.4); the protocol behind that figure is not given.
- The live phone control used "high jaw movements" (Sec. 3.5), as the authors state; the articulation behind 97.22% on three commands (Fig. 5d) is not given.

## What the field needs next

- M05: recognition accuracy with flat, pyramid and porous pyramid films on the same words and wearer.
- M12: a held-out session after re-donning and held-out participants on the 30 words, with chance (3.3%) and repeated runs, as [[5]](#ref-5) does for participants<!--calc-->.
- M04: mouthed and voiced recordings of the same words.

## Questions for the authors

- How many people recorded the 30-word set, and what were the training, validation and test proportions?
- Were test windows cut from recording groups that also supplied training windows?
- Which data chose the 75% overlap and the training epoch?
- Were the words mouthed without sound, whispered or voiced?
- Was a person held out for the cross-individual result?
- Why are 300 repetitions recorded per word<!--calc--> but 120 samples per class analysed?

## Appendix: literature search

- **M05 / skin-strain-sensor-channel-count.** Inclusion rule of the topic table: speech or silent-speech decoding studies that name a skin-mounted mechanical sensor; design compared: number of sensing channels and placement. Counts, all years: pattern match 27 unique studies; usual design in the topic table several channels, 18 (pattern match). Inclusion rule for this review: speech decoders (closed-set words, letters, phrases or commands, or word sequences) whose input includes a skin- or mask-mounted mechanical sensor on the face or neck (strain, pressure, triboelectric, piezoelectric, ionic hydrogel, vibration e-skin, accelerometer or inertial unit), silent, whispered or voiced; EMG-only systems, contactless radar, optical sensing, intraoral plates, non-decoders and reviews excluded; versions merged by title; same-group papers counted separately. Prior = first public before 2025-07-12 (target published online 2026-01-12, received 2025-07-02, no preprint); [concurrent] 2025-07-12 to 2026-07-12. Population: 16 prior unique studies (confirmed), drawn from this topic's candidates, from keyword matches in sensor descriptions and titles across the collection (105 records), each with an include or exclude decision, and one triboelectric throat sensor for voice commands outside the collection [[8]](#ref-8). Principle: strain 5, accelerometer or inertial 4, triboelectric 3 ([[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8)), vibration sensor 2, ionic hydrogel 1, piezoelectric 1 ([[7]](#ref-7)). Mechanical channels: one 10 (two films in series and a piezoelectric element beside EMG counted as one), several 6. Placement: throat or neck 8; face, lips or mask 6; chin 2 ([[2]](#ref-2), [[7]](#ref-7)). Later systems report 98.75% (seven-channel epidermal strain array, phrase count not stated) and 98.7% (textile scarf, five phrases), on vocabularies not shown to reach 30 words. The target's reference list holds no earlier mechanical-sensor speech decoder: refs. 20-25 are vision, EMG and radar systems, and ref. 37 is a triboelectric neck-gesture array. Read at the matching passage: [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3), [[5]](#ref-5). Known-item recall: 0.8 for this review's five seeds (inertial units of [[2]](#ref-2) missed by the topic wording); the topic table's stored value, 0.5, concerns two surface-EMG seeds outside this rule.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lin, S., Guo, Y., Zeng, X., Zhou, X., Zhang, Y., Li, C., et al. “TENG-Based Self-Powered Silent Speech Recognition Interface: from Assistive Communication to Immersive AR/VR Interaction.” *Nano-Micro Letters*, 2026, 18, 143. doi:[10.1007/s40820-025-01982-z](https://doi.org/10.1007/s40820-025-01982-z). Target. Published online 2026-01-12. [wiki: doi-10.1007-s40820-025-01982-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40820-025-01982-z/article.md) [wiki: pmc-12791100-teng](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng/article.md) [wiki: pmc-12791100-teng-ssrs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12791100-teng-ssrs/article.md)
2. <a id="ref-2"></a>Liu, S., Fawden, T., Zhu, R., Malliaras, G. G., Bance, M. “A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction.” *Science Advances*, 2024, 10(26), eado9576. doi:[10.1126/sciadv.ado9576](https://doi.org/10.1126/sciadv.ado9576). Prior; inertial units on lip, chin and head; best earlier per-user word result in the population. [wiki: pmc-11204283-liplang-wearable](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-liplang-wearable/article.md) [wiki: pmc-11204283-lip-mocap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11204283-lip-mocap/article.md) [wiki: doi-10.1126-sciadv.ado9576](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.ado9576/article.md)
3. <a id="ref-3"></a>Tang, C., Xu, M., Yi, W., Zhang, Z., Occhipinti, E., Dong, C., et al. “Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency.” *npj Flexible Electronics*, 2024, 8, 27. doi:[10.1038/s41528-024-00315-1](https://doi.org/10.1038/s41528-024-00315-1). arXiv:[2311.15683](https://arxiv.org/abs/2311.15683). Prior; one-channel textile strain choker on the throat. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency) [wiki: arxiv-2311.15683](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.15683/article.md) [wiki: doi-10.1038-s41528-024-00315-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-024-00315-1/article.md)
4. <a id="ref-4"></a>Lu, Y., Tian, H., Cheng, J., Zhu, F., Liu, B., Wei, S., et al. “Decoding lip language using triboelectric sensors with deep learning.” *Nature Communications*, 2022, 13, 1401. doi:[10.1038/s41467-022-29083-0](https://doi.org/10.1038/s41467-022-29083-0). Prior; triboelectric mouth-corner sensors; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-lip-language-using-triboelectric-sensors-with-deep-learning) [wiki: pmc-8931018-tribo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8931018-tribo/article.md) [wiki: doi-10.1038-s41467-022-29083-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-29083-0/article.md)
5. <a id="ref-5"></a>Hong, S., Yoo, J., Park, S. “Soft Multiaxial Strain Mapping Interface with AI-Driven Decoding for Silent Speech in Noise.” *Cyborg and Bionic Systems*, 2026, 7, 0536. doi:[10.34133/cbsystems.0536](https://doi.org/10.34133/cbsystems.0536). Held-out-participant word result from a neck-worn strain interface. [concurrent] [wiki: pmc-13006734-cvos-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-cvos-ssi/article.md) [wiki: pmc-13006734-strainssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13006734-strainssi/article.md) [wiki: doi-10.34133-cbsystems.0536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0536/article.md)
6. <a id="ref-6"></a>Li, J., Shi, Y., Chen, J., Huang, Q., Ye, M., Guo, W. “Flexible Self-Powered Low-Decibel Voice Recognition Mask.” *Sensors*, 2024, 24(10), 3007. doi:[10.3390/s24103007](https://doi.org/10.3390/s24103007). Prior; self-powered triboelectric sensor with a CNN-LSTM decoder; not cited by the target. [wiki: pmc-11124924-csteng-mask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11124924-csteng-mask/article.md)
7. <a id="ref-7"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). Prior; chin-mounted piezoelectric pressure and vibration sensor with EMG; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md)
8. <a id="ref-8"></a>Yao, C., Liu, S., Liu, Z., Huang, S., Sun, T., He, M., et al. “Deep learning-enhanced anti-noise triboelectric acoustic sensor for human-machine collaboration in noisy environments.” *Nature Communications*, 2025, 16, 4276. doi:[10.1038/s41467-025-59523-6](https://doi.org/10.1038/s41467-025-59523-6). Prior; triboelectric sensor on the larynx for voice commands; not in the collection.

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
- [`components/M05/skin-strain-sensor-channel-count.csv`](../../components/M05/skin-strain-sensor-channel-count.csv): M05 topic "skin-strain-sensor-channel-count", every candidate paper with its decision (7329 slot-filled, 27 pattern match, usual design in 18, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
