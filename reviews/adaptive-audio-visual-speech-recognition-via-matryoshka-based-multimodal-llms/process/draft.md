# Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs

Umberto Cappellazzo, Minsu Kim, Stavros Petridis. IEEE ASRU, 2025. [doi:10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763) [arXiv:2503.06362](https://arxiv.org/abs/2503.06362)

## Verdict

The paper [[1]](#ref-1) changes two components. In M06 one LLM-based AVSR model serves four token-rate pairs chosen at inference; none of 427 prior VSR/AVSR studies does this (pattern match, Appendix), so M06 is ahead for speech, though the design comes from Matryoshka vision-language models [[2]](#ref-2), [[3]](#ref-3), as the authors state. M03, a loss over all scales with three LoRA layouts, is standard: no layout wins everywhere, as the authors concede. The single-model claim rests on SS; MS, used for the cost analysis, trails the per-rate baseline at every LRS2 rate pair (Table I). Training passes are unmatched and no spread is reported; the LRS2 sentences contradict Tables I and II.

## Against the field, component by component

### M06 Processing: one model for several token rates

**Usual approach:** one trained model per token rate; none of 427 prior VSR/AVSR studies names a Matryoshka or elastic multi-rate design (pattern match, Appendix). Prior LLM decoders use one rate: deduplication in VSP-LLM [[4]](#ref-4) (about 50%, Sec. 1) and K-fold stacking in the same group's Llama-AVSR [[5]](#ref-5) (2024-09, the target's baseline, counted as a prior), K fixed per model (Sec. II–III). MMS-LLaMA [[6]](#ref-6) [concurrent], like Llama-AVSR, needs "retraining for each specific token rate" [[7]](#ref-7) (Sec. 2.3).

**State of the art:** MoME [[7]](#ref-7) [later] (2025, same group), one model on the same rates, encoders and LLM, reaches 1.8/1.7/2.9/2.9% LRS3 WER against Llama-MTSK SS's 2.3/2.2/3.3/3.6% (Table 1): 0.7 points, 19% relative, lower at (16,5) (inference).

In the whole wiki, Matryoshka or elastic inference appears only in the target, Llama-SMoP [[8]](#ref-8) [concurrent], which cites it, and work from 2025-10 on (Appendix). SS matches or beats the per-rate model in 13 of 16 cells, two datasets and two backbones (Tables I and IV) (inference). MS does not: 4.8/5.9/6.4/8.9% against 4.1/4.5/5.3/8.1% on LRS2 (Table I), and MoME finds it worse at every SNR (Table 2). Verdict: ahead for speech recognition; the authors' stated difference from [[2]](#ref-2), [[3]](#ref-3) is LoRA in place of full fine-tuning (Sec. I).

### M03 Training: one loss over all scales, three LoRA layouts

**Usual approach:** of 427 prior VSR/AVSR studies, 209 name end-to-end or full fine-tuning and 4 name LoRA (pattern match, upper bounds, Appendix); the target keeps the frozen-encoder LoRA recipe of VSP-LLM [[4]](#ref-4) and Llama-AVSR [[5]](#ref-5). No prior study averages a loss over token scales or uses scale-specific LoRA (0 and 0, Appendix).

**State of the art:** MoME [[7]](#ref-7) [later] (2025) replaces LoRA with sparse Matryoshka experts on the same backbone and is lower at every rate pair, 4.3% against SS's 6.4% on LRS2 at (16,5) (Table 1).

Best layout: SS on LRS2 in Table I, MS on LRS2 in Table II (2.1% against 2.4%), MSS on LRS3 at (16,2) and (16,5) in Table I. The authors say so ("no single approach is superior across all configurations", Sec. III-C), and name two LoRA targets (Sec. II-C, III-A). Verdict: standard.

### M12 Evaluation: no spread, LRS2 sentences against the tables

**Usual approach:** at least 153 of 195 prior AVSR studies give WER without seeds or intervals (pattern match, Appendix); so does the target.

**State of the art:** USR 2.0 [[9]](#ref-9) [later] (2026) reports mean and standard deviation over three random seeds (App. Table 13).

"SS outperforms all other approaches across all rates" on LRS2 (Sec. III-B), but at (4,5) the per-rate model has 4.5% and SS 4.7% (Table I). "All competing methods utilize at least 1982 hours", but Table II lists CM-seq2seq at 380 and Efficient Conformer at 818 LRS2 hours; the authors concede the LRS2 gap (Sec. III-B). The LRS3 "SOTA" 0.9% (SS, 433 h) ties the per-rate row and leads auto-avsr (1.0%) and USR (1.1%) by tenths without spread (Table II); Llama-AVSR reported 0.77% at 1,756 h [[5]](#ref-5) (Table I). Verdict: standard.

### M13 Cost: token counts from an assumed input

**Usual approach:** FLOPs are named in 14 and latency in 64 of 427 prior VSR/AVSR studies (pattern match, upper bounds, Appendix); the target gives TFLOPs (Fig. 5).

**State of the art:** MoME [[7]](#ref-7) [later] (2025) times a 23-s input on an L40 GPU: 12.75 s at 1,673 tokens, 6.74 s at 184 (Table 5).

The 8.6× is an assumed 757-token input (500 audio, 250 video, 7 prompt tokens) over 88 tokens (Sec. III-C); whether TFLOPs include the frozen encoders, which are not shortened, is unstated. MoME's time falls to 0.53 of the uncompressed time for a 9.1-fold token cut (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt | Text labels | – | standard |
| M03 Training and adaptation | Loss over all scales; MS, SS or MSS LoRA; frozen encoders and LLM | End-to-end or full fine-tuning (pattern match 209) | [[7]](#ref-7) experts, lower at every rate pair [later] | standard |
| M04 Use-time action | Voiced; babble in training | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | One LLM for four token-rate pairs | One model per token rate (pattern match 427) | [[7]](#ref-7) 2.9% against 3.6% at (16,5), same backbone [later] | ahead |
| M07 Lexicon and LM | No external LM | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test; partition unnamed | Public split | – | standard |
| M12 Evaluation | No spread; LRS2 text contradicts tables | No spread reported (pattern match 153) | [[9]](#ref-9) three seeds [later] | standard |
| M13 Device and cost | TFLOPs from an assumed input; no latency | FLOPs rarely reported | [[7]](#ref-7) measured latency, L40 GPU [later] | standard |

## Where the claims outrun the evidence

- Table III's baseline is an uncompressed model pooled at inference [[1]](#ref-1); its 160.0% at rate 10 against MS's 3.0% shows that untrained pooling fails, not that joint training beats per-rate training.
- Each example is trained at every scale [[1]](#ref-1), each baseline at one for the same 10 epochs; the (16,5) gains may come from the extra passes (inference).
- Tables I and IV name no compression operator; Fig. 7 has (16,4) for (16,5) [[1]](#ref-1).

## What the field needs next

- M06: elastic inference at untrained rates, against per-rate models with matched training compute.
- M03: seeds for MS, SS and MSS.
- M13: measured latency and memory per rate pair, encoders and LLM separated.
- M12: LRS2 at matched labelled hours.

## Questions for the authors

- Which compression operator produced Tables I and IV, and which LoRA projections were adapted?
- Which test partitions, normalization and seeds were used?
- Do Fig. 5 TFLOPs include the encoders?
- How many training steps did Llama-MTSK and each Llama-AVSR model take?

## Appendix: literature search

- Setting, the same for every topic: sentence-level VSR and AVSR with text output, LRS2 and LRS3 the shared benchmarks. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09; month from the arXiv id, else year (2024 and 2025 without a month: date unresolved). The same group's Llama-AVSR (2024-09), the target's baseline, counts as a prior. Counts are full-text pattern matches, related-work mentions included (upper bounds); versions count once; the target is excluded.
- M06, llm-avsr-token-rate-elasticity. Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the full text sets the token-sequence length given to the decoder (LLM decoder, compression rate on tokens or frames, one model serving several token rates: Matryoshka or elastic inference, LoRA and scale-specific LoRA, FLOPs and latency); vision-language Matryoshka models [[2]](#ref-2), [[3]](#ref-3) are outside the population and named by citation. Ledger counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match (739 without the target; prior 427, [concurrent] 60, [later] 105, date unresolved 147). Prior: Matryoshka 0, elastic multi-rate 0, compression rate 2 hits (0 designs), LLM decoder 8 hits (2 systems), LoRA 4, FLOPs 14, latency 64. [Concurrent]: Matryoshka 1 (Llama-SMoP), elastic multi-rate 0, compression rate 2 (Llama-AVSR; Llama-SMoP at one rate). [Later]: Matryoshka 9, elastic multi-rate 2. Read: [[5]](#ref-5), [[4]](#ref-4) (prior), [[6]](#ref-6) ([concurrent]), [[7]](#ref-7) (state of the art). Known-item recall 1.0.
- M03, frozen-encoder-parameter-efficient-training-vsr (published table, appended). Inclusion rule: the published rule (training regime named in the full text of the same VSR/AVSR population), dated against 2025-03, plus a loss averaged over token scales and scale-specific LoRA; modality- or task-specific adapters do not count as scale-specific. Ledger counts: 1,526 unique studies slot-filled for M03; 740 unique studies pattern match. Prior (427): end-to-end or full fine-tuning 209, frozen encoder 20, adapters or prompt tuning 17, LoRA 4, multi-scale loss 0, scale-specific LoRA 0. Read: [[5]](#ref-5) (prior), [[7]](#ref-7) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the published rule (AVSR studies classified by additive-noise, babble and run-variability protocol named in the full text). Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique studies pattern match (348 without the target; prior 195, [concurrent] 33, [later] 61, date unresolved 59). Prior: run variability 42 (upper bound), LRS3 61, LRS2 58, babble or NOISEX 71, LRS3 with a variability hit 12. Read: [[9]](#ref-9) (state of the art), [[7]](#ref-7) (Table 2). Known-item recall 1.0.
- M13: FLOPs and latency counts come from the M06 population above; state of the art read: [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms.bib](adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). First public as arXiv:2503.06362 (2025-03); text read: v2 (6 Aug 2025). [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
2. <a id="ref-2"></a>Cai, M., Yang, J., Gao, J., Lee, Y. J. “Matryoshka Multimodal Models.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2405.17430](https://arxiv.org/abs/2405.17430). Prior; vision-language; named by citation (target reference list).
3. <a id="ref-3"></a>Hu, W., Dou, Z., Li, L. H., Kamath, A., Peng, N., Chang, K. “Matryoshka Query Transformer for Large Vision-Language Models.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2405.19315](https://arxiv.org/abs/2405.19315). Prior; vision-language; named by citation (target reference list).
4. <a id="ref-4"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; deciding prior for M06. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Same group's earlier paper (2024-09, inside the window) and the target's baseline; counted as a prior; deciding prior for M06. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.52202/085713-1336](https://doi.org/10.52202/085713-1336). arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). Same group; state of the art for one model serving several token rates. [later] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
8. <a id="ref-8"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Same group. [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
