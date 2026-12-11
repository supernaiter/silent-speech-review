# MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification

Xabier de Zuazo, Ibon Saratxaga, Eva Navas. Odyssey 2026, pp. 121-128. [doi:10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18) · [arXiv:2512.01443](https://arxiv.org/abs/2512.01443)

## Verdict

On LibriBrain 2025 Standard-track phoneme classification (39 classes, 100-trial averaged windows, F1-macro on the competition holdout), the first public version reported 65.83% against 73.82% for the public-leaderboard leader and 88.90% against 91.66% for speech detection (arXiv v1, Table 1) [[1]](#ref-1); in the final ranking the same system is first at 73.6%, 0.6 points above BrainWatson's 73%, while its speech detection stays below the 92.18% Standard-track winner [[2]](#ref-2), and no later system in the population reports a higher phoneme score (Appendix). The two changed components, a Conformer decoder (M06) and per-window instance normalization (M03), both depart from the two earlier MEG classifiers of perceived speech units (Appendix) and are both standard, because neither gain is isolated from the rest of the recipe. The phoneme win rests on five-seed majority voting and 100-trial averaging: the paper reports no non-Conformer phoneme baseline, and its larger Conformer scores 44.29 against 44.09 for a smaller one (Table 3). The claim that Conformers "transfer productively" to MEG holds for speech detection, not yet for phonemes.

## Against the field, component by component

### M06 Decoder: Conformer on raw MEG windows

**Usual approach:** Before this paper, both earlier MEG classifiers of perceived speech units used linear decoders on epoched sensor data, a linear SVM per time point [[3]](#ref-3) and an Elastic Net that beat feed-forward, convolutional and Transformer models in the same group's phone-pair study [[4]](#ref-4); none of the 2 used a Conformer (Appendix).

**State of the art:** The final 2025 ranking puts this system first on Standard-track phonemes at 73.6%, with the state-space MEGState second at 73% [[2]](#ref-2), [[5]](#ref-5) [concurrent]; for speech detection the Standard-track best is 92.18% and the Extended-track best 95.6% [[2]](#ref-2), against this paper's 88.90%.

The speech evidence is clean: with data, windows and seeds matched, the Conformer scores 87.59±0.70 F1-macro on test against 79.67±0.50 for SEANet (Table 2; W=0, p=0.002). The phoneme evidence is not. The winning margin over MEGState is 0.6 points [[2]](#ref-2), smaller than this paper's own spread across five pre-ensemble seeds (±1.77, Sec. 6), and both teams ensembled five models: 55.09 to 73.60 here, 55.74 to 68.41 for MEGState on the public leaderboard [[5]](#ref-5). The organisers attribute about +13 points across teams to majority voting [[2]](#ref-2). Verdict: standard: new against the two earlier studies, but its gain on the winning task is not isolated, and on speech it trails three Standard-track entries.

### M03 Input normalization: per-window instance normalization

**Usual approach:** Both earlier studies z-scored with statistics pooled over a prestimulus baseline [[3]](#ref-3) or over a recording and phone pair [[4]](#ref-4); per-window normalization appears in 0 of 2 (Appendix).

**State of the art:** In 2026 the organisers named instance-level normalization as critical for holdout generalization in the winning team [[2]](#ref-2); the [concurrent] MEBM systems also normalize each segment separately [[6]](#ref-6), [[7]](#ref-7).

The paper states that instance normalization improved holdout generalization by "over +200%", against +17.8% for batch and +88.2% for layer normalization (Sec. 6), but gives no base scores, split or seed count for these figures. Its own diagnosis shows why: holdout windows have a bimodal RMS distribution with a peak near 0.08 and mean 0.64±0.22, against 0.51±0.09 on test (Sec. 7.4, Fig. 7). Per-window normalization thus corrects a scale shift specific to this holdout. Verdict: standard; the departure is real but its size is not anchored.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LibriBrain training sessions (audiobook listening, one participant) | Listening to stories or syllables, several participants | – | standard |
| M02 Training-only supervision | Speech/silence and 39 phoneme labels from the benchmark | Stimulus-aligned unit labels | – | standard |
| M03 Training and adaptation | Per-window instance normalization | Pooled-statistics z-score; of 2 prior (2) | Phoneme Standard track 73.6% (this paper), MEGState 73%; speech Standard 92.18%, 2026 [[2]](#ref-2) | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 306-channel MEG, 250 Hz, one participant | Whole-head MEG | – | standard |
| M06 Processing and decoding | Conformer on raw windows, five-seed majority vote for phonemes | Linear classifier on epochs; of 2 prior (2) | Phoneme Standard track 73.6% (this paper), MEGState 73%; speech Standard 92.18%, 2026 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None (argmax per window) | None | – | not applicable |
| M08 Output | Speech/silence and phoneme class | Unit class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark voice-activity and phoneme alignments | Stimulus annotations | – | standard |
| M12 Evaluation | Official splits, ten seeds, Wilcoxon tests | One score per system | – | standard |
| M13 Device and cost | Offline GPU training and evaluation | Offline | – | not applicable |

## Where the claims outrun the evidence

- The phoneme baseline has three values. The Odyssey Table 1 lists the official Baseline at 6.10%; arXiv v1 lists 60.39% for the same row, which matches the competition reference model [[8]](#ref-8); the organisers' report gives 44% [[2]](#ref-2). The ensemble gain is also restated, +15.4% in v1 and +33.6% in the Odyssey version.
- "A key step toward scalable brain-computer interfaces" (Abstract) rests on windows averaged over 100 trials. Without averaging, the same backbone scores 5.37±0.21 F1-macro on test (Table 4), close to the 5.38% best single-trial hidden-track score on the holdout [[2]](#ref-2), against chance of 2.6% for balanced classes. The authors concede single-subject data (Sec. 8).
- "Our phoneme results exceed those reported by systems submitted to the Extended track" (Sec. 6) is correct, 73.6% against 60.4% [[2]](#ref-2), but that track lacked competitive depth, so it says nothing about extra data.

## What the field needs next

- M06: a phoneme comparison of Conformer, convolutional and state-space decoders with ensemble size, averaging and seeds fixed, to say which backbone carries the score.
- M03: holdout F1-macro with and without instance normalization, with base scores, on a second listener.
- M04: single-trial phoneme decoding as the headline, since averaged windows do not exist in use.

## Questions for the authors

- Which split gives 55.09±1.77, and which base scores produce the "+200%", "+17.8%" and "+88.2%" figures?
- Why does the Odyssey Table 1 list the phoneme Baseline at 6.10% when v1 lists 60.39%?
- How does the Conformer compare with SEANet on the phoneme task?

## Appendix: literature search

Window: prior = first public before 2025-06; [concurrent] 2025-06 to 2026-06; [later] after 2026-06, by month (target first public 1 Dec 2025, arXiv:2512.01443v1). LibriBrain [[9]](#ref-9) and the competition description [[8]](#ref-8) appeared in June 2025 and are [concurrent]; the organisers' report [[2]](#ref-2) has a year (2026) and no month. One population for M03 and M06. Inclusion rule: classifiers of perceived speech units (phonemes, phone pairs, phonetic features, syllables) or of speech activity from non-invasive MEG recorded during listening; word, sentence and semantic decoders, segment retrieval, sound-category decoding, production, imagery and covert tasks, EEG-only and intracranial recordings, datasets with word-level baselines only, reviews and neurophysiology studies without a classifier are excluded; versions merged by title; every work the target cites screened by the same rule. Records screened: 74 (54 keyword matches on title and index text, 20 added from the LibriBrain screen and the reference list); excluded 62; included 12 records, 10 unique studies besides the target: prior 2, [concurrent] 6, [later] 2; unclassified 0.

- M06, perceived-speech-meg-unit-classifier-architecture. Inclusion rule: the population above; design compared: classifier family. Slot-filled: 7,345 unique studies; keyword matches 46 unique studies. Prior (of 2): linear classifier best or only 2; attention-based encoder tested 1; Conformer 0 (confirmed). Known-item recall 1.0 (7 of 7 MEG speech-unit and speech-activity classifiers). Deciding priors read: [[3]](#ref-3), [[4]](#ref-4). State of the art [[2]](#ref-2), Table 1; [[5]](#ref-5), Table 1.
- M03, perceived-speech-meg-input-normalization. Inclusion rule: the population above; design compared: normalization statistics. Slot-filled: 1,526 unique studies; keyword matches 46 unique studies. Prior (of 2): pooled-statistics z-score 2; per-window instance normalization 0 (confirmed). Read: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6); state of the art [[2]](#ref-2), Sec. 3.4.2.

## References

Numbered by first citation. BibTeX in the same order and keys: [megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification.bib](megconformer-conformer-based-meg-decoder-for-robust-speech-and-phoneme-classification.bib).

1. <a id="ref-1"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 121-128. doi:[10.21437/Odyssey.2026-18](https://doi.org/10.21437/Odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443v1 (1 Dec 2025, LibriBrain Workshop, NeurIPS 2025) with preliminary leaderboard numbers; Odyssey 2026 version reports the final ranking. [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
2. <a id="ref-2"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Organisers' report of the final rankings on the competition holdout.
3. <a id="ref-3"></a>Beach, S. D., Ozernov-Palchik, O., May, S. C., Centanni, T. M., Gabrieli, J. D. E., Pantazis, D. “Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks.” *Neurobiology of Language*, 2021, 2(2), 254-279. doi:[10.1162/nol_a_00034](https://doi.org/10.1162/nol_a_00034). [wiki: pmc-8360503-meg-subphonemic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-meg-subphonemic/article.md) [wiki: doi-10.1162-nol_a_00034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-nol_a_00034/article.md)
4. <a id="ref-4"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding phone pairs from MEG signals across speech modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Same group; prior. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
5. <a id="ref-5"></a>Suzuki, S., Hsu, C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *arXiv preprint (LibriBrain Competition 2025, NeurIPS 2025)*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). BrainWatson team; second in the Standard-track phoneme ranking. [concurrent] [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
6. <a id="ref-6"></a>Li, S., Zheng, L., Liang, J., Zhang, Z. “MEBM-Speech: Multi-scale Enhanced BrainMagic for Robust MEG Speech Detection.” *arXiv preprint*, 2026. arXiv:[2603.02255](https://arxiv.org/abs/2603.02255). [concurrent] [wiki: arxiv-2603-02255-mebm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-02255-mebm/article.md)
7. <a id="ref-7"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). [concurrent] [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
8. <a id="ref-8"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS 2025 Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). [concurrent] [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
9. <a id="ref-9"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). [concurrent] [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
