# MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification

Xabier de Zuazo, Ibon Saratxaga, Eva Navas. Odyssey 2026, pp. 121-128. [doi:10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18) · [arXiv:2512.01443](https://arxiv.org/abs/2512.01443)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LibriBrain training sessions (audiobook listening, one participant) | Listening to stories or syllables, several participants |  | ● Standard (Official Standard-track training data only.) |
| M02 Teacher signal | Speech/silence and 39 phoneme labels from the benchmark | Stimulus-aligned unit labels |  | ● Standard (Class weighting by inverse square root of counts.) |
| M03 Train / calibrate | Per-window instance normalization | Pooled-statistics z-score; of 5 prior | 5 of 5 | ● Standard (Gain stated as over +200% with no base scores.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Phoneme task scored on 100-trial averages; single-trial 5.37% (Table 4).) |
| M05 Sensing | 306-channel MEG, 250 Hz, one participant | Whole-head MEG |  | ● Standard (One participant.) |
| M06 Decoding | Conformer on raw windows, five-seed majority vote for phonemes | Linear classifier on epochs; of 5 prior | 4 of 5 | ▲ Ahead (Beats SEANet encoder on speech, 87.59 vs 79.67 over ten seeds; no non-Conformer phoneme baseline.) |
| M07 Runtime aids | None (argmax per window) | None |  | – Not applicable (No language model.) |
| M08 Output | Speech/silence and phoneme class | Unit class |  | ● Standard (Speech output smoothed to remove segments under 240 ms.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark voice-activity and phoneme alignments | Stimulus annotations |  | ● Standard (No new reference.) |
| M12 Evaluation | Official splits, ten seeds, Wilcoxon tests | One score per system |  | ● Standard (Ensemble scored on holdout, ablations on test; holdout set of each score not always named.) |
| M13 Hardware & limits | Offline GPU training and evaluation | Offline |  | – Not applicable (No real-time or device evaluation.) |

</details>

## Verdict

No result on this benchmark predates the paper's six-month window: at first public it reported 65.83% phoneme and 88.90% speech F1-macro on the preliminary public-leaderboard holdout, against the [concurrent] organiser reference models at 60.39% and 68.04% [[1]](#ref-1) and a public-leaderboard leader at 73.82% and 91.66% (arXiv v1, Table 1) [[2]](#ref-2); today its later submission is first on the independent final-ranking holdout for Standard-track phonemes at 73.6%, 0.6 points above BrainWatson's 73%, while the Standard-track speech winner reaches 92.18% [[3]](#ref-3). The Conformer decoder (M06) is ahead: none of the five earlier MEG classifiers of perceived speech units used one (Appendix), and on speech detection it beats the SEANet-style encoder of the closest prior design [[4]](#ref-4) by 87.59 to 79.67 F1-macro over ten seeds (Table 2). Per-window instance normalization (M03) is standard: new against the five priors, but its stated gain has no base scores. The phoneme win is not shown to come from the Conformer: no non-Conformer phoneme baseline is reported, and the isolated gain is five-seed majority voting.

## Against the field, component by component

### M06 Decoder: Conformer on raw MEG windows

**Usual approach:** Before this paper, 4 of the 5 earlier MEG classifiers of perceived speech units used linear decoders: linear SVM [[5]](#ref-5), ridge regression [[6]](#ref-6), LDA [[7]](#ref-7) and Elastic Net, best in the same group's phone-pair study [[8]](#ref-8); the fifth used a SEANet-based convolutional encoder for speech detection and voicing [[4]](#ref-4); none used a Conformer (Appendix).

**State of the art:** The final 2025 ranking puts this system first on Standard-track phonemes at 73.6%, with the state-space MEGState second at 73% [[3]](#ref-3), [[9]](#ref-9) [concurrent]; for speech detection the Standard-track best is 92.18% and the Extended-track best 95.6% [[3]](#ref-3); the paper's 88.90% sits just above the 88.89% tenth-place entry (Table 1).

On speech detection the Conformer scores 87.59±0.70 F1-macro on test against 79.67±0.50 for SEANet, the encoder family of the closest prior [[4]](#ref-4), with the same data, windows and ten seeds (Table 2; W=0, p=0.002). The gap is several times the seed spread<!--calc-->, though from one participant. The final margin over MEGState is 0.6 points [[3]](#ref-3), within the single-model seed spread of ±1.77 (Sec. 6), so the order of the two teams is not shown to be stable<!--calc-->. Both ensembled five models, on different sets: 55.09 (set unstated) to 73.60 here, 55.74 to 68.41 for MEGState [[9]](#ref-9); the organisers attribute about +13 points across teams to majority voting [[3]](#ref-3). Verdict: ahead, for a design first made to work on this task and shown on speech detection; the phoneme ranking is not attributable to it, and the custom Conformer beats Conformer Small only by 44.29 to 44.09 (Table 3; p=0.844).

### M03 Input normalization: per-window instance normalization

**Usual approach:** All 5 earlier studies z-scored with statistics pooled over a baseline [[5]](#ref-5), a training set [[6]](#ref-6), [[7]](#ref-7), a batch [[4]](#ref-4) or a recording and phone pair [[8]](#ref-8); per-window normalization appears in 0 of 5 (Appendix).

**State of the art:** In 2026 the organisers named instance-level normalization as critical for holdout generalization in the winning team [[3]](#ref-3) [later]; the [concurrent] MEBM systems also normalize each segment separately [[10]](#ref-10), [[11]](#ref-11).

The paper states that instance normalization improved holdout generalization by "over +200%", against +17.8% for batch and +88.2% for layer normalization (Sec. 6), with no base scores, split or seed count. Its diagnosis shows why: holdout windows have a bimodal RMS distribution with a peak near 0.08 and mean 0.64±0.22, against 0.51±0.09 on test (Sec. 7.4, Fig. 7), so the step corrects a scale shift specific to this holdout. Verdict: standard; the departure is real but its size is not anchored.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LibriBrain training sessions (audiobook listening, one participant) | Listening to stories or syllables, several participants | – | standard |
| M02 Training-only supervision | Speech/silence and 39 phoneme labels from the benchmark | Stimulus-aligned unit labels | – | standard |
| M03 Training and adaptation | Per-window instance normalization | Pooled-statistics z-score; of 5 prior (5) | Phoneme Standard track 73.6% (this paper), MEGState 73%; speech Standard 92.18%, 2026 [[3]](#ref-3) | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 306-channel MEG, 250 Hz, one participant | Whole-head MEG | – | standard |
| M06 Processing and decoding | Conformer on raw windows, five-seed majority vote for phonemes | Linear classifier on epochs; of 5 prior (4) | Phoneme Standard track 73.6% (this paper), MEGState 73%; speech Standard 92.18%, 2026 [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None (argmax per window) | None | – | not applicable |
| M08 Output | Speech/silence and phoneme class | Unit class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark voice-activity and phoneme alignments | Stimulus annotations | – | standard |
| M12 Evaluation | Official splits, ten seeds, Wilcoxon tests | One score per system | – | standard |
| M13 Device and cost | Offline GPU training and evaluation | Offline | – | not applicable |

## Where the claims outrun the evidence

- The phoneme baseline has three values. The Odyssey Table 1 lists the official Baseline at 6.10%; arXiv v1 lists 60.39% for the same row, which matches the competition reference model [[1]](#ref-1); the organisers' report gives 44% [[3]](#ref-3). The ensemble gain also moves from +15.4% (v1) to +33.6%.
- "A key step toward scalable brain-computer interfaces" (Abstract) rests on windows averaged over 100 trials. Without averaging, the same backbone scores 5.37±0.21 F1-macro on test (Table 4), close to the 5.38% best single-trial hidden-track score on the holdout [[3]](#ref-3), against chance of 2.6% for balanced classes. The authors concede single-subject data (Sec. 8).
- The Odyssey Table 1 does not name its holdout set: v1 scored the public-leaderboard holdout, final rankings used an independent one [[3]](#ref-3), yet 88.90% speech appears in both versions.

## What the field needs next

- M06: a phoneme comparison of Conformer, convolutional and state-space decoders with ensemble size, averaging and seeds fixed, to say which backbone carries the score.
- M03: holdout F1-macro with and without instance normalization, with base scores, on a second listener.

## Questions for the authors

- Which split gives 55.09±1.77, and which base scores produce the "+200%", "+17.8%" and "+88.2%" figures?
- Why does the Odyssey Table 1 list the phoneme Baseline at 6.10% when v1 lists 60.39%?
- How does SEANet score on the phoneme task?

## Appendix: literature search

Window: prior = first public before 2025-06; [concurrent] 2025-06 to 2026-06; [later] after 2026-06, by month (target first public 1 Dec 2025, arXiv:2512.01443v1). LibriBrain [[12]](#ref-12) and the competition description [[1]](#ref-1) appeared in June 2025 and are [concurrent]; the organisers' report [[3]](#ref-3) appeared in November 2026 and is [later]. One population for M03 and M06. Inclusion rule: classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity from non-invasive MEG recorded during listening; word, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions merged by title; every work the target cites and works cited by included studies screened by the same rule. Records screened: 77 (54 keyword matches on title and index text, 23 added from the LibriBrain screen and reference lists); excluded 62; included 15 records, 13 unique studies besides the target: prior 5, [concurrent] 6, [later] 2; unclassified 0. Prior studies: Beach et al. 2021, Gwilliams et al. 2022 and Jayalath et al. 2024 (both read from their published texts), MEG-MASC 2023, de Zuazo et al. 2025.

- M06, perceived-speech-meg-unit-classifier-architecture. Inclusion rule: the population above; design compared: classifier family. Slot-filled: 7,345 unique studies; keyword matches 46 unique studies. Prior (of 5): linear classifier best or only 4; SEANet-based convolutional encoder 1; attention-based encoder tested 1; Conformer 0 (confirmed). Known-item recall 0.78 (7 of 9 MEG speech-unit and speech-activity classifiers; Jayalath 2024 and MEG-MASC added from reference lists). Deciding priors read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). State of the art [[3]](#ref-3), Table 1; [[9]](#ref-9), Table 1.
- M03, perceived-speech-meg-input-normalization. Inclusion rule: the population above; design compared: normalization statistics. Slot-filled: 1,526 unique studies; keyword matches 46 unique studies. Prior (of 5): pooled-statistics z-score 5; per-window instance normalization 0 (confirmed). Read: the five priors above and [[10]](#ref-10); state of the art [[3]](#ref-3), Sec. 3.4.2.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS 2025 Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
2. <a id="ref-2"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 121-128. doi:[10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443v1 (1 Dec 2025, LibriBrain Workshop, NeurIPS 2025) with preliminary leaderboard numbers; Odyssey 2026 version reports the final ranking. [concurrent] [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
3. <a id="ref-3"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Organisers' report of the final rankings on the competition holdout. [later]
4. <a id="ref-4"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *arXiv preprint; ICML 2025*, 2024. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
5. <a id="ref-5"></a>Beach, S. D., Ozernov-Palchik, O., May, S. C., Centanni, T. M., Gabrieli, J. D. E., Pantazis, D. “Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks.” *Neurobiology of Language*, 2021, 2(2), 254-279. doi:[10.1162/nol_a_00034](https://doi.org/10.1162/nol_a_00034). [wiki: pmc-8360503-meg-subphonemic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-meg-subphonemic/article.md) [wiki: doi-10.1162-nol_a_00034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-nol_a_00034/article.md)
6. <a id="ref-6"></a>Gwilliams, L., King, J., Marantz, A., Poeppel, D. “Neural dynamics of phoneme sequences reveal position-invariant code for content and order.” *Nature Communications*, 2022, 13, 6606. doi:[10.1038/s41467-022-34326-1](https://doi.org/10.1038/s41467-022-34326-1).
7. <a id="ref-7"></a>Gwilliams, L., Flick, G., Marantz, A., Pylkkänen, L., Poeppel, D., King, J. “Introducing MEG-MASC a high-quality magneto-encephalography dataset for evaluating natural speech processing.” *Scientific Data*, 2023, 10, 862. doi:[10.1038/s41597-023-02752-5](https://doi.org/10.1038/s41597-023-02752-5). [wiki: pmc-10695966-megmasz](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10695966-megmasz/article.md)
8. <a id="ref-8"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding phone pairs from MEG signals across speech modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Same group; prior. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
9. <a id="ref-9"></a>Suzuki, S., Hsu, C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *arXiv preprint (LibriBrain Competition 2025, NeurIPS 2025)*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). BrainWatson team; second in the Standard-track phoneme ranking. [concurrent] [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
10. <a id="ref-10"></a>Li, S., Zheng, L., Liang, J., Zhang, Z. “MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection.” *arXiv preprint*, 2026. arXiv:[2603.02255](https://arxiv.org/abs/2603.02255). [concurrent] [wiki: arxiv-2603-02255-mebm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-02255-mebm/article.md)
11. <a id="ref-11"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). [concurrent] [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
12. <a id="ref-12"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [concurrent] [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/perceived-speech-meg-input-normalization.csv`](../../components/M03/perceived-speech-meg-input-normalization.csv): M03 topic "perceived-speech-meg-input-normalization", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/perceived-speech-meg-unit-classifier-architecture.csv`](../../components/M06/perceived-speech-meg-unit-classifier-architecture.csv): M06 topic "perceived-speech-meg-unit-classifier-architecture", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark confirms earlier reports that LaBraM gains nothing on speech EEG; decoders sit far below same-corpus results; test-subject early stopping.
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score; no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
