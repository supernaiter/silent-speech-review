# Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding

Olak, Boccato, Ferrante. arXiv preprint, 2026 (first public March 2026). [doi:10.48550/arXiv.2603.20246](https://doi.org/10.48550/arXiv.2603.20246) [arXiv:2603.20246](https://arxiv.org/abs/2603.20246)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (T12) | Cued attempted speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Phoneme and word labels; auxiliary MFCC loss | Text-derived phoneme labels |  | ● Standard (MFCC loss as in Makin et al. 2020; 14.8 to 14.6% PER.) |
| M03 Train / calibrate | Gated per-day affine and feature-wise transform | Per-day input layer, of 8 | 6 of 8 | ▲ Ahead (14.5% vs 17.2% PER for the per-day linear layer, 5 seeds.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 128 area-6v electrodes | Intracortical arrays |  | ● Standard (Unchanged.) |
| M06 Decoding | Transformer encoder, autoregressive phoneme and BART word decoders | Framewise CTC, of 8 | 7 of 8 | ▲ Ahead (Ahead by design: 0 of 8 earlier decoders decode phonemes autoregressively.) |
| M07 Runtime aids | Direct BART; rescoring with phoneme consistency and LLM score | n-gram search, LLM rescoring |  | ● Standard (19.4% WER rescored.) |
| M08 Output | Phonemes and sentence text | Phonemes and text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels | Cued sentence text |  | ● Standard (Unchanged.) |
| M12 Evaluation | 880 sentences reported; no separate selection set described; 5 seeds | Held-out benchmark partition |  | ● Standard (No competition-holdout result.) |
| M13 Hardware & limits | Offline; one H100 GPU | Laboratory GPU and CPU |  | ● Standard (46 s per 880 sentences direct.) |

</details>

## Verdict

On the 880-sentence held-out partition of the T12 recordings, the paper's [[1]](#ref-1) phoneme error rate of 14.3 ± 0.3% (5 seeds, no language model) was a new best against 15.44 ± 0.46% for a GRU with diphone CTC (mean over runs; best run 15.34%) [[2]](#ref-2), a 1.14-point margin<!--calc-->, and it is level today with the [concurrent] 14.39% of a cross-species pretrained encoder [[3]](#ref-3). Both changed components are ahead: an autoregressive phoneme decoder (M06) by design, used by none of 8 earlier decoders of these recordings (Appendix), and a gated per-day affine and feature-wise transform (M03), 2.7 points better than the per-day linear layer in the same model. The result belongs to the pairing: the authors credit "the contextual decoding formulation itself" since the model without MFCC supervision reaches 14.8% (Sec. 4), but that model also uses the new day transform; with the linear day layer it scores 17.2% (Table 1), worse than published GRU decoders [[2]](#ref-2). At word level the paper trails: 19.4% WER, offline and with LLM-assisted rescoring, against 17.15% for a causal time-masked Transformer with only a 3-gram model on the same 880 sentences [[4]](#ref-4).

## Against the field, component by component

### M06 Decoding: autoregressive attention decoders instead of framewise CTC

**Usual approach:** framewise phoneme or character outputs trained with CTC in 7 of 8 earlier T12 decoders [[5]](#ref-5), [[2]](#ref-2); the eighth generates words with an LLM [[6]](#ref-6); none decodes phonemes autoregressively (Appendix).
**State of the art:** this paper's 14.3% and the [concurrent] 14.39% of BIT (arXiv 2025) [[3]](#ref-3); earlier best 15.44 ± 0.46% (arXiv 2024) [[2]](#ref-2).

Transformer encoders had trailed GRUs here: 38.88% against 15.44% PER (App. A.5 of [[2]](#ref-2)). With phoneme targets alone the paper's model reaches 14.8 ± 0.3% (Table 1), 0.54 points below the diphone decoder trained from the same transcripts<!--calc-->. In-house, with the same front end and day transform, it beats a GRU with CTC by 2.6 points (17.4% to 14.8%)<!--calc-->, a GRU weaker than Li et al.'s 16.63 ± 0.19% (Table 6 of [[2]](#ref-2)) and "not an exact reimplementation" (Sec. 2.4). Li et al. describe 600 validation sentences, not 880 (Sec. 4.1 of [[2]](#ref-2)). Autoregressive neural-to-text decoders are older on other signals [[7]](#ref-7). Verdict: ahead by design (Appendix); the system result belongs to the pairing with M03.

### M03 Calibration: gated affine and feature-wise day transform

**Usual approach:** a learned per-day input layer in 6 of 8 earlier T12 decoders [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8); one Transformer uses no day parameters [[4]](#ref-4); none adds day-conditioned feature-wise modulation (Appendix).
**State of the art:** NHS, 14.5% in the matched model (Table 1); none of the included studies isolates a better day transform (Appendix), and BIT's 14.39% (arXiv 2025) [[3]](#ref-3) compares whole encoders.

With model, data and labels fixed, NHS beats the per-day linear layer by 2.7 PER and 2.6 WER points and no transform by 3.6 and 4.4 (Sec. 3.1), several times the seed SDs of 0.3 to 0.6. Limits, stated by the authors: known day identity (Sec. 4); on unseen days, penalties of about 6 rising to 10 to 13 points (Sec. 3.1). The gain is shown only in this Transformer. Verdict: ahead, by result against the earlier design under matched conditions.

### M07 Word decoding and language model

**Usual approach:** CTC outputs searched with an n-gram model, then LLM rescoring [[5]](#ref-5), [[9]](#ref-9), or words generated by an LLM [[6]](#ref-6).
**State of the art:** on the same 880 sentences, 17.15% WER from a causal Transformer with only a 3-gram model (2025) [[4]](#ref-4); with a fine-tuned LLM decoder and no n-gram search, 21.6% for [concurrent] MoDAl (arXiv 2026) [[10]](#ref-10).

Direct BART decoding (25.6%) is 0.7 points below Feng et al.'s LLM decoder [[6]](#ref-6)<!--calc-->; random initialisation gives 25.8% (Table 4). Offline LLM-assisted rescoring reaches 19.4%, 2.25 points above the causal 3-gram decoder [[4]](#ref-4)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme and word labels; auxiliary MFCC loss | Text-derived phoneme labels | – | standard |
| M03 Training and adaptation | Gated per-day affine and feature-wise transform | Per-day input layer, of 8 (6) | – | ahead |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | 128 area-6v electrodes | Intracortical arrays | – | standard |
| M06 Processing and decoding | Transformer encoder, autoregressive phoneme and BART word decoders | Framewise CTC, of 8 (7) | 14.39% PER (arXiv 2025) [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Direct BART; rescoring with phoneme consistency and LLM score | n-gram search, LLM rescoring | 17.15% WER, causal, 3-gram (2025) [[4]](#ref-4) | standard |
| M08 Output | Phonemes and sentence text | Phonemes and text | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | 880 sentences reported; no separate selection set described; 5 seeds | Held-out benchmark partition | – | standard |
| M13 Device and cost | Offline; one H100 GPU | Laboratory GPU and CPU | – | standard |

## Where the claims outrun the evidence

- No run sets a GRU and the sequence-to-sequence decoder against each other under the per-day linear layer; under it the latter is 0.6 to 1.9 points worse than published GRU decoders [[2]](#ref-2)<!--calc-->, so the new best belongs to the pairing.
- Table 1 mixes test sets: 19.7% PER and 17.4% WER are from real-time blocks [[5]](#ref-5), 5.77% WER from the competition sentences [[2]](#ref-2).
- Model selection and rescoring weights use validation data (Secs. 2.5, 2.6), yet only train and test partitions are described (Sec. 2.1), all 8,800 training sentences are used (Sec. 3.4), and the 880 trials are called both validation (Sec. 3.2) and test (Table 2). Feghhi et al. also tuned on them [[4]](#ref-4); Fiedler et al. held out each training day's first block [[8]](#ref-8).
- Sec. 3.1 calls the 2.7- and 2.6-point deltas relative to the full model; they match the model without MFCC (14.5%, Table 1). The lowest PER is 14.2%, with a randomly initialised BART (Table 4).
- The projection (2.9% PER at 100k sentences) fits five data fractions of one participant; the authors urge caution (Sec. 3.4).

## What the field needs next

1. M06 and M03: GRU and sequence-to-sequence decoders, each with the linear layer and with NHS, the GRU reproduced to 16.62% [[2]](#ref-2).
2. M03: NHS with inferred day identity on held-out days, against pseudo-label adaptation [[4]](#ref-4).
3. M07: the phoneme outputs through n-gram search and LLM rescoring, scored on the competition holdout.

## Questions for the authors

- Were model selection and rescoring weights tuned on the 880 sentences?
- What WER did the RNN–CTC + MFCC + Willett LM pipeline of Table 2 reach?

## Appendix: literature search

One population serves both topics. Inclusion rule: decoders that map the intracortical attempted-speech recordings of participant T12 (Willett et al. 2023 data) to phoneme, character or word sequences, any architecture, online or offline; prior means first public before 2025-09, [concurrent] 2025-09 to 2026-09 (target 2026-03). Excluded: reviews and perspectives, voice synthesis, handwriting, typing and cursor decoders, analyses without a new sentence decoder, isolated phoneme or word classification, ECoG, sEEG, EEG and MEG, and intracortical decoders of other participants; versions merged. Every keyword match, and an earlier encoder-to-BART attempt on these recordings whose authors withdrew its results [[11]](#ref-11), has an include or exclude decision. Included: 8 prior [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6), [[2]](#ref-2), [[12]](#ref-12), [[8]](#ref-8), [[13]](#ref-13), [[4]](#ref-4) and 8 [concurrent], among them [[3]](#ref-3) and [[10]](#ref-10).

**M06, intracortical-speech-sequence-decoder-output.** Inclusion rule: the population above; design compared: framewise CTC outputs or an autoregressive attention decoder, with the encoder family recorded. Counts: 7,345 slot-filled (unique studies); 151 keyword matches (unique studies) plus 12 records matched only in the main text. Usual design among the 8 prior: framewise CTC 7, autoregressive text decoder 1, autoregressive phoneme decoder 0 (confirmed); encoders recurrent 5, Transformer 2, hybrid state-space 1. Transformers tried and reported worse than a GRU: [[2]](#ref-2) App. A.5 and the benchmark's first-place entry as reported in [[4]](#ref-4) Sec. 1. Same design outside the population: an ECoG encoder-decoder emitting words [[7]](#ref-7). Read: [[3]](#ref-3) App. C, Table 4 (state of the art); [[2]](#ref-2) Table 1, App. A.5; [[6]](#ref-6) Sec. 5; [[4]](#ref-4) Sec. 1, 3.3, Table 4; [[5]](#ref-5) Results; [[13]](#ref-13) Sec. 3.3; [[8]](#ref-8) Sec. III; [[12]](#ref-12) Sec. 4.1; [[9]](#ref-9) Sec. 5; [[7]](#ref-7) Results. Known-item recall 1.0 (2 of 2 T12 decoders cited by the target).

**M03, intracortical-speech-day-specific-input-transform.** Inclusion rule: the population above; design compared: per-day input layer, session embeddings, no day-specific parameters, or day-conditioned feature-wise modulation with an affine map; block z-scoring not counted. Counts: 1,526 slot-filled (unique studies); 151 keyword matches (unique studies) plus 99 records matched only in the main text, all electrode, materials or non-speech papers. Usual design among the 8 prior: per-day input layer 6 (named in the text of 3, taken over with the model of [[5]](#ref-5) in 3), no day parameters 1, session embeddings 1 [[13]](#ref-13), feature-wise modulation or gated affine 0 (confirmed). Read: [[5]](#ref-5), [[6]](#ref-6) Fig. 1, [[8]](#ref-8) Sec. III, [[4]](#ref-4) Sec. 4.1, [[3]](#ref-3) (state of the art). Known-item recall 1.0 (4 of 4).

**Unchanged slots.** M01, M02, M04, M05 and M08 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Olak, M., Boccato, T., Ferrante, M. “Decoding the decoder: Contextual sequence-to-sequence modeling for intracortical speech decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.20246](https://doi.org/10.48550/arXiv.2603.20246). arXiv:[2603.20246](https://arxiv.org/abs/2603.20246). arXiv v1 (2026-03-10) [wiki: arxiv-2603.20246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.20246/article.md)
2. <a id="ref-2"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *Journal of Neural Engineering*, 2025, 22, 056026. doi:[10.1088/1741-2552/adfab1](https://doi.org/10.1088/1741-2552/adfab1). arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). arXiv v1 (2024-11) gives the values cited [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38, 103247-103272. doi:[10.52202/085713-3112](https://doi.org/10.52202/085713-3112). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). bioRxiv preprint January 2023 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
6. <a id="ref-6"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
7. <a id="ref-7"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
8. <a id="ref-8"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.09459](https://doi.org/10.48550/arXiv.2501.09459). arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
9. <a id="ref-9"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
10. <a id="ref-10"></a>Chen, Y., Chin, P. “MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis.” *International Conference on Multimodal Interaction (ICMI '26)*, 2026. arXiv:[2605.00025](https://arxiv.org/abs/2605.00025). arXiv v3 (2026-08-06) [concurrent] [wiki: arxiv-2605.00025](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.00025/article.md) [wiki: arxiv-2605.00025-modal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.00025-modal/article.md)
11. <a id="ref-11"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.06326](https://doi.org/10.48550/arXiv.2501.06326). arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
12. <a id="ref-12"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
13. <a id="ref-13"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). arXiv v2 (2025-11-07) [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)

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
- [`components/M03/intracortical-speech-day-specific-input-transform.csv`](../../components/M03/intracortical-speech-day-specific-input-transform.csv): M03 topic "intracortical-speech-day-specific-input-transform", every candidate paper with its decision (1526 slot-filled, 151 pattern match, usual design in 6, 9 read in full)
- [`components/M06/intracortical-speech-sequence-decoder-output.csv`](../../components/M06/intracortical-speech-sequence-decoder-output.csv): M06 topic "intracortical-speech-sequence-decoder-output", every candidate paper with its decision (7345 slot-filled, 151 pattern match, usual design in 7, 10 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
