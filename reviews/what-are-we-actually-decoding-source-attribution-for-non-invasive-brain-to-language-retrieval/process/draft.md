# What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval

Xinyu Zhang, Sichao Liu, Runhao Lu, Alexandra Woolgar, Lihui Wang. arXiv preprint, 2026. [arXiv:2605.24524](https://arxiv.org/abs/2605.24524)

## Verdict

On 3 s heard-speech segment retrieval the local decoder [[1]](#ref-1) reaches 44.4% top-1 among 1,464 Gwilliams candidates, level with the best earlier results under a similar stimulus-disjoint split, 41.3% [[2]](#ref-2) and 41.94% [[3]](#ref-3) among 1,363, but 21.7% among 825 MOUS candidates against 36.8% among 1,270 [[2]](#ref-2); today the same group's [concurrent] history prior reaches 58.82% and 29.98% on the identical pools [[4]](#ref-4). Both changed components are standard: 7 of 34 earlier perception decoders report a no-brain control, and 17 of 34 already use at test the fact that windows share a sentence, which is what the group context bias adds (Appendix). The duration result holds, noise scoring 66.3% R@1 with variable-length inputs and 1.53% with fixed windows (Sec. 4.2), but on the authors' own Whisper-based model (the paper's Appendix C.1). The rise from 44.4% to 52.1% needs stimulus-side sentence boundaries (Sec. 3.4) and falls to 0.59 points under session isolation (Table 17). The evidence-limited reading of the EEG and MOUS controls fails: their local decoders sit far below published results on the same recordings (Table 24).

## Against the field, component by component

### M12 Evaluation: no-brain controls and duration shortcuts

**Usual approach:** 27 of 34 earlier decoders of perceived words, segments or sentences from EEG or MEG report no no-brain control; 7 test noise, shuffled or language-model-only inputs [[5]](#ref-5), one of them on a retrieval endpoint [[6]](#ref-6) (Appendix). The paper adds noise tests at two input lengths (Sec. 4.2).

**State of the art:** on word decoding rather than retrieval, a [concurrent] study (2026) keeps the overlap of word windows in its no-brain control and finds 22.0% balanced accuracy without brain data against 22.3% with it [[7]](#ref-7).

The length test names the cue: the same noise falls from 66.3% to 1.53% once lengths are fixed (Sec. 4.2). The retrieval endpoint passes its noise test, 0.079% top-1 against 0.068% chance (Table 6), as EEG passage retrieval did in 2024 [[6]](#ref-6). Verdict: standard; the controls are more complete than in 27 of 34 earlier studies, but each kind has a prior, and the length result has one dataset and no spread (Fig. 2a).

### M07 Use-time information: group context bias over sentence buckets

**Usual approach:** of 34 earlier perception decoders, 17 score each window on its own, 14 take a whole sentence recording as one input, and 3 combine per-word outputs across a sentence at test, by a trained transformer [[8]](#ref-8) or beam search with a language model [[9]](#ref-9) (Appendix). The paper adds to fixed local scores a bias pooled over the windows of the presented sentence (Sec. 3.4).

**State of the art:** on the same pools the [concurrent] history prior of the same group reaches 58.82% and 29.98% top-1 (2026) [[4]](#ref-4), against 52.1% and 28.6% here (Table 3).

The bias is a training-free counterpart of the sentence-level transformer in [[8]](#ref-8), which gains about 50% relative over its window model; the paper compares only with its own training-time coupling model (App. E.9). Without pooling top-1 falls to 42.3% (Table 4), and the gain vanishes on noise (Table 6), so it comes from cross-window evidence. They leave the oracle element: queries are grouped by the presented sentence (Sec. 3.4), and the authors concede a deployable system would have to estimate such groups (App. E.1). The bias recovers 8.0 of 43.8 points of oracle headroom (App. E.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Contrastive training to frozen wav2vec 2.0 features | Contrastive alignment to speech features | – | standard |
| M02 Training-only supervision | Matched audio window, in-batch negatives | Paired audio targets | – | standard |
| M03 Training and adaptation | Subject layer, shared model; GCB set on Gwilliams validation | Subject layer, shared model | – | standard |
| M04 Use-time action | Passive listening (English, Dutch) | Passive listening | – | standard |
| M05 Sensors | 208/272-channel MEG, 60-channel EEG, 3 s windows | Whole-head MEG or EEG | – | standard |
| M06 Processing and decoding | Dense-TCNN encoder; 44.4% top-1 (Gwilliams) | Exp-dilated convolutional retrieval encoder | 41.94% top-1 among 1,363, other pool [[3]](#ref-3) (2025) | standard |
| M07 Lexicon and LM | Sentence-bucket bias, queries grouped by sentence | Each window decoded on its own; of 34 (17) | 58.82% / 29.98% top-1, same pools [[4]](#ref-4) (2026) | standard |
| M08 Output | Ranked audio windows | Ranked candidates | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Stimulus-identity split; MOUS timings from Whisper | Held-out stimuli, seen participants | – | standard |
| M12 Evaluation | Noise at two input lengths; oracle buckets | No no-brain control; of 34 (27) | – | standard |
| M13 Device and cost | Offline study | Offline | – | not applicable |

## Where the claims outrun the evidence

- On Brennan EEG the best backbone reaches 0.72% top-1 among 388 candidates (Table 24); [[2]](#ref-2) reported 5.2% among 190 on the same recordings, ten times its random model (Table A.1)<!--calc-->. On MOUS, 21.7% among 825 faces 36.8% among 1,270. App. B.1 blames "neural evidence quality rather than architecture selection"; the earlier results contradict this, and Table 3 omits them.
- One gain, four sizes: 7.7 ± 0.9 points in Table 3, 8.0 in App. E.3, 8.6 in Sec. 4.3, while the per-seed bootstrap intervals in Table 11, [10.0, 11.6], [8.7, 10.4] and [8.6, 10.4], all lie above 7.7.
- Sec. 1 calls the 66.3% the outcome of "a standard variable-length sentence-decoding protocol", yet App. C.1 says the diagnostic "is not used as a free-form generative decoder"; that published decoders exploit duration is inferred, not shown.
- The noise test replaces each window independently (App. C.2), so it does not probe the window-overlap route shown by [[7]](#ref-7).

## What the field needs next

- M07: estimate sentence boundaries from the recording, report the gain against boundary error, and compare with a trained sentence-context model [[8]](#ref-8) on the same pools.
- M12: run the length test on a published variable-length decoder and add an overlap-preserving no-brain control [[7]](#ref-7).
- M06: report the local decoder on the published splits of [[2]](#ref-2) before calling data evidence-limited.

## Questions for the authors

- Why are the MOUS and Brennan local results below the published values on the same recordings?
- How many sentences form each test pool, and how many windows fall in one query group?
- Which figure is the Gwilliams gain, and why do the Table 11 intervals lie above the Table 3 mean?

## Appendix: literature search

Window: prior = first public before 2025-11; [concurrent] 2025-11 to 2026-11 (target arXiv v1, 23 May 2026); [later] after 2026-11.

**M12, topic noninvasive-perceived-word-evaluation** (topic table, keys appended for this review). Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during perception of language, any decoder type; production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic or envelope reconstruction, attention decoding, sub-word units, visual decoding and other signals excluded; versions merged; works the target cites screened by the same rule. Counts: 503 unique studies by keyword matches (main text), 6,960 unique studies slot filled for M12. Population: 41 prior studies, 34 with source text classified per study and 7 cited by the target without source text (DeWave, UniCoRN, Feng et al. 2023, BELT, Zhou et al. 2024, MEGformer, BrainECHO), not classified; 5 studies of the earlier screen are [concurrent]. Design: no no-brain control 27 of 34; no-brain control 7 of 34 (noise or synthetic input 5, shuffled input 1, language-model-only null 1), 1 of them on a retrieval endpoint. Read: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3); state of the art [[7]](#ref-7) ([concurrent]). Known-item recall: 8 of 8 cited decoders present in the collection, 1.0.

**M07, topic noninvasive-perceived-speech-test-time-sentence-context.** Inclusion rule: the same population; the design is what a decoder uses at test beyond the current window (no context; the whole sentence or passage as one input; per-word outputs combined across a sentence); language models used only in training and averaging over repeated presentations do not count. Counts: 503 unique studies by keyword matches (main text), 34 classified. Design: each window, word or trial on its own 17 of 34; whole sentence or passage as one input 14 of 34; per-word outputs combined across a sentence 3 of 34; 7 not classified. Read: [[8]](#ref-8), [[9]](#ref-9); state of the art [[4]](#ref-4) ([concurrent]). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [what-are-we-actually-decoding-source-attribution-for-non-invasive-brain-to-language-retrieval.bib](what-are-we-actually-decoding-source-attribution-for-non-invasive-brain-to-language-retrieval.bib).

1. <a id="ref-1"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Target. arXiv v1, 23 May 2026. [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; best earlier result on the three datasets (Table A.1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Klein, T., Minakowski, P., Sager, S., Schotthöfer, S. “Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters.” *arXiv preprint*, 2025. arXiv:[2510.08059](https://arxiv.org/abs/2510.08059). Prior; best earlier top-1 on the Gwilliams split of Défossez et al. [wiki: arxiv-2510.08059](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.08059/article.md)
4. <a id="ref-4"></a>Zhang, X., Liu, S. “Confidence-Ordering Reversal under Contextual Priors in Neural Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.08229](https://doi.org/10.48550/arXiv.2610.08229). arXiv:[2610.08229](https://arxiv.org/abs/2610.08229). Concurrent; same group, same pools and split. [concurrent] [wiki: arxiv-2610.08229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.08229/article.md) [wiki: arxiv-2610-08229-priors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-08229-priors/article.md)
5. <a id="ref-5"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; noise-input control for EEG-to-text. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
6. <a id="ref-6"></a>Mcguire, N., Moshfeghi, Y. “Towards Brain Passage Retrieval -- An Investigation of EEG Query Representations.” *arXiv preprint*, 2024. arXiv:[2412.06695](https://arxiv.org/abs/2412.06695). Prior; noise-query control on a retrieval endpoint. [wiki: arxiv-2412.06695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.06695/article.md)
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; window-overlap timing shortcut with a no-brain control. [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md)
8. <a id="ref-8"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; sentence-level transformer over word windows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
9. <a id="ref-9"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; LLM rescoring of word predictions at test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
