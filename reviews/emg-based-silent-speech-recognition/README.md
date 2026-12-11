# EMG Based Silent Speech Recognition

Swetha, S., Sharmeela, A. S., Sharmila, R. · International Journal for Research in Applied Science and Engineering Technology · 2026 · [doi:10.22214/ijraset.2026.82364](https://doi.org/10.22214/ijraset.2026.82364)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent commands | Cued articulation |  | ● Standard (Speaking mode not defined.) |
| M02 Teacher signal | Class labels only | Cue labels, no audio or text |  | ● Standard (–) |
| M03 Train / calibrate | Supervised, own repetitions | Supervised training |  | ● Standard (Speaker pooling not stated.) |
| M04 Use-time act | Silent; sliding windows, majority vote | Silent or overt articulation |  | ● Standard (Window length not stated.) |
| M05 Sensing | One channel, Bio-Amp EXG Pill, Arduino | Several EMG channels | 32 of 36 | ● Standard (Three earlier one-channel systems.) |
| M06 Decoding | RMS, ZCR, spectral features; cubic SVM | Hand-crafted features, classical classifier | 20 of 36 | ● Standard (No second classifier.) |
| M07 Runtime aids | None (five classes) | Closed set, no language model |  | – Not applicable (–) |
| M08 Output | Command label as text | Class label |  | ● Standard (–) |
| M09 Confirmation | None | No confirmation step |  | – Not applicable (–) |
| M10 Correction | None | No correction step |  | – Not applicable (–) |
| M11 Eval reference | Own five-class set | Own corpus, prompt labels |  | ✕ Not reported (Speakers and repetitions not given.) |
| M12 Evaluation | Train/test sets, ratio not stated | Trials from the training recordings | 20 of 36 | ✕ Not reported (Table 1 contradicts the text.) |
| M13 Hardware & limits | Arduino to MATLAB on a host; 180-250 ms | Host-side decoding |  | ● Standard (No cost or live accuracy.) |

</details>

## Verdict

At publication the headline, 94.2% on four silent commands plus rest from one EMG channel [[1]](#ref-1), was below earlier surface-EMG results on larger vocabularies: 95.13% on 65 mouthed words over nine speakers with a feature SVM [[2]](#ref-2) and 96% on ten words [[3]](#ref-3); today the best is 97.2% on 30 words [[4]](#ref-4) [concurrent], and the nearest one-channel result, 90.33% on ten words [[5]](#ref-5), cannot be ranked against it without a speaker count or split (§III.D). Neither changed component is new: one-channel acquisition had three earlier precedents, one read by an Arduino (M05, standard, Appendix), and RMS and zero-crossing features with an SVM follow the most common classifier design, 20 of 36 earlier studies (M06, standard, Appendix). The evaluation (M12) is not reported, with no participant count, repetition count or split ratio (§III.D), and Table 1's per-class accuracies fit no stated definition (§IV.A). The real-time claim has a 180 to 250 ms response time but no live accuracy (§IV.C).

## Against the field, component by component

### M05 Sensors: one channel on a hobbyist amplifier

**Usual approach:** 32 of 36 earlier surface-EMG closed-set classifiers record several channels, from 2 to 320 (Appendix); the paper records one three-electrode channel on the throat or jaw through a Bio-Amp EXG Pill and an Arduino (Abstract, §III.B).

**State of the art:** the best one-channel result is 90.33% on ten isolated words from one participant under a 70/30 split (2025) [[5]](#ref-5); with four channels, 94.3% on 30 silent words (2025) [[4]](#ref-4) [concurrent].

The paper calls earlier systems multi-channel (§I), but one-channel designs were in print: a facial sensor read by an Arduino Uno [[6]](#ref-6), and a chin channel beside a piezoelectric sensor [[7]](#ref-7) or an EEG channel [[5]](#ref-5). The paper cites none of them (Appendix). Its site is "throat or jaw", with no muscle, sampling rate or filter cut-offs (§III.B). A [concurrent] study that varied electrode count on silent words found four better than two or three [[4]](#ref-4). Verdict: standard (three precedents, Appendix).

### M06 Decoder: RMS and zero-crossing features with a cubic SVM

**Usual approach:** 20 of 36 earlier studies classify hand-crafted features with a classical or shallow classifier, 3 with an SVM (4 counting [[7]](#ref-7)), and 8 use a learned deep network (Appendix); the paper's features, cubic SVM and majority voting (§III.C to III.E) are that usual design.

**State of the art:** 97.2 ± 1.3% on 30 silent words across three subjects with a deep network on MFCC features from four fingertip electrodes, in the 2026 journal version of a 2025 preprint at 94.3% [[4]](#ref-4) [concurrent].

The design's best earlier result is a feature SVM at 95.13% on 65 mouthed words, nine speakers and 11 sensors [[2]](#ref-2). No second classifier or feature ablation is reported (§III.D), and Eq. 3 defines a mean-absolute-value feature the results omit. On the closest earlier hardware, one chin EMG channel with eight letters on a fixed 60/20/20 split, a feature SVM reached 80.83% and a CNN on raw EMG 88.75% [[7]](#ref-7), 7.92 points higher<!--calc-->; the paper never tests that alternative. Verdict: standard.

### M12 Evaluation: a headline without a protocol

**Usual approach:** 20 of 36 earlier studies test on trials from the training recordings by random split or cross-validation; one holds out a session and one tests electrode shift (Appendix); the paper names only "training and testing sets" (§III.D).

**State of the art:** per-subject reporting with spread, 97.2 ± 1.3% over three subjects on 30 words (2026) [[4]](#ref-4) [concurrent].

The 94.2% has no repeated runs or chance level (20% here)<!--calc-->. With the same one-sensor Arduino design on five spoken items, naive-Bayes accuracy on one item ranged from 20% to 100% across four speakers [[6]](#ref-6); without a speaker count, the 94.2% cannot support "reliable classification performance" (§IV.A). Table 1 gives Down 92.6% recall against "above 93% for all command classes" (§IV.A); at 94.2% overall on five classes one-versus-rest accuracy would average about 97.7%, yet per-class values run from 93.0% to 96.2%, none equal to its recall, and their mean, 94.46%, is not the 94.2% overall<!--calc-->. The authors concede degradation with electrode displacement (§IV.E) but test no re-attachment. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent commands | Cued articulation | – | standard |
| M02 Training-only supervision | Class labels only | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Supervised, own repetitions | Supervised training | – | standard |
| M04 Use-time action | Silent; sliding windows, majority vote | Silent or overt articulation | – | standard |
| M05 Sensors | One channel, Bio-Amp EXG Pill, Arduino | Several EMG channels (32) | 90.33%, ten words, one channel [[5]](#ref-5) (2025) | standard |
| M06 Processing and decoding | RMS, ZCR, spectral features; cubic SVM | Hand-crafted features, classical classifier (20) | 97.2%, 30 silent words, three subjects [[4]](#ref-4) [concurrent] (2026) | standard |
| M07 Lexicon and LM | None (five classes) | Closed set, no language model | – | not applicable |
| M08 Output | Command label as text | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Own five-class set | Own corpus, prompt labels | – | not reported |
| M12 Evaluation | Train/test sets, ratio not stated | Trials from the training recordings (20) | – | not reported |
| M13 Device and cost | Arduino to MATLAB on a host; 180-250 ms | Host-side decoding | – | standard |

## Where the claims outrun the evidence

- "Real-time" use (Abstract, §IV.C) rests on an undefined 180 to 250 ms response time; Table 2 repeats the offline 94.2% and gives no accuracy for the live sliding-window loop.
- "Low-cost" (Abstract) carries no cost figure; decoding runs in MATLAB on a host (§III.A).
- The reference list misleads: references 6 and 18 share one locator under two titles, reference 10 repeats reference 1, and the pages given for references 3, 4, 5, 8, 12, 13, 19 and 20 belong to other articles (§II, References).

## What the field needs next

- M12: report participants, repetitions and per-subject accuracy, and test a session recorded after the electrodes are re-attached.
- M06: compare the cubic SVM with LDA and a CNN on raw signal on the same split, with repeated runs.
- M13: measure live sliding-window accuracy and define the latency interval.

## Questions for the authors

- How many people were recorded, were any speech-impaired, how many repetitions per command were collected, and was the split random over pooled windows, per speaker or across sessions?
- What does the Accuracy column of Table 1 measure?
- What sampling rate, window and filter settings were used, and on which data was Eq. 5 computed?

## Appendix: literature search

- Population for all three topics (one population, design labels assigned per study): surface-EMG closed-set classifiers of isolated words, phrases, syllables, letters or commands, silent or voiced, first public before 2025-11 (target first public 2026-05-12 on the publisher's page; issue dated July 2026; window at month resolution). Continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids, non-EMG sensors and reviews excluded; versions merged by title; same-group papers counted separately. 36 unique studies: the 28 studies of the population used for the topic wearable-integrated-dry-emg-speech-sensing (cutoff 2024-10-11; the test separation of [[6]](#ref-6) corrected to 5-fold cross-validation from its Sec. 3.3) plus eight studies first public from 2024-10-11 to 2025-10, among them [[3]](#ref-3), [[7]](#ref-7) and [[5]](#ref-5). The target's own references add no identifiable closed-set EMG classifier. Excluded as [concurrent]: three studies first public in 2026, and [[4]](#ref-4) (preprint 2025-11-07, journal 2026-06), used only for today.
- M05 single-channel-emg-command-sensing. Inclusion rule: the population above; design compared is the number of EMG channels; a study fusing one EMG channel with a non-EMG sensor counts as one channel. Slot-filled 7,329 unique studies; keyword matches 95 unique studies. Usual design at the target's time: several channels, 32 of 36 (confirmed, unique studies); one EMG channel 3; not resolved 1. State of the art for one channel: [[5]](#ref-5). Deciding priors read: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5); also read: [[3]](#ref-3).
- M06 emg-command-classifier-family. Inclusion rule: the population above; design compared is hand-crafted features with a classical or shallow classifier versus a learned deep network. Slot-filled 7,345 unique studies; keyword matches 95 unique studies. Usual design: features with a classical or shallow classifier, 20 of 36 (confirmed, unique studies; SVM 3, or 4 counting [[7]](#ref-7)); learned deep network 8; both compared 1; not resolved 7. State of the art: [[4]](#ref-4). Read: [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4) [concurrent].
- M12 emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is how test samples are separated from training samples. Slot-filled 6,960 unique studies; keyword matches 95 unique studies. Usual design: test trials from the training recordings, 20 of 36 (confirmed, unique studies); held-out session after repositioning 1; electrode shift and held-out users 1; not resolved 14. State of the art: [[4]](#ref-4). Read: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Swetha, S., Sharmeela, A. S., Sharmila, R. “EMG Based Silent Speech Recognition.” *International Journal for Research in Applied Science and Engineering Technology*, 2026, 14(7), 1718-1725. doi:[10.22214/ijraset.2026.82364](https://doi.org/10.22214/ijraset.2026.82364). Target. Vol. 14 issue VII (July 2026); publisher page publish date 2026-05-12. [wiki: doi-10.22214-ijraset.2026.82364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.22214-ijraset.2026.82364/article.md)
2. <a id="ref-2"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; feature SVM on 65 mouthed words, standing comparison and matched-design anchor for M06. [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
3. <a id="ref-3"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025, 74, 1-10. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Prior; four textile channels, ten silent words, standing comparison. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
4. <a id="ref-4"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Concurrent; Research Square preprint doi:10.21203/rs.3.rs-7777281/v1 (2025-11-07, 94.3%) and journal version 2026-06-09 (97.2%); state of the art today for M06 and M12. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md)
5. <a id="ref-5"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Prior; one EMG channel under the chin; deciding prior and state of the art for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
6. <a id="ref-6"></a>Putra, D. S., Weru, Y. U. W., Fardiansyah, Fitriady, Fakhruddin, Yahya, Z. “Pattern Recognition of Facial Electromyography (FEMG) Signal for Aceh Language Speech using Naive Bayes and Learning Vector Quantization (LVQ).” *IOP Conference Series: Materials Science and Engineering*, 2021, 1062, 012055. doi:[10.1088/1757-899X/1062/1/012055](https://doi.org/10.1088/1757-899X/1062/1/012055). Prior; one EMG sensor read by an Arduino Uno; deciding prior for M05 and M12. [wiki: doi-10.1088-1757-899x-1062-1-012055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1757-899x-1062-1-012055/article.md)
7. <a id="ref-7"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). Prior; one EMG channel with a piezoelectric sensor; feature SVM versus CNN on the same split; deciding prior for M05 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md)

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
- [`components/M05/single-channel-emg-command-sensing.csv`](../../components/M05/single-channel-emg-command-sensing.csv): M05 topic "single-channel-emg-command-sensing", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/emg-command-classifier-family.csv`](../../components/M06/emg-command-classifier-family.csv): M06 topic "emg-command-classifier-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/emg-command-evaluation-reporting.csv`](../../components/M12/emg-command-evaluation-reporting.csv): M12 topic "emg-command-evaluation-reporting", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
