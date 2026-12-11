# Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces

A. Nayeemulla Khan, A. Shahina, Mythreya Kesavan, B. Mitul Krishna, P. Likhith Venkat. Research Square preprint, 2026 (posted 7 April 2026). DOI: [10.21203/rs.3.rs-8963357/v1](https://doi.org/10.21203/rs.3.rs-8963357/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech of four Spanish direction words (public protocol) | Cued inner speech |  | ● Standard (Protocol of the public recordings.) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Pooled training on all participants, then per-participant fine-tuning | Per-participant training |  | ● Standard (Wei et al. 2022 also report pooled and individual schemes [@wei2022inner].) |
| M04 Use-time act | Offline, four cued words; second dataset is four-class motor imagery | Offline cued inner speech, closed set |  | ● Standard (BCI IV 2a is motor imagery (Sec. 3.1.2), not inner speech.) |
| M05 Sensing | 128-channel scalp EEG; 22-channel EEG (BCI IV 2a); five-channel Emotiv data without results | High-density scalp EEG |  | ● Standard (Emotiv recordings described, no result reported (Sec. 3.1.2).) |
| M06 Decoding | LSTM, BLSTM and Transformer on normalised EEG; hard voting and weighted averaging | Of 7 prior decoders on these recordings: hand-crafted features with a shallow classifier | 4 of 8,995 | ● Standard (Imagined-speech EEG transformer since 2021 [@lee2021eegtransformer]; conformer and stacked ensemble on these recordings before [@radwan2025stochasticity] [@tasin2024ensemble].) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set.) |
| M08 Output | One of four class labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Pooled and per-participant models; partition unit, window and test counts not stated; held-out participants about 25% (text only) | Of 6 classified prior decoders: trial-level partition stated for the reported scores | 3 of 8,995 | ▼ Behind (3 of 6 earlier studies state a trial-level partition and 1 holds out participants; the target states none and reports 42,932 test samples against 2,236 inner-speech trials.) |
| M13 Hardware & limits | Offline; 1 to 1.2 s per time step, hardware not named | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

