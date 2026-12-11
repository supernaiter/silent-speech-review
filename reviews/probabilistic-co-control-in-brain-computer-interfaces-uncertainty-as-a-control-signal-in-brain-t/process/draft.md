# Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding

Jingya Huang, Sowmya Manojna Narasimha, Aashish N. Patel, Ram Dyuthi Sristi, Gal Mishne, Vikash Gilja. bioRxiv preprint, 2026. [doi:10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749)

## Verdict

The paper is the first to measure whether brain-to-text decoder confidences match their errors: none of the 13 earlier intracortical sentence decoders with source text reports a calibration measure (Appendix), its CTC decoders show word-level calibration errors of 0.258 (T12) and 0.155 (T15) [[1]](#ref-1), still the only such figures for these recordings; its decoders are not scored on the benchmark holdout, where the best earlier word error rate was 5.8% [[2]](#ref-2) and the best [concurrent] one is 5.01% [[3]](#ref-3). The evaluation (M12) is ahead by design: calibration error and resolution at frame and word level, with confidence-only interventions, have no earlier counterpart in any signal (Appendix). The training change (M06) is standard, a return to the framewise forced-alignment targets of the 2021 handwriting decoder [[4]](#ref-4), and it raises phoneme error from 0.212 to 0.232 and doubles frame calibration error<!--calc-->, against the abstract's "without degrading decoding accuracy". The language-model claim (M07) is behind: it is tested only with n-gram search, while 4 of 6 earlier benchmark decoders add a large language model (Appendix).

## Against the field, component by component

### M12 Evaluation: calibration of decoder confidence

**Usual approach:** all 13 earlier intracortical sentence decoders with source text report error rates only (Appendix), e.g. [[5]](#ref-5), [[6]](#ref-6).

**State of the art:** no earlier speech or language decoder in any signal measures confidence calibration (Appendix); in 2026 only [concurrent] EEG-based decoders also report it [[7]](#ref-7). The closest prior [[8]](#ref-8) temperature-scales language-model confidences before fusing them with recognizer scores, warning that "over-confidence can seriously hurt the ensemble performance" (Sec. 3.2), but does not measure the signal decoder.

Ahead by design, with the diagnosis repeated on both participants: on T15, wrong frames carry mean confidence 0.817 against 0.970 for correct ones (Sec. 3.1). The oracle, however, is not a calibration bound. It sharpens frames the ground truth marks correct and flattens those it marks wrong (Sec. 2.8), telling the search where the errors are. Its gain of up to 0.079 word error on T12 over one-hot confidences (Sec. 3.2) is a ceiling on error localisation, not on calibration. The authors concede it is "not a realizable algorithm" (Sec. 2.8) yet call it an upper bound "achievable via post-hoc calibration".

### M06 Processing: training objective

**Usual approach:** 11 of 13 classified earlier intracortical sentence decoders train with CTC (Appendix); the paper adds cross-entropy training on a CTC forced alignment and fuses both.

**State of the art:** 5.01% holdout word error (2026) from a CTC encoder with language-model merging of seed candidates [[3]](#ref-3) ([concurrent]); the paper reports no holdout score.

Standard. The handwriting decoder of [[4]](#ref-4) already trained on framewise targets from a forced-alignment model (Extended Data Fig. 1), and the same group moved to CTC because it matched "a CE-trained" model without timing labels [[9]](#ref-9) (Sec. 3.1). Cross-entropy raises phoneme error from 0.212 to 0.232, a 9% relative loss beyond the reported spreads of 0.009 and 0.002<!--calc-->, and frame calibration error from 0.025 to 0.051 through under-confidence (Sec. 3.3); only resolution (0.022 vs 0.017) improves. The fusion gains 0.006 to 0.011 word error over the best CTC seed chosen on validation, with no spread and no temperature-scaled CTC baseline.

### M07 Use-time language model

**Usual approach:** a large language model acts at use time in 4 of 6 earlier holdout-scored decoders (Appendix); the benchmark baseline adds "a large language model" rescoring stage [[2]](#ref-2) (Sec. 1). The paper stops at n-gram search (Sec. 2.6).

**State of the art:** 5.01% holdout word error (2026) with language-model merging [[3]](#ref-3) ([concurrent]).

Behind against the best comparable work [[2]](#ref-2); four earlier studies meet the condition. The claim of integration "with independently trained language models" (Abstract) rests on n-gram word-error reductions of 0.222 against 0.184 (Sec. 3.3), a stage that rescoring later overrides.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Attempted speech of prompted sentences (released data) | Attempted speech of cued sentences | – | standard |
| M02 Training-only supervision | Prompt-derived phoneme sequences | Prompt-derived phoneme labels | – | standard |
| M03 Training and adaptation | Days pooled; best CTC model chosen on validation | Days pooled with day-specific input layers | – | standard |
| M04 Use-time action | Offline reanalysis | Online or offline sentence decoding | – | standard |
| M05 Sensors | Released T12 (128-ch) and T15 (256-ch) Utah-array features | Utah arrays in speech motor cortex | – | standard |
| M06 Processing and decoding | CTC alignment, then framewise cross-entropy; CTC and CE fused | CTC over unaligned labels; of 13 classified (11) | 5.01% WER, B2T '24 holdout [[3]](#ref-3) (2026) | standard |
| M07 Lexicon and LM | Lexicon WFST with n-gram model only | LLM stage at use time; of 6 (4) | 5.01% WER with LLM merging [[3]](#ref-3) (2026) | behind |
| M08 Output | Top-K word sequences with scores | Top hypothesis text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | Error flagging proposed, not run | None offline | – | not applicable |
| M11 Reference construction | Forced alignment of the prompt as frame reference | Prompt text as reference | – | standard |
| M12 Evaluation | Frame and word calibration error and resolution; oracle interventions | Error rates only, no calibration; of 13 (13) | – | ahead |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Significantly more reliable" (Abstract): no statistical test is reported, and calibration error worsens with cross-entropy (Sec. 3.3).
- Frame correctness is scored against a forced alignment (Sec. 2.7), and the cross-entropy decoder trains on one; if it is the same alignment, that decoder is scored on its own targets.

## What the field needs next

- M12: report word-level calibration error next to holdout word error.
- M06: compare CTC, temperature-scaled CTC, cross-entropy and fusion on the holdout over at least five seeds.
- M07: repeat the integration analysis with LLM rescoring and seed-candidate merging.
- M10: test word-confidence error flagging online (proposed in Fig. 1).

## Questions for the authors

- Which participant, split and how many initializations underlie Fig. 5?
- Is the frame reference alignment the one used to train the cross-entropy decoder?
- What are the holdout word error rates with the benchmark's language-model rescoring?
- Which network, n-gram order and language-model weight were used?

## Appendix: literature search

Topic M06, intracortical-text-decoder-training-objective. Inclusion rule: sentence or free-text decoders driven by intracortical microelectrode recordings (attempted speech, handwriting, inner speech), online or offline; isolated-word or phoneme classifiers, voice synthesis, ECoG, sEEG, non-invasive recordings and reviews excluded; versions merged; design = the training objective, classified at the passage that names the loss. Candidates: 240 unique studies by index match (pattern match tier; slot filled in 7,345 unique studies). Included: 14 prior unique studies (first public before 2025-10) plus later and [concurrent] decoders that are not classified. Prior designs, 13 classified: CTC 11; framewise forced-alignment targets with cross-entropy 1 [[4]](#ref-4); objective not stated in the main text 1 [[6]](#ref-6); 1 study without source text. Usual design: CTC, 11 of 13 (confirmed). Read at the matching passage: [[4]](#ref-4), [[9]](#ref-9), [[2]](#ref-2); state of the art [[3]](#ref-3). Known-item recall: 1.0 (4 of 4).

Topic M12, decoder-confidence-calibration-evaluation. Inclusion rule: speech, language or text decoders from any signal in the collection that measure how well output confidence matches accuracy (calibration error, reliability diagram, Brier decomposition, confidence-accuracy curve, calibrated prediction-set coverage); confidence thresholds, temperature scaling or label smoothing without a calibration measure, statistical uncertainty of results, reviews and equipment calibration excluded. Candidates: 53 records (10 unique studies by index match, pattern match tier; 40 records from main-text keyword matches, all read at the matching passage; 2 records of the same group; a second keyword pass over every source text added none). Included: 4 unique studies; prior (before 2025-10) 0; [concurrent] 3 [[7]](#ref-7); the target. Usual design among the 14 prior intracortical sentence decoders of topic M06: error rates only, 13 of 13 with source text (confirmed). Closest prior read: [[8]](#ref-8). The same group's earlier word-level error analysis (Interspeech 2025) has no calibration measure. Known-item recall: 1.0 (3 of 3).

Topic M07, brain-to-text-benchmark-language-model (topic table, appended). Inclusion rule: sentence decoders from intracortical recordings scored on the Brain-to-Text '24 or '25 holdouts; window moved to the target (prior before 2025-10), adding one study (n-gram search, language-model stage not stated). Prior: 6 unique studies; LLM rescoring or merging 3, end-to-end LLM decoder 1, n-gram only or not stated 2 (confirmed). Read: [[2]](#ref-2); state of the art [[3]](#ref-3). Known-item recall: 0.86 (6 of 7) in the topic table; 1.0 (6 of 6) for the prior population of this review.

## References

Numbered by first citation. BibTeX in the same order and keys: [probabilistic-co-control-in-brain-computer-interfaces-uncertainty-as-a-control-signal-in-brain-t.bib](probabilistic-co-control-in-brain-computer-interfaces-uncertainty-as-a-control-signal-in-brain-t.bib).

1. <a id="ref-1"></a>Huang, J., Narasimha, S. M., Patel, A. N., Sristi, R. D., Mishne, G., Gilja, V. “Probabilistic Co-Control in Brain-Computer Interfaces: Uncertainty as a Control Signal in Brain-to-Text Decoding.” *bioRxiv*, 2026. doi:[10.64898/2026.04.02.715749](https://doi.org/10.64898/2026.04.02.715749). Target. bioRxiv v1, posted 6 Apr 2026. [wiki: doi-10.64898-2026.04.02.715749-cocontrol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64898-2026.04.02.715749-cocontrol/article.md)
2. <a id="ref-2"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons Learned.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.17227](https://doi.org/10.48550/arXiv.2412.17227). arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). Prior; best earlier holdout WER and the use-time LLM stage (Sec. 1). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
3. <a id="ref-3"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An Accurate and Memory-Efficient CTC Decoder for Speech Neuroprostheses.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.14002](https://doi.org/10.48550/arXiv.2603.14002). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). Concurrent; best holdout WER (Sec. 4.3). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightbeam-an-accurate-and-memory-efficient-ctc-decoder-for-speech-neuroprostheses) [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
4. <a id="ref-4"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; deciding prior for M06 (framewise forced-alignment targets). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Prior; source of the T12 data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
6. <a id="ref-6"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). Prior; source of the T15 data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: pmc-11328962-rapidcal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11328962-rapidcal/article.md) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md) [wiki: doi-10.1056-NEJMoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-NEJMoa2314132/article.md)
7. <a id="ref-7"></a>Ahmadi, H., Santamaría-Vázquez, E., Mesin, L., Hornero, R. “Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1). Concurrent; reports expected calibration error for a covert-speech decoder. [concurrent] [wiki: doi-10.21203-rs.3.rs-9365678-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9365678-v1/article.md)
8. <a id="ref-8"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. doi:[10.48550/arXiv.2402.05457](https://doi.org/10.48550/arXiv.2402.05457). arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior; closest design for M12 (temperature-scaled confidences before fusion). [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
9. <a id="ref-9"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2023. doi:[10.48550/arXiv.2311.03611](https://doi.org/10.48550/arXiv.2311.03611). arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). Prior; deciding prior for M06 (CTC chosen over CE). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/plug-and-play-stability-for-intracortical-brain-computer-interfaces-a-one-year-demonstration-of-seam) [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md)
