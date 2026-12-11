# Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model

Xiaojing Hao, Xiaoqi Lu, Dahua Yu. Network Modeling Analysis in Health Informatics and Bioinformatics 15:115, 2026 (published online 16 April 2026). DOI: [10.1007/s13721-025-00725-9](https://doi.org/10.1007/s13721-025-00725-9)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech, four direction words (public protocol) | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Per-subject training | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline, four cued words per condition | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel EEG; 84 electrodes weighted, others linked above r = 0.3 | High-density scalp EEG |  | ● Standard (–) |
| M06 Decoding | Differential entropy; correlation graph; METIS-coarsened Chebyshev graph convolution | Of 7 prior decoders on these recordings: shallow classifier on hand-crafted features | 4 of 8,995 | ● Standard (–) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set.) |
| M08 Output | One of four command labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Three incompatible descriptions of samples and split, none tied to a table | Of 6 classified priors: one partition tied to the results | 3 of 8,995 | ▼ Behind (–) |
| M13 Hardware & limits | Offline; 8.7% fewer FLOPs than without coarsening | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

On four-word inner speech in the Thinking Out Loud recordings [[1]](#ref-1) the 79.51% per-subject headline [[2]](#ref-2) has no shared measure: the higher earlier figures, 99.24% for an SVM chosen as the best of many feature and kernel combinations [[3]](#ref-3) and 81.13% with feature selection before 10-fold cross-validation [[4]](#ref-4), are no safer than the target's, and today a [concurrent] 90.23% on trial-level folds [[5]](#ref-5) faces a [concurrent] nested benchmark putting seven decoders at 23.0% to 25.2% against 25% chance [[6]](#ref-6). The changed component, METIS-coarsened Chebyshev graph convolution over differential-entropy features, is standard: it is taken unchanged from Defferrard et al. [[7]](#ref-7) and a pyramidal EEG emotion network [[8]](#ref-8), and no protocol-safe result shows it helps. Evaluation is behind: the paper gives three descriptions of its samples and split, an 80/20 split over ten seeds of "transient neural states" (Sec. 3.1), an 80/10/10 split of trials (Sec. 5.1) and one feature vector per trial (Sec. 4.1), and ties none to a table, while 3 of 6 classified earlier decoders state one partition tied to their results (Appendix). The state-of-the-art claim (Sec. 4.5, Sec. 7) therefore rests on an unidentified protocol.

## Against the field, component by component

### M06 Decoder: pyramid graph convolution on differential-entropy graphs

**Usual approach:** Of 7 earlier decoders on these recordings, 4 use hand-crafted features with a shallow classifier and none a graph network (Appendix) [[9]](#ref-9); the 3 earlier imagined-speech EEG decoders with an electrode graph feed graph features to conventional classifiers (Appendix) [[10]](#ref-10) [[11]](#ref-11) [[12]](#ref-12).

**State of the art:** The best per-participant figure on these recordings (2026) is 90.23% on trial-level folds [[5]](#ref-5) [concurrent], with phase features averaged across trials and 64.09% on unseen participants; the best imagined-speech graph decoder (2026) reaches 31.20% on unseen subjects of other recordings [[13]](#ref-13) [concurrent].

The graph network is new on these recordings and among imagined-speech graph decoders (Appendix), but that earns no design credit: the design is copied whole from the two cited sources [[7]](#ref-7) [[8]](#ref-8), and the only evidence that it helps, the 5.71-point drop without coarsening (Table 4)<!--calc-->, comes from the unidentified protocol and contradicts Sec. 1.3, which says the non-coarsened GCN keeps full accuracy. Standard. The feature is weaker than claimed: differential entropy is said to beat band power and coherence (Sec. 1.1), but neither is tested (Tables 2, 4), and it follows a 128-point moving average (Sec. 3.3.1) whose first spectral zero at 1024 Hz is 8 Hz<!--calc-->, strongly attenuating the beta band of Sec. 2.4, whose gamma band mostly lies above the 40 Hz band-pass of Sec. 3.1.

### M12 Evaluation: partition unit

**Usual approach:** 3 of 6 classified earlier decoders on these recordings state one partition tied to their results, at the trial level, and 1 holds out participants [[14]](#ref-14) (Appendix); the paper states three incompatible descriptions.

**State of the art:** Nested 5×5 cross-validation (2026) puts seven decoders at 23.0% to 25.2% against 25% chance [[6]](#ref-6) [concurrent].

The paper does not exclude that windows of one trial fall on both sides: a 2.5 s trial gives at least 20 smoothed 128-sample windows if they do not overlap<!--calc-->, and Sec. 3.1 counts such states as samples that "augment the sample size". A graph-free Bi-GRU at 72.4% (Table 2) is twice the 36.12% of a BiLSTM on raw signals under nested folds [[15]](#ref-15)<!--calc-->; with features and protocol both different, Table 2 does not show what the graph adds. The behind rule is met by Gasparini et al., Lopez-Bernal et al. and Tasin et al.; the best of them, Tasin et al., was read. This undoes two conclusions: the state-of-the-art claim (Sec. 4.5, Sec. 7), as the partition behind it is unidentified, and the superiority over the baselines (Sec. 5.4), as the 5.21-point margin over the graph-attention baseline (Table 2)<!--calc--> is one number per model with no spread, although ten seeds are claimed and subjects vary with SD 4.81 (Table 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four direction words (public protocol) | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-subject training | Per-participant training | – | standard |
| M04 Use-time action | Offline, four cued words per condition | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel EEG; 84 electrodes weighted, others linked above r = 0.3 | High-density scalp EEG | – | standard |
| M06 Processing and decoding | Differential entropy; correlation graph; METIS-coarsened Chebyshev graph convolution | Of 7 prior decoders on these recordings: shallow classifier on hand-crafted features (4) | 90.23%, per participant, trial-level folds [[5]](#ref-5) [concurrent] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four command labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Three incompatible descriptions of samples and split, none tied to a table | Of 6 classified priors: one partition tied to the results (3) | Nested cross-validation: 23.0-25.2%, chance 25% [[6]](#ref-6) [concurrent] | behind |
| M13 Device and cost | Offline; 8.7% fewer FLOPs than without coarsening | Offline analysis | – | standard |

## Where the claims outrun the evidence

- The Highlights claim priority for a pyramid GCN on this dataset, the Abstract disclaims it, and Sec. 4.5 and Sec. 7 claim state-of-the-art accuracy without citing the higher earlier figures on these recordings [[3]](#ref-3) [[4]](#ref-4).
- Table 3 gives a subject mean of 78.92% (SD 4.81), not 79.51%; Table 2 names no condition; the Fig. 4 caption makes the three conditions the classes.
- The regions taken from Nieto et al. name 13 electrodes (Sec. 3.3.5)<!--calc-->, yet 84 are called prior-selected (Sec. 4.2); the set and the 0.3 threshold were tuned on accuracy with no data split named (Sec. 3.3.5, 4.2).

## What the field needs next

- **M12:** rerun the network and its baselines with nested cross-validation that keeps each trial's windows together, beside the nested benchmark [[6]](#ref-6).
- **M06:** on that protocol, test the graph against a parameter-matched network on the same vectors.
- **M05:** select electrodes and threshold inside the training folds.

## Questions for the authors

- Which partition produced Tables 1 to 4, and can windows of one trial fall in both sets?
- Which differential-entropy definition (Sec. 2.4 or Sec. 3.3.2) was used?
- How were 84 electrodes obtained from the 13 named?
- Which condition does Table 2 report?

## Appendix: literature search

Window: prior = first public before 2025-10-16; [concurrent] 2025-10-16 to 2026-10-16 (target published online 2026-04-16, no earlier version found); [later] after 2026-10-16.

- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, plus a main-text search for the dataset name; every candidate included or excluded. Prior designs (of 7, labelled study by study; the two records of Radwan et al. merged): shallow classifier on hand-crafted features 4, convolutional or hybrid 2, recurrent 1, graph network 0. Priors: van den Berg et al. 2021 [[16]](#ref-16) (EEGNet; design from its description in later work, partition unclassified), Gasparini et al. 2022, Wei et al. 2022, Sun 2024, Lopez-Bernal et al. 2024, Tasin et al. 2024, Radwan et al. 2025. [Concurrent]: STCCA, the dual-branch model, BrainStack, an EMD-SVM study, the nested benchmark, Khan et al. 2026 and leakage-controlled linear baselines. The target cites one decoder in this population (Gasparini et al.) and the dataset descriptor. Same group: no earlier speech decoder. Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[14]](#ref-14), [[5]](#ref-5).
- M06, imagined-speech-eeg-graph-network-decoder. Inclusion rule: decoders of imagined, inner, covert or unspoken speech from scalp EEG whose classifier uses an electrode graph (graph signal processing or graph learning features, connectivity networks, learned graph convolution or attention); connectivity reported only as analysis, reviews, intracranial, MEG and fMRI work, attention decoding and lip-reading graph networks excluded. Slot-filled: 7,345 unique studies; keyword match: 26 unique studies (records and main text). Prior designs (of 3, labelled study by study): graph-derived features to a conventional classifier 3, learned graph convolution 0. The target cites no decoder in this population; its design sources lie outside it [[7]](#ref-7) [[8]](#ref-8). [Concurrent]: [[13]](#ref-13). Known-item recall 1.0 (3 of 3). Read: [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13).
- M12, thinking-out-loud-inner-speech-partition-unit. Inclusion rule: the first population; design compared: stated unit of the train and test partition (trials within participant, held-out participants, not stated). Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior designs (of 7, 6 labelled study by study): trial-level within participant 3, held-out participants 1, unit not stated 2, unclassified 1. Behind rule: 3 earlier studies state one partition tied to their results, which the target does not; best comparable work Tasin et al., read. Read: [[15]](#ref-15), [[9]](#ref-9), [[4]](#ref-4), [[3]](#ref-3), [[14]](#ref-14), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor (bioRxiv 2021-04), trials per condition (Table 4); cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
2. <a id="ref-2"></a>Hao, X., Lu, X., Yu, D. “Constructing differential entropy feature graphs with prior knowledge for inner-speech EEG analysis using a pyramid GCN model.” *Network Modeling Analysis in Health Informatics and Bioinformatics*, 2026, 15, 115. doi:[10.1007/s13721-025-00725-9](https://doi.org/10.1007/s13721-025-00725-9). Target. Version of record, published online 16 April 2026. [concurrent] [wiki: cogneuro-00725-degraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cogneuro-00725-degraph/article.md)
3. <a id="ref-3"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions, four Thinking Out Loud words; best of many IMF and kernel combinations, partition unit not stated (Table 6); not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
4. <a id="ref-4"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; stacked logistic-regression ensemble, per-subject 10-fold cross-validation run after per-subject MRMR feature selection; not cited by the target. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
5. <a id="ref-5"></a>Abdalla, H. E. M., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Concurrent; version 1 posted 7 November 2025 on other recordings; the Thinking Out Loud result (90.23% per participant, 5-fold; 64.09% cross-subject; phase features averaged across trials) is in version 3 (5 October 2026). [concurrent] [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
6. <a id="ref-6"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Concurrent; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4). [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
7. <a id="ref-7"></a>Defferrard, M., Bresson, X., Vandergheynst, P. “Convolutional Neural Networks on Graphs with Fast Localized Spectral Filtering.” *Advances in Neural Information Processing Systems 29*, 2016. arXiv:[1606.09375](https://arxiv.org/abs/1606.09375). Prior; Chebyshev spectral graph convolution with graph coarsening and pooling; cited by the target.
8. <a id="ref-8"></a>Jin, M., Du, C., He, H., Cai, T., Li, J. “PGCN: Pyramidal Graph Convolutional Network for EEG Emotion Recognition.” *IEEE Transactions on Multimedia*, 2024, 26, 9070-9082. doi:[10.1109/TMM.2024.3385676](https://doi.org/10.1109/TMM.2024.3385676). Prior; pyramidal graph convolutional network for EEG emotion recognition; cited by the target.
9. <a id="ref-9"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inter-trial coherence features with SVM and kNN, 5-fold cross-validation; not cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
10. <a id="ref-10"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Prior; graph signal processing and graph learning features with SVMs, three imagined words plus rest. [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)
11. <a id="ref-11"></a>Mohan, A., Anand, R. S. “Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models.” *Research Square preprint*, 2024. doi:[10.21203/rs.3.rs-4809756/v1](https://doi.org/10.21203/rs.3.rs-4809756/v1). Prior; functional connectivity graph features to conventional classifiers and a CNN. [wiki: doi-10.21203-rs.3.rs-4809756-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-4809756-v1/article.md)
12. <a id="ref-12"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Prior; PLV and PLI connectivity networks as input to conventional models. [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
13. <a id="ref-13"></a>Duraisamy, S., Leiva, L. A. “Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding.” *Proc. Interspeech 2026*, 2026, 4790-4795. doi:[10.21437/Interspeech.2026-2884](https://doi.org/10.21437/Interspeech.2026-2884). Concurrent; channel-wise graph attention, leave-one-subject-out. [concurrent] [wiki: isca-duraisamy26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy26_interspeech/article.md)
14. <a id="ref-14"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; held-out-subject and per-subject results on Thinking Out Loud; not cited by the target. [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
15. <a id="ref-15"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM on the four Thinking Out Loud words, per-subject cross-validation on trials; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
16. <a id="ref-16"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on the four Thinking Out Loud words; not cited by the target.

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
- [`components/M06/imagined-speech-eeg-graph-network-decoder.csv`](../../components/M06/imagined-speech-eeg-graph-network-decoder.csv): M06 topic "imagined-speech-eeg-graph-network-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
