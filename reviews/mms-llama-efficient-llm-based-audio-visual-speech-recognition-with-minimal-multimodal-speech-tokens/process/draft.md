# MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens

Jeong Hun Yeo, Hyeongseop Rha, Se Jin Park, Yong Man Ro. Findings of ACL 2025. [doi:10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065) [arXiv:2503.11315](https://arxiv.org/abs/2503.11315)

## Verdict

The paper [[1]](#ref-1) changes one component, M06: it shortens the audio-visual token stream an LLM decodes, by frame-wise fusion and a Q-Former whose query count scales with duration and predicted speaking rate. The compression is real against a same-LLM baseline (Table 2) but standard against the field: duration-scaled Q-Former tokens come from SALMONN [[2]](#ref-2), which the authors credit (Sec. 3.2), and token shortening for an LLM lip reader from the same group's VSP-LLM [[3]](#ref-3). The new part, a token count conditioned on speaking rate, appears in none of 427 prior VSR/AVSR studies (pattern match, Appendix), but its 0.05-point gain is not separated from simply adding tokens. The "state of the art" claims rest on 0.72% against 0.76% and 0.77% (Table 1) with no spread reported, and the noisy comparison pairs Whisper-Flamingo cells from two models and another babble file.

## Against the field, component by component

### M06 Processing: speech-token compression before an LLM decoder

**Usual approach:** Before 2024-09, 2 of 427 VSR/AVSR studies decode with an LLM after reading (pattern match, Appendix): VSP-LLM [[3]](#ref-3) and SynesLM [[4]](#ref-4). VSP-LLM shortens the sequence by deduplicating visual speech units (about 50%, Sec. 1); no prior study in the population uses a Q-Former (Appendix).

**State of the art:** DoubleHelix [[5]](#ref-5) [later] (2026), with identical encoders and LLaMA-3.2-3B, reports 0.68% LRS3 clean WER at 1,759 hours against 0.72% here, "a 5.6% relative improvement" (Sec. 4.2), and 0.83% against 0.9% at 433 hours; it does not report a token rate.

The efficiency gain is mostly the fusion, not the Q-Former. On the 433-hour ablation (Table 2), early fusion halves tokens (25 to 12.5 per second) and cuts FLOPs from 2.24T to 1.81T; the Q-Former and predictor then cut tokens a further 72% (12.5 to 3.538 per second) but FLOPs only 20% (1.81T to 1.44T) (inference). Even 0.826 tokens per second costs 1.35T, so most remaining compute lies outside the LLM's audio-visual tokens (inference). The 86% token reduction (Sec. 1) is against Llama-AVSR [[6]](#ref-6) [concurrent], which stacks K = 4 audio and K = 2 video frames (Sec. III-A). FLOPs, named in 14 of 427 prior studies (pattern match, Appendix), are given without the modules or input length they cover, and no latency is reported (Sec. 5.2).

Window-level Q-Formers already gave audio LLMs duration-proportional query counts [[2]](#ref-2) (prior, named by citation; Sec. 3.2). The rate-conditioned allocation has no counterpart among 427 prior or 60 [concurrent] VSR/AVSR studies (pattern match, Appendix). Its evidence is thin: at query frequency 3 it adds 0.7 tokens per second and moves WER from 0.95% to 0.90% (Table 2), while frequency 4 without the predictor gives 0.91% clean (Table 5); no token-matched comparison is reported. MoME [[7]](#ref-7) [later] adds that the model must be retrained for each token rate (Sec. 2). Verdict: standard.

### M12 Evaluation: unrepeated SOTA claims and mismatched noisy rows

**Usual approach:** Of 195 prior AVSR studies, at least 153 report no seeds, repeated runs or intervals, and on LRS3 at least 49 of 61 (pattern match, Appendix). MMS-LLaMA reports one WER per cell.

**State of the art:** USR 2.0 [[8]](#ref-8) [later] (2026) reports LRS3 low-resource AVSR WER as mean and standard deviation over three seeds (2.9 ± 0.1%, App. Table 13).

At 1,759 hours, 0.72% leads Whisper-Flamingo's 0.76% and Llama-AVSR's 0.77% (Table 1) by 5 to 7% relative (inference). Its own repeats suggest noise of that size (inference): Table 4 (frequency 5, no predictor, 433 hours; Sec. 5.2.3) gives 0.90% clean and 2.40% noisy, Table 5's frequency-5 row 0.92% clean and 2.91% at 0 dB. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; Whisper pseudo-labels (VoxCeleb2); speech-rate targets | Text labels | – | standard |
| M03 Training and adaptation | Frozen encoders; QLoRA on LLaMA 3.2 3B | Frozen encoder with LoRA LLM | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Frame-wise AV fusion; rate-scaled Q-Former; 3.5 tokens/s | LLM decoder with fixed-rate or deduplicated tokens; of 427 prior (pattern match 2) | [[5]](#ref-5) 0.68%, same encoders and LLM, 1,759 h [later] | standard |
| M07 Lexicon and LM | No external LM | Neural LM or LLM rescoring | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test; size not written | Public split | – | standard |
| M12 Evaluation | No spread reported; copied rows | No spread reported; of 195 prior AVSR (pattern match 153) | [[8]](#ref-8) mean ± SD over three seeds [later] | standard |
| M13 Device and cost | FLOPs and GPU memory; no latency | FLOPs rarely reported | – | standard |

## Where the claims outrun the evidence

- Table 1 pairs Whisper-Flamingo's 5.6% noisy with 0.76% clean at 1,759 hours; in its source [[9]](#ref-9) (Table 3) 5.6% is the noise-trained beam-15 model (2.0% clean) and 0.76% the clean-trained beam-1 model (14.9% noisy). Its babble comes from 30 LRS3 speakers (Sec. 3.3), not NOISEX, and its authors warn that "Noisy WER from methods using different noise datasets are not directly comparable" (Table 3 caption).
- "Our model also achieves state-of-the-art performance, with a WER of 1.9%" (Sec. 5.1) ties the 100K-hour LP Conformer row (1.9%, Table 1); the training babble is NOISEX (Sec. 4.2.1), as is Llama-AVSR's test noise (Sec. III-C).
- Sec. 5.1 assigns 0.77% to Whisper-Flamingo and 0.76% to Llama-AVSR; Table 1 has the reverse.
- The 433-hour Table 1 row (2.4% noisy, 0.9% clean) repeats the values of the frequency-5, no-predictor configuration (Tables 3–4: 2.40%, 0.90%); the paper does not say whether it is that model or the 3.5-token model of Table 2.
- The authors concede that visual-only accuracy trails VSP-LLM, 28.7% against 26.7% (Table 7, Sec. 5.3.2), and that the framework is limited to AVSR (Sec. 7).

## What the field needs next

- M06: rate-conditioned against fixed-frequency queries at matched token counts, by speaking-rate group.
- M06 and M13: latency and FLOPs split by encoder, Q-Former and LLM at one input length.
- M12: several seeds for the 0.72% model and its comparators, and noisy rows re-run with one babble file.

## Questions for the authors

- Which Whisper size is used, and do training and test babble share a noise file?
- Which configuration produced the 433-hour Table 1 row?
- Which data chose query frequency and checkpoints?
- How many LRS3 test utterances are scored, and how is text normalized?
- Is Table 2's WER clean or noisy (Sec. 5.2.1)?

## Appendix: literature search

- Setting, the same for every topic: sentence-level VSR and AVSR with text output, LRS3 the shared benchmark. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09; month from the arXiv id, else year (2024 and 2025 without a month: date unresolved). Counts are full-text pattern matches, related-work mentions included, unless marked read; versions count once; the target is excluded.
- M06, generative-text-decoder-vsr (published table, appended). Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the text shortens the speech-token sequence given to the decoder (LLM decoder, Q-Former, token-length reduction, duration-scaled queries, rate-conditioned token count, unit deduplication; FLOPs and latency reporting); audio-only speech LLMs are outside the population and named by citation. Ledger counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match (739 without the target; prior 427, [concurrent] 60, [later] 105, date unresolved 147). Prior: LLM decoder 8 hits, 2 systems after reading [[3]](#ref-3) [[4]](#ref-4); token-length reduction 1 design (VSP-LLM deduplication); Q-Former 0; duration-scaled queries 0; rate-conditioned token count 0; FLOPs 14. [Concurrent]: LLM decoder 17, token-length reduction 3 (including [[6]](#ref-6)), Q-Former 3, rate-conditioned 0. Outside the population, full-text hits for a rate-conditioned token count are speech-perception uses of speaking rate or [later] works citing the target. Read: [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9) (prior); [[6]](#ref-6) ([concurrent]); [[5]](#ref-5) (state of the art); [[7]](#ref-7) ([later]). Known-item recall 1.0 (published seeds).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the published rule and regexes (additive noise at stated SNRs, babble, run variability) over the AVSR population. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique studies pattern match (348 without the target; prior 195, [concurrent] 33, [later] 61, date unresolved 59). Prior: run-variability pattern 42 (upper bound), babble or NOISEX 71, LRS3 61, LRS3 with a variability pattern 12. Read: [[9]](#ref-9) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0.
- M13: the FLOPs count comes from the M06 population above.
- Lineage: frozen encoders with QLoRA follow [[3]](#ref-3); VoxCeleb2 pseudo-labels follow [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens.bib](mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens.bib).

1. <a id="ref-1"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). First public as arXiv:2503.11315 (2025-03); text read: v2 (5 Jun 2025). [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
2. <a id="ref-2"></a>Tang, C., Yu, W., Sun, G., Chen, X., Tan, T., Li, W., et al. “SALMONN: Towards Generic Hearing Abilities for Large Language Models.” *arXiv preprint*, 2023. arXiv:[2310.13289](https://arxiv.org/abs/2310.13289). Prior; named by citation (target reference list).
3. <a id="ref-3"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; same group; deciding prior for M06. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
4. <a id="ref-4"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *arXiv preprint*, 2024. arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior. [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
5. <a id="ref-5"></a>Cheng, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Preprint, v1. [later] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). [later] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Values from arXiv:2406.10082v3 (2024-11-19). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
10. <a id="ref-10"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; source of the VoxCeleb2 pseudo-labelling recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
