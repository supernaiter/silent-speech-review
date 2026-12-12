# A hybrid neural network based on the small-world network for inner speech recognition

Sichu Sun. Applied and Computational Engineering 42:254-262 (Proceedings of the 2023 International Conference on Machine Learning and Automation), 2024. DOI: [10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech, four words | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Training pool not stated | Per-participant training |  | ✕ Not reported (Scores per participant; model per participant or pooled not stated.) |
| M04 Use-time act | Offline, four words, 10 subjects | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel EEG, all channels | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | BSA spikes, small-world Izhikevich layer on electrode positions, CNN readout | Of 4 prior on Thinking Out Loud: hand-crafted features with a shallow classifier | 3 of 4 | ● Standard (Closely related brain-coordinate small-world spiking design on EEG since 2021 [@kumarasinghe2021brain]; no ablation of the spiking layer.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Partition, test size and runs not stated | Of 4 prior on Thinking Out Loud: per-subject folds stated | 1 of 4 | ✕ Not reported (Undoes the comparison of Table 2.) |
| M13 Hardware & limits | Offline; no runtime; no code | Offline analysis |  | ✕ Not reported ('Rapid' aim without timing.) |

</details>

## Verdict

At first public in February 2024 the paper's 27.66% mean four-word accuracy on the Thinking Out Loud recordings [[1]](#ref-1), [[2]](#ref-2) was well below the best earlier figures with a stated partition, 36.1% for a BiLSTM on raw signals under per-subject nested cross-validation [[3]](#ref-3) and 29.67% for EEGNet on left-hemisphere channels [[4]](#ref-4), and level with weaker baselines at 25.8% to 27.9% [[3]](#ref-3), [[5]](#ref-5); today the best per-participant figure is 90.23% under 5-fold cross-validation [[6]](#ref-6), and 54.13% with feature selection inside the training folds [[7]](#ref-7). The changed decoder, a small-world spiking layer read out by a CNN, is standard: it is the first spiking decoder on these recordings (0 of 4 priors, Appendix), but a closely related brain-coordinate, small-world spiking design was applied to scalp EEG in 2021 [[8]](#ref-8), and no run shows that the spiking layer adds anything. The claim of above-chance decoding that compares well with LSTM and EEGNet (Sec. 5.3, Table 2) does not hold: the LSTM row is the weaker network of its source, the EEGNet row comes from six-word recordings with 16.67% chance [[9]](#ref-9), and no test size or significance test backs a 2.66-point margin over chance<!--calc-->.

## Against the field, component by component

### M06 Decoder: small-world spiking layer with a CNN readout

**Usual approach:** Of the four earlier decoders on these recordings (Appendix), three run hand-crafted features through a shallow classifier [[3]](#ref-3), [[10]](#ref-10), [[5]](#ref-5) and two run EEGNet or recurrent networks on the signals [[4]](#ref-4), [[3]](#ref-3); none uses spiking units. The paper instead feeds Ben's Spiker Algorithm (BSA) spikes to Izhikevich neurons wired as a small-world network on the electrode positions, then a CNN (Secs. 4.2, 5.1).

**State of the art:** 90.23% per participant under 5-fold cross-validation (2026) [[6]](#ref-6); the best earlier figure with a stated partition was 36.1% [[3]](#ref-3), 8.44 points above this paper<!--calc-->, while Wei et al. report 99.24% without stating how trials were split [[10]](#ref-10).

The design has an EEG precedent. NeuCube, as used by Kumarasinghe et al. [[8]](#ref-8) for kinematics regression, places spiking neurons in 3D brain-atlas coordinates, wires them "using the small-world connectivity principle", lists BSA among its encoders, and learns without labels before a supervised readout; neuron model and readout differ, and the paper does not cite it. What is new is the transfer to inner speech, and there it falls well below the best figures on these recordings. Two of the three readouts of the spiking layer score below chance, which the author attributes to the task (Sec. 5.2). No ablation removes the spiking layer or replaces small-world with random wiring, so the "physiologically plausible" network (Sec. 4.1) is a description, not a measured gain. Standard.

### M12 Evaluation: test partition and the comparison table

**Usual approach:** Of the four earlier decoders on these recordings, one states nested per-subject folds for its networks and four folds of 118 to 142 test trials for its SVM and XGBoost [[3]](#ref-3), one pools subjects [[5]](#ref-5), one states no partition [[10]](#ref-10) (Appendix). The paper states no partition, no test-set size and no repeated runs (Secs. 4.3, 5.1 to 5.3).

**State of the art:** 54.13% within subject with in-fold feature selection and 30 repeated runs (2026) [[7]](#ref-7); one seven-decoder nested benchmark (2026) stays at 25.2% balanced accuracy or below, chance 25% [[11]](#ref-11).

This gap undoes the conclusion that the network "exceeds mere probabilistic outcomes" and so shows that hybrid networks are feasible (Sec. 5.3). Table 2 sets 27.66% against "LSTM 27.20" and "EEGNet 24.90". The first is the LSTM row of Gasparini et al., whose BiLSTM on the same input reached 36.1% (their Table 1). The second is Cooney et al. on six imagined words from other recordings [[9]](#ref-9), as the text concedes ("data from the Imagined Speech dataset"). EEGNet on left-hemisphere channels of the same recordings had reached 29.67% [[4]](#ref-4), so even on the same recordings the table places the network below both cited architectures. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four words | Cued inner speech | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Training pool not stated | Per-participant training | – | not reported |
| M04 Use-time action | Offline, four words, 10 subjects | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel EEG, all channels | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | BSA spikes, small-world Izhikevich layer on electrode positions, CNN readout | Of 4 prior on Thinking Out Loud: hand-crafted features with a shallow classifier (3) | 90.23%, per participant, 5-fold CV [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Partition, test size and runs not stated | Of 4 prior on Thinking Out Loud: per-subject folds stated (1) | 54.13%, in-fold feature selection [[7]](#ref-7) [later]; at most 25.2% in one nested benchmark [[11]](#ref-11) [later] | not reported |
| M13 Device and cost | Offline; no runtime; no code | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Mean recall (38.90%) is 11.24 points above mean accuracy (27.66%) in Table 1<!--calc-->; for participant 6, recall is 46.67% against 28.70% accuracy. With four cued words, macro recall should be close to accuracy; an 11-point gap points to very unequal test classes or an inconsistent metric computation, and no class counts are given<!--calc-->.
- Participant 7 scores 23.33%, below chance (Table 1), yet the Abstract says the approach "outperforms random chance".
- The Abstract states an aim of "rapid" classification, but Sec. 4 and Sec. 5 give no runtime figure.
- The author concedes that individual differences and language-region channels were left unstudied (Sec. 6).

## What the field needs next

- M06: the same CNN on BSA spikes or raw signals without the spiking layer, and the spiking layer with random wiring, in the same folds.
- M12: per-subject nested cross-validation with stated test sizes and a permutation test, reported beside [[11]](#ref-11).
- M12: baselines, including the BiLSTM of [[3]](#ref-3), rerun in the same folds.

## Questions for the authors

- How were trials split into training and test sets, and how many test trials did each participant have?
- Was one model trained per participant or one model for all ten?
- How can mean recall exceed mean accuracy by more than ten points on four words?

## Appendix: literature search

Window: prior = first public before 2023-08-23; [concurrent] 2023-08-23 to 2024-08-23; [later] after 2024-08-23 (target first public 2024-02-23, online).

- M06, thinking-out-loud-inner-speech-decoder-family (topic table, append-only). Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, plus a main-text search for the dataset name; every candidate included or excluded. Prior designs at the target's date (of 4, labelled study by study): hand-crafted features with a shallow classifier 3 ([[3]](#ref-3), [[10]](#ref-10), [[5]](#ref-5), the last as reported by [[12]](#ref-12)); network on the signals 2 ([[4]](#ref-4), from the listing in [[3]](#ref-3), and [[3]](#ref-3)); spiking or brain-coordinate network 0. [Concurrent]: [[13]](#ref-13). [Later]: [[12]](#ref-12), [[6]](#ref-6), [[11]](#ref-11), [[7]](#ref-7) and five others; two theses of 2026 are date unresolved. Decoders cited by the target on other recordings (Cooney et al. 2020 [[9]](#ref-9), Wang et al. 2013, Sereshkeh et al. 2017, Abdulghani et al. 2022) are excluded by the rule. Known-item recall 1.0 (1 of 1 same-dataset decoder cited by the target and held in the collection; van den Berg et al. 2021 has no record).
- M06, spiking-neural-network-decoder (topic table, append-only). Inclusion rule: studies that decode speech, language or other neural or articulatory signals with a spiking network as classifier or encoder; Siamese networks, the SNNS simulator, reviews, editorials and neuromorphic sensing without a spiking decoder excluded; versions merged. Slot-filled: 7,345 unique studies; keyword match: 29 unique studies, every candidate included or excluded. Prior designs at the target's date (of 4): spiking decoder of speech-related neural signals 0; event-camera lip reading 1; non-speech neural decoding 3, of which a brain-coordinate small-world spiking reservoir on scalp EEG 1 ([[8]](#ref-8), read). The target's spiking reference (Loiselle et al. 2005) is acoustic speech recognition and is excluded.
- M12, thinking-out-loud-inner-speech-partition-unit (topic table, append-only). Inclusion rule: the population of the first topic; design compared: the stated partition unit and test-set size. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior designs (of 4): per-subject folds stated 1 ([[3]](#ref-3)); subjects pooled 1 ([[5]](#ref-5)); partition unit not stated 1 ([[10]](#ref-10), 99.24%); no record 1 ([[4]](#ref-4)). Read: [[3]](#ref-3), [[10]](#ref-10), [[11]](#ref-11), [[7]](#ref-7). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sun, S. “A hybrid neural network based on the small-world network for inner speech recognition.” *Applied and Computational Engineering (Proceedings of the 2023 International Conference on Machine Learning and Automation)*, 2024, 42, 254-262. doi:[10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786). Target; published online 23 February 2024. [wiki: doi-10.54254-2755-2721-42-20230786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.54254-2755-2721-42-20230786/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor of the Thinking Out Loud recordings (bioRxiv 2021-04); cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM 27.2% and BiLSTM 36.1% on raw data from all channels (Table 1), per-subject nested cross-validation for the networks, four-fold splits for SVM and XGBoost; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on left-hemisphere channels of the four Thinking Out Loud words, 29.67% as listed by Gasparini et al. (Table 3); cited by the target.
5. <a id="ref-5"></a>Merola, N. R., Venkataswamy, N. G., Imtiaz, M. H. “Can Machine Learning Algorithms Classify Inner Speech from EEG Brain Signals?.” *2023 IEEE World AI IoT Congress (AIIoT)*, 2023, 466-470. doi:[10.1109/AIIoT58121.2023.10174580](https://doi.org/10.1109/AIIoT58121.2023.10174580). Prior; random forest, SVM and kNN on the Thinking Out Loud recordings, 27.5%, 33.9% and 25.8% with subjects pooled, as reported by Radwan et al. 2025; not cited by the target.
6. <a id="ref-6"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; dual-branch phase-locking network; Thinking Out Loud added in version 3 (5 October 2026), 90.23% per participant, 5-fold cross-validation. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
7. <a id="ref-7"></a>Karakaş, M. F. “Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach.” *Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi*, 2026, 34(1), 2156-2166. doi:[10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961). Later; EMD-hybrid SVM on Thinking Out Loud, 54.13% within subject, 10-fold cross-validation repeated 30 times, feature selection inside training folds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-brain-signals-for-inner-speech-eeg-signal-sub-band-decomposition-and-machine-learning-appro) [wiki: doi-10.31796-ogummf.1871961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31796-ogummf.1871961/article.md)
8. <a id="ref-8"></a>Kumarasinghe, K., Kasabov, N., Taylor, D. “Brain-inspired spiking neural networks for decoding and understanding muscle activity and kinematics from electroencephalography signals during hand movements.” *Scientific Reports*, 2021, 11, 2486. doi:[10.1038/s41598-021-81805-4](https://doi.org/10.1038/s41598-021-81805-4). Prior; NeuCube-based spiking network on scalp EEG: brain-atlas 3D reservoir, small-world initial connectivity, unsupervised STDP before a supervised readout; not cited by the target. [wiki: pmc-7844055-spikingkinematics](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7844055-spikingkinematics/article.md)
9. <a id="ref-9"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; EEGNet 24.90% on six imagined words of the Coretto recordings, chance 16.67%; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
10. <a id="ref-10"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions, four Thinking Out Loud words, 99.24% (Table 6), partition unit not stated; not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
11. <a id="ref-11"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
12. <a id="ref-12"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Later; tree-ensemble decoders on Thinking Out Loud; its related work reports Merola et al. 2023. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
13. <a id="ref-13"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Concurrent; inter-trial coherence templates with SVM and kNN on Thinking Out Loud. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploring-inter-trial-coherence-for-inner-speech-classification-in-eeg-based-brain-computer-interfac) [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)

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
- [`components/M06/spiking-neural-network-decoder.csv`](../../components/M06/spiking-neural-network-decoder.csv): M06 topic "spiking-neural-network-decoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 3, 3 read in full)
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
