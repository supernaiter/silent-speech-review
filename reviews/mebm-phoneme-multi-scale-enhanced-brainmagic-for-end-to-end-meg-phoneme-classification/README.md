# MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification

Jinghua Liang, Zifeng Zhang, Songyi Li, Linze Zheng. 2025 PNPL Competition at NeurIPS 2025; arXiv preprint, 2026. [arXiv:2603.02254](https://arxiv.org/abs/2603.02254)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audiobook listening, one listener | Listening (dataset protocol) |  | ● Standard (Training data unnamed.) |
| M02 Teacher signal | 39 phoneme labels from the dataset alignment | Forced-alignment phoneme labels |  | ● Standard (Labels as supplied.) |
| M03 Train / calibrate | One class per draw, variable averaging depth, hand-set class weights | Class-weighted loss on averages; of 1 prior 39-phoneme recipe | 1 of 1 | ● Standard (Weighted loss worth 0.98 points.) |
| M04 Use-time act | Listening; averaged test inputs | 100-repetition averages |  | ● Standard (–) |
| M05 Sensing | 306-channel MEG | Whole-head MEG |  | ● Standard (–) |
| M06 Decoding | BrainMagic encoders plus multi-scale dilated blocks | Linear classifier; of 7 prior | 4 of 7 | ● Standard (Added branches worth 1.20 and 1.35 points.) |
| M07 Runtime aids | None | None for isolated phonemes |  | – Not applicable (–) |
| M08 Output | Probabilities over 39 phonemes per window | Closed-set phoneme class |  | ● Standard (–) |
| M09 Confirmation | None | None offline |  | – Not applicable (–) |
| M10 Correction | None | None offline |  | – Not applicable (–) |
| M11 Eval reference | Dataset phoneme alignment | Corpus alignment |  | ● Standard (–) |
| M12 Evaluation | Six seeds on the tuning sessions | Organisers' holdout, macro-F1 |  | ● Standard (Selection and reporting share sessions.) |
| M13 Hardware & limits | Offline, 4.7 M parameters | Offline laboratory MEG |  | ● Standard (Averaged signals only.) |

</details>

## Verdict

On LibriBrain 2025 phoneme classification (39 classes, 100-repetition averages, macro-F1 on the competition's final-ranking holdout), the team behind this paper [[1]](#ref-1) scored 60.4% in the Extended track, 16.4 points above the 44% of the organisers' earlier reference model on the competition holdout and 13.2 points below the 73.6% of MEGConformer [concurrent] [[2]](#ref-2), still the best [[3]](#ref-3)<!--calc-->. The June 2025 figure of 60.39% for that reference names no split [[4]](#ref-4), and the paper itself gives only 60.95% on its own validation set (Table 1) and up to 72% "decoding accuracy" on half of the online test (Sec. 3.2). The decoder (M06) is standard: its gain sits in the BrainMagic encoder of Défossez et al. [[5]](#ref-5), while the multi-scale branch and the attention pooling the paper adds are worth 1.20 and 1.35 macro-F1 points against a seed standard deviation of 0.90 (Table 1)<!--calc-->. The training recipe (M03) is standard: the organisers' reference recipe already averaged same-phoneme windows in training and used a class-weighted loss [[6]](#ref-6). The strongest overreach is the ablation claim, because selection, tuning and every Table 1 number use the same two sessions (Sec. 3.1), and the training data go unnamed although the organisers list the team in the Extended track, whose entrants had to confirm data beyond LibriBrain [[3]](#ref-3).

## Against the field, component by component

### M06 Decoder: BrainMagic encoders with a parallel multi-scale branch

**Usual approach:** Of the 7 earlier MEG classifiers of perceived speech units, 4 use a linear classifier as best or only model and 3 a convolutional encoder, among them both LibriBrain references for the 39 phonemes [[6]](#ref-6) [[4]](#ref-4) (Appendix). None of the 7 (Appendix) uses the BrainMagic encoder, built for segment retrieval [[5]](#ref-5); the paper runs three of them beside 12 multi-scale dilated blocks (Sec. 2.1).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% macro-F1 on the final-ranking holdout, Standard track [[2]](#ref-2); MEGState's team [concurrent] second at 73% [[7]](#ref-7) [[3]](#ref-3).

Removing the BrainMagic encoder costs 6.52 points, the multi-scale branch 1.20 and the attention pooling 1.35 (Table 1)<!--calc-->; MEGState also uses multi-scale convolution [[7]](#ref-7). On the holdout the entry is 5.3 points below the third Standard-track prize winner at 65.7% [[3]](#ref-3)<!--calc-->. The 13.2-point gap to the winner is about the +13 points the organisers attribute to seed voting [[3]](#ref-3), so an unensembled submission could explain it; the paper does not say which it sent<!--calc-->. Verdict: standard; none of the 7 earlier studies pairs BrainMagic with a multi-scale branch (Appendix), but no matched result places the pairing above the field.

### M03 Training: single-class draws, variable averaging depth, tuned class weights

**Usual approach:** The only earlier 39-phoneme MEG recipe, the organisers' reference in two reports, uses a class-weighted loss, and LibriBrain averages same-phoneme windows in training and evaluation [[6]](#ref-6) [[4]](#ref-4) (Appendix). The paper averages fewer than 100 windows for rare classes (Eq. 2) and hand-sets ten class weights from 0.05 to 10.00 (Table 2).

**State of the art:** In 2026 the organisers reported that the top two entries weighted the loss by inverse-square-root or temperature-scaled class frequency [[3]](#ref-3).

The weighted loss is worth 0.98 points (Table 1)<!--calc-->; the sampler is not ablated. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audiobook listening, one listener | Listening (dataset protocol) | – | standard |
| M02 Training-only supervision | 39 phoneme labels from the dataset alignment | Forced-alignment phoneme labels | – | standard |
| M03 Training and adaptation | One class per draw, variable averaging depth, hand-set class weights | Class-weighted loss on averages; of 1 prior 39-phoneme recipe (1) | – | standard |
| M04 Use-time action | Listening; averaged test inputs | 100-repetition averages | – | standard |
| M05 Sensors | 306-channel MEG | Whole-head MEG | – | standard |
| M06 Processing and decoding | BrainMagic encoders plus multi-scale dilated blocks | Linear classifier; of 7 prior (4) | 73.6% macro-F1, final-ranking holdout, 100-window averages, Standard track, five-seed vote, 2025 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None for isolated phonemes | – | not applicable |
| M08 Output | Probabilities over 39 phonemes per window | Closed-set phoneme class | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | Dataset phoneme alignment | Corpus alignment | – | standard |
| M12 Evaluation | Six seeds on the tuning sessions | Organisers' holdout, macro-F1 | – | standard |
| M13 Device and cost | Offline, 4.7 M parameters | Offline laboratory MEG | – | standard |

## Where the claims outrun the evidence

- Selection and reporting share data. Sherlock1 sessions 11 and 12 serve for model selection, hyperparameter tuning and every Table 1 entry (Sec. 3.1), so "Removing any individual component leads to a consistent degradation" (Sec. 3.2) rests on gaps of about one seed standard deviation, measured where the configuration was chosen.
- The local set does not mirror the holdout. The paper claims "statistical alignment with the competition's evaluation protocol" (Sec. 1), yet Eq. 1 averages n or 1.5n windows for classes with fewer than 100 per session, while the competition's evaluation data average 100 repetitions [[3]](#ref-3)<!--calc-->.
- The 72% is called "decoding accuracy" although the leaderboard scores macro-F1, and "the first half" names no holdout partition (Sec. 3.2); the competition keeps the public-leaderboard holdout apart from the final-ranking holdout [[3]](#ref-3). Beside the authors' explanation, their submission strategy (Sec. 3.2), a second explanation is possible: the holdout held a hidden single-trial partition whose shifting statistics teams noticed [[3]](#ref-3).
- "Competitive" (Abstract) holds within the Extended track only, whose best score, this team's 60.4%, trailed all three Standard-track prize winners [[3]](#ref-3). The authors note that the study relies on averaged signals (Sec. 4).

## What the field needs next

- M06: BrainMagic alone, the full model and a convolutional reference, same sampler, selected on separate sessions.
- M03: hand-tuned weights against an inverse-square-root rule; the variable-depth sampler against fixed 100-window averages.
- M12: macro-F1 on a named holdout partition at 1, 10 and 100 averaged windows.

## Questions for the authors

- Which sessions trained the final model, and did the Extended-track entry use data beyond LibriBrain or pretrained BrainMagic weights?
- Which metric and partition give "up to 72%", and was the submission an ensemble?
- On which data were the class weights in Table 2 tuned?
- How many classes were discarded from the local set for too few samples (Sec. 3.1)?

## Appendix: literature search

Window: prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08, by month (target first public 27 Feb 2026, arXiv:2603.02254v1). LibriBrain [[6]](#ref-6) and the competition description [[4]](#ref-4) appeared in June 2025 and are prior; MEGConformer [[2]](#ref-2), MEGState [[7]](#ref-7) and the same group's MEBM-Speech [[8]](#ref-8) are [concurrent]; the organisers' report [[3]](#ref-3) is [later]. One population for M03 and M06. Inclusion rule: classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity from non-invasive MEG recorded during listening; word, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions merged by title; every work the target cites screened by the same rule. Records screened: 75 (54 keyword matches on title and index text, 21 added from the LibriBrain screen, a word-level MEG screen and reference lists); excluded 60, among them Verkhlyutov et al. 2023 and Jia et al. 2025 (word or sentence decoding); included 15 records, 13 unique studies besides the target: prior 7, [concurrent] 5, [later] 1; unclassified 0. Prior studies: Beach et al. 2021 [[9]](#ref-9), Gwilliams et al. 2022 [[10]](#ref-10), MEG-MASC 2023 [[11]](#ref-11), Jayalath et al. 2024 [[12]](#ref-12), de Zuazo et al. 2025 [[13]](#ref-13), LibriBrain 2025 [[6]](#ref-6), competition reference 2025 [[4]](#ref-4). Excluded works cited by the target: Défossez et al. 2023 [[5]](#ref-5) (segment retrieval; source of the BrainMagic encoder), Metzger et al. 2023, Willett et al. 2023 and Card et al. 2024 (intracranial).

- M06, perceived-speech-meg-unit-classifier-backbone. Inclusion rule: the population above; design compared: classifier family and backbone. Slot-filled: 7,345 unique studies; keyword matches 46 unique studies. Prior (of 7): linear classifier best or only 4; convolutional encoder 3; BrainMagic spatial-attention and dilated-convolution encoder 0 (Jayalath et al. 2024 adapt the SEANet encoder from the same codebase, without spatial attention); parallel multi-scale convolutional branch 0 (confirmed). LibriBrain and the competition description are two reports of one group's reference model. Known-item recall 0.78 (7 of 9 known MEG speech-unit and speech-activity classifiers; Jayalath et al. 2024 and MEG-MASC added from reference lists). Deciding priors read: [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), [[12]](#ref-12), [[13]](#ref-13), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11). State of the art [[2]](#ref-2), Sec. 6; [[3]](#ref-3), Table 1.
- M03, perceived-speech-meg-phoneme-class-balancing. Inclusion rule: the population above; design compared: class balancing and training-time averaging. Slot-filled: 1,526 unique studies; keyword matches 46 unique studies. Prior 39-phoneme classifiers 2 of 7, both reports of one group's reference recipe, counted once: class-weighted loss 1 of 1 (attributed by LibriBrain to the competition reference, Sec. 4.2; LibriBrain's main model is unweighted); same-phoneme averaging stated for training 1 of 1; one class drawn per iteration with variable averaging depth 0 of 7 (confirmed). The other 5 prior studies classify binary contrasts or regress features; de Zuazo et al. 2025 balance phone pairs by subsampling. Read: [[6]](#ref-6), [[4]](#ref-4), [[13]](#ref-13); [concurrent] [[7]](#ref-7), Algorithm 1; state of the art [[3]](#ref-3), Sec. 3.4.2.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *2025 PNPL Competition at the 39th Conference on Neural Information Processing Systems (NeurIPS 2025); arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). Team I love silksong in the 2025 PNPL Competition. Fixed version arXiv:2603.02254v1 (27 Feb 2026). [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
2. <a id="ref-2"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 121-128. doi:[10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443v1 (1 Dec 2025, LibriBrain Workshop, NeurIPS 2025) with preliminary leaderboard numbers; Odyssey 2026 version reports the final ranking. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification) [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
3. <a id="ref-3"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2023-2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Organisers' report of the final rankings on the competition holdout. [later]
4. <a id="ref-4"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS 2025 Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J.-R. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
7. <a id="ref-7"></a>Suzuki, S., Hsu, C.-C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *arXiv preprint (LibriBrain Competition 2025, NeurIPS 2025)*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). BrainWatson team; second in the Standard-track phoneme ranking. [concurrent] [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
8. <a id="ref-8"></a>Li, S., Zheng, L., Liang, J., Zhang, Z. “MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection.” *NeurIPS 2025 PNPL Competition Workshop; arXiv preprint*, 2026. arXiv:[2603.02255](https://arxiv.org/abs/2603.02255). Same group as the target. [concurrent] [wiki: arxiv-2603-02255-mebm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-02255-mebm/article.md)
9. <a id="ref-9"></a>Beach, S. D., Ozernov-Palchik, O., May, S. C., Centanni, T. M., Gabrieli, J. D. E., Pantazis, D. “Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks.” *Neurobiology of Language*, 2021, 2(2), 254-279. doi:[10.1162/nol_a_00034](https://doi.org/10.1162/nol_a_00034). [wiki: pmc-8360503-meg-subphonemic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-meg-subphonemic/article.md) [wiki: doi-10.1162-nol_a_00034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-nol_a_00034/article.md)
10. <a id="ref-10"></a>Gwilliams, L., King, J.-R., Marantz, A., Poeppel, D. “Neural dynamics of phoneme sequences reveal position-invariant code for content and order.” *Nature Communications*, 2022, 13, 6606. doi:[10.1038/s41467-022-34326-1](https://doi.org/10.1038/s41467-022-34326-1).
11. <a id="ref-11"></a>Gwilliams, L., Flick, G., Marantz, A., Pylkkänen, L., Poeppel, D., King, J.-R. “Introducing MEG-MASC a high-quality magneto-encephalography dataset for evaluating natural speech processing.” *Scientific Data*, 2023, 10, 862. doi:[10.1038/s41597-023-02752-5](https://doi.org/10.1038/s41597-023-02752-5). [wiki: pmc-10695966-megmasz](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10695966-megmasz/article.md)
12. <a id="ref-12"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *arXiv preprint; ICML 2025*, 2024. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
13. <a id="ref-13"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding phone pairs from MEG signals across speech modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Same group as MEGConformer. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)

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
- [`components/M03/perceived-speech-meg-phoneme-class-balancing.csv`](../../components/M03/perceived-speech-meg-phoneme-class-balancing.csv): M03 topic "perceived-speech-meg-phoneme-class-balancing", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/perceived-speech-meg-unit-classifier-backbone.csv`](../../components/M06/perceived-speech-meg-unit-classifier-backbone.csv): M06 topic "perceived-speech-meg-unit-classifier-backbone", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
