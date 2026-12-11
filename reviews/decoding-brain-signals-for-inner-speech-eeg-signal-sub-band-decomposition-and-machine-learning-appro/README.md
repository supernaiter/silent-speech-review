# Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach

Mehmet Fatih Karakaş. Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi (ESOGU Engineering and Architecture Faculty Journal) 34(1), 2156-2166, 2026. DOI: [10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech of four Spanish direction words | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline, four words, 10 participants, inner-speech condition only | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels |  | ● Standard (–) |
| M06 Decoding | EMD into six sub-bands; 26 features per channel and sub-band (19,968); LASSO; linear SVM | Of 11 prior on Thinking Out Loud: hand-crafted features, shallow classifier (5; learned networks 6) | 5 of 8,995 | ● Standard (EMD with SVM: Wei et al. 2022; pooled features with selection: Tasin et al. 2024.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Random 10-fold over trials per participant, 30 repeats; LASSO inside folds; λ and configuration chosen on the same folds | Per-participant random folds over trials |  | ● Standard (Selection inside folds, unlike Tasin et al. 2024.) |
| M13 Hardware & limits | Offline; no timing or code reported | Offline analysis |  | ✕ Not reported (CPU and real-time suitability claimed without measurement (Sec. 4.1).) |

</details>

## Verdict

At first public in April 2026 the 54.13% four-word accuracy per participant on the Thinking Out Loud recordings [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: it lies above the earlier per-participant figure obtained with nested cross-validation, 36.12% [[3]](#ref-3), and below three that fitted features, templates or settings on data including their test trials or stated no partition, 59.55% [[4]](#ref-4), 81.13% [[5]](#ref-5) and 99.24% [[6]](#ref-6); today a nested cross-validation benchmark puts seven decoders there at 23.0% to 25.2% balanced accuracy against 25% chance [[7]](#ref-7) [concurrent]. The changed component, empirical mode decomposition (EMD) into sub-bands feeding 19,968 pooled features, LASSO and a linear SVM, is standard: Wei et al. had classified EMD modes of these recordings with an SVM [[6]](#ref-6) and Tasin et al. had pooled 24,448 features with a selection step [[5]](#ref-5), neither cited (Appendix). LASSO is fitted inside each training fold (Sec. 2.3), unlike Tasin et al.'s selection before the folds, but λ and the best of 60 configurations were chosen on the same test folds (Sec. 2.3, Sec. 3)<!--calc-->. The 18.44-point gain credited to sub-band decomposition does not hold as tested: the undecomposed baseline is limited to 0.5-45 Hz against 0.5-100 Hz and enters LASSO with one sixth of the features<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: EMD sub-bands, pooled hybrid features, LASSO, linear SVM

**Usual approach:** Of 11 earlier decoders on the Thinking Out Loud recordings, 6 use learned networks and 5 hand-crafted features with a shallow classifier; 4 build features on a sub-band or time-frequency decomposition, EMD [[6]](#ref-6), Morlet wavelets [[4]](#ref-4) or discrete wavelets [[5]](#ref-5) [[8]](#ref-8) (Appendix). The paper joins the hand-crafted line and departs from Wei et al. by pooling 26 features per channel and sub-band under LASSO.

**State of the art:** Under nested 5×5 cross-validation, seven decoders reach 23.0% to 25.2% balanced accuracy on these four words, chance 25% (2026) [[7]](#ref-7) [concurrent]; without nested selection the highest per-participant figures are 90.23% (5-fold, 2026) [[9]](#ref-9) [concurrent], from features not stated to be fitted inside the folds, and, before the paper, 81.13% (10-fold, 2024) [[5]](#ref-5). The paper sits 27.0 points below that prior<!--calc-->.

Wei et al. decomposed the same recordings by EMD and classified single or combined intrinsic mode functions with an SVM, reporting 99.24% per participant with no partition unit stated (Table 6) [[6]](#ref-6): the paper's best configuration minus the pooling, 1 of 11 priors (Appendix). Tasin et al. pooled "a total of 24448 features" from time, frequency and wavelet domains and selected a subset [[5]](#ref-5); the 19,968-feature pool with LASSO is that recipe with another selector. The author's effect sizes rank feature type and classifier above decomposition (Table 1). The undecomposed baseline is filtered to 0.5-45 Hz (Sec. 2.2) where the pipeline keeps 0.5-100 Hz (Sec. 2.1), a range where facial muscle activity can also carry word identity<!--calc-->, and offers 3,328 inputs against 19,968 under the same λ = 0.005<!--calc-->. The +0.1844 accuracy (Table 3), 51.7% relative to 0.3569<!--calc-->, thus measures band, dimensionality and decomposition together. Verdict: standard. Not behind: the three earlier figures above 54.13% come with no stated partition [[6]](#ref-6), selection and a feature count tuned on the evaluation folds [[5]](#ref-5) or phase templates computed per word and session [[4]](#ref-4), none under a matched protocol.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech of four Spanish direction words | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 participants, inner-speech condition only | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel scalp EEG, all channels | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | EMD into six sub-bands; 26 features per channel and sub-band (19,968); LASSO; linear SVM | Of 11 prior on Thinking Out Loud: hand-crafted features, shallow classifier (5; learned networks 6) (5) | Nested-CV benchmark: 23.0-25.2% balanced accuracy, chance 25% [[7]](#ref-7) [concurrent] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Random 10-fold over trials per participant, 30 repeats; LASSO inside folds; λ and configuration chosen on the same folds | Per-participant random folds over trials | Nested-CV benchmark: 23.0-25.2% balanced accuracy [[7]](#ref-7) [concurrent] | standard |
| M13 Device and cost | Offline; no timing or code reported | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Table 4 lists Lopez-Bernal et al. at 67.50% (SVM) and 58.76% (kNN) under "10 x CV"; their paper reports averages of 59.55% and 56.08% from 5-fold cross-validation, and 67.5% matches single per-session cells of their Tables 1 and 2 (e.g. subject 1, session 1, SVM), not an average [[4]](#ref-4).
- The 33.90% result is credited to Merola et al. in Table 4 [[10]](#ref-10) but to Gasparini et al. in Sec. 4 [[3]](#ref-3).
- "Higher than most existing approaches" (Sec. 4) mixes hold-out, leave-one-subject-out and 10-fold figures (Table 4) and omits 99.24% [[6]](#ref-6) and 81.13% [[5]](#ref-5); Sec. 5 concedes that "some literature studies showed better results".
- Stable LASSO selections across 30 reshuffles (Sec. 4) show a stable selector, not "stable neural markers". Fig. 4 calls recall significantly above chance with no test named, and the random folds (Sec. 3) can mix trials of each participant's three same-day sessions, where concurrent leave-one-session-out baselines find that decoding "collapses across same-day sessions" [[11]](#ref-11) [concurrent]. Session mixing alone does not explain 54.13%: with random nested folds a band-power random forest scores 23.0% [[7]](#ref-7) [concurrent].

## What the field needs next

- **M06:** an undecomposed baseline with the same 0.5-100 Hz band and a matched feature count, isolating the decomposition.
- **M12:** λ chosen by nested cross-validation and folds that hold out a session, reported beside the nested benchmark [[7]](#ref-7).

## Questions for the authors

- How were each participant's sessions distributed over the folds, and how many trials entered?
- How were exactly six EMD modes obtained per trial and channel?
- On which data was λ = 0.005 chosen?

## Appendix: literature search

Window: prior = first public before 2025-10-20; [concurrent] 2025-10-20 to 2026-10-20; [later] after 2026-10-20 (published online 2026-04-20; no earlier version found).

- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded; every decoder the paper cites on these recordings decided. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, every candidate included or excluded; five decoders the paper cites in Table 4 are added to the population and labelled by their entries there [[12]](#ref-12) [[10]](#ref-10) [[13]](#ref-13) [[14]](#ref-14) [[15]](#ref-15). Prior designs (of 11, labelled study by study): hand-crafted features with a shallow classifier 5; learned network 6; sub-band or time-frequency decomposition as feature basis 4 (Radwan et al. among tested alternatives); EMD into intrinsic mode functions, then SVM 1; multi-domain features pooled across channels with a selection step 1 (Merola et al. undetermined for the last three). Priors: [[6]](#ref-6), [[3]](#ref-3), Sun 2024, [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8) and the five above. [Concurrent]: [[9]](#ref-9), [[7]](#ref-7), [[11]](#ref-11), STCCA, BrainStack and two further 2026 decoders. Same-group priors: 0. Read at the deciding passage: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9). Known-item recall: 2 of 2 decoders the paper cites that are in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Karakaş, M. F. “Decoding Brain Signals for Inner Speech: EEG Signal Sub-Band Decomposition and Machine Learning Approach.” *Eskişehir Osmangazi Üniversitesi Mühendislik ve Mimarlık Fakültesi Dergisi*, 2026, 34(1), 2156-2166. doi:[10.31796/ogummf.1871961](https://doi.org/10.31796/ogummf.1871961). Target. Published online 20 April 2026; submitted 26 January 2026, accepted 3 March 2026. [wiki: doi-10.31796-ogummf.1871961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.31796-ogummf.1871961/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor (bioRxiv 2021-04); ten participants, four Spanish direction words, three conditions; cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM, per-subject folds, 36.12% four-word average; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; Morlet-wavelet inter-trial coherence with SVM and kNN, 5-fold per subject and session, 59.55% and 56.08% averages; cited by the target (Table 4, with other values). [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
5. <a id="ref-5"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; 24,448 time, frequency and wavelet features per subject, MRMR selection on each subject's data, stacked logistic regression, 10-fold per subject; not cited by the target. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
6. <a id="ref-6"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; EMD into intrinsic mode functions of these recordings, SVM on single or combined IMFs; 99.24% per participant with no partition unit stated (Table 6); not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
7. <a id="ref-7"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Concurrent; posted 21 May 2026; subject-specific nested 5x5 cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
8. <a id="ref-8"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; tree ensembles on CSP and learned features, 46.6% per subject and 32% on held-out subjects; not cited by the target. [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
9. <a id="ref-9"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Concurrent; version 1 (7 November 2025) on other recordings; version 3 (5 October 2026) adds Thinking Out Loud, 90.23% per participant, 5-fold. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
10. <a id="ref-10"></a>Merola, N. R., Venkataswamy, N. G., Imtiaz, M. H. “Can Machine Learning Algorithms Classify Inner Speech from EEG Brain Signals?.” *2023 IEEE World AI IoT Congress (AIIoT)*, 2023, 466-470. doi:[10.1109/AIIoT58121.2023.10174580](https://doi.org/10.1109/AIIoT58121.2023.10174580). Prior; time-frequency and statistical features with SVM, 33.90% hold-out as listed in the target's Table 4.
11. <a id="ref-11"></a>Luporini, G. “Does spoken speech teach imagined speech? Leakage-controlled linear baselines on three public datasets (sEMG + EEG).” *Zenodo*, 2026. doi:[10.5281/zenodo.22441724](https://doi.org/10.5281/zenodo.22441724). Concurrent; leave-one-session-out linear baselines on two Thinking Out Loud participants. [concurrent] [wiki: zenodo-imgspeech-baselines](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-imgspeech-baselines/article.md) [wiki: zenodo-22441724-leakctrl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-22441724-leakctrl/article.md)
12. <a id="ref-12"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet, 29.67% as listed in the target's Table 4.
13. <a id="ref-13"></a>Tyrrell, K., Kapourchali, M. H. “Unsupervised Learning for Exploring Hidden Structures in Self-Talk.” *2023 IEEE 19th International Conference on Body Sensor Networks (BSN)*, 2023, 1-4. doi:[10.1109/BSN58485.2023.10331182](https://doi.org/10.1109/BSN58485.2023.10331182). Prior; shift-invariant sparse coding with a CNN, 30.70% hold-out as listed in the target's Table 4.
14. <a id="ref-14"></a>Ng, H. W., Guan, C. “Efficient Representation Learning for Inner Speech Domain Generalization.” *Computer Analysis of Images and Patterns (CAIP 2023), Lecture Notes in Computer Science*, 2023, 131-141. doi:[10.1007/978-3-031-44237-7_13](https://doi.org/10.1007/978-3-031-44237-7_13). Prior; Siamese VAE with domain generalization, 29.92% leave-one-subject-out as listed in the target's Table 4.
15. <a id="ref-15"></a>Ng, H. W., Guan, C. “Subject-independent meta-learning framework towards optimal training of EEG-based classifiers.” *Neural Networks*, 2024, 172, 106108. doi:[10.1016/j.neunet.2024.106108](https://doi.org/10.1016/j.neunet.2024.106108). Prior; meta-learning, 31.15% leave-one-subject-out as listed in the target's Table 4.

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


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
