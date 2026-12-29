# STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition

Liang Dong, Hengyi Shao, Lin Zhang, Lei Li. Sensors 25(21):6541, 2025. [doi:10.3390/s25216541](https://doi.org/10.3390/s25216541)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent imagination; Dataset I also holds pronounced and visualized trials | Cued imagined speech |  | ● Standard (Training trials follow the same pooled set as the test.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-subject supervised training, Adam, 200 epochs, no named selection data | Per-subject supervised training |  | ● Standard (No validation set or seeds stated.) |
| M04 Use-time act | Dataset I: pronounced, inner and visualized trials pooled as one four-class task | Inner-speech trials only; of 5 prior Thinking Out Loud decoders | 4 of 5 | ▼ Behind (Four read priors decode inner-speech trials alone; the target mixes in pronounced and visualized trials.) |
| M05 Sensing | 128-, 62- and 32-channel scalp EEG; 5% channel dropout costs about 14 points | Scalp EEG caps |  | ● Standard (Large loss under channel dropout.) |
| M06 Decoding | Parallel temporal and spatial convolution branches coupled by bidirectional cross-attention, then multi-head self-attention | One stream, attention after feature extraction; of 6 prior attention decoders | 5 of 6 | ▲ Ahead (Ahead on the matched pooled-condition result (45.45% vs 36.1%); the coupling itself was in TSCA-Net (intracortical, 2024), and the gain over the best re-run baseline is inside fold spread.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classification.) |
| M08 Output | One class per trial (4, 11 or 10 classes) | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels | Cue labels |  | ● Standard (Unchanged.) |
| M12 Evaluation | Per-subject random stratified 5-fold CV; Wilcoxon test with unstated unit; LOSO on Dataset I | Within-subject k-fold cross-validation |  | ● Standard (Significance holds on per-subject means only for Dataset I; LOSO accuracies of 27.50-30.37% sit near four-class chance.) |
| M13 Hardware & limits | Offline; code released; 7.155 M parameters | Offline |  | ● Standard (Authors state the offline limitation.) |

</details>

## Verdict

At publication STCCA's 45.45% four-class accuracy on pooled Thinking Out Loud trials [[1]](#ref-1) was the best result on that condition, 9.35 points above the 36.1% of the one earlier decoder whose fold sizes imply the same pooling [[2]](#ref-2)<!--calc-->; higher inner-speech-only figures (81.13%, 99.24%) use another trial pool and protocol [[3]](#ref-3), [[4]](#ref-4), and no later pooled result exists. The decoder (M06) is ahead on that matched result but not by design: TSCA-Net already coupled temporal and spatial branches by cross-attention for intracortical handwriting imagery [[5]](#ref-5), and over EEG-Deformer re-run on the same folds the gain is 1.95 points, inside the fold standard deviations (Table 3). The use-time task (M04) is behind: Dataset I pools pronounced, inner and visualized trials, where four of five earlier decoders use inner speech only (Appendix). Significance holds on per-subject means only for Dataset I<!--calc-->, and the leave-one-subject-out results do not show the claimed generalization.

## Against the field, component by component

### M06 Processing and decoding: cross-attention between temporal and spatial branches

**Usual approach:** 5 of 6 earlier imagined-speech EEG classifiers with an attention or transformer layer apply it in one stream after feature extraction [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), and CBraMod concatenates parallel spatial and temporal attention [[11]](#ref-11) (Appendix); FAST [concurrent] tokenizes by brain region [[12]](#ref-12). STCCA couples two convolution branches by attention in both directions (Sec. 2.4).

**State of the art:** On four words with pooled trials, 36.1% (2022) [[2]](#ref-2); inner-speech-only results (81.13%, 99.24%) rest on per-subject feature selection or an unstated split [[3]](#ref-3), [[4]](#ref-4).

The coupling is not new across signals: TSCA-Net added a cross-attention module between temporal and spatial features [[5]](#ref-5), a framing STCCA repeats without citing it. Within imagined-speech EEG, 0 of 6 earlier classifiers uses it (Appendix). The lead over Gasparini et al. is mostly shared by EEG-Deformer on the same folds (43.50%, Table 3), so it belongs more to the protocol than to the coupling<!--calc-->. The ablation against summation, concatenation and plain attention appears only in Fig. 6, for two of three datasets. Gains over EEG-Deformer are 1.95, 3.98 and 1.98 points (Tables 3 to 5); with 27 trials per Dataset II test fold (Table 2), 3.98 points is about one trial<!--calc-->. Verdict: ahead on the matched result; the coupling's own benefit is not established.

### M04 Use-time action: which Thinking Out Loud trials are decoded

**Usual approach:** 4 of 5 classified earlier four-class decoders on these recordings use inner-speech trials only (Appendix) [[4]](#ref-4), [[13]](#ref-13), [[3]](#ref-3), [[10]](#ref-10). STCCA says participants "silently imagine four Spanish words" (Sec. 3.1).

**State of the art:** On inner-speech trials, nested cross-validation with permutation tests (2026) finds no decoder above the 25.0% chance level (Table 4) [later] [[14]](#ref-14).

Table A1's per-class counts equal the pronounced, inner and visualized sums of the dataset paper for all ten participants, for example 25, 50 and 50 trials for sub-01 and 27, 54 and 54 for sub-06 (Table 4) [[15]](#ref-15). Inner speech is about 40% of each class<!--calc-->, so 45.45% is a direction result over spoken, imagined and visualized trials. Gasparini et al.'s fold sizes (118 to 142 test trials per subject, Sec. 4.1) fit only the pooled counts, although that paper calls the task inner speech [[2]](#ref-2). Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent imagination; Dataset I also holds pronounced and visualized trials | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject supervised training, Adam, 200 epochs, no named selection data | Per-subject supervised training | – | standard |
| M04 Use-time action | Dataset I: pronounced, inner and visualized trials pooled as one four-class task | Inner-speech trials only; of 5 prior Thinking Out Loud decoders (4) | Inner-speech condition, not the target pool: [[14]](#ref-14) 23.0-25.2% balanced accuracy, nested CV, chance 25.0% [later] | behind |
| M05 Sensors | 128-, 62- and 32-channel scalp EEG; 5% channel dropout costs about 14 points | Scalp EEG caps | – | standard |
| M06 Processing and decoding | Parallel temporal and spatial convolution branches coupled by bidirectional cross-attention, then multi-head self-attention | One stream, attention after feature extraction; of 6 prior attention decoders (5) | [[2]](#ref-2) 36.1%, four words, pooled conditions, 4-fold CV | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One class per trial (4, 11 or 10 classes) | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue labels | – | standard |
| M12 Evaluation | Per-subject random stratified 5-fold CV; Wilcoxon test with unstated unit; LOSO on Dataset I | Within-subject k-fold cross-validation | – | standard |
| M13 Device and cost | Offline; code released; 7.155 M parameters | Offline | – | standard |

## Where the claims outrun the evidence

- "Significantly outperforms the baseline methods" at p < 0.05 on all three datasets (Sec. 3.3): on per-subject means one of six subjects favours EEG-Deformer in Tables 4 and 5, and a Wilcoxon signed-rank test gives p = 0.22 (Dataset II) and p = 0.16 (Dataset III), against p = 0.027 for Dataset I<!--calc-->. The unit of the paper's test is not stated.
- "Strong generalization capability when tested on unseen subjects" (Sec. 3.3) rests on leave-one-subject-out accuracies of 27.50% to 30.37% on four classes (Table 8).
- Dropping 5% of channels lowers Dataset I accuracy from 45.45% to a mean of 31.41%, and dropping 10% gives 30.86%, higher than 5% for S01, S04 and S07 (Table 6)<!--calc-->. The loss does not grow with the dose.
- Sec. 1 counts 22 subjects, Sec. 3.3 counts 18, and Table 2 lists fewer Dataset I trials than Table A1.
- The target's own reference 4 reports 59.55% on inner-speech trials of the same four words [[13]](#ref-13) but is absent from the comparison.

## What the field needs next

- M04: inner-speech trials alone, with pronounced and visualized trials as separate controls.
- M12: nested selection, a label-permutation null and subjects as the unit of the significance test, as in [[14]](#ref-14).
- M06: the coupling against concatenation and against TSCA-Net's design, with several seeds on all three datasets.

## Questions for the authors

- Which Thinking Out Loud conditions enter Dataset I, and what does STCCA score on inner-speech trials alone?
- Was the Wilcoxon test run over subjects or over folds?
- In the channel-dropout test, was the model retrained?
- Which six Kara One participants were selected?

## Appendix: literature search

Target first public 2025-10 (Sensors, 23 October 2025); windows by month: prior before 2025-04, [concurrent] 2025-04 to 2026-04 (FAST, 2025-04-02, is 21 days outside a day-level window).

- M06, imagined-speech-eeg-attention-branch-fusion (new topic). Inclusion rule: scalp-EEG classifiers of imagined, inner or covert speech that contain an attention or transformer layer, labelled by how temporal and spatial information meet; related-work mentions, heard-speech regression, EEG-to-text, intracranial and MEG decoders, reviews and theses excluded; versions count once. Same-design work outside this boundary is named as a cross-signal precedent. Counts: slot-filled 7,345; pattern match 55 unique studies (keyword matches for attention and transformer terms in the main text of studies with EEG and imagined-speech terms), each with a decision, plus CBraMod and Radwan et al., found outside the keyword set. Prior: 6 classified (one stream 5; parallel branches concatenated 1; cross-attention between branches 0), 3 unclassified (Li et al. 2024, references 11 and 12 of the target; Datta et al. 2021). Concurrent classified 6, none with cross-attention. Cross-signal precedent: TSCA-Net (2024, intracortical imagined handwriting) [[5]](#ref-5); D-FaST, a re-run baseline, fuses attention branches by concatenation (target Sec. 3.3). Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[5]](#ref-5), [[16]](#ref-16), [[2]](#ref-2). Known-item recall 0.75 (3 of 4; FAST missed by the keywords).
- M04, thinking-out-loud-four-class-trial-pool (new topic). Inclusion rule: decoders reporting four-class accuracy on Thinking Out Loud, labelled by trial pool and split; dataset papers, other datasets, reviews and theses excluded. Counts: slot-filled 5,595; pattern match 78 unique studies. Prior: 5 classified (inner-speech trials only 4, pooled 1), 1 unclassified (van den Berg et al. 2021, no source text). Later: 3 classified, all inner-speech trials only. Read: [[15]](#ref-15), [[2]](#ref-2), [[4]](#ref-4), [[13]](#ref-13), [[3]](#ref-3), [[10]](#ref-10), [[14]](#ref-14). Known-item recall 1.0 (4 of 4).
- M12 has no topic of its own; its cell uses the within-subject cross-validation design of earlier imagined-speech EEG decoders.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Target. [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md)
2. <a id="ref-2"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; four-class Thinking Out Loud, BiLSTM, per-subject 4-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
3. <a id="ref-3"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; inner-speech trials, per-subject 10-fold cross-validation; not cited by the target. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
4. <a id="ref-4"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; Thinking Out Loud inner-speech trials, SVM on empirical mode decomposition; not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
5. <a id="ref-5"></a>Xu, M., Zhou, W., Shen, X. “Temporal-spatial cross attention network for recognizing imagined characters.” *Scientific Reports*, 2024, 14. doi:[10.1038/s41598-024-59263-5](https://doi.org/10.1038/s41598-024-59263-5). Prior; intracortical imagined handwriting; temporal and spatial modules coupled by cross-attention; not cited by the target. [wiki: pmc-11224314-imgchars](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11224314-imgchars/article.md)
6. <a id="ref-6"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
7. <a id="ref-7"></a>Lee, D., Kim, S., Lee, K. “Decoding High-level Imagined Speech using Attention-based Deep Neural Networks.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310). arXiv:[2112.06922](https://arxiv.org/abs/2112.06922). Prior. [wiki: arxiv-2112.06922](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.06922/article.md) [wiki: arxiv-2112-06922-adnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112-06922-adnn/article.md)
8. <a id="ref-8"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; imagined-sentence EEG corpus with a decoder. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
9. <a id="ref-9"></a>Lotey, T., Verma, A., Roy, P. P. “EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters.” *arXiv preprint*, 2024. arXiv:[2412.17818](https://arxiv.org/abs/2412.17818). Prior; EEG Conformer adapted to speech imagery. [wiki: arxiv-2412.17818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17818/article.md)
10. <a id="ref-10"></a>Radwan, Y. A., Ahmed, M. E., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; inner-speech trials of Thinking Out Loud, subject-dependent split; not cited by the target. [wiki: pmc-11802819-stochovf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-stochovf/article.md) [wiki: pmc-11802819-bruteextratree](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-bruteextratree/article.md) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
11. <a id="ref-11"></a>Wang, J., Zhao, S., Luo, Z., Zhou, Y., Jiang, H., Li, S., et al. “CBraMod: A Criss-Cross Brain Foundation Model for EEG Decoding.” *arXiv preprint*, 2024. arXiv:[2412.07236](https://arxiv.org/abs/2412.07236). Prior; parallel spatial and temporal attention fused by concatenation; imagined speech among downstream tasks; not cited by the target.
12. <a id="ref-12"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Concurrent; region tokenizers then transformer; not cited by the target. [concurrent] [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
13. <a id="ref-13"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inner-speech trials, per-session 5-fold cross-validation; reference 4 of the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
14. <a id="ref-14"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark including Thinking Out Loud inner speech. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
15. <a id="ref-15"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset paper, trials per participant, class and condition (Table 4). [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md)
16. <a id="ref-16"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). Prior; heard-speech EEG regression with cross-attention, outside the imagined-speech population. [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md) [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md)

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
- [`components/M04/thinking-out-loud-four-class-trial-pool.csv`](../../components/M04/thinking-out-loud-four-class-trial-pool.csv): M04 topic "thinking-out-loud-four-class-trial-pool", every candidate paper with its decision (5595 slot-filled, 78 pattern match, usual design in 4, 8 read in full)
- [`components/M06/imagined-speech-eeg-attention-branch-fusion.csv`](../../components/M06/imagined-speech-eeg-attention-branch-fusion.csv): M06 topic "imagined-speech-eeg-attention-branch-fusion", every candidate paper with its decision (7345 slot-filled, 55 pattern match, usual design in 5, 11 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
