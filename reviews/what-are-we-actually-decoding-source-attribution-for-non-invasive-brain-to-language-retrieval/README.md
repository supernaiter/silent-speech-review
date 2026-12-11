# What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval

Xinyu Zhang, Sichao Liu, Runhao Lu, Alexandra Woolgar, Lihui Wang. arXiv preprint, 2026. [arXiv:2605.24524](https://arxiv.org/abs/2605.24524)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Contrastive training to frozen wav2vec 2.0 features | Contrastive alignment to speech features |  | ● Standard (–) |
| M02 Teacher signal | Matched audio window, in-batch negatives | Paired audio targets |  | ● Standard (–) |
| M03 Train / calibrate | Subject layer, shared model; GCB set on Gwilliams validation | Subject layer, shared model |  | ● Standard (–) |
| M04 Use-time act | Passive listening (English, Dutch) | Passive listening |  | ● Standard (–) |
| M05 Sensing | 208/272-channel MEG, 60-channel EEG, 3 s windows | Whole-head MEG or EEG |  | ● Standard (–) |
| M06 Decoding | Dense-TCNN encoder; 44.4% top-1 (Gwilliams) | Exp-dilated convolutional retrieval encoder |  | ● Standard (Beats only its own reimplementations; MOUS 21.7% vs 36.8% and 39.43%.) |
| M07 Runtime aids | Sentence-bucket bias, queries grouped by sentence | Each window decoded on its own; of 35 | 18 of 35 | ● Standard (3 of 35 pool window outputs across a sentence at test; 14 feed a whole sentence.) |
| M08 Output | Ranked audio windows | Ranked candidates |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (–) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (–) |
| M11 Eval reference | Stimulus-identity split; MOUS timings from Whisper | Held-out stimuli, seen participants |  | ● Standard (–) |
| M12 Evaluation | Noise at two input lengths; oracle buckets | No no-brain control; of 35 | 28 of 35 | ● Standard (7 of 35 report a no-brain control.) |
| M13 Hardware & limits | Offline study | Offline |  | – Not applicable (–) |

</details>

## Verdict

On 3 s heard-speech segment retrieval the local decoder [[1]](#ref-1) reaches 44.4% top-1 among 1,464 Gwilliams candidates, level with 41.3% [[2]](#ref-2) and 41.94% [[3]](#ref-3) among 1,363 under a similar split, but 21.7% among 825 MOUS candidates against 36.8% among 1,270 [[2]](#ref-2); MEGformer's higher 55.08% and 39.43% use other segments and splits [[4]](#ref-4). Both changed components are standard: 7 of 35 earlier perception decoders report a no-brain control, and 3 of 35 already pool window outputs across a sentence at test, as the group context bias does (Appendix). The noise result is not cleanly about duration: noise scores 66.3% next-token R@1 in the variable-length arm and 1.53% in the fixed-window arm, yet the arms also differ in split (Fig. 2a), and the first uses the authors' own Whisper-based model (Appendix C.1). The rise from 44.4% to 52.1% needs stimulus-side sentence boundaries (Sec. 3.4), as the authors concede (Appendix E.1); [concurrent] work by the same group reaches 58.82% on that pool with the same grouping, using only preceding windows [[5]](#ref-5). Brennan EEG, the one control called evidence-limited, sits far below the published result on the same recordings (Table 24).

## Against the field, component by component

### M12 Evaluation: no-brain controls and duration shortcuts

**Usual approach:** 28 of 35 earlier decoders of perceived words, segments or sentences from EEG or MEG report no no-brain control; 7 test noise, shuffled or language-model-only inputs [[6]](#ref-6), one of them on a retrieval endpoint [[7]](#ref-7) (Appendix). The paper adds noise tests at two input lengths.

**State of the art:** on word decoding, a [concurrent] study (2026) that keeps window overlap in its no-brain control finds 22.0% balanced accuracy without brain data against 22.3% with it [[8]](#ref-8).

Noise falls from 66.3% to 1.53% and real MEG from 90.6% to 5.10% between the arms (Sec. 4.2), but the abstract credits fixed-duration windows and stimulus-identity splits together, so length alone is not isolated. The retrieval endpoint passes its noise test, 0.079% top-1 against 0.068% chance (Table 6). Verdict: standard; each kind of control has a prior, and the length result has one dataset and no spread (Fig. 2a).

### M07 Use-time information: group context bias over sentence buckets

**Usual approach:** of 35 earlier perception decoders, 18 score each window on its own and 14 take a whole sentence recording as one input; 3 pool per-word outputs across a sentence at test, by a trained transformer [[9]](#ref-9) or beam search with a language model [[10]](#ref-10) (Appendix). The paper adds to fixed local scores a bias pooled over the windows of the presented sentence (Sec. 3.4).

**State of the art:** with the same stimulus-timed sentence grouping, using only preceding windows, the [concurrent] history prior of the same group reaches 58.82% and 29.98% top-1 on the same pools (2026) [[5]](#ref-5), against 52.1% and 28.6% here (Table 3).

The bias is a training-free counterpart of the sentence-level transformer in [[9]](#ref-9), which gains about 50% relative; the paper compares only with its own coupling model (App. E.9). Without pooling top-1 falls to 42.3% (Table 4), and the gain vanishes on noise (Table 6). When sessions are held out and the pool grows to 7,011, the gain shrinks to 0.59 points, which the authors trace to weaker local scores (Table 17). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Contrastive training to frozen wav2vec 2.0 features | Contrastive alignment to speech features | – | standard |
| M02 Training-only supervision | Matched audio window, in-batch negatives | Paired audio targets | – | standard |
| M03 Training and adaptation | Subject layer, shared model; GCB set on Gwilliams validation | Subject layer, shared model | – | standard |
| M04 Use-time action | Passive listening (English, Dutch) | Passive listening | – | standard |
| M05 Sensors | 208/272-channel MEG, 60-channel EEG, 3 s windows | Whole-head MEG or EEG | – | standard |
| M06 Processing and decoding | Dense-TCNN encoder; 44.4% top-1 (Gwilliams) | Exp-dilated convolutional retrieval encoder | – | standard |
| M07 Lexicon and LM | Sentence-bucket bias, queries grouped by sentence | Each window decoded on its own; of 35 (18) | 58.82% / 29.98% top-1, same pools and grouping [[5]](#ref-5) (2026) | standard |
| M08 Output | Ranked audio windows | Ranked candidates | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | Stimulus-identity split; MOUS timings from Whisper | Held-out stimuli, seen participants | – | standard |
| M12 Evaluation | Noise at two input lengths; oracle buckets | No no-brain control; of 35 (28) | – | standard |
| M13 Device and cost | Offline study | Offline | – | not applicable |

## Where the claims outrun the evidence

- On Brennan EEG the best backbone reaches 0.72% top-1 among 388 candidates (Table 24); [[2]](#ref-2) reported 5.2% among 190 on the same recordings. App. B.1 blames "neural evidence quality rather than architecture selection"; the earlier result contradicts this, and Table 3 omits it. MOUS is a transfer test, not an evidence-limited one, but its 21.7% also trails 36.8%; the authors expect Whisper word timings to cost "slightly" (App. A.5), which hardly explains 15 points<!--calc-->.
- Fixed-length noise is labelled near random (Fig. 2a), yet 1.53% is about 31 times the 0.05% random baseline<!--calc-->.
- One gain, three sizes: 7.7 ± 0.9 points in Table 3, 8.0 in App. E.3 (a run with a 44.1% base) and 8.6 in Sec. 4.3, while the per-seed bootstrap intervals in Table 11, [10.0, 11.6], [8.7, 10.4] and [8.6, 10.4], all lie above 7.7; for Exp-dilated, 8.7 sits below [9.7, 11.4] to [10.5, 12.3].
- Sec. 1 calls the 66.3% the outcome of "a standard variable-length sentence-decoding protocol", yet App. C.1 says the diagnostic "is not used as a free-form generative decoder"; that published decoders exploit duration is inferred.

## What the field needs next

- M07: estimate sentence boundaries from the recording, report the gain against boundary error, and compare with a trained sentence-context model [[9]](#ref-9) on the same pools.
- M12: run the length test on a published variable-length decoder with the split fixed, and add an overlap-preserving no-brain control [[8]](#ref-8).
- M06: report the local decoder on the published splits of [[2]](#ref-2) before calling data evidence-limited.

## Questions for the authors

- Why are the MOUS and Brennan local results below published values on the same recordings?
- How many sentences form each test pool, and how many windows fall in one query group?
- Which figure is the Gwilliams gain, and why do the Table 11 intervals lie above the Table 3 mean?

## Appendix: literature search

Window: prior = first public before 2025-11; [concurrent] 2025-11 to 2026-11 (target arXiv v1, 23 May 2026); [later] after 2026-11.

**M12, topic noninvasive-perceived-word-evaluation** (topic table, keys appended for this review). Inclusion rule: decoders of words, speech segments or sentences from scalp EEG or MEG during perception of language, any decoder type; production-only tasks, reviews, datasets without a decoder, neurophysiology, acoustic or envelope reconstruction, attention decoding, sub-word units, visual decoding and other signals excluded; versions merged; works the target cites screened by the same rule. Counts: 503 unique studies by keyword matches (main text), 6,960 unique studies slot filled for M12. Population: 41 prior studies, 35 with source text classified per study (MEGformer from its open-access proceedings PDF) and 6 cited by the target without source text (DeWave, UniCoRN, Feng et al. 2023, BELT, Zhou et al. 2024, BrainECHO), not classified; 8 [concurrent] studies (5 from the earlier screen) excluded from the count. Design: no no-brain control 28 of 35; no-brain control 7 of 35 (noise or synthetic input 5, shuffled input 1, language-model-only null 1), 1 of them on a retrieval endpoint. Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); state of the art [[8]](#ref-8) ([concurrent]). Known-item recall: 8 of 8 cited decoders present in the collection, 1.0.

**M07, topic noninvasive-perceived-speech-test-time-sentence-context.** Inclusion rule: the same population; the design is what a decoder uses at test beyond the current window (no context; the whole sentence or passage as one input; per-word outputs combined across a sentence); language models used only in training and averaging over repeated presentations do not count. Counts: 503 unique studies by keyword matches (main text), 35 classified. Design: each window, word or trial on its own 18 of 35; whole sentence or passage as one input 14 of 35; per-word outputs combined across a sentence 3 of 35; 6 not classified. Read: [[9]](#ref-9), [[10]](#ref-10); state of the art [[5]](#ref-5) ([concurrent]). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, X., Liu, S., Lu, R., Woolgar, A., Wang, L. “What Are We Actually Decoding? Source Attribution for Non-Invasive Brain-to-Language Retrieval.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.24524](https://doi.org/10.48550/arXiv.2605.24524). arXiv:[2605.24524](https://arxiv.org/abs/2605.24524). Target. arXiv v1, 23 May 2026. [wiki: arxiv-2605.24524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524/article.md) [wiki: arxiv-2605.24524-srcattr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24524-srcattr/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; best earlier result on the three datasets (Table A.1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Klein, T., Minakowski, P., Sager, S., Schotthöfer, S. “Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters.” *NeurIPS 2025 Workshop on Foundation Models for the Brain and Body (spotlight); arXiv preprint*, 2025. arXiv:[2510.08059](https://arxiv.org/abs/2510.08059). Prior; best earlier top-1 on the Gwilliams split of Défossez et al. [wiki: arxiv-2510.08059](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.08059/article.md)
4. <a id="ref-4"></a>Boyko, M., Druzhinina, P., Kormakov, G., Beliaeva, A., Sharaev, M. “MEGFormer: Enhancing Speech Decoding from Brain Activity Through Extended Semantic Representations.” *Medical Image Computing and Computer Assisted Intervention – MICCAI 2024, Lecture Notes in Computer Science 15002*, 2024, 281-290. doi:[10.1007/978-3-031-72069-7_27](https://doi.org/10.1007/978-3-031-72069-7_27). Prior; highest earlier Gwilliams top-1 at 3 s, under its own segmentation and split (Table 1).
5. <a id="ref-5"></a>Zhang, X., Liu, S. “Confidence-Ordering Reversal under Contextual Priors in Neural Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2610.08229](https://doi.org/10.48550/arXiv.2610.08229). arXiv:[2610.08229](https://arxiv.org/abs/2610.08229). Concurrent; same group, same pools and split. [concurrent] [wiki: arxiv-2610.08229](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610.08229/article.md) [wiki: arxiv-2610-08229-priors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2610-08229-priors/article.md)
6. <a id="ref-6"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; noise-input control for EEG-to-text. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
7. <a id="ref-7"></a>Mcguire, N., Moshfeghi, Y. “Towards Brain Passage Retrieval -- An Investigation of EEG Query Representations.” *arXiv preprint*, 2024. arXiv:[2412.06695](https://arxiv.org/abs/2412.06695). Prior; noise-query control on a retrieval endpoint. [wiki: arxiv-2412.06695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.06695/article.md)
8. <a id="ref-8"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.40359](https://doi.org/10.48550/arXiv.2609.40359). arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). Concurrent; window-overlap timing shortcut with a no-brain control. [concurrent] [wiki: arxiv-2609-40359-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-40359-shortcuts/article.md) [wiki: arxiv-2609.40359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359/article.md)
9. <a id="ref-9"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; sentence-level transformer over word windows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
10. <a id="ref-10"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; LLM rescoring of word predictions at test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)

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
- [`components/M07/noninvasive-perceived-speech-test-time-sentence-context.csv`](../../components/M07/noninvasive-perceived-speech-test-time-sentence-context.csv): M07 topic "noninvasive-perceived-speech-test-time-sentence-context", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/noninvasive-perceived-word-evaluation.csv`](../../components/M12/noninvasive-perceived-word-evaluation.csv): M12 topic "noninvasive-perceived-word-evaluation", every candidate paper with its decision (6960 slot-filled, 503 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
