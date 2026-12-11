# LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses

Feghhi, Hu, Hadidi, Kao. Interspeech 2026 (first public March 2026). [doi:10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947) [arXiv:2603.14002](https://arxiv.org/abs/2603.14002)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued attempted speech |  | ● Standard (Benchmark recordings.) |
| M02 Teacher signal | Phoneme CTC labels | Phoneme CTC labels |  | ● Standard (Benchmark lineage.) |
| M03 Train / calibrate | Per-participant encoders | Per-participant training |  | ● Standard (Benchmark GRU; time-masked Transformer.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | Utah arrays, 128/256 electrodes | Intracortical arrays |  | ● Standard (Benchmark recordings.) |
| M06 Decoding | GPU beam search, no WFST | Lexicon + n-gram graph search |  | ● Standard (Adapted from an ASR decoder.) |
| M07 Runtime aids | LLM fused into the first pass | Second pass after n-gram, of 9 | 7 of 9 | ▲ Ahead (First LLM-in-search for implant phoneme decoding; closest prior non-invasive.) |
| M08 Output | Sentence text with punctuation | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels | Cued sentence text |  | ● Standard (Hidden test labels.) |
| M12 Evaluation | 10 seeds, paired t-tests | Held-out test sentences |  | ● Standard (SOTA test against one merged run.) |
| M13 Hardware & limits | About 10 GB host RAM | Decoder memory not reported, of 9 | 8 of 9 | ▲ Ahead (34x and 27x less RAM than the WFST decoder.) |

</details>

## Verdict

At first public the paper's [[1]](#ref-1) Brain-to-Text '24 result, 5.01% WER (10-seed mean, merged by an 8B LLM), was a new best, 0.76 points under the best prior merged ensemble (5.77% [[2]](#ref-2)) and 0.09 under the [concurrent] 5.10% [[3]](#ref-3), and remains the lowest published '24 value; its '25 public 2.08% was 0.32 points behind the 1.76% the [concurrent] work had posted two weeks earlier [[3]](#ref-3); the earlier '25 Kaggle leaderboard goes uncompared [[4]](#ref-4)<!--calc-->. The language model (M07) is ahead as a first demonstration for implant phoneme decoding: 0 of 9 earlier decoders here put an LLM inside the first-pass search (Appendix); the closest prior is non-invasive and word-level [[5]](#ref-5). Host memory (M13) is ahead: about 10 GB against 320 GB, at lower WER on the same encoders (Table 1). The beam search (M06) is standard, adapted from ASR [[6]](#ref-6). The strongest confound is in-domain fine-tuning of the LLM, worth 10.8% and 12.4% relative on validation, against test leads over the WFST decoder of 3.5% to 8.6% relative, so the decoder is not shown to beat the WFST graph with unadapted language models<!--calc-->. The "10 GB" and record claims describe different systems (Sec. 4.2).

## Against the field, component by component

### M07 Language model: LLM fused into the first-pass beam search

**Usual approach:** 8 of the 9 earlier text decoders on the Brain-to-Text recordings decode with an n-gram or WFST first pass, 7 rescoring or merging afterwards, mostly with LLMs [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9); one decodes end to end [[10]](#ref-10) (Appendix). LightBeam rescores live hypotheses with a fine-tuned Llama 3.2 1B every 1 to 1.2 s inside the search.
**State of the art:** '24: this paper's 5.01% (2026); '25 public: the [concurrent] BIT's 1.76%, 29 encoders merged by fine-tuned GPT-4 (2026) [[3]](#ref-3).

The idea is prior: delayed fusion in subword ASR [[11]](#ref-11) (Sec. 2), and an uncited non-invasive decoder adding Llama 3.2-1B scores inside a closed-vocabulary word beam search [[5]](#ref-5). New is making it work for phoneme CTC output over a 100,000-word lexicon from implants (Appendix). The ablation supports it: with the same fine-tuned LLM applied only at the end of the trial, validation WER rises from 14.17% to 17.17% ('24) and from 6.36% to 8.31% ('25), over 10 seeds (Table 3). Against the WFST decoder the test gains shrink to 0.22 to 0.54 points<!--calc--> (Tables 1, 2), with a fine-tuned Llama 1B against an unadapted OPT 6.7B (Secs. 3.3, 3.4). The authors concede a per-participant calibration phase (Sec. 5). Verdict: ahead, as a first demonstration in this setting.

### M13 Cost: decoder host memory

**Usual approach:** 8 of the 9 earlier decoders report no host memory for the text decoder (Appendix); the one figure, from the same group, is about 60 GB for a 3-gram setup [[12]](#ref-12).
**State of the art:** this paper (2026): 9.4 GB ('24) and 11.6 GB ('25) against 322.9 and 317.8 GB for the re-implemented WFST decoder on the same GRU seeds, at lower WER (Table 1).

That is 34 and 27 times less, and 5 to 6 times less than the 3-gram setup, itself about 4 points worse than the 5-gram decoder [[12]](#ref-12)<!--calc-->. The end-to-end decoder [[10]](#ref-10) needs no n-gram graph but scored 24.69% on '24 [[3]](#ref-3), about 15 points behind the 5-gram baseline<!--calc-->. Verdict: ahead, by result on a matched condition. Speed moves the other way: mean RTF 0.14 against 0.05 ('24) and 0.06 against 0.01 ('25) on an RTX 5090 (Secs. 4.1, 5); RTF is measured on recorded test trials, with no online use (App. H).

### M06 Decoding: beam search without a WFST graph

**Usual approach:** phoneme CTC output searched over a lexicon and n-gram graph, 8 of 9 earlier decoders (Appendix), mostly the benchmark's Kaldi decoder [[7]](#ref-7).
**State of the art:** here, the benchmark WFST search (2023), 9.71% at 322.9 GB ('24, GRU, Table 1); the GPU design is FlexCTC's (2025) [[6]](#ref-6).

The memory result comes from replacing the 5-gram with a 4.9 GB 4-gram, which the LLM fusion makes affordable (Sec. 1); the vectorized lexicon serves GPU speed (App. E.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC labels | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Per-participant encoders | Per-participant training | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Utah arrays, 128/256 electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | GPU beam search, no WFST | Lexicon + n-gram graph search | – | standard |
| M07 Lexicon and LM | LLM fused into the first pass | Second pass after n-gram, of 9 (7) | 5.01% '24 (this paper); 1.76% '25 public [[3]](#ref-3) | ahead |
| M08 Output | Sentence text with punctuation | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | 10 seeds, paired t-tests | Held-out test sentences | – | standard |
| M13 Device and cost | About 10 GB host RAM | Decoder memory not reported, of 9 (8) | 9.4 GB, 9.37% WER (this paper) | ahead |

## Where the claims outrun the evidence

- "Establishing a new SOTA relative to published results" (Sec. 4.2) is tested on '25 against BIT's first-version 2.21%; the revision public since 28 February 2026 reports 1.76% on '25 public [[3]](#ref-3), and the '25 Kaggle leaderboard (466 teams [[4]](#ref-4)) is left out.
- On '24 the 0.09-point lead compares a 10-seed mean with one merged submission whose spread is unknown [[3]](#ref-3); a one-sample test against a single value does not establish the lead (Sec. 4.2).
- Sec. 3.4.2 fine-tunes the LLM on "the combined training and validation sentences"; App. F says training only (and 1 epoch against 3 in Table A6). If Sec. 3.4.2 holds, Table 3's validation ablations score an LLM that has read those sentences.

## What the field needs next

1. M07: LightBeam and the WFST decoder with the same language models, both fine-tuned or both unadapted.
2. M13: memory and latency of the whole system, merger included, on bedside hardware.
3. M07: an online test, since revisions at each fusion step change what the user sees (the "jitter" of Sec. 5).

## Questions for the authors

- Were the validation sentences in the LLM fine-tuning set (Sec. 3.4.2) or not (App. F)?
- Do any '24 test sentences appear among the '25 fine-tuning sentences, both drawn from Switchboard (App. A)?
- What WER does LightBeam reach with an unadapted Llama 3.2 1B on the test sets?
- How much memory and time does the system behind 5.01% and 2.08% need?

## Appendix: literature search

**M07, brain-to-text-benchmark-use-time-language-model.** 7,388 unique studies scanned; counts: 119 slot-filled, 19 keyword matches (unique studies). Inclusion rule for this review: text decoders (sentence output) from the intracortical attempted-speech recordings of the Brain-to-Text participants (T12, the '24 data; T15, the '25 data), any decoder design, online or offline; voice synthesis, cursor control, handwriting decoders and reviews excluded; versions once; prior = first public before 2025-09, [concurrent] 2025-09 to 2026-09. Boundary: intracortical, open-vocabulary phoneme decoders, where an LLM inside a phoneme-level CTC search arises; the closest priors outside it, a non-invasive word-level decoder with a 1B LLM in its beam search [[5]](#ref-5) and delayed fusion in ASR [[11]](#ref-11), are named in M07. Card 2024 and Feng 2024, cited by the target, are included. Population: 9 prior decoders: [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[13]](#ref-13), [[2]](#ref-2), [[14]](#ref-14), [[15]](#ref-15), [[12]](#ref-12); 13 [concurrent] studies and 2 of unresolved date are excluded from the prior count<!--calc-->; a handwriting decoder from the same lab is excluded. Design compared: where the language model enters at use time. Counts (confirmed): n-gram or WFST first pass with further language-model rescoring or LLM merging after it, 7 of 9 (Willett 2023 through its offline improved model); n-gram first pass alone, 1 of 9; end-to-end LLM, 1 of 9; LLM inside the first-pass search, 0 of 9. Read in full: [[2]](#ref-2), [[12]](#ref-12), [[5]](#ref-5) (prior); [[3]](#ref-3) ([concurrent]). Known-item recall of the keyword search: 0.71 (5 of 7 decoders cited by the target); 0.88 over this topic's earlier seed set.

**M13, brain-to-text-decoder-memory-footprint.** Inclusion rule and population as for M07; counts: 6,075 slot-filled, 19 keyword matches (unique studies). Design compared: whether the decoder's host memory is reported. Counts (confirmed): not reported, 8 of 9; reported, 1 of 9 (about 60 GB, 3-gram setup) [[12]](#ref-12). Read in full: [[12]](#ref-12), [[2]](#ref-2) (prior). Known-item recall: 0.71.

**Unchanged slots (M01–M05, M08–M12).** No topic audit; the table gives no count. M12: 10 encoder seeds with paired t-tests on the hidden test sets.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). arXiv v1; Interspeech version with the same results [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5; v1 (2025-11) titled "Decoding inner speech with an end-to-end brain-to-text neural interface"; '25 public 2.21% in v1, 1.76% from v3 (2026-02-28) [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding.” *arXiv preprint*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [concurrent] [wiki: arxiv-2603.13321](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.13321/article.md)
5. <a id="ref-5"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking non-invasive brain-to-text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
6. <a id="ref-6"></a>Grigoryan, L., Bataev, V., Karpov, N., Andrusenko, A., Lavrukhin, V., Ginsburg, B. “FlexCTC: GPU-powered CTC beam decoding with advanced contextual abilities.” *arXiv preprint*, 2025. arXiv:[2508.07315](https://arxiv.org/abs/2508.07315).
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). bioRxiv January 2023 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
9. <a id="ref-9"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md)
10. <a id="ref-10"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
11. <a id="ref-11"></a>Hori, T., Kocour, M., Haider, A., McDermott, E., Zhuang, X. “Delayed fusion: Integrating large language models into first-pass decoding in end-to-end speech recognition.” *arXiv preprint*, 2025. arXiv:[2501.09258](https://arxiv.org/abs/2501.09258).
12. <a id="ref-12"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). arXiv v2 (2025-11) for the merged-ensemble result [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
13. <a id="ref-13"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
14. <a id="ref-14"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
15. <a id="ref-15"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)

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
- [`components/M07/brain-to-text-benchmark-use-time-language-model.csv`](../../components/M07/brain-to-text-benchmark-use-time-language-model.csv): M07 topic "brain-to-text-benchmark-use-time-language-model", every candidate paper with its decision (119 slot-filled, 19 pattern match, usual design in 15, 3 read in full)
- [`components/M13/brain-to-text-decoder-memory-footprint.csv`](../../components/M13/brain-to-text-decoder-memory-footprint.csv): M13 topic "brain-to-text-decoder-memory-footprint", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
