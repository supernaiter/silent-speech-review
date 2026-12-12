# Contrastive representation learning with transformers for robust auditory EEG decoding

Lies Bollens, Bernd Accou, Hugo Van hamme, Tom Francart. Scientific Reports 15:28744, 2025 (preprint October 2024). [doi:10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4)

## Verdict

At first public, the paper set new bests on the official 2023 Auditory EEG Decoding Challenge test sets with 180 training subjects against the winners' 71: 87.01% match-mismatch final score against 82.13%, and 0.1762 Pearson r for envelope regression against 0.1589 [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3). Both still stand, but not on matched data: the [later] SCANS, trained on the 71 challenge subjects, scores 86.1 [[4]](#ref-4), above the target's single model at 85.27<!--calc-->, so only the 16-model ensemble with extra data keeps the lead. No matched-data run is reported (Dataset; Fig. 7), so no component earns the record. The contrastive objective (M02) is standard, preceded by a CLIP loss on listening EEG [[5]](#ref-5) and an InfoNCE loss over segments of the same story with the same wav2vec 2.0 model [[6]](#ref-6) (Appendix). The transformer encoder (M06) is standard: a transformer won the 2023 regression task [[3]](#ref-3), and depth gives no significant gain on held-out subjects (Results, Ablation Study).

## Against the field, component by component

### M02 Training objective: multi-negative contrastive loss

**Usual approach:** 9 of 11 earlier neural models that match listening EEG to speech train a binary loss with one mismatched segment (Appendix), as in [[7]](#ref-7) and [[8]](#ref-8); the [concurrent] 2024 challenge format adds four mismatched segments. The paper uses a symmetric CLIP loss over 128 three-second segments of the same recording.

**State of the art:** The paper's 87.01% ensemble with 180 training subjects (2024) is still the best on the 2023 test set; the [later] SCANS, with 71 subjects and its own impostors, reaches 87.09% / 84.12% against the target's single model at 85.72% / 84.37% [[4]](#ref-4), [[1]](#ref-1).

Défossez et al. trained a CLIP loss with in-batch negatives and wav2vec 2.0 targets on listening M/EEG [[5]](#ref-5); Wang et al. trained InfoNCE on SparrKULee with 32 negatives from "other segments of the same stimulus" and the same Dutch wav2vec 2.0 model [[6]](#ref-6). The target cites both (Introduction) [[1]](#ref-1); the combination is new, the objective is not.

Without the CLIP loss, accuracy falls to "around 70%" (Results, Ablation Study), below the challenge's dilated-convolution baseline trained on 71 subjects (77.59% / 77.34%) [[4]](#ref-4). The ablation shows this encoder needs the contrastive loss, not that contrastive training beats a good binary objective. Verdict: standard.

### M06 EEG encoder: convolution plus a ten-block transformer

**Usual approach:** 12 of 21 earlier models with a classified EEG encoder use convolutions, among them the winner's 50-model dilated ensemble [[2]](#ref-2); 3 add attention layers [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10) (Appendix). The paper stacks ten convolution-attention-feedforward blocks.

**State of the art:** The paper's 0.1762 Pearson r ensemble with 180 training subjects (2024) is still the best regression score on the official 2023 test set; the prior best was 0.1589 (0.1895 seen, 0.0976 unseen) with 71 subjects [[3]](#ref-3), and no later result exists on that set (Appendix).

A single model scores 0.1852 on seen subjects; the authors concede the seen-subject lead disappears without ensembling (Discussion) [[1]](#ref-1). The lead left is on unseen subjects (0.1188 against 0.0976), where the training pools differ most. Depth helps significantly only for seen subjects (Results, Ablation Study), yet the Discussion calls it "vital". Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories | Listening to continuous speech | – | standard |
| M02 Training-only supervision | CLIP loss, negatives from the same recording; wav2vec 2.0 | Of 11 prior matching models: binary loss, one mismatched segment (9) | 87.01%, 2023 test; 180 vs 71 training subjects (this paper, 2024) | standard |
| M03 Training and adaptation | Pooled training on 180 subjects (109 not public); fine-tuning | Subject-independent training on the 71 challenge subjects | – | standard |
| M04 Use-time action | Listening, offline | Listening, offline | – | standard |
| M05 Sensors | 64-channel scalp EEG, 64 Hz | 64-channel scalp EEG | – | standard |
| M06 Processing and decoding | Convolution plus 10-block transformer, 3.5M parameters | Of 21 prior: convolutional encoder (12) | 0.1762 r, 2023 test; 180 vs 71 training subjects (this paper, 2024) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Match decision; envelope from a linear readout | Match decision or regressed envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Time-aligned stimulus segment | Time-aligned stimulus segment | – | standard |
| M12 Evaluation | Official test sets; 16 runs averaged; Wilcoxon tests | Official challenge test sets | – | standard |
| M13 Device and cost | Offline; ensemble about 56M parameters | Offline | – | standard |

## Where the claims outrun the evidence

- The 109 extra training subjects are not public (Dataset). By Fig. 7 the model needs at least 50 training subjects for 80% on held-out subjects, which suggests that part of the single model's 3.39-point lead over the winner's 80.98% there comes from data<!--calc--> [[1]](#ref-1); the figure gives no value at 71 subjects.
- "Without explicitly training the model for these tasks" overstates task 1, which the authors call a simplified contrastive loss (Discussion) [[1]](#ref-1).
- Five contradictions [[1]](#ref-1): 15 ensemble members in Results, 16 elsewhere; 14 held-out subjects in Dataset, 15 in Experiments; a training-size curve over 1-194 subjects in Methods and 1 to 190 in Fig. 7, though 180 subjects lie outside test set 2; held-out-subject regression without CLIP both significantly lower and not different (Ablation Study); the wav2vec gain significant in Results, "not significant" in Discussion.
- The fine-tuning gain is called a median rise from 87.32% to 90.12%, but 87.32% is the test-set-1 mean [[1]](#ref-1).

## What the field needs next

- M02 and M03: train the encoder on the 71 challenge subjects with a binary and with the CLIP loss, reporting the spread over runs.
- M06: test transformer depth on held-out subjects with run-level variance.
- M03: fine-tune on unseen subjects, calibration separate from test data.

## Questions for the authors

- What do the full and no-CLIP models score with the 71 challenge subjects only?
- Which data served for validation, model selection and early stopping?
- How was the no-CLIP variant trained?

## Appendix: literature search

Window: prior = first public before 2024-04; [concurrent] 2024-04 to 2025-04; [later] after 2025-04 (target first public 2024-10, Research Square preprint).

M02, topic eeg-heard-speech-decoder-cross-trial-contrastive-objective. Inclusion rule (this review): neural networks that relate scalp EEG recorded during listening to the heard continuous speech, by regressing a stimulus feature or by matching EEG segments to speech segments (match-mismatch, segment identification). Excluded: linear decoders and CCA without a network, attention classifiers without speech input, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, EEG denoising or normalization, datasets, challenge overviews and reviews. Versions are merged by title, and every decoder the target cites is screened by the same rule. Topic-table counts: slot-filled 31 unique studies; keyword matches 121 unique studies. Keyword scans (main text): match-mismatch terms 32 records, contrastive terms with listening terms 27 records, all decided. Population: 25 prior unique studies, 11 of them matching models. Objective: regression to the stimulus feature 12 of 25; binary match/mismatch loss with one mismatched segment 9 of 25 (9 of 11 matching models); multi-negative contrastive 2 of 25 [[5]](#ref-5), [[6]](#ref-6); deep canonical-correlation objective 1; unclassified 1 (confirmed by study-by-study screen). Concurrent 10 and later 5 unique studies, not counted as prior; the 2024 challenge task (one of five candidates) was first public in 2024-04 and its baseline and entries fall in the concurrent window. Wang et al. is a prior entry of that format. Read: [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[10]](#ref-10) (priors), [[4]](#ref-4) (state of the art), target. Known-item recall: 0.6 for the topic table's earlier seeds; 1.0 (4 of 4) for this review's seeds, the decoders cited by the target that the collection holds.

M06, topic eeg-speech-envelope-decoder-architecture. Inclusion rule: same population and window as the M02 topic. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 165 unique studies. EEG encoder of the 25 prior studies (21 classified): convolutional 12 of 21; LSTM-based 4; attention layers 3 [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10), the Borsdorf class taken from its abstract (multi-head attention and GRU on both EEG and speech); fully connected 1; WaveNet 1; unclassified 4. No later study in the population reports on the official 2023 regression test set. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Target. Research Square preprint rs-5013011 v1, posted 2024-10-04 (doi:10.21203/rs.3.rs-5013011/v1), with the same headline numbers; Scientific Reports version of record 2025-08-06. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md) [wiki: pmc-12329020-contrastaad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12329020-contrastaad/article.md)
2. <a id="ref-2"></a>Thornton, M. D., Mandic, D. P., Reichenbach, T. J. “Decoding envelope and frequency-following EEG responses to continuous speech using deep neural networks.” *IEEE Open Journal of Signal Processing*, 2024, 5, 700-716. doi:[10.1109/OJSP.2024.3378593](https://doi.org/10.1109/OJSP.2024.3378593). arXiv:[2312.09768](https://arxiv.org/abs/2312.09768). Prior; winner of the 2023 match-mismatch task (ensemble of dilated convolutional networks); challenge values as reported by the target.
3. <a id="ref-3"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka system for ICASSP 2023 auditory EEG challenge.” *ICASSP 2023 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; winner of the 2023 regression task (transformer); values as reported by the target.
4. <a id="ref-4"></a>Hassan, K. M. N., Williamson, D. S. “SCANS: Supervised contrastive temporal alignment of neural responses and speech stimuli.” *Interspeech 2026*, 2026, 1218-1222. doi:[10.21437/Interspeech.2026-2651](https://doi.org/10.21437/Interspeech.2026-2651). Later; contrastive match-mismatch model trained on the challenge split. [later] [wiki: isca-hassan26-scans](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hassan26-scans/article.md) [wiki: isca-hassan26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hassan26_interspeech/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; CLIP loss with wav2vec 2.0 targets on listening M/EEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Wang, B., Xu, X., Zhang, Z., Zhu, H., Yan, Y., Wu, X., et al. “Self-supervised speech representation and contextual text embedding for match-mismatch classification with EEG recording.” *2024 IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 111-112. doi:[10.1109/ICASSPW62465.2024.10625969](https://doi.org/10.1109/ICASSPW62465.2024.10625969). arXiv:[2401.04964](https://arxiv.org/abs/2401.04964). Prior; arXiv v1 2024-01-10; InfoNCE over 32 segments of the same stimulus, Dutch wav2vec 2.0 features.
7. <a id="ref-7"></a>Monesi, M. J., Accou, B., Francart, T., Van hamme, H. “Extracting different levels of speech information from EEG using an LSTM-based model.” *Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). Prior; binary match-mismatch model, same group. [wiki: isca-monesi21-eeglstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21-eeglstm/article.md) [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md)
8. <a id="ref-8"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG speech match mismatch tasks with word boundaries.” *Interspeech 2023*, 2023, 5177-5181. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). Prior; binary cross-entropy match-mismatch at sentence level. [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md) [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md)
9. <a id="ref-9"></a>Borsdorf, M., Pahuja, S., Ivucic, G., Cai, S., Li, H., Schultz, T. “Multi-head attention and GRU for improved match-mismatch classification of speech stimulus and EEG response.” *ICASSP 2023 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10096959](https://doi.org/10.1109/ICASSP49357.2023.10096959). Prior; attention-based match-mismatch entry of the 2023 challenge.
10. <a id="ref-10"></a>Cui, F., Guo, L., He, L., Liu, J., Pei, E., Wang, Y., et al. “Relate auditory speech to EEG by shallow-deep attention-based network.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2303.10897](https://doi.org/10.48550/arXiv.2303.10897). arXiv:[2303.10897](https://arxiv.org/abs/2303.10897). Prior; 2023 challenge match-mismatch entry, attention blocks in the EEG branch, 78.94% final score.
