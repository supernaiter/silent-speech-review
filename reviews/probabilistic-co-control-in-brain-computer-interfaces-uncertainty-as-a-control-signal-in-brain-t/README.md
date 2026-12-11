# Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding

Jingya Huang, Sowmya Manojna Narasimha, Aashish N. Patel, Ram Dyuthi Sristi, Gal Mishne, Vikash Gilja. bioRxiv preprint, 2026. [doi:10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Attempted speech of prompted sentences (released data) | Attempted speech of cued sentences |  | ● Standard (–) |
| M02 Teacher signal | Prompt-derived phoneme sequences | Prompt-derived phoneme labels |  | ● Standard (–) |
| M03 Train / calibrate | Days pooled; best CTC model chosen on validation | Days pooled with day-specific input layers |  | ● Standard (Split and seed count not stated.) |
| M04 Use-time act | Offline reanalysis | Online or offline sentence decoding |  | ● Standard (–) |
| M05 Sensing | Released T12 and T15 Utah-array features | Utah arrays in speech motor cortex |  | ● Standard (–) |
| M06 Decoding | CTC alignment, then framewise cross-entropy; CTC and CE fused | CTC over unaligned labels; of 13 classified | 11 of 13 | ● Standard (PER 0.232 vs 0.212.) |
| M07 Runtime aids | Lexicon WFST with n-gram model (first pass) only | n-gram first pass, then LLM; LLM in 5 of 6 | 5 of 6 | ● Standard (LLM stage set aside (Sec. 4.2).) |
| M08 Output | Top-K word sequences with scores | Top hypothesis text |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (–) |
| M10 Correction | Error flagging proposed, not run | None offline |  | – Not applicable (–) |
| M11 Eval reference | Forced alignment of the prompt as frame reference | Prompt text as reference |  | ● Standard (Which model aligns the reference is not stated.) |
| M12 Evaluation | Frame and word calibration error and resolution; oracle interventions | Error rates only, no calibration; of 13 | 13 of 13 | ▲ Ahead (Word calibration error 0.258 (T12), 0.155 (T15).) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (Compute of fusion not given.) |

</details>

## Verdict

The paper is the first to measure whether brain-to-text decoder confidences match their errors: none of the 13 earlier intracortical sentence decoders examined reports a calibration measure (Appendix), its CTC decoders show word-level calibration errors of 0.258 (T12) and 0.155 (T15) [[1]](#ref-1), still the only such figures for these recordings; its decoders are not scored on the benchmark holdout, where the best earlier word error rates were 5.68% (one run) [[2]](#ref-2) and 5.77% [[3]](#ref-3), and the best [concurrent] one is 5.01% [[4]](#ref-4). The evaluation (M12) is ahead as a first demonstration in neural decoding: confidence calibration analysis, established in speech recognition [[5]](#ref-5), had not been applied to any brain-signal speech or text decoder (Appendix). The training change (M06) is standard, a return to the framewise forced-alignment targets of the 2021 handwriting decoder [[6]](#ref-6), and it raises phoneme error from 0.212 to 0.232, which the authors call slight, and doubles calibration error<!--calc-->, against the abstract's "significantly more" reliable predictions "without degrading decoding accuracy". The language-model analysis (M07) stays at the n-gram first pass, while 5 of 6 earlier benchmark decoders add a large language model (Appendix).

## Against the field, component by component

### M12 Evaluation: calibration of decoder confidence

**Usual approach:** all 13 earlier intracortical sentence decoders examined report error rates only (Appendix), e.g. [[7]](#ref-7), [[8]](#ref-8).

**State of the art:** no earlier brain-signal speech or text decoder measures confidence calibration (Appendix); in 2026 only [concurrent] EEG-based decoders also report it [[9]](#ref-9). The method comes from acoustic recognition, where word-confidence calibration dates to 2011 [[5]](#ref-5) (target ref. 89); [[10]](#ref-10) warns that "over-confidence can seriously hurt the ensemble performance" (Sec. 3.2) of fused recognizers.

Ahead as a first demonstration, repeated on both participants: on T15, wrong frames carry mean confidence 0.817 against 0.970 for correct ones (Sec. 3.1). The oracle, however, is not a calibration bound. It sharpens frames the ground truth marks correct and flattens wrong ones (Sec. 2.8), revealing where errors are. Its gain of up to 0.079 word error on T12 over one-hot confidences (Sec. 3.2) is a ceiling on error localisation, not on calibration. The authors call it "not a realizable algorithm" yet an upper bound "achievable via post-hoc calibration" (Sec. 2.8).

### M06 Processing: training objective

**Usual approach:** 11 of 13 classified earlier intracortical sentence decoders train with CTC (Appendix); the paper adds cross-entropy on a CTC alignment and fuses both.

**State of the art:** no matched comparison of training objectives on calibration exists; the best holdout word error, 5.01% in 2026 [[4]](#ref-4) ([concurrent]), uses CTC, and the paper reports no holdout score.

Standard. The handwriting decoder of [[6]](#ref-6) already trained on framewise targets from a forced-alignment model (Extended Data Fig. 1), and the same group moved to CTC because it matched "a CE-trained" model without timing labels [[11]](#ref-11) (Sec. 3.1). Cross-entropy raises phoneme error from 0.212 to 0.232, a 9% relative loss beyond the reported spreads of 0.009 and 0.002<!--calc-->, and calibration error from 0.025 to 0.051 through under-confidence (Sec. 3.3). Resolution (0.022 vs 0.017) and error-detection area (0.469 vs 0.426) improve, and only cross-entropy confidence falls under signal loss (Fig. 6B). Fusion gains 0.006 to 0.011 word error over the validation-picked CTC seed, with no spread or temperature-scaled baseline.

### M07 Use-time language model

**Usual approach:** most earlier holdout-scored decoders run an n-gram first pass, and 5 of 6 add a large language model (Appendix), as in the benchmark baseline [[3]](#ref-3) (Sec. 1). The paper analyses the first pass only (Sec. 2.6).

**State of the art:** 5.01% holdout word error (2026) with LLM merging [[4]](#ref-4) ([concurrent]).

Standard: the first pass produces the lists rescorers consume. The authors set LLM rescoring aside because it "incurs substantial computational" cost (Sec. 4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech of prompted sentences (released data) | Attempted speech of cued sentences | – | standard |
| M02 Training-only supervision | Prompt-derived phoneme sequences | Prompt-derived phoneme labels | – | standard |
| M03 Training and adaptation | Days pooled; best CTC model chosen on validation | Days pooled with day-specific input layers | – | standard |
| M04 Use-time action | Offline reanalysis | Online or offline sentence decoding | – | standard |
| M05 Sensors | Released T12 and T15 Utah-array features | Utah arrays in speech motor cortex | – | standard |
| M06 Processing and decoding | CTC alignment, then framewise cross-entropy; CTC and CE fused | CTC over unaligned labels; of 13 classified (11) | – | standard |
| M07 Lexicon and LM | Lexicon WFST with n-gram model (first pass) only | n-gram first pass, then LLM; LLM in 5 of 6 (5) | 5.01% WER with LLM merging [[4]](#ref-4) (2026) | standard |
| M08 Output | Top-K word sequences with scores | Top hypothesis text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | Error flagging proposed, not run | None offline | – | not applicable |
| M11 Reference construction | Forced alignment of the prompt as frame reference | Prompt text as reference | – | standard |
| M12 Evaluation | Frame and word calibration error and resolution; oracle interventions | Error rates only, no calibration; of 13 (13) | – | ahead |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Significantly more reliable" (Abstract): no statistical test is reported, and calibration error worsens with cross-entropy (Sec. 3.3).
- Integration "with independently trained language models" (Abstract) is shown only for n-gram search (0.222 vs 0.184, Sec. 3.3).
- Calibration error is a sum over an unstated number of bins (Eq. 14), so 0.258 and 0.155 are not comparable with bin-averaged values.
- Frame correctness is scored against a forced alignment (Sec. 2.7) and the cross-entropy decoder trains on one; the paper does not say whether they are the same.

## What the field needs next

- M12: report word calibration error beside holdout word error.
- M06: compare CTC, temperature-scaled CTC, cross-entropy and fusion on the holdout over at least five seeds.
- M07: repeat the analysis with LLM rescoring.

## Questions for the authors

- Which participant, split and how many initializations underlie Fig. 5?
- How many bins underlie calibration error, and are Fig. 3B and 3C assigned to T12 and T15 as in Sec. 3.1 or as in the caption?

## Appendix: literature search

Topic M06, intracortical-text-decoder-training-objective. Inclusion rule: sentence or free-text decoders driven by intracortical microelectrode recordings (attempted speech, handwriting, inner speech), online or offline; isolated-word or phoneme classifiers, voice synthesis, ECoG, sEEG, non-invasive recordings and reviews excluded; versions merged; design = the training objective, classified at the passage that names the loss. Candidates: 240 unique studies by index match (pattern match tier; slot filled in 7,345 unique studies). Included: 14 prior unique studies (first public before 2025-10) plus later and [concurrent] decoders that are not classified. Prior designs, 13 classified: CTC 11; framewise forced-alignment targets with cross-entropy 1 [[6]](#ref-6); objective not stated in the main text 1 [[8]](#ref-8); 1 study without source text. Usual design: CTC, 11 of 13 (confirmed). Read at the matching passage: [[6]](#ref-6), [[11]](#ref-11), [[3]](#ref-3); state of the art [[4]](#ref-4). Known-item recall: 1.0 (4 of 4).

Topic M12, decoder-confidence-calibration-evaluation. Inclusion rule: speech, language or text decoders from any signal in the collection that measure how well output confidence matches accuracy (calibration error, reliability diagram, Brier decomposition, confidence-accuracy curve, calibrated prediction-set coverage); confidence thresholds, temperature scaling or label smoothing without a calibration measure, statistical uncertainty of results, reviews and equipment calibration excluded. Candidates: 53 records (10 unique studies by index match, pattern match tier; 40 records from main-text keyword matches, all read at the matching passage; 2 records of the same group; a second keyword pass over every source text added none). Included: 4 unique studies; prior (before 2025-10) 0; [concurrent] 3 [[9]](#ref-9); the target. Usual design among the 14 prior intracortical sentence decoders of topic M06: error rates only, 13 of 13 classified (confirmed; 1 study without source text). Closest prior read: [[10]](#ref-10); acoustic-recognition calibration (target refs. 84-89, e.g. [[5]](#ref-5)) lies outside the collection. The same group's earlier word-level error analysis (Interspeech 2025) has no calibration measure. Known-item recall: 1.0 (3 of 3).

Topic M07, brain-to-text-benchmark-language-model (topic table, appended). Inclusion rule: sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 holdouts; window moved to the target (prior before 2025-10), adding one study [[2]](#ref-2) (fine-tuned LLM, Table 1). Prior: 6 unique studies; LLM rescoring or merging 4, end-to-end LLM decoder 1, n-gram only 1 (confirmed). Read: [[3]](#ref-3), [[2]](#ref-2); state of the art [[4]](#ref-4). Known-item recall: 0.86 (6 of 7) in the topic table; 1.0 (6 of 6) for the prior population of this review.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, J., Narasimha, S. M., Patel, A. N., Sristi, R. D., Mishne, G., Gilja, V. “Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding.” *bioRxiv*, 2026. doi:[10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749). Target. bioRxiv v1, posted 6 Apr 2026. [wiki: doi-10.64898-2026.04.02.715749-cocontrol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.04.02.715749-cocontrol/article.md)
2. <a id="ref-2"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.48550/arXiv.2507.02800](https://doi.org/10.48550/arXiv.2507.02800). arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). Prior; best earlier holdout WER (Table 1, one run) and LLM stage for M07. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/time-masked-transformers-with-lightweight-test-time-adaptation-for-neural-speech-decoding) [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
3. <a id="ref-3"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.17227](https://doi.org/10.48550/arXiv.2412.17227). arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Prior; best earlier holdout WER and the use-time LLM stage (Sec. 1). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.14002](https://doi.org/10.48550/arXiv.2603.14002). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). Concurrent; best holdout WER (Sec. 4.3). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
5. <a id="ref-5"></a>Yu, D., Li, J., Deng, L. “Calibration of Confidence Measures in Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2011, 19(8), 2461-2473. doi:[10.1109/TASL.2011.2141988](https://doi.org/10.1109/TASL.2011.2141988). Prior; origin of word-confidence calibration in acoustic recognition, cited by the target as ref. 89.
6. <a id="ref-6"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; deciding prior for M06 (framewise forced-alignment targets). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md)
7. <a id="ref-7"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; source of the T12 data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior; source of the T15 data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md)
9. <a id="ref-9"></a>Ahmadi, H., Santamaría-Vázquez, E., Mesin, L., Hornero, R. “Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1). Concurrent; reports expected calibration error for a covert-speech decoder. [concurrent] [wiki: doi-10.21203-rs.3.rs-9365678-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9365678-v1/article.md)
10. <a id="ref-10"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. doi:[10.48550/arXiv.2402.05457](https://doi.org/10.48550/arXiv.2402.05457). arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; closest design for M12 (temperature-scaled confidences before fusion). [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
11. <a id="ref-11"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. doi:[10.48550/arXiv.2311.03611](https://doi.org/10.48550/arXiv.2311.03611). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). Prior; deciding prior for M06 (CTC chosen over CE). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/plug-and-play-stability-for-intracortical-brain-computer-interfaces-a-one-year-demonstration-of-seam) [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)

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
- [`components/M06/intracortical-text-decoder-training-objective.csv`](../../components/M06/intracortical-text-decoder-training-objective.csv): M06 topic "intracortical-text-decoder-training-objective", every candidate paper with its decision (7345 slot-filled, 240 pattern match, usual design in 11, 4 read in full)
- [`components/M07/brain-to-text-benchmark-language-model.csv`](../../components/M07/brain-to-text-benchmark-language-model.csv): M07 topic "brain-to-text-benchmark-language-model", every candidate paper with its decision (119 slot-filled, 14 pattern match, usual design in 4, 2 read in full)
- [`components/M12/decoder-confidence-calibration-evaluation.csv`](../../components/M12/decoder-confidence-calibration-evaluation.csv): M12 topic "decoder-confidence-calibration-evaluation", every candidate paper with its decision (6960 slot-filled, 10 pattern match, usual design in 13, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
