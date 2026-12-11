# A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals

Quentin Auster, Kateryna Shapovalenko, Chuang Ma, Demaio Sun. arXiv preprint, 2025. [arXiv:2511.04691](https://arxiv.org/abs/2511.04691)

## Verdict

On the Brennan listening EEG data the paper [[1]](#ref-1) reports 30.96% for its best proposed change against its own 30.51% baseline on 20 of 33 listeners, in a column that shares no definition with the best earlier result, 25.7 ± 2.9% top-10 among 190 segments with all 33 listeners [[2]](#ref-2), still the reference today. Both changed components are standard: 4 of 20 earlier heard-speech decoders already pool listeners with participant-specific parameters (Appendix), and the recurrent variant lowered accuracy to 28.64% (Table 2). The evaluation is behind and undoes the main claim: the credited gains of 0.15 and 0.45 points come from one run each, while the same model varies by ± 2.9 points across three runs on these data [[2]](#ref-2). The largest gains in Table 2, a higher clamp (34.98%) and a subject embedding (38.41%), are settings in the Meta ablation grid the repository ships (ablation_final.py), not credited contributions.

## Against the field, component by component

### M03 Training and adaptation: participant-specific attention

**Usual approach:** of 20 earlier decoders of heard speech from scalp EEG or MEG, 9 pool participants without participant parameters, 5 train per participant and 4 pool with participant-specific layers or embeddings (Appendix) [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). The paper adds an attention gate to the subject layer and a spatial attention map per listener (Sec. 4).

**State of the art:** on these data the best result is still 25.7 ± 2.9% top-10 among 190 segments with 33 listeners and a 5.3% random baseline (2023, Table 2 of [[2]](#ref-2)). [Concurrent] per-subject adapters add 1.18 points top-10 on MEG over three seeds [[6]](#ref-6)<!--calc-->.

The additions move accuracy from 30.51% to 30.66% and 30.96% (Table 2). The baseline learns one matrix per subject after the spatial attention (Sec. 2.2 of [[2]](#ref-2)); removing it on these data costs 5.5 points (25.7 to 20.2, Table 3)<!--calc-->. The motivation, shared maps not focused on auditory regions (Sec. 4), is untested: no per-listener map is shown. Verdict: standard.

### M06 Processing and decoding: recurrent stage and clamping

**Usual approach:** 3 of the 20 earlier decoders use recurrent layers (Appendix); the baseline module is convolutional with input clamping [[2]](#ref-2), and the released configuration leaves the dual-path RNN off (dual_path: 0, defaults.yaml).

**State of the art:** no result on these data has passed the convolutional module of [[2]](#ref-2) at 25.7 ± 2.9% top-10 (2023).

The bidirectional LSTM with attention gives 28.64% against 30.51%; the authors suspect overfitting (Sec. 7). The claim that removing merger dropout hurt (Sec. 7) rests on a row that also changes the clamp and adds a subject embedding (33.27%); [[2]](#ref-2) found no loss without that dropout on these data (26.8 ± 0.7% against 25.7 ± 2.9%, Table 3). Verdict: standard.

### M12 Evaluation: one run per variant, mixed measures

**Usual approach:** of the 20 earlier decoders, 10 report a chance level or permutation null, and 1 reports spread over repeated training runs (Appendix).

**State of the art:** on these data [[2]](#ref-2) (2023) reports three runs with spread and a 5.3% random baseline.

The conclusion that "Two of these enhancements yielded measurable improvements" (Sec. 8) rests on differences of 0.15 and 0.45 points; the run spread of the same model on this dataset is 2.9 points, 6 to 19 times larger<!--calc-->. The rerun baseline sits 4.76 points above the published 25.75%<!--calc-->, yet the paper calls this close alignment (Sec. 7). The authors concede the 20-listener sample may overfit (Sec. 9). Verdict: behind, by the best comparable work: [[2]](#ref-2) reports chance and run spread on these data, and 10 of 20 earlier studies report chance (Appendix); the paper reports neither.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to an audiobook chapter | Listening datasets | – | standard |
| M02 Training-only supervision | wav2vec 2.0 features of the heard audio | Pretrained speech features | – | standard |
| M03 Training and adaptation | Pooled 20 listeners; subject layer plus per-listener attention | Pooled, no participant parameters, of 20 (9) | 25.7% top-10 of 190 segments, Brennan EEG [[2]](#ref-2) | standard |
| M04 Use-time action | Perception only | Perception only | – | standard |
| M05 Sensors | 62-channel laboratory EEG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | Convolutional module; BiLSTM-attention and clamp variants | Convolutional module, no recurrence | 25.7% top-10 of 190 segments, Brennan EEG [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Closed candidate set, no language model | Closed sets | – | standard |
| M08 Output | Ranked segments or words | Labels or ranked segments | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | 20 of 33 listeners; split unstated | Public dataset splits | – | not reported |
| M12 Evaluation | One run per row; no chance; mixed measures | Chance reported, of 20 (10) | 25.7 ± 2.9% top-10, three runs, chance 5.3% [[2]](#ref-2) | behind |
| M13 Device and cost | Offline, laboratory EEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **One column, three measures.** Table 2 places Meta's 25.75% under Accuracy (Vocab); in [[2]](#ref-2) it is top-10 accuracy among 190 segments (Sec. 2.6). Sec. 6 defines the column as the share of predicted words found in the target vocabulary; the Meta code in the repository computes a top-10 word measure (wer.py). Such a score rewards frequent words, as the same group's uncited earlier study on these data found [[7]](#ref-7).
- **Accuracy reported as WER.** The abstract's "+0.15% WER improvement" and "+0.45%" are accuracy differences from Table 2; the repository README gives 0.29%, 1.28% and 6.13% for the same changes. WER General and Levenshtein distance are defined (Sec. 6) without values in Table 2.
- **Listening, not thinking.** Sec. 6 targets interfaces "where users think of words"; all data are passive listening (Sec. 3), and "inexpensive" means a 62-channel laboratory cap (Sec. 3) with no cost measure.

## What the field needs next

- M12 and M03: three or more seeds per Table 2 row on all 33 listeners, with the top-10 segment measure of [[2]](#ref-2) and chance.
- M03: per-listener attention tested on held-out listeners with minutes of calibration data.
- M06: the clamp and subject-embedding effects, the largest in Table 2, repeated with spread.

## Questions for the authors

- Which measure produced the Accuracy (Vocab) column of Table 2?
- Which 20 listeners, which split, and which data selected checkpoints?
- Table 2 lists an LSTM in the baseline; was it active, given dual_path: 0 in the released configuration?
- Does "Subject Embed Only" keep the subject layer?
- How many runs, with which seeds, stand behind each row?

## Appendix: literature search

M03 perceived-speech-noninvasive-subject-specific-parameters (one population also used for M06 and M12). Inclusion rule: decoders that identify, classify or generate the content of heard natural speech (segments, words, phonemes or sentences; text, mel spectrograms or waveforms) from scalp EEG or MEG; isolated vowel, syllable or phoneme-category perception, auditory attention decoding, envelope tracking without content identification, match-mismatch, imagery, production and reading tasks, intracranial and fMRI recordings, datasets without a decoder, neurophysiology studies and reviews excluded; versions once; prior = first public before 2025-04, [concurrent] 2025-04 to 2026-04.

- Counts: 1,526 slot-filled studies for the training slot; 340 unique studies with keyword matches. Every candidate dated up to 2025 or undated was screened: 20 prior studies included, 11 [concurrent], 13 versions merged, 236 excluded; 136 dated 2026 fall after the prior window. Works the target cites: [[2]](#ref-2) included; Tang et al. 2023 (fMRI), Zhang et al. 2018 (motor imagery) and Caucheteux et al. 2022 (fMRI) excluded.
- Designs among the 20 prior studies (pattern match, unique studies): pooled without participant parameters 9; per-participant models 5; pooled with participant-specific parameters 4; single participant 1; unresolved 1. Usual design: pooled without participant parameters, 9 of 20.
- M06: recurrent layers named at least three times in the main text, 3 of 20 (pattern match, upper bound).
- M12: chance level, random baseline or permutation null, 10 of 20; spread over repeated training runs, 1 of 20 (pattern match).
- Same-group prior: [[7]](#ref-7) (Shapovalenko co-author, same data).
- Read at the matching passage: [[2]](#ref-2) (Tables 1-3, Sec. 2.2, 2.6), [[7]](#ref-7) (Sec. 7.2), [[4]](#ref-4) (Results), [[5]](#ref-5) (Abstract), [[3]](#ref-3) (Abstract), [[6]](#ref-6) [concurrent] (Sec. 7.1, Table 1).
- Known-item recall: 1.0 (2 of 2: the decoder the target cites and the same-group prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-penny-for-your-thoughts-decoding-speech-from-inexpensive-brain-signals.bib](a-penny-for-your-thoughts-decoding-speech-from-inexpensive-brain-signals.bib).

1. <a id="ref-1"></a>Auster, Q., Shapovalenko, K., Ma, C., Sun, D. “A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals.” *arXiv*, 2025. doi:[10.48550/arXiv.2511.04691](https://doi.org/10.48550/arXiv.2511.04691). arXiv:[2511.04691](https://arxiv.org/abs/2511.04691). Target. arXiv v1, 28 Oct 2025; Carnegie Mellon University course project (Fall 2023). [wiki: arxiv-2511.04691](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.04691/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. arXiv v1 25 Aug 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
4. <a id="ref-4"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior. arXiv v1 (11 Dec 2024) titled "Decoding individual words from non-invasive brain recordings across 723 participants". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Prior. arXiv v1 3 Jan 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Klein, T., Minakowski, P., Sager, S., Schotthöfer, S. “Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters.” *arXiv*, 2025. arXiv:[2510.08059](https://arxiv.org/abs/2510.08059). Concurrent. arXiv v1 9 Oct 2025. [concurrent] [wiki: arxiv-2510.08059](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.08059/article.md)
7. <a id="ref-7"></a>Chen, T. Y., Chen, Y., Soederhaell, P., Agrawal, S., Shapovalenko, K. “Decoding EEG Speech Perception with Transformers and VAE-based Data Augmentation.” *arXiv*, 2025. arXiv:[2501.04359](https://arxiv.org/abs/2501.04359). Prior, same group (Shapovalenko co-author). arXiv v1 8 Jan 2025; v2 29 Dec 2025. [wiki: arxiv-2501.04359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04359/article.md) [wiki: arxiv-2501-04359-augvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-04359-augvae/article.md)
