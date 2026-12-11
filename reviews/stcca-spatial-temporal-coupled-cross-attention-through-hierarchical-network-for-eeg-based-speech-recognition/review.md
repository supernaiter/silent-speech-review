# STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition

Liang Dong, Hengyi Shao, Lin Zhang, Lei Li. Sensors 25(21):6541, 2025. [doi:10.3390/s25216541](https://doi.org/10.3390/s25216541)

## Verdict

At publication STCCA's 45.45% four-class accuracy on the Thinking Out Loud recordings [[1]](#ref-1) sat below an earlier subject-specific 81.13% on inner-speech trials of the same four words [[2]](#ref-2) and above the 36.1% of the one earlier decoder that also pooled conditions [[3]](#ref-3); today a nested benchmark on the inner-speech trials puts seven decoders at 23.0% to 25.2% balanced accuracy against 25.0% chance [[4]](#ref-4). The decoder (M06) is ahead by design: none of 4 earlier attention-equipped imagined-speech EEG classifiers couples temporal and spatial branches by cross-attention (Appendix), but its gain over the best re-run baseline is 1.95 points, inside the fold standard deviations (Table 3). The use-time task (M04) is behind: Dataset I pools pronounced, inner and visualized trials, while three earlier decoders on the same recordings use inner-speech trials only (Appendix). Significance holds on per-subject means only for Dataset I, and the leave-one-subject-out results do not show the claimed generalization.

## Against the field, component by component

### M06 Processing and decoding: cross-attention between temporal and spatial branches

**Usual approach:** All 4 earlier imagined-speech EEG classifiers with an attention or transformer layer place it after convolution in one stream (Appendix) [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); FAST [concurrent] tokenizes by brain region before a transformer [[9]](#ref-9). STCCA instead couples two convolution branches by attention in both directions (Sec. 2.4).

**State of the art:** The highest earlier figure on the same four words is 81.13% (2024), inner-speech trials, 10-fold cross-validation with per-subject feature selection [[2]](#ref-2); under nested selection (2026) the same words fall to 23.0% to 25.2% [later] [[4]](#ref-4).

The one earlier EEG speech decoder with cross-attention, CAT-WaveNet, uses it for heard-speech mel regression [[10]](#ref-10) (Appendix). The authors' ablation (Sec. 3.4) swaps the coupling for summation, concatenation and plain attention at the same 7.155 M parameters (Table 12), but its values appear only in Fig. 6, for two of three datasets. Against EEG-Deformer, the strongest re-run baseline, the gains are 1.95, 3.98 and 1.98 points (Tables 3 to 5); a Dataset II test fold holds 27 trials (Table 2), so 3.98 points is about one trial per fold<!--calc-->. Verdict: ahead by design; the size of the benefit is not established.

### M04 Use-time action: which Thinking Out Loud trials are decoded

**Usual approach:** 3 of 4 classified earlier four-class decoders on these recordings use inner-speech trials only (Appendix) [[11]](#ref-11), [[2]](#ref-2), [[12]](#ref-12). STCCA says participants "silently imagine four Spanish words" (Sec. 3.1).

**State of the art:** On inner-speech trials, nested cross-validation with permutation tests (2026) finds no decoder above the 25.0% chance level (Table 4) [later] [[4]](#ref-4).

STCCA's Table A1 lists 125 or 150 trials per class for most subjects: exactly the sums of 25 pronounced, 50 inner and 50 visualized trials for sub-01 and 30, 60 and 60 for sub-02 in the dataset paper (Table 4) [[13]](#ref-13). Inner speech is about 40% of each class, and in the visualized condition participants mentally move a circle on the screen<!--calc-->. The 45.45% is a direction result over spoken, imagined and visual imagery. Gasparini et al. pooled the same way (Sec. 4.1) [[3]](#ref-3); the three read priors that use inner speech alone meet the condition the target does not. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent imagination; Dataset I also holds pronounced and visualized trials | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject supervised training, Adam, 200 epochs, no named selection data | Per-subject supervised training | – | standard |
| M04 Use-time action | Dataset I: pronounced, inner and visualized trials pooled as one four-class task | Inner-speech trials only; of 4 prior Thinking Out Loud decoders (3) | [[4]](#ref-4) 23.0-25.2% balanced accuracy, inner speech, nested CV, chance 25.0% [later] | behind |
| M05 Sensors | 128-, 62- and 32-channel scalp EEG; 5% channel dropout costs about 14 points | Scalp EEG caps | – | standard |
| M06 Processing and decoding | Parallel temporal and spatial convolution branches coupled by bidirectional cross-attention, then multi-head self-attention | One stream, convolution then attention; of 4 prior attention decoders (4) | [[2]](#ref-2) 81.13%, inner-speech trials only, 10-fold CV with per-subject feature selection | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One class per trial (4, 11 or 10 classes) | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue labels | – | standard |
| M12 Evaluation | Per-subject random stratified 5-fold CV; Wilcoxon test with unstated unit; LOSO on Dataset I | Within-subject k-fold cross-validation | [[4]](#ref-4) nested 5-fold CV with permutation tests [later] | standard |
| M13 Device and cost | Offline; code released; 7.155 M parameters | Offline | – | standard |

## Where the claims outrun the evidence

- "Significantly outperforms the baseline methods" at p < 0.05 on all three datasets (Sec. 3.3): on per-subject means one of six subjects favours EEG-Deformer in Tables 4 and 5, and a Wilcoxon signed-rank test gives p = 0.22 (Dataset II) and p = 0.16 (Dataset III), against p = 0.027 for Dataset I<!--calc-->. The unit of the paper's test is not stated.
- "Strong generalization capability when tested on unseen subjects" (Sec. 3.3) rests on leave-one-subject-out accuracies of 27.50% to 30.37% on four classes (Table 8).
- Dropping 5% of channels lowers Dataset I accuracy from 45.45% to a mean of 31.41% (Table 6), a 31% relative loss<!--calc-->; whether the model was retrained is not stated.
- Sec. 1 counts 22 subjects, Sec. 3.3 counts 18, and Table 2 lists fewer Dataset I trials than Table A1.
- The target's own reference 4 reports 59.55% on the same four words [[11]](#ref-11) but is absent from the comparison.

## What the field needs next

- M04: inner-speech trials alone, with pronounced and visualized trials as separate controls.
- M12: nested selection, a label-permutation null and subjects as the unit of the significance test, as in [[4]](#ref-4).
- M06: the four fusion variants with several seeds on all three datasets, per subject.

## Questions for the authors

- Which Thinking Out Loud conditions enter Dataset I, and what does STCCA score on inner-speech trials alone?
- Was the Wilcoxon test run over subjects or over folds?
- On which data were the epoch count and hyperparameters chosen?
- In the channel-dropout test, was the model retrained?
- Which six Kara One participants were selected?

## Appendix: literature search

Target first public 2025-10 (Sensors, 23 October 2025); prior means first public before 2025-04, [concurrent] 2025-04 to 2026-04.

- M06, imagined-speech-eeg-attention-branch-fusion (new topic). Inclusion rule: scalp-EEG classifiers of imagined, inner or covert speech that contain an attention or transformer layer, labelled by how temporal and spatial information meet; related-work mentions, heard-speech regression, EEG-to-text, intracranial and MEG decoders, reviews and theses excluded; versions count once. Counts: slot-filled 7,345; pattern match 55 unique studies (keyword matches for attention and transformer terms in the main text of studies with EEG and imagined-speech terms), each with a decision. Prior: 4 classified (one stream with attention after convolution 4; branches fused by sum or concatenation 0; cross-attention between branches 0), 1 unclassified (Li et al. 2024, cross-fusion graph network for silent-reading EEG, reference 11 of the target, no source text). Concurrent classified 6, none with cross-attention. Cross-attention keyword check over all main texts: among imagined-speech EEG classifiers only the target. Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2). Known-item recall 0.75 (3 of 4; FAST missed by the keywords and added from a search for covert-speech transformers).
- M04, thinking-out-loud-four-class-trial-pool (new topic). Inclusion rule: decoders reporting four-class accuracy on Thinking Out Loud, labelled by trial pool and split; dataset papers, other datasets, reviews and theses excluded. Counts: slot-filled 5,595; pattern match 78 unique studies. Prior: 4 classified (inner-speech trials only 3, pooled 1), 2 unclassified (Wei et al. 2022, class set not identified; van den Berg et al. 2021, no source text). Read: [[13]](#ref-13), [[3]](#ref-3), [[11]](#ref-11), [[2]](#ref-2), [[12]](#ref-12), [[4]](#ref-4). Known-item recall 1.0 (4 of 4).
- M12 has no topic of its own; its cell uses the within-subject cross-validation design of earlier imagined-speech EEG decoders.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Target. [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md)
2. <a id="ref-2"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). Prior; inner-speech trials, per-subject 10-fold cross-validation; not cited by the target. [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; four-class Thinking Out Loud, BiLSTM, per-subject 4-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark including Thinking Out Loud inner speech. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
6. <a id="ref-6"></a>Lee, D., Kim, S., Lee, K. “Decoding High-level Imagined Speech using Attention-based Deep Neural Networks.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310). arXiv:[2112.06922](https://arxiv.org/abs/2112.06922). Prior. [wiki: arxiv-2112.06922](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.06922/article.md) [wiki: arxiv-2112-06922-adnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112-06922-adnn/article.md)
7. <a id="ref-7"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; imagined-sentence EEG corpus with a decoder. [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
8. <a id="ref-8"></a>Lotey, T., Verma, A., Roy, P. P. “EEG-based Mental Imagery Task Adaptation via Ensemble of Weight-Decomposed Low-Rank Adapters.” *arXiv preprint*, 2024. arXiv:[2412.17818](https://arxiv.org/abs/2412.17818). Prior; EEG Conformer adapted to speech imagery. [wiki: arxiv-2412.17818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17818/article.md)
9. <a id="ref-9"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Concurrent; region tokenizers then transformer; not cited by the target. [concurrent] [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
10. <a id="ref-10"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). Prior; heard-speech EEG regression with cross-attention, outside the imagined-speech population. [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md) [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md)
11. <a id="ref-11"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Prior; inner-speech trials, per-session 5-fold cross-validation; reference 4 of the target. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
12. <a id="ref-12"></a>Radwan, Y. A., Ahmed, M. E., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior; inner-speech trials of Thinking Out Loud, subject-dependent split; not cited by the target. [wiki: pmc-11802819-stochovf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-stochovf/article.md) [wiki: pmc-11802819-bruteextratree](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-bruteextratree/article.md) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md)
13. <a id="ref-13"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset paper, trials per participant, class and condition (Table 4). [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md)
