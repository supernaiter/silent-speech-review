# Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters

Timon Klein, Piotr Minakowski, Sebastian Sager, Steffen Schotthöfer. arXiv preprint, 2025 (v2 2026; earlier version at the NeurIPS 2025 Workshop on Foundation Models for the Brain and Body). [arXiv:2510.08059](https://arxiv.org/abs/2510.08059)

## Verdict

On heard-speech segment retrieval from Gwilliams MEG (same split, 1,363 test segments) the best adapter setting reaches 41.94% top-1 [[1]](#ref-1), level with the 41.3% Défossez et al. reported for a full per-subject layer [[2]](#ref-2); the closest later work, on another split, scores a Défossez-type decoder at 41.9% and a new backbone at 44.4% [[3]](#ref-3). The one changed component, a shared weight plus a low-rank correction per subject, is ahead by design for speech and language decoding: none of six earlier pooled decoders with subject parameters factorises them this way (Appendix), and it keeps accuracy with half of the subject parameters. The claimed accuracy gain (Abstract; Sec. 8) is not established, because it rests on a re-run baseline below the published value and on a rank chosen on test scores. The motor-imagery parameter control does not match parameters, and no experiment exceeds 27 subjects, as the authors concede (Sec. 9).

## Against the field, component by component

### M03 Training: subject-specific parameters in a pooled decoder

**Usual approach:** Five of six earlier pooled speech or language decoders with per-subject parameters give each subject a full matrix, the subject layer of Défossez et al. [[2]](#ref-2) adopted by Wang et al. [[4]](#ref-4), d'Ascoli et al. [[5]](#ref-5), El Gedawy et al. [[6]](#ref-6) and Lévy et al. [[7]](#ref-7); the sixth feeds a subject-ID embedding [[8]](#ref-8) (Appendix). The paper keeps one shared weight and adds a rank-r correction per subject.

**State of the art:** No later result uses the Défossez split. The closest, under a stimulus-identity split with 1,464 Gwilliams candidates [[3]](#ref-3) (2026), scores the Défossez-type reference at 41.9% top-1 and a new backbone at 44.4%, so the later gain comes from the backbone; a test-time prior over preceding windows lifts that pool to 58.82% [[9]](#ref-9).

Défossez et al. learn one D1 x D1 matrix per subject and d'Ascoli et al. and Lévy et al. keep a full subject layer; none of them, nor the nine [concurrent] and twelve [later] pooled decoders (Appendix), splits it into a shared part and a low-rank remainder. On the motor-imagery side, the closest prior the paper cites, Liang et al. [[10]](#ref-10), aligns subjects by a distribution-matching penalty without per-subject weights. The closest later per-subject low-rank adapters [[11]](#ref-11) adapt the language model, not the neural input.

The design buys parameters, not accuracy. Rank 64 reaches 41.94% with 1,006k subject parameters against 1,968k for the full layer; rank 8 reaches 40.32% with 190k, 0.28 points below the re-run layer and 0.98 below the published one<!--calc-->. The subject layer is about 2M of 9.5M parameters for 27 subjects (Sec. 6.1), so the saving grows with cohort size. Verdict: ahead, by design, with the three deciding priors read.

### M12 Evaluation: settings selected on the test segments

**Usual approach:** The three earlier decoders the paper builds on keep a validation split apart: Défossez et al. stop on it [[2]](#ref-2), d'Ascoli et al. early-stop on validation top-10 [[5]](#ref-5), Lévy et al. split sentences into train, validation and test [[7]](#ref-7). The paper reports all 17 rank and scale settings on the test segments with no validation scores, and Table 6 lists "Early stopping (∼50% of test set)", although the BrainMagick code it builds on creates a separate validation set.

**State of the art:** Later work on the same dataset fixes its settings on the Gwilliams validation split before testing [[3]](#ref-3) (2026).

This undoes the claim that SuLoRA "exceeds the baseline performance" (Abstract). The best setting is 1.34 points above the re-run baseline<!--calc-->, but the re-run is 0.7 points below the published 41.3% on the same split<!--calc-->. The authors' α = 3r rule (Sec. 7.1) narrows the choice to five ranks, of which two exceed 41.3%, the best by 0.64 points with a seed standard deviation of 0.92<!--calc-->; rank 64 was still picked on test scores. The authors disclose the one-GPU re-run (Sec. 7.1). Verdict: behind the best comparable work, since all three read earlier decoders keep selection data apart from the test set.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Story listening | Story listening | – | standard |
| M02 Training-only supervision | wav2vec 2.0 features of heard audio | wav2vec 2.0 features | – | standard |
| M03 Training and adaptation | Shared weight plus rank-r adapter per subject | Full-rank matrix per subject (5) | – | ahead |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | MEG 208 ch, 27 participants | Public MEG sets | – | standard |
| M06 Processing and decoding | BrainMagick CNN | BrainMagick CNN | – | standard |
| M07 Lexicon and LM | None (segment retrieval) | Retrieval | – | not applicable |
| M08 Output | Heard 3 s segment among 1,363 | Segment retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus timing | Stimulus timing | – | standard |
| M12 Evaluation | Rank chosen on test scores; 3 seeds | Validation split for stopping and selection | – | behind |
| M13 Device and cost | Offline, one GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- The per-subject LoRA control is meant to test whether the gain is "an artifact of having a certain number of trainable parameters per subject" (Sec. 7.4), yet it has 10,980 active parameters against 64,740 for SuLoRA on EEGNeX (Table 3), so beating it cannot "prove" the hybrid design; on the transformer the control is at chance (25.81%, four classes).
- Table 3 sets a between-subject spread (59.36 ± 14.42, the mean and spread of the Table 7 per-subject values) against a three-seed spread (64.72 ± 0.56); a paired per-subject comparison is missing.
- "SuLoRA supports zero-shot generalization" (Sec. 7.2) conflicts with Table 2 and with Sec. 9, which calls true zero-shot generalization future work: the shared weights average 37.44% over nine held-out subjects against 39.89% for the subject-agnostic model<!--calc-->, 25.2 points lower on subject 1<!--calc-->.
- Sec. 1 says code and data "are publicly available", Appendix D that the implementation "will be released" upon acceptance.

## What the field needs next

- M03: a rank-versus-cohort sweep on hundreds of participants, as the authors propose (Sec. 9).
- M03: a new participant fitted by training only its adapter, against a full subject layer and a matched subject embedding.
- M12: rank, scale and stopping chosen on the validation split, with a baseline that reproduces 41.3%.

## Questions for the authors

- Did MEG early stopping use the BrainMagick validation split or half of the test segments (Table 6)?
- How was rank 64 chosen among the α = 3r settings, and what are their validation scores?
- What are SuLoRA's per-subject accuracies on the motor-imagery sets?
- How many labelled minutes does a new participant need when only its adapter is trained?

## Appendix: literature search

M03, pooled-neural-decoder-subject-parameters. Inclusion rule: speech or language decoders from neural recordings (EEG, MEG, fMRI, ECoG, sEEG, intracortical) that train one model on data pooled across participants and give each participant its own parameters; each study is labelled at its method passage as full-rank per-subject matrix, subject embedding, shared weight plus low-rank per-subject correction, or per-subject head. Excluded: per-participant models, whole-model fine-tuning without subject parameters, pooled models without subject parameters, non-language tasks, reviews; versions count once. The boundary follows the review's field, speech and language decoding; the paper's own non-language priors were checked separately: Liang et al. [[10]](#ref-10), cited by the target, was read and uses no per-subject weights. Prior means first public before 2025-04; [concurrent] 2025-04 to 2026-04; [later] after 2026-04. Counts: training slot filled in 1,526 unique studies; keyword matches in 21 unique studies plus 45 further candidate rows matched only in the method text; every candidate row decided (41 include, 27 exclude), none unclassified<!--calc-->. Prior population: 6 unique studies [[2]](#ref-2) [[4]](#ref-4) [[5]](#ref-5) [[8]](#ref-8) [[6]](#ref-6) [[7]](#ref-7). Usual design (keyword matches labelled per study): full-rank per-subject matrix 5 of 6; subject embedding 1 of 6; low-rank correction 0 of 6. [Concurrent]: 9 studies, full matrix 6, embedding 3, low-rank 0. [Later]: 12 studies, full matrix 10, embedding 2, low-rank 0. A whole-collection search for low-rank or LoRA terms near subject or participant found no earlier pooled decoder; the later hits are [[11]](#ref-11) (language-model adapters) and one analysis bottleneck. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7), [[10]](#ref-10) (deciding priors), [[3]](#ref-3), [[9]](#ref-9) (state of the art). Known-item recall: 2 of 2 pooled speech decoders cited by the target.

M12, no separate topic: the stopping and selection rules of the three read earlier decoders above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Klein, T., Minakowski, P., Sager, S., Schotthöfer, S. “Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.08059](https://doi.org/10.48550/arXiv.2510.08059). arXiv:[2510.08059](https://arxiv.org/abs/2510.08059). Target. v1 2025-10-09 (motor imagery only; earlier version a spotlight at the NeurIPS 2025 FMBB workshop); v2 2026-02-20 adds the MEG speech experiment. [wiki: arxiv-2510.08059](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.08059/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; source of the subject layer and the split the target adopts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Later; closest later Gwilliams retrieval, stimulus-identity split with a Défossez-type reference. [later] [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md)
4. <a id="ref-4"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
5. <a id="ref-5"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. arXiv v1 (Dec 2024) titled "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
6. <a id="ref-6"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). Prior. [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
7. <a id="ref-7"></a>Lévy, J., Zhang, M., Pinet, S., Rapin, J., Banville, H., d'Ascoli, S., et al. “Noninvasive decoding of typed sentences from human brain activity.” *Nature Neuroscience*, 2026, 29(10), 2438–2444. doi:[10.1038/s41593-026-02303-2](https://doi.org/10.1038/s41593-026-02303-2). arXiv:[2502.17480](https://arxiv.org/abs/2502.17480). Prior. Preprint arXiv:2502.17480 (2025), "Brain-to-Text Decoding: A Non-invasive Approach via Typing". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-a-non-invasive-approach-via-typing) [wiki: arxiv-2502.17480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17480/article.md) [wiki: doi-10.1038-s41593-026-02303-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-026-02303-2/article.md) [wiki: pmc-13633113-b2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-b2qwerty/article.md) [wiki: pmc-13633113-brain2qwerty](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13633113-brain2qwerty/article.md)
8. <a id="ref-8"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv preprint*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md)
9. <a id="ref-9"></a>Zhang, X., Liu, S. “Confidence-Ordering Reversal under Contextual Priors in Neural Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.08229](https://doi.org/10.48550/arXiv.2610.08229). arXiv:[2610.08229](https://arxiv.org/abs/2610.08229). Later; test-time history prior. [later] [wiki: arxiv-2610.08229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.08229/article.md) [wiki: arxiv-2610-08229-priors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-08229-priors/article.md)
10. <a id="ref-10"></a>Liang, S., Li, L., Zu, W., Feng, W., Hang, W. “Adaptive deep feature representation learning for cross-subject EEG decoding.” *BMC Bioinformatics*, 2024, 25, 393. doi:[10.1186/s12859-024-06024-w](https://doi.org/10.1186/s12859-024-06024-w). Prior; cited by the target; motor-imagery domain adaptation.
11. <a id="ref-11"></a>Zhang, M., Lévy, J., Rommel, C., Rapin, J., Bel, C., Bonnaire, J., et al. “Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.18114](https://doi.org/10.48550/arXiv.2608.18114). arXiv:[2608.18114](https://arxiv.org/abs/2608.18114). Later; per-subject LoRA on the language model. [later] [wiki: arxiv-2608.18114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114/article.md) [wiki: arxiv-2608-18114-natsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608-18114-natsent/article.md) [wiki: arxiv-2608.18114-brain2qwerty2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.18114-brain2qwerty2/article.md)
