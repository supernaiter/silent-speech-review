# MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification

Jinghua Liang, Zifeng Zhang, Songyi Li, Linze Zheng. 2025 PNPL Competition at NeurIPS 2025; arXiv preprint, 2026. [arXiv:2603.02254](https://arxiv.org/abs/2603.02254)

## Verdict

On LibriBrain 2025 phoneme classification (39 classes, 100-repetition averages, macro-F1 on the competition's final-ranking holdout), the team behind this paper [[1]](#ref-1) scored 60.4% in the Extended track [[2]](#ref-2), level with the 60.39% the organisers published in June 2025 for their reference model with no split named [[3]](#ref-3) and 13.2 points below the 73.6% of MEGConformer [concurrent] [[4]](#ref-4), still the best<!--calc-->. The paper reports neither, only 60.95% on its own validation set (Table 1) and up to 72% "accuracy" on half of the online test (Sec. 3.2). The decoder (M06) is standard: its gain sits in the BrainMagic encoder of Défossez et al. [[5]](#ref-5), while the two branches the paper adds are worth 1.20 and 1.35 macro-F1 points against a seed standard deviation of 0.90 (Table 1)<!--calc-->. The training recipe (M03) is standard: LibriBrain already averaged same-phoneme windows in training and used a class-weighted loss [[6]](#ref-6). The strongest overreach is the ablation claim, because selection, tuning and every Table 1 number use the same two sessions (Sec. 3.1), and the training data go unnamed although the organisers list the team in the Extended track, whose entrants had to confirm data beyond LibriBrain [[2]](#ref-2).

## Against the field, component by component

### M06 Decoder: BrainMagic encoders with a parallel multi-scale branch

**Usual approach:** Of the 7 earlier MEG classifiers of perceived speech units, 4 use a linear classifier as best or only model and 3 a convolutional encoder, among them both LibriBrain references for the 39 phonemes [[6]](#ref-6) [[3]](#ref-3) (Appendix). None of the 7 (Appendix) uses the BrainMagic encoder, built for segment retrieval [[5]](#ref-5); the paper runs three of them beside 12 multi-scale dilated blocks (Sec. 2.1).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% macro-F1 on the final-ranking holdout, Standard track [[4]](#ref-4); MEGState's team [concurrent] second at 73% [[7]](#ref-7) [[2]](#ref-2).

Removing the BrainMagic encoder costs 6.52 points, the multi-scale branch 1.20 and the attention pooling 1.35 (Table 1)<!--calc-->; MEGState also uses multi-scale convolution [[7]](#ref-7). On the final-ranking holdout the entry is 16.4 points above the 44% the organisers' report gives their reference model, 5.3 below the third Standard-track prize winner at 65.7% and 13.2 below the winner [[2]](#ref-2)<!--calc-->. That gap matches the +13 points the organisers attribute to seed ensembling [[2]](#ref-2), and the paper does not say whether it submitted an ensemble. Verdict: standard; none of the 7 earlier studies pairs BrainMagic with a multi-scale branch (Appendix), but no matched result places the pairing above the field.

### M03 Training: single-class draws, variable averaging depth, tuned class weights

**Usual approach:** Both earlier 39-phoneme MEG classifiers use a class-weighted loss, and LibriBrain averages same-phoneme windows in training and evaluation [[6]](#ref-6) (Appendix). The paper averages fewer than 100 windows for rare classes (Eq. 2) and hand-sets ten class weights from 0.05 to 10.00 (Table 2).

**State of the art:** In 2026 the organisers reported that the top two entries weighted the loss by inverse-square-root or temperature-scaled class frequency [[2]](#ref-2).

The weighted loss is worth 0.98 points (Table 1)<!--calc-->; the sampler is not ablated. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audiobook listening, one listener | Listening (dataset protocol) | – | standard |
| M02 Training-only supervision | 39 phoneme labels from the dataset alignment | Forced-alignment phoneme labels | – | standard |
| M03 Training and adaptation | One class per draw, variable averaging depth, hand-set class weights | Class-weighted loss on averages; of 2 prior 39-phoneme classifiers (2) | – | standard |
| M04 Use-time action | Listening; averaged test inputs | 100-repetition averages | – | standard |
| M05 Sensors | 306-channel MEG | Whole-head MEG | – | standard |
| M06 Processing and decoding | BrainMagic encoders plus multi-scale dilated blocks | Linear classifier; of 7 prior (4) | 73.6% macro-F1, final-ranking holdout, 2025 [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None for isolated phonemes | – | not applicable |
| M08 Output | Probabilities over 39 phonemes per window | Closed-set phoneme class | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | Dataset phoneme alignment | Corpus alignment | – | standard |
| M12 Evaluation | Six seeds on the tuning sessions | Organisers' holdout, macro-F1 | – | standard |
| M13 Device and cost | Offline, 4.7 M parameters | Offline laboratory MEG | – | standard |

## Where the claims outrun the evidence

- Selection and reporting share data. Sherlock1 sessions 11 and 12 serve for model selection, hyperparameter tuning and every Table 1 entry (Sec. 3.1), so "Removing any individual component leads to a consistent degradation" (Sec. 3.2) rests on gaps of about one seed standard deviation, measured where the configuration was chosen.
- The local set does not mirror the holdout. The paper claims "statistical alignment with the competition's evaluation protocol" (Sec. 1), yet Eq. 1 averages n or 1.5n windows for classes with fewer than 100 per session, while the competition's evaluation data average 100 repetitions [[2]](#ref-2)<!--calc-->.
- The 72% names neither metric nor partition (Sec. 3.2); the competition scores macro-F1 and keeps the public-leaderboard holdout apart from the final-ranking holdout [[2]](#ref-2). Beside the authors' own explanation, their submission strategy (Sec. 3.2), the holdout held a hidden single-trial partition whose shifting statistics teams noticed [[2]](#ref-2).
- "Competitive" (Abstract) holds within the Extended track only, whose best score, this team's 60.4%, trailed all three Standard-track prize winners [[2]](#ref-2). The authors state that the study relies on averaged signals and leave single-trial decoding to future work (Sec. 4).

## What the field needs next

- M06: BrainMagic alone, the full model and a convolutional reference with the same sampler, selected on separate sessions, with and without ensembling.
- M03: the hand-tuned weights against an inverse-square-root rule, and the variable-depth sampler against fixed 100-window averages.
- M12: macro-F1 on a named holdout partition at 1, 10 and 100 averaged windows.

## Questions for the authors

- Which sessions trained the final model, and did the Extended-track entry use data beyond LibriBrain or pretrained BrainMagic weights?
- Which metric and partition give "up to 72%", and was the submission an ensemble?
- On which data were the class weights in Table 2 tuned?
- How many classes were discarded from the local set for too few samples (Sec. 3.1)?

## Appendix: literature search

Window: prior = first public before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after 2026-08, by month (target first public 27 Feb 2026, arXiv:2603.02254v1). LibriBrain [[6]](#ref-6) and the competition description [[3]](#ref-3) appeared in June 2025 and are prior; MEGConformer [[4]](#ref-4), MEGState [[7]](#ref-7) and the same group's MEBM-Speech [[8]](#ref-8) are [concurrent]; the organisers' report [[2]](#ref-2) is [later]. One population for M03 and M06. Inclusion rule: classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity from non-invasive MEG recorded during listening; word, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions merged by title; every work the target cites screened by the same rule. Records screened: 72 (54 keyword matches on title and index text, 18 added from the LibriBrain screen and reference lists); excluded 57; included 15 records, 13 unique studies besides the target: prior 7, [concurrent] 5, [later] 1; unclassified 0. Prior studies: Beach et al. 2021 [[9]](#ref-9), Gwilliams et al. 2022 [[10]](#ref-10), MEG-MASC 2023 [[11]](#ref-11), Jayalath et al. 2024 [[12]](#ref-12), de Zuazo et al. 2025 [[13]](#ref-13), LibriBrain 2025 [[6]](#ref-6), competition reference 2025 [[3]](#ref-3). Excluded works cited by the target: Défossez et al. 2023 [[5]](#ref-5) (segment retrieval; source of the BrainMagic encoder), Metzger et al. 2023, Willett et al. 2023 and Card et al. 2024 (intracranial).

- M06, perceived-speech-meg-unit-classifier-backbone. Inclusion rule: the population above; design compared: classifier family and backbone. Slot-filled: 7,345 unique studies; keyword matches 46 unique studies. Prior (of 7): linear classifier best or only 4; convolutional encoder 3; BrainMagic spatial-attention and dilated-convolution encoder 0; parallel multi-scale convolutional branch 0 (confirmed). Known-item recall 0.78 (7 of 9 known MEG speech-unit and speech-activity classifiers; Jayalath et al. 2024 and MEG-MASC added from reference lists). Deciding priors read: [[6]](#ref-6), [[3]](#ref-3), [[5]](#ref-5), [[12]](#ref-12), [[13]](#ref-13), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11). State of the art [[4]](#ref-4), Sec. 6; [[2]](#ref-2), Table 1.
- M03, perceived-speech-meg-phoneme-class-balancing. Inclusion rule: the population above; design compared: class balancing and training-time averaging. Slot-filled: 1,526 unique studies; keyword matches 46 unique studies. Prior 39-phoneme classifiers 2 of 7; class-weighted loss 2 of 2 (the competition reference as stated by LibriBrain, Sec. 4.2); same-phoneme averaging stated for training 1 of 2; one class drawn per iteration with variable averaging depth 0 of 7 (confirmed). The other 5 prior studies classify binary contrasts or regress features; de Zuazo et al. 2025 balance phone pairs by subsampling. Read: [[6]](#ref-6), [[3]](#ref-3), [[13]](#ref-13); [concurrent] [[7]](#ref-7), Algorithm 1; state of the art [[2]](#ref-2), Sec. 3.4.2.

## References

Numbered by first citation. BibTeX in the same order and keys: [mebm-phoneme-multi-scale-enhanced-brainmagic-for-end-to-end-meg-phoneme-classification.bib](mebm-phoneme-multi-scale-enhanced-brainmagic-for-end-to-end-meg-phoneme-classification.bib).

1. <a id="ref-1"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *2025 PNPL Competition at the 39th Conference on Neural Information Processing Systems (NeurIPS 2025); arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). Team I love silksong in the 2025 PNPL Competition. Fixed version arXiv:2603.02254v1 (27 Feb 2026). [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
2. <a id="ref-2"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Organisers' report of the final rankings on the competition holdout. [later]
3. <a id="ref-3"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS 2025 Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
4. <a id="ref-4"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 121-128. doi:[10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443v1 (1 Dec 2025, LibriBrain Workshop, NeurIPS 2025) with preliminary leaderboard numbers; Odyssey 2026 version reports the final ranking. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification) [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
7. <a id="ref-7"></a>Suzuki, S., Hsu, C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *arXiv preprint (LibriBrain Competition 2025, NeurIPS 2025)*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). BrainWatson team; second in the Standard-track phoneme ranking. [concurrent] [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
8. <a id="ref-8"></a>Li, S., Zheng, L., Liang, J., Zhang, Z. “MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection.” *NeurIPS 2025 PNPL Competition Workshop; arXiv preprint*, 2026. arXiv:[2603.02255](https://arxiv.org/abs/2603.02255). Same group as the target. [concurrent] [wiki: arxiv-2603-02255-mebm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-02255-mebm/article.md)
9. <a id="ref-9"></a>Beach, S. D., Ozernov-Palchik, O., May, S. C., Centanni, T. M., Gabrieli, J. D. E., Pantazis, D. “Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks.” *Neurobiology of Language*, 2021, 2(2), 254-279. doi:[10.1162/nol_a_00034](https://doi.org/10.1162/nol_a_00034). [wiki: pmc-8360503-meg-subphonemic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-meg-subphonemic/article.md) [wiki: doi-10.1162-nol_a_00034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-nol_a_00034/article.md)
10. <a id="ref-10"></a>Gwilliams, L., King, J., Marantz, A., Poeppel, D. “Neural dynamics of phoneme sequences reveal position-invariant code for content and order.” *Nature Communications*, 2022, 13, 6606. doi:[10.1038/s41467-022-34326-1](https://doi.org/10.1038/s41467-022-34326-1).
11. <a id="ref-11"></a>Gwilliams, L., Flick, G., Marantz, A., Pylkkänen, L., Poeppel, D., King, J. “Introducing MEG-MASC a high-quality magneto-encephalography dataset for evaluating natural speech processing.” *Scientific Data*, 2023, 10, 862. doi:[10.1038/s41597-023-02752-5](https://doi.org/10.1038/s41597-023-02752-5). [wiki: pmc-10695966-megmasz](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10695966-megmasz/article.md)
12. <a id="ref-12"></a>Jayalath, D., Landau, G., Shillingford, B., Woolrich, M., Parker Jones, O. “The Brain's Bitter Lesson: Scaling Speech Decoding With Self-Supervised Learning.” *arXiv preprint; ICML 2025*, 2024. arXiv:[2406.04328](https://arxiv.org/abs/2406.04328).
13. <a id="ref-13"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding phone pairs from MEG signals across speech modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Same group as MEGConformer. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
