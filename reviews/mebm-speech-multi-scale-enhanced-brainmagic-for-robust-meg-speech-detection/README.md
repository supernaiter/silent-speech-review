# MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection

Songyi Li, Linze Zheng, Jinghua Liang, Zifeng Zhang. NeurIPS 2025 PNPL Competition Workshop; arXiv preprint, 2026. [arXiv:2603.02255](https://arxiv.org/abs/2603.02255)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audiobook listening, one listener | Listening to speech |  | ● Standard (Training sessions not named.) |
| M02 Teacher signal | Benchmark labels, onsets jittered ±2 frames | Benchmark labels |  | ● Standard (Jitter not ablated.) |
| M03 Train / calibrate | Squared-error regression; selection on sessions 11-12 | Framewise classification loss |  | ● Standard (Probability output has a NeuroVAD precedent; regression vs classification not compared.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Offline.) |
| M05 Sensing | 204 gradiometers at 100 Hz | Whole sensor array; of 4 prior | 3 of 4 | ● Standard (No 306-channel comparison.) |
| M06 Decoding | BrainMagic plus multi-scale convolution and BiLSTM | Convolution, no recurrent stage; of 4 prior | 3 of 4 | ● Standard (Branches add 0.17 points, within seed spread.) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary detection.) |
| M08 Output | Speech/silence per time point | Speech/silence per time point |  | ● Standard (Interpolated to per-sample output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark annotations | Stimulus annotations |  | ● Standard (Alignment not described.) |
| M12 Evaluation | Six seeds on tuning sessions | One score per system |  | ● Standard (No baseline or balanced score.) |
| M13 Hardware & limits | Offline GPU | Offline |  | – Not applicable (Real-time use deferred.) |

</details>

## Verdict

The system scores about 89% F1-macro on the competition's online server (Sec. 3.2) [[1]](#ref-1), which scores the public-leaderboard holdout [[2]](#ref-2): well above the 68.04% of the organisers' reference model, the earliest F1-macro score on this task [[3]](#ref-3), but level with the [concurrent] top-10 line of 88.89% and below the 91.66% leader there [[4]](#ref-4); on the independent final-ranking holdout its team scored 90.74% in the Extended track, below the 92.18% Standard-track best [[2]](#ref-2). The decoder (M06) is standard: a recurrent stage giving a speech probability at every time point drove MEG voice-activity detection in NeuroVAD in 2020 [[5]](#ref-5), and the paper's ablation gives its new multi-scale and BiLSTM branches 0.17 points over the BrainMagic encoder alone, less than one seed standard deviation (Table 1)<!--calc-->. Keeping only the 204 gradiometers at 100 Hz (M05) is standard too, with NeuroVAD as precedent and no 306-channel run behind the claim of no loss (Sec. 1). The strongest overreach is "strong generalization to unseen sessions": checkpoints and thresholds are chosen on the reported sessions, and the training data go unnamed although the organisers list the team in the Extended track, whose entrants had to confirm data beyond LibriBrain [[2]](#ref-2). The first stated innovation, continuous probability decoding instead of framewise classification, is not scored against the framewise baseline (Sec. 3.2).

## Against the field, component by component

### M06 Decoder: BrainMagic with parallel multi-scale and recurrent branches

**Usual approach:** Before this paper, 3 of the 4 earlier MEG speech-activity detectors used a convolutional encoder with no recurrent stage [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3); the fourth, NeuroVAD, fed per-time-point gradiometer features to an LSTM that gives the probability of speech at each time point [[5]](#ref-5) (Appendix). The paper adds multi-scale convolution and BiLSTM branches to the BrainMagic encoder [[8]](#ref-8).

**State of the art:** In 2026 the organisers' final ranking gives 92.18% F1-macro for the Standard-track best and 95.6% for the Extended-track best, which used a closed-set audio database, with this team at 90.74% [[2]](#ref-2) [later]; the two other Extended-track speech prize winners also used bidirectional LSTM heads, and smoothing raised F1-macro by about 21 points on average where applied.

Table 1 does not carry the claim for the added branches. The full model scores 89.34±0.24; without the multi-scale branch 89.17±0.19, without the BiLSTM 89.21±0.17, without both 89.17±0.21. Each removal costs 0.13 to 0.17 points, inside the full model's seed spread<!--calc-->, which the authors call "moderate yet consistent degradation" (Sec. 3.2). Removing the BrainMagic encoders costs about one point (88.36±0.13), and removing them with the BiLSTM 3.75 points (85.59±0.20)<!--calc-->; only the two added branches sit inside the seed spread. Smoothing, the step the field credits with the largest gain (here average pooling), is not ablated (Table 1), nor is the regression target. Verdict: standard; the recurrent probability decoder has a prior in NeuroVAD and no matched result places this one above the field.

### M05 Sensors: gradiometers only at 100 Hz

**Usual approach:** 3 of the 4 earlier detectors use the whole array: 306 sensors in LibriBrain and the competition [[7]](#ref-7), [[3]](#ref-3), every sensor of each dataset in Jayalath et al. [[6]](#ref-6); NeuroVAD alone kept gradiometers only, for noise suppression [[5]](#ref-5) (Appendix). The paper keeps 204 gradiometers and downsamples to 100 Hz.

**State of the art:** In 2026 the organisers report a 306-channel input template shared by high-performing teams [[2]](#ref-2) [later].

The authors claim lower cost "without degrading performance" (Sec. 1) but report no run on all channels or at the native rate. Verdict: standard; a precedent exists and the accuracy cost is unmeasured.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audiobook listening, one listener | Listening to speech | – | standard |
| M02 Training-only supervision | Benchmark labels, onsets jittered ±2 frames | Benchmark labels | – | standard |
| M03 Training and adaptation | Squared-error regression; selection on sessions 11-12 | Framewise classification loss | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 204 gradiometers at 100 Hz | Whole sensor array; of 4 prior (3) | – | standard |
| M06 Processing and decoding | BrainMagic plus multi-scale convolution and BiLSTM | Convolution, no recurrent stage; of 4 prior (3) | 92.18% Standard; 95.6% Extended (closed-set audio database), final holdout, 2026 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech/silence per time point | Speech/silence per time point | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark annotations | Stimulus annotations | – | standard |
| M12 Evaluation | Six seeds on tuning sessions | One score per system | – | standard |
| M13 Device and cost | Offline GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- Selection and reporting share data. The official validation and test sessions (Sherlock1, 11 and 12) serve for tuning, for picking five checkpoints and for sweeping 99 thresholds, and Table 1 is scored on them (Sec. 2.1, Sec. 3.1). The online result of about 89% suggests that the headline survives; the ranking of the two added branches, built from differences of 0.17 points or less, does not.
- Track and training data are missing. The paper names no training sessions and no track; the organisers list the team, I love silksong, in the Extended track, where entrants had to confirm data beyond LibriBrain [[2]](#ref-2). If external data were used, the method section is incomplete; if not, 90.74% sits 1.44 points below the Standard-track best<!--calc-->.
- Generalization rests on one listener and a label prior. Speech fills about 78% of frames in every split, and on the organisers' balanced hidden track the best entry, from another team, reached 51.44% F1-macro against 50% chance [[2]](#ref-2). The paper reports neither class balance nor a baseline (Sec. 3.2); the authors themselves defer cross-subject adaptation and real-time use (Sec. 4).

## What the field needs next

- M06: the framewise classifier and the probability-regression variant with the same encoder, pooling and threshold rule, scored on the official test split with thresholds fixed on separate data.
- M05: the same model on all 306 channels at the native rate against 204 gradiometers at 100 Hz.
- M12: a balanced speech/silence evaluation, so that the label prior earns no credit.

## Questions for the authors

- Which sessions trained the model, and did the Extended-track entry use data beyond LibriBrain?
- Which threshold and checkpoint were selected, and was the threshold re-swept for each ablation row?

## Appendix: literature search

Window: prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08, by month (target first public 27 Feb 2026, arXiv:2603.02255v1). LibriBrain [[7]](#ref-7) and the competition description [[3]](#ref-3) appeared in June 2025 and are prior; the organisers' report [[2]](#ref-2) is [later]. One population for M05 and M06. Inclusion rule: detectors of speech activity (speech versus silence or non-speech, per time point or per segment) from non-invasive MEG, during listening or speaking; word, phoneme, sentence and semantic decoders, segment retrieval, yes/no decoding of trials segmented beforehand by an acoustic detector, EEG-only and intracranial recordings, reviews and neurophysiology studies without a detector are excluded; versions merged by title; every work the target cites screened by the same rule. Records screened: 20 (14 keyword matches on title and index text, 12 unique; 6 added from the target's reference list and from reference lists of included studies); excluded 9; included 11 records, 8 unique studies besides the target: prior 4, [concurrent] 3, [later] 1; unclassified 0. The other 2025 competition entries are [concurrent] and enter through the organisers' report [[2]](#ref-2), Table 1; none is prior. Prior studies: NeuroVAD 2020 [[5]](#ref-5), Jayalath et al. 2024 [[6]](#ref-6), LibriBrain 2025 [[7]](#ref-7), competition reference 2025 [[3]](#ref-3). Excluded works cited by the target: Défossez et al. 2023 [[8]](#ref-8) (segment retrieval; source of the BrainMagic encoder), Moses et al. 2016 (intracranial), ConvConcatNet 2024 (EEG spectrogram reconstruction).

- M06, meg-speech-activity-detector-architecture. Inclusion rule: the population above; design compared: decoder family. Slot-filled: 7,345 unique studies; keyword matches 12 unique studies. Prior (of 4): convolutional encoder with no recurrent stage 3; recurrent network giving a per-time-point speech probability 1; parallel convolutional and recurrent branches 0 (confirmed). Known-item recall 0.86 (6 of 7 MEG speech-activity detectors; Jayalath et al. 2024 added from a reference list). Deciding priors read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3). State of the art [[2]](#ref-2), Table 1; [concurrent] [[4]](#ref-4), Table 1.
- M05, meg-speech-activity-detector-sensor-set. Inclusion rule: the population above; design compared: sensor set. Slot-filled: 7,329 unique studies; keyword matches 12 unique studies. Prior (of 4): whole sensor array 3; gradiometers only 1 (confirmed). Known-item recall 0.86 (same seven detectors). Read: the four priors above; state of the art [[2]](#ref-2), Sec. 3.4.1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, S., Zheng, L., Liang, J., Zhang, Z. “MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection.” *NeurIPS 2025 PNPL Competition Workshop; arXiv preprint*, 2026. arXiv:[2603.02255](https://arxiv.org/abs/2603.02255). Team I love silksong in the 2025 PNPL Competition. [wiki: arxiv-2603-02255-mebm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-02255-mebm/article.md)
2. <a id="ref-2"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Organisers' report of the final rankings on the competition holdout. [later]
3. <a id="ref-3"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS 2025 Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
4. <a id="ref-4"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 121-128. doi:[10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443v1 (1 Dec 2025, LibriBrain Workshop, NeurIPS 2025) with preliminary leaderboard numbers; Odyssey 2026 version reports the final ranking. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification) [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
5. <a id="ref-5"></a>Dash, D., Ferrari, P., Dutta, S., Wang, J. “NeuroVAD: Real-Time Voice Activity Detection from Non-Invasive Neuromagnetic Signals.” *Sensors*, 2020, 20(8), 2248. doi:[10.3390/s20082248](https://doi.org/10.3390/s20082248). [wiki: pmc-7218843-neurovad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7218843-neurovad/article.md)
6. <a id="ref-6"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *arXiv preprint; ICML 2025*, 2024. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
7. <a id="ref-7"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
8. <a id="ref-8"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)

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
- [`components/M05/meg-speech-activity-detector-sensor-set.csv`](../../components/M05/meg-speech-activity-detector-sensor-set.csv): M05 topic "meg-speech-activity-detector-sensor-set", every candidate paper with its decision (7329 slot-filled, 12 pattern match, usual design in 3, 6 read in full)
- [`components/M06/meg-speech-activity-detector-architecture.csv`](../../components/M06/meg-speech-activity-detector-architecture.csv): M06 topic "meg-speech-activity-detector-architecture", every candidate paper with its decision (7345 slot-filled, 12 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
