# MoDAl: Self-Supervised Neural Modality Discovery via Decorrelation for Speech Neuroprosthesis

Chen, Chin. ICMI '26, 2026. [doi:10.1145/3776574.3832754](https://doi.org/10.1145/3776574.3832754) · [arXiv:2605.00025](https://arxiv.org/abs/2605.00025)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences (T12) | Cued attempted speech |  | ● Standard (Benchmark recordings.) |
| M02 Teacher signal | Phoneme CTC pretraining of the area-6v encoder | Phoneme CTC pretraining |  | ● Standard (As in Feng et al. 2024.) |
| M03 Train / calibrate | CE + text contrastive + inter-encoder decorrelation, shared space | CTC or cross-entropy only, 8 of 8 prior T12 decoders | 8 of 8 | ▲ Ahead (New objective on these recordings; its share is 2.3 points on the tuning split.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | Areas 6v and 44 (three encoders) | Area 6v only, stated in 4 of 8 prior; area 44 kept in 0 of 8 | 4 of 8 | ● Standard (New input; gain not separated from encoder count.) |
| M06 Decoding | ResCNN + BiGRU encoder, utterance-level side encoders, QLoRA audio-LLM (Aero-1-Audio-1.5B) | GRU encoder; LLM decoder as in Feng et al. |  | ● Standard (Front end and decoder differ from Feng et al.; same decoder as concurrent BIT.) |
| M07 Runtime aids | LLM decoder, no external n-gram LM | n-gram LM plus LLM rescoring |  | ● Standard (End-to-end setting.) |
| M08 Output | Sentence text | Sentence text |  | ● Standard (Benchmark output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels; parser-derived probe labels | Benchmark sentence labels |  | ● Standard (Probe labels from a rule-based parser.) |
| M12 Evaluation | 5 seeds, 95% CI; selection and all ablations on the labelled tuning split | Seed spread reported |  | ● Standard (Holdout scored for the main comparison only.) |
| M13 Hardware & limits | Offline; no latency or memory | Offline benchmark scoring |  | ✕ Not reported (No decoding cost for a 1.5B decoder.) |

</details>

## Verdict

On the hidden Brain-to-Text '24 holdout, MoDAl-Full's 17.7% word error rate [[1]](#ref-1) was the best end-to-end result against prior work (Feng et al., 24.7% [[2]](#ref-2)), but BIT, a [concurrent] end-to-end decoder the paper cites, had already reported 15.67% for one model and 10.22% for an ensemble with the same 1.5B audio-language-model decoder [[3]](#ref-3); the [later] MAS-BIT reaches 6.929% end to end [[4]](#ref-4) and cascades 5.68% (prior) [[5]](#ref-5) and 5.01% [[6]](#ref-6) [concurrent]. The objective (M03) is ahead by design: no earlier decoder of these recordings trains a neural-text contrastive or decorrelation term, and no decoder anywhere decorrelates its encoders (Appendix); its measured share is 2.3 points on the tuning split <!--calc-->. Keeping the area-44 arrays (M05) is new for these recordings (Appendix) but stays standard: at equal encoder count the area-44 encoder beats a second area-6v encoder by 0.2 points, inside the seed intervals <!--calc-->. The claim that the area-44 gain "arises entirely from the decorrelation mechanism" is contradicted by Tables 1 and 2.

## Against the field, component by component

### M03 Training objective: text contrast plus decorrelation between encoders

**Usual approach:** 8 of 8 earlier T12 decoders train with phoneme CTC or sequence cross-entropy alone (Appendix) [[2]](#ref-2) [[7]](#ref-7); contrastive alignment of neural data to a text embedding space was used before in intracranial EEG [[8]](#ref-8) and on these recordings first by BIT [[3]](#ref-3) [concurrent].

**State of the art:** 6.929% end-to-end on the '24 holdout (MAS-BIT, 2026; one model, one seed, encoders initialised from BIT's) [[4]](#ref-4) [later]; MoDAl trails it and BIT [[3]](#ref-3).

The three-encoder model with cross-entropy alone already scores 23.9% on test against Feng et al.'s 26.3% (Table 2, row 1; Table 1), about half of the 4.7-point lead <!--calc-->. The contrastive term then adds 1.9 points and decorrelation 0.4, the latter only inside the shared projection (Table 2) <!--calc-->; the authors report that halving the batch to 64 erases both (Sec. 4.3.1). The rest comes from encoder and decoder changes: 25.0% without the ResCNN front end, 26.4% without channel dropout (Table 8), and an audio-language model in place of Feng et al.'s Llama 2 [[2]](#ref-2). Of 22 studies matching decorrelation terms, none decorrelates neural encoders; the nearest is a token-level loss in an audio-visual LLM [[9]](#ref-9) [concurrent] (Appendix). Ahead by design, with 5 seeds on one participant; not by result.

### M05 Signals: keeping the area-44 arrays

**Usual approach:** 4 of 8 earlier T12 decoders state area-6v-only input, 1 uses half the channels without naming the area, 3 do not state the arrays, and 0 of 8 keep area 44 in the final input (Appendix) [[10]](#ref-10) [[11]](#ref-11) [[5]](#ref-5).

**State of the art:** 6.929% end-to-end on the '24 holdout (MAS-BIT, 2026) [[4]](#ref-4) [later], 10.8 points below MoDAl-Full <!--calc-->.

Willett et al. got chance, about 100% word error rate, from the area-44 arrays alone [[10]](#ref-10); Fiedler et al. dropped them for that reason [[11]](#ref-11). MoDAl-Full beats MoDAl-1 by 0.8 points on test and 1.1 on the holdout, with non-overlapping intervals over 5 seeds (Table 1), but it has three encoders and MoDAl-1 one. Table 3's control has two: a second area-6v encoder 22.5%, the area-44-only encoder 22.3%, the mixed encoder 22.2%, all ±0.3. With no three-encoder area-6v model, the area-44 gain is not separated from adding encoders: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences (T12) | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC pretraining of the area-6v encoder | Phoneme CTC pretraining | – | standard |
| M03 Training and adaptation | CE + text contrastive + inter-encoder decorrelation, shared space | CTC or cross-entropy only, 8 of 8 prior T12 decoders (8) | 6.929% end-to-end, '24 holdout; one model, one seed, BIT-pretrained encoders [[4]](#ref-4) [later] | ahead |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Areas 6v and 44 (three encoders) | Area 6v only, stated in 4 of 8 prior; area 44 kept in 0 of 8 (4) | 6.929% end-to-end, '24 holdout; one model, one seed, BIT-pretrained encoders [[4]](#ref-4) [later] | standard |
| M06 Processing and decoding | ResCNN + BiGRU encoder, utterance-level side encoders, QLoRA audio-LLM (Aero-1-Audio-1.5B) | GRU encoder; LLM decoder as in Feng et al. | – | standard |
| M07 Lexicon and LM | LLM decoder, no external n-gram LM | n-gram LM plus LLM rescoring | – | standard |
| M08 Output | Sentence text | Sentence text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark labels; parser-derived probe labels | Benchmark sentence labels | – | standard |
| M12 Evaluation | 5 seeds, 95% CI; selection and all ablations on the labelled tuning split | Seed spread reported | – | standard |
| M13 Device and cost | Offline; no latency or memory | Offline benchmark scoring | – | not reported |

## Where the claims outrun the evidence

- "Previous best end-to-end method" (Abstract; Table 1) is Feng et al. [[2]](#ref-2); BIT's 15.67% [[3]](#ref-3), 2.03 points better, is missing though Sec. 2 cites BIT <!--calc-->.
- MoDAl-1's gain over Feng et al. is "attributable to contrastive alignment with text" (Sec. 4.2), but cross-entropy alone with three encoders already reaches 23.9% (Table 2, row 1), and the front end and decoder differ (Table 8).
- The area-44 gain "arising entirely from the decorrelation mechanism" (Abstract; Sec. 1): without decorrelation the three-encoder model scores 22.0% (Table 2, row 2) against 22.4% for MoDAl-1 (Table 1), half of the 0.8 points <!--calc-->.
- Models "are selected based on test-set WER" (Sec. 4.1); earlier entrants tune on this labelled partition too [[5]](#ref-5), and the holdout stays clean, but every ablation is reported only on it.
- "Approaching the performance of cascaded systems" (Sec. 1) rests on 15.4% (Table 1); on that holdout prior cascades reached 7.98% for one model [[3]](#ref-3) and 5.68% merged [[5]](#ref-5).
- The probes (Table 5; Sec. 4.4.3) read BE(1) as area-44 syntax, but BE(1) also receives area-6v spike power (Sec. 4.3.2; Sec. 4.4.3). Sentence length is predicted better from BE(1) (R² 0.87) than from text (0.75), which points to utterance duration <!--calc-->.

## What the field needs next

- M05: a three-encoder area-6v-only model beside MoDAl-Full, scored on the hidden holdout.
- M03: the decorrelation term added to BIT's encoder and decoder, scored on the hidden holdout.
- M12: ablations on the hidden holdout or a separate validation split.

## Questions for the authors

- Why is BIT's 15.67% end-to-end result absent from Table 1, and where does the 15.4% cascade value come from?
- What does a one-encoder model with cross-entropy only score?
- How does "entirely from decorrelation" account for Table 2, row 2?
- How many seeds lie behind Table 4 and Fig. 2?

## Appendix: literature search

Population for both topics: text decoders trained and scored on the T12 attempted-speech recordings (Willett 2023 / Brain-to-Text '24), versions merged. Prior = first public before 2025-10; [concurrent] 2025-10 to 2026-10 (target arXiv v1, 2026-04); [later] after. 27 candidates judged: 22 included (8 prior, 12 concurrent, the target, 1 later), 5 excluded (participant T15 or other participants only, or handwriting). Prior studies: [[10]](#ref-10) [[12]](#ref-12) [[2]](#ref-2) [[7]](#ref-7) [[13]](#ref-13) [[11]](#ref-11) [[14]](#ref-14) [[5]](#ref-5). Fiedler et al. share an author (Chin) with the target.

- M05 t12-area-44-decoder-input. Inclusion rule: the population above; design compared: whether the area-44 arrays feed the decoder; boundary: other participants, handwriting, analysis-only papers and ECoG grids over inferior frontal cortex excluded. Slot-filled 7,329 unique studies (whole collection); pattern match "area 44" in main text, 38 unique studies, each judged: no sentence decoder other than the target uses the area-44 arrays as input. Usual design (confirmed, prior): area-6v only stated in 4 of 8; 256 of 512 channels without the area named 1 of 8; arrays not stated 3 of 8; area 44 kept in the final input 0 of 8 (Willett et al. tested it alone and dropped it). Papers read at the matching passages: [[10]](#ref-10) [[11]](#ref-11) [[5]](#ref-5) [[7]](#ref-7) [[2]](#ref-2) (prior), [[4]](#ref-4) (state of the art).
- M03 multi-encoder-decorrelation-and-text-contrastive-objective. Inclusion rule: the population above; design compared: CTC, cross-entropy through a language model, added neural-text contrastive term, added decorrelation term between encoders. Slot-filled 1,526 unique studies; pattern match (decorrelation loss or objective, Barlow Twins, redundancy reduction, cross-correlation loss or matrix, orthogonality loss or constraint, HSIC; main text) 22 unique studies, each judged: none trains a decorrelation term between neural encoders. Usual design (confirmed, prior): CTC or cross-entropy alone, 8 of 8; contrastive term 0 of 8 (first on these recordings in the [concurrent] BIT [[3]](#ref-3); earlier in intracranial EEG [[8]](#ref-8)). Papers read at the matching passages: [[2]](#ref-2) [[10]](#ref-10) [[8]](#ref-8) (prior), [[3]](#ref-3) [concurrent] and [[9]](#ref-9) [concurrent] (nearest designs), [[4]](#ref-4) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, Y., Chin, P. “MoDAl: Self-supervised neural modality discovery via decorrelation for speech neuroprosthesis.” *Proceedings of the International Conference on Multimodal Interaction (ICMI '26)*, 2026. doi:[10.1145/3776574.3832754](https://doi.org/10.1145/3776574.3832754). arXiv:[2605.00025](https://arxiv.org/abs/2605.00025). arXiv v1 2026-04-22; v3 read [wiki: arxiv-2605.00025](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.00025/article.md)
2. <a id="ref-2"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5 [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1 [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mas-bit-a-multi-agent-system-for-end-to-end-brain-to-text-decoding)
5. <a id="ref-5"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
6. <a id="ref-6"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [concurrent] [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
7. <a id="ref-7"></a>Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E. “Brain-to-text decoding with context-aware neural representations and large language models.” *arXiv preprint*, 2024. arXiv:[2411.10657](https://arxiv.org/abs/2411.10657). [wiki: arxiv-2411.10657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.10657/article.md)
8. <a id="ref-8"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A transfer learning framework for semantic reconstruction of continuous language from human intracranial EEG.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md)
9. <a id="ref-9"></a>Anand, Cappellazzo, U., Petridis, S., Pantic, M. “Mitigating attention sinks and massive activations in audio-visual speech recognition with LLMs.” *arXiv preprint*, 2025. arXiv:[2510.22603](https://arxiv.org/abs/2510.22603). [concurrent] [wiki: arxiv-2510.22603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22603/article.md) [wiki: arxiv-2510-22603-atsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-atsink/article.md) [wiki: arxiv-2510-22603-attsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-attsink/article.md)
10. <a id="ref-10"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620, 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
11. <a id="ref-11"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the language of the brain.” *arXiv preprint*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
13. <a id="ref-13"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
14. <a id="ref-14"></a>Lamprou, Z., Moshfeghi, Y. “On creating a brain-to-text decoder.” *arXiv preprint*, 2025. arXiv:[2501.06326](https://arxiv.org/abs/2501.06326). [wiki: arxiv-2501.06326](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.06326/article.md)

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
- [`components/M03/multi-encoder-decorrelation-and-text-contrastive-objective.csv`](../../components/M03/multi-encoder-decorrelation-and-text-contrastive-objective.csv): M03 topic "multi-encoder-decorrelation-and-text-contrastive-objective", every candidate paper with its decision (1526 slot-filled, 22 pattern match, usual design in 8, 4 read in full)
- [`components/M05/t12-area-44-decoder-input.csv`](../../components/M05/t12-area-44-decoder-input.csv): M05 topic "t12-area-44-decoder-input", every candidate paper with its decision (7329 slot-filled, 38 pattern match, usual design in 4, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
