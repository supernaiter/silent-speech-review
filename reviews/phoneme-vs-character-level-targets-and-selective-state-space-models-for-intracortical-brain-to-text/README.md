# Phoneme- vs. Character-Level Targets and Selective State-Space Models for Intracortical Brain-to-Text

Lucas Zamora Vera, Jose A. Gonzalez-Lopez. arXiv preprint, 2026. [arXiv:2607.26751](https://arxiv.org/abs/2607.26751)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued attempted speech |  | ● Standard (Benchmark data.) |
| M02 Teacher signal | CTC on phoneme or character labels | Alignment-free CTC labels |  | ● Standard (Benchmark training.) |
| M03 Train / calibrate | Per-session input layer and normalization | Per-session adaptation |  | ● Standard (Details not stated.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | Four 64-channel arrays | Intracortical arrays |  | ● Standard (Benchmark data.) |
| M06 Decoding | ConvMambaGRU vs GRU; Mamba ablations | GRU/RNN encoder, 11 prior | 6 of 11 | ● Standard (Below own GRU and prior Transformers.) |
| M07 Runtime aids | Unigram (phonemes) | Word model beyond unigram, 7 prior | 7 of 7 | ▼ Behind (Sets every WER.) |
| M08 Output | Phoneme vs character targets | Phoneme/diphone targets, 11 prior | 8 of 11 | ● Standard (Phonemes win; unequal LMs.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels; validation split | Hidden test labels |  | ● Standard (Test split not used.) |
| M12 Evaluation | 5 runs vs 1 run | Seed spread or one value |  | ● Standard (Utterance-level test.) |
| M13 Hardware & limits | Offline; one GPU | Laboratory |  | ● Standard (Code not yet released.) |

</details>

## Verdict

On the Brain-to-Text '25 validation split, the proposed ConvMambaGRU encoder [[1]](#ref-1) reaches 13.44 ± 0.28% phoneme error rate over five runs, below its own retrained GRU (12.96 ± 0.47%) and the best prior encoder without extra data, a Transformer at 8.87% (published RNN baseline 9.64%, pretrained Transformer 7.12%) [[2]](#ref-2). The paper's best system, the phonetic GRU, reaches 21.19% word error rate with a unigram language model, against 7.26% for the same GRU design with an n-gram and LLM decoder in [concurrent] work [[3]](#ref-3). The encoder result is standard and replicates two earlier Mamba results [[4]](#ref-4), [[5]](#ref-5). The phoneme-versus-character comparison is the useful part, since the only earlier same-encoder comparison here produced no working decoder (Appendix) [[6]](#ref-6); with unequal language models and run selection, its direction holds and its size does not.

## Against the field, component by component

### M06 Processing: selective state-space encoder

**Usual approach:** a GRU or RNN encoder with phoneme CTC, the main encoder in 6 of 11 earlier studies on these recordings [[7]](#ref-7), [[8]](#ref-8); the paper inserts a convolutional front end and Mamba blocks before a GRU.

**State of the art:** Transformer encoders lead on this split (2025): 7.12% validation phoneme error with pretraining and 8.87% without, against 9.64% for the RNN [[2]](#ref-2); on the hidden test set, with the same decoder, a time-masked Transformer beats the GRU, 4.44% against 5.77% public word error rate [[3]](#ref-3).

Two of the 11 earlier studies tested state-space encoders (Appendix), both on the other benchmark participant (T12). A bidirectional Mamba matched the GRU's phoneme error rate but was 1.5 points worse in word error rate [[4]](#ref-4); in POSSM, Mamba gave 32.19% and S4D 35.99% against 30.06% for the GRU [[5]](#ref-5). The paper's Mamba-only ablation is 2.02 points (16% relative) behind its GRU, against 2.13 points (7% relative) in POSSM<!--calc-->. Three groups and two participants now agree that plain Mamba does not beat the GRU here; the paper cites [[4]](#ref-4) only for "recurrent baselines remain hard to beat" (Sec. 4.1) and omits POSSM. Verdict: standard.

### M08 Output: phoneme versus character targets

**Usual approach:** phoneme or diphone CTC targets, then a lexicon and language model, in 8 of 11 earlier studies [[7]](#ref-7), [[9]](#ref-9); characters in 2 [[10]](#ref-10), [[6]](#ref-6).

**State of the art:** phoneme pipelines hold the leading results, 7.26% word error rate on this split (2026) [[3]](#ref-3); the best greedy, no-LM character decoder on it (2026), from the same group, reaches 23.80% character error rate, against 30.00% for the benchmark GRU [[11]](#ref-11).

The one earlier same-encoder comparison [[6]](#ref-6) scored BLEU 0.01 with phonemes and 0.07 with characters, and its authors discarded those results as invalid. The paper's 21.19% against 26.28% word error rate for the GRU agrees with the field's default. Verdict: standard; the winning branch is the usual design.

### M07 Language model: unigram for phonemes

**Usual approach:** all 7 earlier studies that turn phonemes into words here use a word model beyond a unigram, 6 with a further language model, among them a 5-gram with OPT rescoring on these T15 recordings [[2]](#ref-2) and the benchmark's 5-gram with LLM rescoring [[4]](#ref-4). The paper uses a unigram for phonemes.

**State of the art:** with the same GRU design and split, 4-gram beam search with an LLM not tuned on validation text gives 7.26% word error rate (2026) [[3]](#ref-3).

The paper's best 21.19% is 2.9 times that figure<!--calc-->. Verdict: behind; 7 of 7 earlier phoneme-to-word studies meet the condition (Appendix), and the authors justify the unigram only as the benchmark's official baseline model (Sec. 4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | CTC on phoneme or character labels | Alignment-free CTC labels | – | standard |
| M03 Training and adaptation | Per-session input layer and normalization | Per-session adaptation | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Four 64-channel arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | ConvMambaGRU vs GRU; Mamba ablations | GRU/RNN encoder, 11 prior (6) | 7.12% validation PER, Transformer [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Unigram (phonemes) | Word model beyond unigram, 7 prior (7) | 7.26% WER, same split [[3]](#ref-3) | behind |
| M08 Output | Phoneme vs character targets | Phoneme/diphone targets, 11 prior (8) | 7.26% WER, phonemes [[3]](#ref-3) | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels; validation split | Hidden test labels | – | standard |
| M12 Evaluation | 5 runs vs 1 run | Seed spread or one value | – | standard |
| M13 Device and cost | Offline; one GPU | Laboratory | – | standard |

## Where the claims outrun the evidence

- **The encoder question.** Sec. 1 calls the value of state-space models here "an open question"; two earlier studies had answered it for Mamba [[4]](#ref-4), [[5]](#ref-5).
- **The baseline.** The retrained GRU (12.96% mean) is about 3.3 points worse than the published RNN baseline on the same split (9.64%) [[2]](#ref-2)<!--calc-->, so "the recurrent baseline remains the strongest decoder" holds for an under-performing recipe.
- **Phonemes versus characters.** The 5.09-point word error gap mixes target unit with decoder strength<!--calc-->: a unigram with lexicon against GPT-2 XL rescoring weighted on the reported validation set (Table 4). The phoneme number is the best of five runs, 0.34 points below their mean; at the authors' observed ratio (0.51 phoneme points to 2.92 word points), selection could explain up to about 2 of the 5.09 points<!--calc-->.
- **Significance of the encoder gap.** The p = 0.023 (Sec. 5) uses the 1,426 utterances of the best run of each model; over the five runs the mean gap is 0.48 points against a GRU standard deviation of 0.47, and Welch's t-test on the runs gives p ≈ 0.09<!--calc-->.

## What the field needs next

- M07: rerun the 2×2 with equally strong word models on both branches, tuned off the reported split and scored on the hidden test set.
- M08: train the character branch over the same five seeds and report greedy error rates without a language model.

## Questions for the authors

- Why a unigram for the phoneme branch when the benchmark provides higher-order and LLM stages?
- What are the word error rates of the other four phonetic GRU runs, and the character branch's error rates without a language model?
- Which sessions form the validation split?

## Appendix: literature search

Collection scanned: 7,388 unique studies. One population serves all three topics: sentence or phoneme-sequence decoders trained and scored on the attempted-speech recordings of the Brain-to-Text benchmark participants (T12, Willett 2023; T15, Card 2024); reviews, handwriting, synthesis-only, cursor-control and non-invasive studies excluded; versions merged. The target's arXiv v1 is dated 2026-07-29: prior means first public before 2026-01-29; [concurrent] means 2026-01-29 to 2027-01-29<!--calc-->. 11 prior studies: [[7]](#ref-7), [[8]](#ref-8), [[12]](#ref-12), [[13]](#ref-13), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[6]](#ref-6), [[5]](#ref-5), [[14]](#ref-14), [[2]](#ref-2); 15 [concurrent] records excluded from the counts<!--calc-->, among them [[3]](#ref-3) and the same group's [[11]](#ref-11). Each prior study was labelled by design from its text.

**M06, brain-to-text-benchmark-state-space-encoder.** Inclusion rule: the population above; design compared: the neural encoder family (GRU or other RNN, Transformer, selective or structured state-space model, hybrids); a state-space model tried and reported inside a study counts as tested. Counts: 7,345 slot-filled unique studies; 19 keyword matches for the benchmark recordings (unique studies), 3 known items added. Usual design among the 11 prior (confirmed): recurrent GRU or RNN as the main encoder 6; Transformer 3; GRU combined with attention or Transformer layers 2; state-space model tested 2 [[4]](#ref-4), [[5]](#ref-5), as the main system 0. Main-text keyword matches for Mamba, selective state space or POSSM across the whole collection: 53 further records, none a further decoder of the benchmark recordings; a random sample of 30 was read at the matching passage. Read: [[4]](#ref-4) Sec. 2.1 and [[5]](#ref-5) Table 3 (prior); [[2]](#ref-2) App. C, Table 4 (state of the art); [[3]](#ref-3) Tables 1 and 2. Known-item recall of the benchmark keywords: 0.73 (8 of 11).

**M08, brain-to-text-benchmark-phoneme-vs-character-target.** Inclusion rule: the same population; design compared: the unit emitted before any lexicon or language model, and whether phoneme and character targets are compared with the same encoder and data; a study counts under every unit it trains and reports. Counts: 3,268 slot-filled unique studies; 19 keyword matches (unique studies), 5 known items added. Among the 11 prior (confirmed): phoneme or diphone targets 8; characters 2; LLM word tokens 1; same-encoder phoneme and character comparison 1 [[6]](#ref-6). Read: [[6]](#ref-6) Table 2 and Sec. 5, [[10]](#ref-10) abstract (prior); [[11]](#ref-11) Table 3 ([concurrent]); [[3]](#ref-3) Table 3 (state of the art). Known-item recall: 0.55 (6 of 11).

**M07, brain-to-text-benchmark-phoneme-decoder-language-model.** Inclusion rule: the same population, restricted to the 7 prior studies that convert phonemes to words; design compared: the phoneme-to-word language model. Counts: 119 slot-filled unique studies (sparse slot); 19 keyword matches (unique studies). Among the 7 (confirmed): word model beyond a unigram 7, with a further language model 6; unigram 0. Read: [[4]](#ref-4) Sec. 1, [[8]](#ref-8) Results, [[2]](#ref-2) App. C (prior); [[3]](#ref-3) Table 3 and Sec. 3.4.2 (state of the art). Known-item recall: 0.55 (6 of 11).

**Unchanged slots.** M01 to M05 and M09 to M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zamora Vera, L., Gonzalez-Lopez, J. A. “Phoneme- vs. character-level targets and selective state-space models for intracortical brain-to-text.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2607.26751](https://doi.org/10.48550/arXiv.2607.26751). arXiv:[2607.26751](https://arxiv.org/abs/2607.26751). arXiv v1 [wiki: arxiv-2607-26751-phonchar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-26751-phonchar/article.md) [wiki: arxiv-2607.26751](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.26751/article.md) [wiki: arxiv-2607.26751-convmamba](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.26751-convmamba/article.md)
2. <a id="ref-2"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *Interspeech*, 2026, 861-865. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
4. <a id="ref-4"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
5. <a id="ref-5"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, real-time neural decoding with hybrid state-space models.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
6. <a id="ref-6"></a>Lamprou, Z., Moshfeghi, Y. “On Creating A Brain-To-Text Decoder.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.06326](https://doi.org/10.48550/arXiv.2501.06326). arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031–1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An accurate and rapidly calibrating speech neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
9. <a id="ref-9"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
10. <a id="ref-10"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2501.09459](https://doi.org/10.48550/arXiv.2501.09459). arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
11. <a id="ref-11"></a>Khanday, O. M., Gonzalez-Lopez, J. A., Ouellet, M., Galdón, A., Olivares Granados, G. “End-to-end intracortical speech decoding from neural activity.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026. arXiv:[2605.24313](https://arxiv.org/abs/2605.24313). [concurrent] [wiki: arxiv-2605.24313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.24313/article.md) [wiki: isca-ody26-khanday](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ody26-khanday/article.md) [wiki: isca-odyssey2026-24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-odyssey2026-24/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
13. <a id="ref-13"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
14. <a id="ref-14"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)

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
- [`components/M06/brain-to-text-benchmark-state-space-encoder.csv`](../../components/M06/brain-to-text-benchmark-state-space-encoder.csv): M06 topic "brain-to-text-benchmark-state-space-encoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 6, 4 read in full)
- [`components/M07/brain-to-text-benchmark-phoneme-decoder-language-model.csv`](../../components/M07/brain-to-text-benchmark-phoneme-decoder-language-model.csv): M07 topic "brain-to-text-benchmark-phoneme-decoder-language-model", every candidate paper with its decision (119 slot-filled, 19 pattern match, usual design in 7, 4 read in full)
- [`components/M08/brain-to-text-benchmark-phoneme-vs-character-target.csv`](../../components/M08/brain-to-text-benchmark-phoneme-vs-character-target.csv): M08 topic "brain-to-text-benchmark-phoneme-vs-character-target", every candidate paper with its decision (3268 slot-filled, 19 pattern match, usual design in 8, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
