# Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces

Emmanouil Nikolopoulos, George Kontaxakis, Enrique J. Gómez, Ignacio Oropesa. Proceedings of the 10th Graz Brain-Computer Interface Conference 2026, 370-375, 2026. DOI: [10.3217/978-3-99161-093-9-064](https://doi.org/10.3217/978-3-99161-093-9-064)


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
| M04 Use-time act | Offline, four words, 10 participants, inner-speech trials only (about 224 per participant) | Offline cued inner speech, closed set |  | ● Standard (–) |
| M05 Sensing | 128-channel scalp EEG; one 39-channel left-hemisphere and midline subset | Scalp EEG, recorded channels |  | ● Standard (The 39-channel subset is the weakest pipeline (23.3%).) |
| M06 Decoding | Nine pipelines: CSP variants, statistical, wavelet, VMD and LPC features with shallow classifiers; filter-bank Xdawn covariances in Riemannian tangent space (best, 32.41%); EEGNet (30.48%) | Learned network, of 13 prior on Thinking Out Loud (hand-crafted features with a shallow classifier 5; Riemannian covariance features 0) | 8 of 8,995 | ● Standard (Riemannian covariance features for imagined speech since Nguyen et al. 2017; EEGNet on these recordings since 2021.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of four word labels | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | Stratified 5-fold over shuffled trials per participant; binomial threshold 29.8%; no test between pipelines; no per-participant results | Per-participant random folds over trials |  | ● Standard (Random trial folds are usual (4 of 13 prior; Appendix); the missing per-participant results and test are handled under claims, not as a split defect.) |
| M13 Hardware & limits | Offline; no parameter count, operation count or run time | Offline analysis |  | ✕ Not reported (Lightweight claimed in the title without measurement.) |

</details>

## Verdict

At first public in September 2026 the paper's best mean accuracy on the four inner-speech words of the Thinking Out Loud recordings, 32.41% from filter-bank Xdawn covariances in Riemannian tangent space [[1]](#ref-1) [[2]](#ref-2), had no fully shared earlier measure: it is under 3 points above the one earlier figure on inner-speech trials alone, 29.67% for a left-hemisphere EEGNet with no stated split [[3]](#ref-3), while higher earlier figures pool conditions or fit on test-including data<!--calc-->; today a concurrent nested benchmark puts the matching xDAWN, Riemannian and EEGNet pipelines at 25.0%, 24.1% and 24.4% balanced accuracy against 25% chance [[4]](#ref-4) [concurrent]. The one changed component, the decoder, is standard: none of the 13 earlier decoders on these recordings used Riemannian covariance features (Appendix), but the method reached imagined-speech EEG in 2017 [[5]](#ref-5), which the paper cites. The claim that Riemannian and compact deep-learning pipelines "significantly outperform" Euclidean ones rests on means 4 to 9 points apart, with no test between pipelines and no per-participant results (Table 1)<!--calc-->. "Lightweight" in the title is not measured in any table or section (p. 372-374), and the best pipeline uses all 128 channels.

## Against the field, component by component

### M06 Decoder: pipeline family

**Usual approach:** Of 13 earlier decoders on these recordings (Appendix), 8 use a learned network and 5 hand-crafted features with a shallow classifier; none uses Riemannian covariance features, and two had already compared both families [[6]](#ref-6) [[7]](#ref-7). The paper adds a filter-bank Xdawn tangent-space pipeline among nine.

**State of the art:** Under subject-specific nested cross-validation on these recordings, seven decoders reach 23.0% to 25.2% balanced accuracy against 25% chance, with xDAWN ranking highest at 25.0% [[4]](#ref-4) [concurrent]; without nested selection the highest figure is 90.23% per participant, from the October 2026 version of a dual-branch network [[8]](#ref-8). The paper's 32.41% is about 8 points above the benchmark's Riemannian figure<!--calc-->; with balanced classes the two accuracy measures nearly coincide.

Riemannian covariance descriptors for imagined-speech EEG come from Nguyen et al. [[5]](#ref-5), cited for Scenario 7 (p. 372); moving them to new recordings is a transfer. Higher earlier figures do not share the paper's trial pool or partition: 36.12% [[6]](#ref-6) and 45.45% [[9]](#ref-9) use more four-class trials per subject than one participant's inner-speech set (Sec. 4.1; Table 2), so they pool conditions<!--calc-->; 59.55% uses per-word phase templates across trials [[10]](#ref-10); 81.13% selects features before the folds [[11]](#ref-11); 99.24% states no split [[12]](#ref-12). On STCCA's folds over all 128 channels EEGNet averages 30.26% [[9]](#ref-9), close to the paper's 30.48%<!--calc-->. Even the benchmark's test-informed oracle selection leaves EEGNet at 28.1% and Riemannian at 25.6% [[4]](#ref-4), below the paper's figures, so selection alone does not explain the gap. Verdict standard: a borrowed design, credited, with no measured gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech of four Spanish direction words | Cued inner speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 participants, inner-speech trials only (about 224 per participant) | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel scalp EEG; one 39-channel left-hemisphere and midline subset | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Nine pipelines: CSP variants, statistical, wavelet, VMD and LPC features with shallow classifiers; filter-bank Xdawn covariances in Riemannian tangent space (best, 32.41%); EEGNet (30.48%) | Learned network, of 13 prior on Thinking Out Loud (hand-crafted features with a shallow classifier 5; Riemannian covariance features 0) (8) | Nested-CV benchmark: 23.0-25.2% balanced accuracy, xDAWN 25.0%, chance 25% [[4]](#ref-4) [concurrent] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Stratified 5-fold over shuffled trials per participant; binomial threshold 29.8%; no test between pipelines; no per-participant results | Per-participant random folds over trials | Nested-CV benchmark: 23.0-25.2% balanced accuracy [[4]](#ref-4) [concurrent] | standard |
| M13 Device and cost | Offline; no parameter count, operation count or run time | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- "Significantly outperform" (p. 370) has no test behind it; Table 1 gives only a grand mean and the best participant. The 29.8% threshold (p. 373) is per participant, yet no per-participant accuracies are given, so it is unknown how many of the ten clear it. STCCA reports per-subject means with SD and a Wilcoxon test [[9]](#ref-9).
- CSP and Xdawn are fitted within each fold but called "strictly unsupervised" (p. 373), although CSP, as the paper defines it, separates classes by variance (p. 372); for PCA, the mutual-information selection of 500 features and the choice of bands and settings, fold placement is not stated.
- The Conclusion's "peak accuracy of 44.5%" (p. 374) is one participant's best (Table 1), not a system result.
- No computation is measured. The authors write that 128-channel setups and Riemannian covariance calculations "impose severe burdens on portable neuroprosthetic hardware" (p. 374); the one reduced montage, 39 channels, is the weakest pipeline at 23.3% (Table 1). A cited decoder used eight electrodes and compact classifiers for edge devices [[13]](#ref-13).
- The authors concede their best models only "replicate the standard ~30% baseline" (p. 373).

## What the field needs next

- M06 and M12: rerun the nine pipelines under nested selection with all label-driven steps inside training folds, reporting per-participant accuracy and a paired test, as in the [concurrent] benchmark [[4]](#ref-4).
- M13: report parameters, operations per trial and latency on a named embedded processor for every pipeline.
- M05: test the Riemannian pipeline on montages of eight to 39 channels, since covariance size grows with the square of the channel count.

## Questions for the authors

- Were PCA and the mutual-information selector fitted on training folds only? On which data were bands, component counts and EEGNet training length chosen?
- What are the per-participant accuracies and fold spread for Scenarios 7 and 9?
- Which test supports "significantly outperform"?

## Appendix: literature search

Window: prior = first public before 2026-03-14; [concurrent] 2026-03-14 to 2027-03-14; [later] after 2027-03-14 (Graz BCI Conference proceedings, 14 September 2026; no earlier version found).

- M06, thinking-out-loud-inner-speech-decoder-family. Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded; every decoder the paper cites decided. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, every candidate included or excluded. Prior designs (of 13: 8 labelled study by study, 5 with no record in the collection labelled from their descriptions in later comparisons): learned network 8; hand-crafted features with a shallow classifier 5; covariance features on the Riemannian manifold or tangent space 0; EEGNet 1; shallow and learned families compared within one study 2. Priors: [[12]](#ref-12), [[6]](#ref-6), Sun 2024, [[10]](#ref-10), [[11]](#ref-11), [[7]](#ref-7), [[3]](#ref-3), Merola et al. 2023, Tyrrell and Kapourchali 2023, Ng and Guan 2023 and 2024, [[9]](#ref-9), BrainStack (2026-01). [Concurrent]: [[4]](#ref-4), [[8]](#ref-8) (version adding these recordings, 2026-10), Karakaş 2026, a leakage-controlled baseline study and two further 2026 decoders. Cited by the paper and excluded from the count: Wang et al. 2026 and Abdulghani et al. 2024 (recordings not identified), [[13]](#ref-13) (other recordings). Deciding prior outside the population: [[5]](#ref-5). Partition (M12): random per-participant trial folds 4 of 13 (Gasparini et al., Lopez-Bernal et al., Tasin et al., STCCA); held-out subjects 3; hold-out split 2; not stated 4. Same-group priors: 0. Read at the deciding passage: [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[11]](#ref-11), [[8]](#ref-8). Known-item recall: 4 of 4 decoders on these recordings that the paper cites and that are in the collection.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nikolopoulos, E., Kontaxakis, G., Gómez, E. J., Oropesa, I. “Comparison of Lightweight EEG Pipelines for Silent Speech Interfaces.” *Proceedings of the 10th Graz Brain-Computer Interface Conference 2026*, 2026, 370-375. doi:[10.3217/978-3-99161-093-9-064](https://doi.org/10.3217/978-3-99161-093-9-064). Target. Graz BCI Conference, 14-17 September 2026; no earlier version found. [wiki: tugraz-093-9-064-eeg-ssi-pipelines](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tugraz-093-9-064-eeg-ssi-pipelines/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor; cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on left-hemisphere channels of these recordings, 29.67%; not cited by the target.
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Concurrent; nested cross-validation benchmark of seven decoders on nine imagined-speech datasets. [concurrent] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior (published 1 December 2017); Riemannian covariance descriptors for imagined-speech EEG on other recordings; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
6. <a id="ref-6"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; LSTM and BiLSTM per participant with nested cross-validation; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
7. <a id="ref-7"></a>Radwan, Y. A., Mohamed, E. A., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; tree ensembles and deep baselines compared; cited by the target. [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
8. <a id="ref-8"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Concurrent for these recordings (version 3, 2026-10-05); dual-branch phase-locking network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
9. <a id="ref-9"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Prior (published 23 October 2025); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition) [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md)
10. <a id="ref-10"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inter-trial coherence features; cited by the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
11. <a id="ref-11"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior (arXiv 2024-12); stacked logistic regression after per-subject feature selection; cited by the target in its 2026 journal version. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
12. <a id="ref-12"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; EMD with SVM on these recordings; not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
13. <a id="ref-13"></a>Kobayashi, N., Nemoto, T., Morooka, T. “High Accuracy Silent Speech BCI Using Compact Deep Learning Model for Edge Computing.” *2023 11th International Winter Conference on Brain-Computer Interface (BCI)*, 2023. doi:[10.1109/BCI57258.2023.10078589](https://doi.org/10.1109/BCI57258.2023.10078589). Prior; imagined vowels from eight left-temporal electrodes with compact classifiers for edge devices; cited by the target.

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
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