On the four Thinking Out Loud words the headline was level per participant (98.81% against 99.24%, SD 0.95) and below pooled (96.43% against 99.67%) with a 2022 SVM whose figures are the best of a kernel and feature search under comparable schemes [[1]](#ref-1), [[2]](#ref-2); today the best reported per-participant figure is a [concurrent] 90.23% with five trial-level folds [[3]](#ref-3), while a [concurrent] nested benchmark puts seven decoders at 23.0% to 25.2% against 25% chance [[4]](#ref-4), the level of the authors' own unseen-participant test (Sec. 4). The changed component, a transformer plus a vote over three sequence models, is standard: a transformer for imagined-speech EEG dates from 2021 [[5]](#ref-5), a conformer had been run on these recordings [[6]](#ref-6) and a stacked ensemble in 2024 [[7]](#ref-7). Evaluation is behind: three of six classified earlier studies state a trial-level partition for their scores and a fourth holds out participants (Appendix), while this paper states no partition unit for any table, and its confusion matrix holds 19 times more test samples than the dataset has inner-speech trials<!--calc-->. The Abstract's claim of confident multi-class use does not hold; the numbers fit recognition of segments from trials the model has partly seen<!--calc-->.

## Against the field, component by component

### M06 Decoder: transformer and classifier voting

**Usual approach:** Four of the seven earlier decoders on these recordings use hand-crafted features with a shallow classifier; one adds a conformer feature extractor [[6]](#ref-6), and one stacks five logistic regressions (81.13% per participant, trial-level folds) [[7]](#ref-7) (Appendix).

**State of the art:** Per participant with five trial-level folds, a [concurrent] dual-branch model (2026) reports 90.23% [[3]](#ref-3); the [concurrent] self-attention model STCCA reaches 45.45% [[8]](#ref-8); on unseen participants the best earlier figure is 32% [[6]](#ref-6).

EEG-Transformer classified 13 imagined-speech classes at 35.07% in 2021 [[5]](#ref-5), the authors cite four EEG transformers themselves (References), and the LSTM and BLSTM branches repeat Table 4's comparator on the same recordings [[9]](#ref-9). The ensemble adds 0.11 points over the transformer alone<!--calc-->, and the text puts the voting ensemble at "around 91%" (Sec. 4) while Table 1 gives 96.54%. The authors concede the ensembles "were not fully integrated into the system" (Sec. 5). Verdict: standard.

### M12 Evaluation: partition unit

**Usual approach:** Of six classified earlier decoders on these recordings, three cross-validate on trials within each participant and one holds out participants in a stated split; two state no partition unit, one of them the 2022 SVM (Appendix). Table 4's comparator tested 118 to 142 trials per fold [[9]](#ref-9).

**State of the art:** The strictest protocol is a [concurrent] benchmark (2026) with subject-specific nested cross-validation; it puts seven decoders at 23.0% to 25.2% balanced accuracy on the four words, chance 25% [[4]](#ref-4), against 90.23% reported with plain trial-level folds [[3]](#ref-3).

The LSTM confusion matrix (Fig. 10) sums to 42,932 test samples with a diagonal of 91.30%, matching the 91.29% of Table 1<!--calc-->. The dataset holds 2,236 inner-speech trials and 5,640 over all three conditions [[10]](#ref-10), so the test samples must be sub-trial units (on average at least 7.6 to 19 per trial) unless results were summed over repeated passes, which the paper does not mention<!--calc-->; Table 3 times the models "for a single time step". No window, split, seed or condition set is given (Secs. 3.2, 4). With segments of one trial on both sides of a random split, the "subject-independent" label, the Table 4 comparison and the Abstract's claim of confident multi-class use fail; the paper's own unseen participants give about 25% (Sec. 4). Verdict: behind, against the best comparable work: three earlier studies state a trial-level partition; the best (81.13%) [[7]](#ref-7) was read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech of four Spanish direction words (public protocol) | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Pooled training on all participants, then per-participant fine-tuning | Per-participant training | – | standard |
| M04 Use-time action | Offline, four cued words; second dataset is four-class motor imagery | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel scalp EEG; 22-channel EEG (BCI IV 2a); five-channel Emotiv data without results | High-density scalp EEG | – | standard |
| M06 Processing and decoding | LSTM, BLSTM and Transformer on normalised EEG; hard voting and weighted averaging | Of 7 prior decoders on these recordings: hand-crafted features with a shallow classifier (4) | 90.23%, four words, per participant, five trial-level folds [[3]](#ref-3) [concurrent] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four class labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Pooled and per-participant models; partition unit, window and test counts not stated; held-out participants about 25% (text only) | Of 6 classified prior decoders: trial-level partition stated for the reported scores (3) | Subject-specific nested 5x5 cross-validation: 23.0-25.2% balanced accuracy, chance 25% [[4]](#ref-4) [concurrent] | behind |
| M13 Device and cost | Offline; 1 to 1.2 s per time step, hardware not named | Offline analysis | – | standard |

## Where the claims outrun the evidence

- "two benchmark datasets with four Classes" (Abstract): BCI IV 2a holds "four distinct motor imagery tasks" (Sec. 3.1.2), yet Fig. 2 calls its trial an inner-speech trial; the 90.58% is not an inner-speech result.
- Table 1 gives the transformer an F1 of 98.19% with precision 96.44% and recall 96.45%; F1 cannot exceed both<!--calc-->.
- The Emotiv recordings (Sec. 3.1.2) come with no result.

## What the field needs next

- M12: the same three models with whole trials assigned to folds within each participant, nested selection and a label-permutation null.
- M06: the transformer against EEGNet and the ensemble on identical trial-level folds, with repeated seeds.

## Questions for the authors

- What is one sample: a time step, a window of which length, or a trial?
- Were the train and test samples drawn from disjoint trials?
- Which conditions (pronounced, inner, visualized) enter the four classes?
- What accuracy do the Emotiv recordings give?

## Appendix: literature search

Window: prior = first public before 2025-10-07; [concurrent] 2025-10-07 to 2026-10-07 (target first public 2026-04-07, Research Square v1); [later] after 2026-10-07. Both topics use one population: decoders evaluated on the Thinking Out Loud four-word inner-speech recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. Candidates: 34 records (23 unique studies) by keyword match on the dataset name, the authors of the descriptor and the four words, plus 86 records from a main-text search for the dataset name and its accession; 120 records (73 unique titles) screened, each included or excluded, unclassified 0. Prior population: 7 unique studies: van den Berg et al. 2021 [[11]](#ref-11) (EEGNet, 29.7%, from the target's Sec. 2; partition unclassified), Gasparini et al. 2022 [[9]](#ref-9), Wei et al. 2022 [[2]](#ref-2), Sun 2024 [[12]](#ref-12), Lopez-Bernal et al. 2024 [[13]](#ref-13), Tasin et al. 2024 [[7]](#ref-7), Radwan et al. 2025 [[6]](#ref-6). [Concurrent]: STCCA [[8]](#ref-8), the nested benchmark [[4]](#ref-4), a dual-branch phase-locking model (Thinking Out Loud added after its 2025-11 first version) [[3]](#ref-3), a graph network, BrainStack, an EMD-SVM study and leakage-controlled linear baselines; two 2026 theses with unresolved month. The target cites two decoders in the population (van den Berg et al., Gasparini et al.); its other references are reviews, motor-imagery and other EEG decoders, and the dataset descriptors [[10]](#ref-10), all excluded. Same group: no earlier speech decoder. Read at the deciding passage besides the target: Wei et al., Gasparini et al., Lopez-Bernal et al., Tasin et al., Radwan et al., EEG-Transformer [[5]](#ref-5), STCCA, the dual-branch model and the nested benchmark.

- M12, thinking-out-loud-inner-speech-partition-unit. Inclusion rule: the population above; design compared: the stated unit of the train/test partition (trials within participant, held-out participants, not stated). Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior designs (of 7, 6 labelled study by study): trial-level within participant 3, held-out participants in a stated split 1, unit not stated 2, unclassified 1. Behind rule: 3 earlier studies state a trial-level partition the target does not; best comparable work: Tasin et al., read; Radwan et al. also read.
- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: the population above; design compared: decoder family (shallow classifier on hand-crafted features, convolutional or hybrid, recurrent, self-attention or transformer) and classifier combination. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies. Prior designs (of 7, labelled study by study): shallow classifier 4, convolutional or hybrid 2, recurrent 1, self-attention 1 (conformer feature extractor), classifier combination 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Khan, A. N., Shahina, A., Kesavan, M., Krishna, B. M., Venkat, P. L. “Inner Speech Classification Using Deep Learning Techniques for EEG-Based Brain-Computer Interfaces.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-8963357/v1](https://doi.org/10.21203/rs.3.rs-8963357/v1). Target. Version 1, posted 7 April 2026. [wiki: doi-10.21203-rs.3.rs-8963357-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8963357-v1/article.md)
2. <a id="ref-2"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions, four Thinking Out Loud words, individual and all-subjects schemes (Table 6); not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
3. <a id="ref-3"></a>Abdalla, H. E. M., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Concurrent; version 1 posted 7 November 2025 on other recordings; the Thinking Out Loud result (90.23% per participant, 5-fold) is in version 3 (5 October 2026). [concurrent] [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Concurrent; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4). [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior; transformer for imagined-speech EEG on other recordings (13 classes); not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
6. <a id="ref-6"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; held-out-subject and per-subject results on Thinking Out Loud; not cited by the target. [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
7. <a id="ref-7"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; stacked logistic-regression ensemble, per-subject 10-fold cross-validation with trials as samples; not cited by the target. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
8. <a id="ref-8"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Concurrent; multi-head self-attention and cross-attention, Thinking Out Loud four classes, per-subject five-fold cross-validation on trials. [concurrent] [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md)
9. <a id="ref-9"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM, per-subject four-fold cross-validation on trials; reference [9] of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
10. <a id="ref-10"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior (bioRxiv 2021-04); dataset descriptor, trials per condition (Table 4). [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
11. <a id="ref-11"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on the four Thinking Out Loud words, 29.7% as described by the target (Sec. 2); reference [8] of the target.
12. <a id="ref-12"></a>Sun, S. “A hybrid neural network based on the small-world network for inner speech recognition.” *Applied and Computational Engineering*, 2024, 42. doi:[10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786). Prior; hybrid network on Thinking Out Loud, 27.66%; partition not stated. [wiki: doi-10.54254-2755-2721-42-20230786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.54254-2755-2721-42-20230786/article.md)
13. <a id="ref-13"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inter-trial coherence features, SVM and kNN, 5-fold cross-validation per subject and session; not cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)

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
- [`components/M06/thinking-out-loud-inner-speech-decoder-family.csv`](../../components/M06/thinking-out-loud-inner-speech-decoder-family.csv): M06 topic "thinking-out-loud-inner-speech-decoder-family", every candidate paper with its decision (7345 slot-filled, 23 pattern match, usual design in 4, 5 read in full)
- [`components/M12/thinking-out-loud-inner-speech-partition-unit.csv`](../../components/M12/thinking-out-loud-inner-speech-partition-unit.csv): M12 topic "thinking-out-loud-inner-speech-partition-unit", every candidate paper with its decision (6960 slot-filled, 23 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
