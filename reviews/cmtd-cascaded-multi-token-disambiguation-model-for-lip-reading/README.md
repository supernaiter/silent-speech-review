# CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading

Yuting Fang, Feng Xue, Zhe Chen, Shujie Li. Research Square preprint, 2026, [doi:10.21203/rs.3.rs-10510743/v1](https://doi.org/10.21203/rs.3.rs-10510743/v1); journal version Multimedia Systems 32, 730 (2026), [doi:10.1007/s00530-026-02785-x](https://doi.org/10.1007/s00530-026-02785-x).


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video (CMLR broadcast news, GRID) | Voiced speech corpora |  | ● Standard (No participant action at training time.) |
| M02 Teacher signal | Cross-entropy on characters / words, decayed weights per head | Cross-entropy on the next token |  | ● Standard (Decayed head weights scored under M06.) |
| M03 Train / calibrate | Supervised training per corpus, Adam | Supervised training |  | ● Standard (Unchanged.) |
| M04 Use-time act | Voiced speech; video only at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Dlib mouth crops, 64x128 | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | Encoder-decoder with two cascaded future-token heads | Next-token decoder; of 12 prior CMLR decoders | 12 of 12 | ▲ Ahead (First transfer to lip reading of a language-model and speech-recognition design; parallel heads give most of the gain.) |
| M07 Runtime aids | 3-gram reranking gated on visual confidence (gap below 0.3) | No language model stated; of 12 prior CMLR decoders | 9 of 12 | ● Standard (Gate new among the 12 but never tested alone.) |
| M08 Output | Characters (CMLR), words (GRID) | Characters / words |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | None |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | Speaker condition and partition not named | Seen-speaker CMLR partition |  | ✕ Not reported (Unseen-speaker methods mixed into Table 1.) |
| M12 Evaluation | One result per system, no spread; omits four lower CMLR results | One result per system, no spread; of 12 prior CMLR decoders | 11 of 12 | ● Standard (Common omission, but it undoes the state-of-the-art claim.) |
| M13 Hardware & limits | Relative decoding speed only | Not reported |  | ● Standard (No latency or parameter count.) |

</details>

## Verdict

At first public in September 2026, CMTD's 22.79% character error rate (CER) on CMLR [[1]](#ref-1) was below the best comparable earlier results: 12.09 points above the 10.7% of Ma et al.'s video-only model trained on CMLR alone with an external-text language model [[2]](#ref-2) and 2.24 points above the same group's SIFLip (20.55%) [[3]](#ref-3)<!--calc-->; the best CMLR figure today is VALLR-Pin's 7.89% with LLM refinement [[4]](#ref-4). The future-token decoder (M06) is ahead as the first transfer to lip reading of a design from language models and speech recognition [[5]](#ref-5), [[6]](#ref-6): none of the 12 classified earlier CMLR decoders trains such heads (Appendix). The cascade adds little: parallel heads give 2.62 of its 3.41 points without reranking (Table 3)<!--calc-->. The gated 3-gram reranking (M07) is standard: no run isolates the gate. The claim of "state-of-the-art performance on CMLR" (§5) fails because Table 1 omits at least seven lower earlier results (Appendix).

## Against the field, component by component

### M06 Decoder: future-token prediction heads

**Usual approach:** all 12 classified earlier CMLR decoders train on the next token only: 8 attention decoders, such as SIFLip and MA-LipNet [[3]](#ref-3), [[7]](#ref-7), 3 hybrid CTC/attention decoders [[2]](#ref-2), [[4]](#ref-4), and one CTC recognizer on reconstructed audio (Appendix). CMTD adds two cascaded heads predicting the two tokens after the next; parallel future-token heads were already trained for language models [[5]](#ref-5) and added to speech recognizers in 2024 [[6]](#ref-6), [[8]](#ref-8).

**State of the art:** Ma et al.'s hybrid CTC/attention model (2022), 10.7% CER on CMLR video-only and 9.1% with audio-feature targets, each a ten-run mean [[2]](#ref-2); CMTD is 12.09 points behind the matched figure<!--calc-->.

The nearest earlier lip reader, SBL, trains its decoder on "the bidirectional context including both the previous and future time steps" [[9]](#ref-9) but predicts no future tokens; the [concurrent] DLLM-VSR refines ambiguous tokens by masked diffusion [[10]](#ref-10). The heads lower CER from 27.08% to 24.22% on CMLR and WER from 2.04% to 1.12% on GRID (§4.5); shown on two corpora, the transfer earns ahead. The cascade is a smaller step: in Table 3 parallel heads reach 24.46% on the main head and the cascade 23.67%, a 0.79-point edge from one run each<!--calc-->; its stable third head (25.04% against 63.08% and 82.22%) matters only for reranking.

Table 3's main-head 23.67% equals Table 2's MTP + loss row, so those rows appear to decode from the main head alone: 3.41 of the 4.29 points between baseline and full model (2.86 from the heads, 0.55 from their decayed weights) come from training<!--calc-->, as the authors' own "supplementary supervision" reading implies (§4.5).

### M07 Language model: confidence-gated n-gram reranking

**Usual approach:** 9 of the 12 classified earlier CMLR decoders state no language model at test; the other three apply one to every utterance: a neural model on CMLR and news2016zh text [[2]](#ref-2), a 6-gram model inside a speech recognizer, and LLM refinement of N-best lists [[4]](#ref-4) (Appendix). CMTD reranks candidate segments with a 3-gram model only when the visual score gap of the top two is below 0.3 (§3.6).

**State of the art:** VALLR-Pin (2025), 7.89% CER on CMLR with pinyin-guided LLM refinement of Ma et al.'s model (9.10% before) [[4]](#ref-4); CMTD is 14.90 points behind<!--calc-->.

The gate is new among the 12 (Appendix) but untested: Table 2 adds FTAI as one block (24.22% to 23.53%), with no always-rerank run, no run without the language model and no threshold sweep. Searching all paths scores 23.69%, worse than the 30-path set's 22.79% (Table 4): the path set acts as a learned prior.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video (CMLR broadcast news, GRID) | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Cross-entropy on characters / words, decayed weights per head | Cross-entropy on the next token | – | standard |
| M03 Training and adaptation | Supervised training per corpus, Adam | Supervised training | – | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced speech | – | standard |
| M05 Sensors | Dlib mouth crops, 64x128 | Mouth crops | – | standard |
| M06 Processing and decoding | Encoder-decoder with two cascaded future-token heads | Next-token decoder; of 12 prior CMLR decoders (12) | [[2]](#ref-2) 10.7% CMLR CER video-only, LM, ten runs | ahead |
| M07 Lexicon and LM | 3-gram reranking gated on visual confidence (gap below 0.3) | No language model stated; of 12 prior CMLR decoders (9) | [[4]](#ref-4) 7.89% CMLR CER with LLM refinement | standard |
| M08 Output | Characters (CMLR), words (GRID) | Characters / words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Speaker condition and partition not named | Seen-speaker CMLR partition | – | not reported |
| M12 Evaluation | One result per system, no spread; omits four lower CMLR results | One result per system, no spread; of 12 prior CMLR decoders (11) | [[2]](#ref-2) 9.1% CMLR CER, ten runs | standard |
| M13 Device and cost | Relative decoding speed only | Not reported | – | standard |

## Where the claims outrun the evidence

- "On CMLR, CMTD outperforms all compared methods" (§4.4) holds only inside Table 1. Missing from the table and the reference list: Ma et al. [[2]](#ref-2), VALLR-Pin [[4]](#ref-4), the same group's SIFLip [[3]](#ref-3), MA-LipNet [[7]](#ref-7) and JEP-KD (14.26% with a speech-recognition teacher) [[11]](#ref-11), all first public before March 2026. Leaving out Ma et al. is common (6 of 8 CMLR comparisons since, Appendix) but does not rescue the claim. On GRID, the paper's 1.00% is above SIFLip's 0.79% on seen speakers [[3]](#ref-3), also omitted.
- Path budget and head count come from sweeps whose defaults equal the reported results (22.79% in Table 4 and Table 1; 23.67% in §4.8.1 and Table 2); the threshold and α are not swept. The default is the best of six budgets on what appears, from the matching 22.79%, to be the test set; three of the six beat the [concurrent] LinProVSR's 23.34% [[12]](#ref-12). No result has a run spread.
- Neither corpus has a named partition or speaker condition (§4.1). The authors concede GRID is "slightly higher than the strongest baseline LinProVSR (0.99%)" (§4.4) and that experiments are limited to broadcast-style data (§5).

## What the field needs next

- M06: capacity-matched heads used only in training versus at decoding, on a strong decoder such as Ma et al.'s.
- M07: a gate ablation (reranking every step, no reranking, threshold sweep) with a language model whose text excludes CMLR test transcripts.

## Questions for the authors

- Which CMLR and GRID partitions and speaker conditions were used?
- On which text was the 3-gram model trained?
- Were the path budget, head count, α and threshold chosen on validation data?

## Appendix: literature search

Target first public 2026-09 (Research Square v1, 2 September 2026); prior means first public before 2026-03, [concurrent] 2026-03 to 2027-03. One population serves all three topics: lip-reading decoders that report a CMLR CER (the M12 topic table, re-dated to the target). Prior: 19 studies, 12 with source text, each classified (CSSMCM, LIBS, LipSound2, Ma et al., LipFormer, MixSpeech, cross-lingual RAVEn, JEP-KD, AudioVSR, SIFLip, VALLR-Pin, MA-LipNet) and 7 with no source text, unclassified (CTCH, CALLip, CT-MIR-Net, LCSNet, GUSLip, WPELip, D2M2Lip). [concurrent]: LinProVSR, the cascade-free model [[13]](#ref-13) (20.38%), LoopVSR (repairs Ma et al.'s pipeline, no new recognizer).

- M06, cmlr-lipreading-decoder-future-token-prediction (new topic). Inclusion rule: the CMLR population above, each classified decoder labelled by its output scheme and by whether it trains heads predicting tokens beyond the next one; a keyword search of every study for multi-token or future-token prediction, with a near-synonym check. Counts: slot-filled 7,345; pattern match 20 unique studies. Prior designs (confirmed, 12 classified): attention decoder, one token per step, 8; hybrid CTC/attention 3; CTC recognizer on reconstructed audio 1; future-token heads 0. Keyword matches for multi-token, future token, blockwise parallel decoding and Medusa heads in the main text of every study: the target plus 17 records, none with a future-token head (causal masking, multi-token words in brain-language studies). Near-synonym check (non-autoregressive, parallel or speculative decoding, future context, right-to-left or bidirectional decoding, mask-predict): 242 records, the lip-reading and audio-visual ones read at the matching passage; none trains future-token heads; [concurrent] DLLM-VSR [[10]](#ref-10) decodes by masked diffusion; SBL [[9]](#ref-9) trains on future target context without future-token heads. The absence holds for lip readers only: future-token heads were published for language models [[5]](#ref-5) and speech recognizers [[6]](#ref-6), [[8]](#ref-8) in 2024. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4). Known-item recall 1.0 (5 of 5 seeds).
- M07, cmlr-lipreading-use-time-language-model (new topic). Inclusion rule: the same population, each classified decoder labelled by the language information used at test (none stated, n-gram, neural language model, LLM) and by whether that use is gated on visual confidence. Counts: slot-filled 119; pattern match 20 unique studies. Prior designs (confirmed, 12 classified): none stated 9; neural language model 1; n-gram 1; LLM N-best refinement 1; gated on visual confidence 0. Read in full: [[2]](#ref-2), [[4]](#ref-4).
- M12, cmlr-lipreading-comparison-coverage (topic table, appended; re-dated to 2026-09). Inclusion rule: the topic-table rule (lip-reading decoders reporting a CMLR CER, labelled by run spread, unseen-speaker test and whether the comparison lists Ma et al.), with VALLR-Pin and MA-LipNet moved to prior and WPELip and D2M2Lip added as unclassified. Counts: slot-filled 6,960; pattern match 20 unique studies. Run spread 1 of 12 classified; after Ma et al. (2022-02), 2 of 8 classified comparisons list it (JEP-KD, VALLR-Pin). Earlier CMLR results below the target's 22.79%: Ma et al. 9.1 and 10.7, VALLR-Pin 7.89, SIFLip 20.55, MA-LipNet 21.49, JEP-KD 14.26 and 19.92 (external speech-recognition teacher) [[11]](#ref-11), CT-MIR-Net 21.45 as reported by JEP-KD, and CTCH 22.0 as reported by Ma et al.: seven systems, none in the target's Table 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fang, Y., Xue, F., Chen, Z., Li, S. “CMTD: Cascaded Multi-Token Disambiguation Model for Lip Reading.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10510743/v1](https://doi.org/10.21203/rs.3.rs-10510743/v1). Target. Research Square v1 (posted 2 September 2026); journal version Multimedia Systems 32(12), 730 (2026), doi:10.1007/s00530-026-02785-x. [wiki: doi-10.21203-rs.3.rs-10510743-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10510743-v1/article.md) [wiki: doi-10.21203-rs.3.rs-10510743.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10510743.v1/article.md) [wiki: doi-10.21203-rs.3.rs-10510743v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10510743v1/article.md) [wiki: rs-10510743-cmtd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10510743-cmtd/article.md) [wiki: rsquare-10510743-cmtd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rsquare-10510743-cmtd/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2506.07572](https://doi.org/10.48550/arXiv.2506.07572). arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>Sun, C., Xie, D., Xie, W., Qin, B., Yang, H. “VALLR-Pin: Uncertainty-Factorized Visual Speech Recognition for Mandarin with Pinyin Guidance.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.20032](https://doi.org/10.48550/arXiv.2512.20032). arXiv:[2512.20032](https://arxiv.org/abs/2512.20032). CMLR result added in v2 (29 December 2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-pin-uncertainty-factorized-visual-speech-recognition-for-mandarin-with-pinyin-guidance) [wiki: arxiv-2512-20032-vallrpin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512-20032-vallrpin/article.md) [wiki: arxiv-2512.20032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.20032/article.md)
5. <a id="ref-5"></a>Gloeckle, F., Idrissi, B. Y., Rozière, B., Lopez-Paz, D., Synnaeve, G. “Better & Faster Large Language Models via Multi-token Prediction.” *Proceedings of the 41st International Conference on Machine Learning*, 2024. doi:[10.48550/arXiv.2404.19737](https://doi.org/10.48550/arXiv.2404.19737). arXiv:[2404.19737](https://arxiv.org/abs/2404.19737).
6. <a id="ref-6"></a>Segal-Feldman, Y., Shamsian, A., Navon, A., Hetz, G., Keshet, J. “Whisper in Medusa's Ear: Multi-head Efficient Decoding for Transformer-based ASR.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2409.15869](https://doi.org/10.48550/arXiv.2409.15869). arXiv:[2409.15869](https://arxiv.org/abs/2409.15869).
7. <a id="ref-7"></a>Rossi, M. “MA-LipNet: Multi-Dimensional Attention Networks for Robust Lipreading.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2601.20881](https://doi.org/10.48550/arXiv.2601.20881). arXiv:[2601.20881](https://arxiv.org/abs/2601.20881). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ma-lipnet-multi-dimensional-attention-networks-for-robust-lipreading) [wiki: arxiv-2601.20881](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20881/article.md) [wiki: arxiv-2601-20881-malipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601-20881-malipnet/article.md) [wiki: arxiv-2601.20881-malipnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20881-malipnet/article.md)
8. <a id="ref-8"></a>Raj, D., Keren, G., Jia, J., Mahadeokar, J., Kalinli, O. “Faster Speech-LLaMA Inference with Multi-token Prediction.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2409.08148](https://doi.org/10.48550/arXiv.2409.08148). arXiv:[2409.08148](https://arxiv.org/abs/2409.08148).
9. <a id="ref-9"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2005.03846](https://doi.org/10.48550/arXiv.2005.03846). arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
10. <a id="ref-10"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456). arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). [concurrent] [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
11. <a id="ref-11"></a>Sun, C., Yang, H., Qin, B. “JEP-KD: Joint-Embedding Predictive Architecture Based Knowledge Distillation for Visual Speech Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.18843](https://doi.org/10.48550/arXiv.2403.18843). arXiv:[2403.18843](https://arxiv.org/abs/2403.18843). [wiki: arxiv-2403.18843](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.18843/article.md)
12. <a id="ref-12"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
13. <a id="ref-13"></a>Yang, L., He, Y., Wu, F., Wang, S. “Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.21808](https://doi.org/10.48550/arXiv.2603.21808). arXiv:[2603.21808](https://arxiv.org/abs/2603.21808). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment) [wiki: arxiv-2603.21808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.21808/article.md) [wiki: arxiv-2603-21808-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-21808-mandarin/article.md)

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
- [`components/M06/cmlr-lipreading-decoder-future-token-prediction.csv`](../../components/M06/cmlr-lipreading-decoder-future-token-prediction.csv): M06 topic "cmlr-lipreading-decoder-future-token-prediction", every candidate paper with its decision (7345 slot-filled, 20 pattern match, usual design in 12, 4 read in full)
- [`components/M07/cmlr-lipreading-use-time-language-model.csv`](../../components/M07/cmlr-lipreading-use-time-language-model.csv): M07 topic "cmlr-lipreading-use-time-language-model", every candidate paper with its decision (119 slot-filled, 20 pattern match, usual design in 9, 3 read in full)
- [`components/M12/cmlr-lipreading-comparison-coverage.csv`](../../components/M12/cmlr-lipreading-comparison-coverage.csv): M12 topic "cmlr-lipreading-comparison-coverage", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
