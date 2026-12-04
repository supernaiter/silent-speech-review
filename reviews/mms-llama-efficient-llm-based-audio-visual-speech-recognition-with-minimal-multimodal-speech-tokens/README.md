# MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens

Jeong Hun Yeo, Hyeongseop Rha, Se Jin Park, Yong Man Ro. Findings of ACL 2025. [doi:10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065) [arXiv:2503.11315](https://arxiv.org/abs/2503.11315)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED and VoxCeleb2 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts; Whisper pseudo-labels (VoxCeleb2); speech-rate targets | Text labels |  | ● Standard (Unchanged [@ma2023autoavsr].) |
| M03 Train / calibrate | Frozen encoders; QLoRA on LLaMA 3.2 3B | Frozen encoder with LoRA LLM |  | ● Standard (As in [@yeo2024vspllm].) |
| M04 Use-time act | Voiced speech; babble at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Frame-wise AV fusion; rate-scaled Q-Former; 3.5 tokens/s | Decoder on full-rate features; LLM decoder in 2 of 427 prior | 2 of 427 | ● Standard (Rate-conditioned count new; one benchmark, no spread, no token-matched control. Duration-scaled tokens in [@tang2023salmonn].) |
| M07 Runtime aids | No external LM | Neural LM or LLM rescoring |  | ● Standard (Unchanged.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | LRS3 test, 1 h; utterance count not stated | Public split |  | ● Standard (Unchanged.) |
| M12 Evaluation | No spread reported; comparator rows mixed across models | No spread reported; of 195 prior AVSR | 153 of 195 | ● Standard (Small margins; no spread reported.) |
| M13 Hardware & limits | FLOPs and GPU memory; no latency | FLOPs rarely reported |  | ● Standard (Scope of FLOPs not stated.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes one component, M06: it shortens the audio-visual token stream an LLM decodes, by frame-wise fusion and a Q-Former whose query count follows duration and predicted speaking rate. Against a same-LLM baseline the compression is real (Table 2). Two parts have precedents: SALMONN's window-level Q-Former [[2]](#ref-2) already yields a token count proportional to duration (Sec. 3–4), although the authors cite it only for fixed-window compression and call their duration allocation novel (Sec. 3.2), and the same group's VSP-LLM [[3]](#ref-3) already shortened LLM lip-reading tokens. The rate-conditioned count is new among 427 prior VSR/AVSR studies (pattern match, Appendix), but it is shown on one benchmark, with no spread and no token-matched control, so M06 is standard, not ahead. The "state of the art" claim rests on 0.72% against 0.76% and 0.77% from systems with different decoders and beams (Table 1), and the noisy comparison pairs Whisper-Flamingo cells from two models and another babble file.

## Against the field, component by component

### M06 Processing: speech-token compression before an LLM decoder

**Usual approach:** In the VSR/AVSR population, a decoder trained on full-rate features; before 2024-09 only 2 of 427 studies decode with an LLM after reading (pattern match, Appendix): VSP-LLM [[3]](#ref-3), which deduplicates visual speech units (about 50%, Sec. 1), and SynesLM [[4]](#ref-4). No prior study in the population uses a Q-Former (Appendix).

**State of the art:** DoubleHelix [[5]](#ref-5) [later] (2026), same encoders and LLaMA-3.2-3B, reports 0.68% LRS3 clean WER at 1,759 hours against 0.72% (Sec. 4.2); it changes fusion, gives no token rate and no spread. For token rate, MoME [[6]](#ref-6) [later] serves several rates from one set of weights, cutting TFLOPs "by up to 8x" at 184 tokens (Sec. 4.5).

Of the 0.80T FLOPs saved on the 433-hour ablation (2.24T to 1.44T, Table 2), fusion, which the authors adapt from LLaVA-Mini pre-fusion (Sec. 1), gives 0.43T; the Q-Former and predictor cut tokens a further 72% (12.5 to 3.538 per second) but give 0.37T (inference). Even 0.826 tokens per second costs 1.35T; audio is padded to 30 seconds before Whisper (Sec. 4.2.1). The 35.7% is against the authors' 3B re-implementation of Llama-AVSR [[7]](#ref-7) [concurrent] (Sec. 5.2.1). FLOPs, named in 14 of 427 prior studies (pattern match, Appendix), are given without their scope, and no latency is reported.

Content-dependent token counts also exist outside the population: SALMONN names speech-recognition-based variable frame-rate reduction (Sec. 2), whose token count follows the recognised content and so speaking rate (inference), and the target cites a Q-Former connector study [[8]](#ref-8) (prior). The rate-conditioned allocation has no counterpart among 427 prior or 60 [concurrent] VSR/AVSR studies (pattern match, Appendix). At query frequency 3 it adds 0.7 tokens per second and moves WER from 0.95% to 0.90% (Table 2); Table 5 gives 0.91% at frequency 4 without it. MoME notes that retraining is needed for each token rate "to match the desired GPU memory usages" (Sec. 2). Verdict: standard.

### M12 Evaluation: no spread for SOTA claims; mismatched noisy rows

**Usual approach:** Of 195 prior AVSR studies, at least 153 report no seeds, repeated runs or intervals, and on LRS3 at least 49 of 61 (pattern match, Appendix). MMS-LLaMA reports one WER per cell.

**State of the art:** USR 2.0 [[9]](#ref-9) [later] (2026) reports LRS3 low-resource AVSR WER as mean and standard deviation over three seeds (2.9 ± 0.1%, App. Table 13).

At 1,759 hours (1,756 by Llama-AVSR's count, Sec. III-B), 0.72% (LLaMA 3.2-3B, beam 5) leads Whisper-Flamingo's 0.76% (Whisper-Large, beam 1) and Llama-AVSR's 0.77% (LLaMA 3.1-8B) by 5 to 7% relative (inference); only the hours match. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; Whisper pseudo-labels (VoxCeleb2); speech-rate targets | Text labels | – | standard |
| M03 Training and adaptation | Frozen encoders; QLoRA on LLaMA 3.2 3B | Frozen encoder with LoRA LLM | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Frame-wise AV fusion; rate-scaled Q-Former; 3.5 tokens/s | Decoder on full-rate features; LLM decoder in 2 of 427 prior (pattern match 2) | [[5]](#ref-5) 0.68%, same encoders and LLM, 1,759 h, no token rate [later]; [[6]](#ref-6) one model for several token rates [later] | standard |
| M07 Lexicon and LM | No external LM | Neural LM or LLM rescoring | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test, 1 h; utterance count not stated | Public split | – | standard |
| M12 Evaluation | No spread reported; comparator rows mixed across models | No spread reported; of 195 prior AVSR (pattern match 153) | [[9]](#ref-9) mean ± SD over three seeds [later] | standard |
| M13 Device and cost | FLOPs and GPU memory; no latency | FLOPs rarely reported | [[6]](#ref-6) latency on an L40 GPU, 23-s input [later] | standard |

## Where the claims outrun the evidence

- Table 1 pairs Whisper-Flamingo's 5.6% noisy with 0.76% clean; in its source [[10]](#ref-10) (Table 3) 5.6% is the noise-trained beam-15 model (2.0% clean) and 0.76% the clean-trained beam-1 model (14.9% noisy). Its babble comes from 30 LRS3 speakers (Sec. 3.3), not NOISEX, and its authors warn that "Noisy WER from methods using different noise datasets are not directly comparable" (Table 3 caption).
- "State-of-the-art" noisy 1.9% (Sec. 5.1) ties the 100K-hour LP Conformer row (Table 1).
- Sec. 5.1 assigns 0.77% to Whisper-Flamingo and 0.76% to Llama-AVSR; Table 1 has the reverse. Sec. 5.2.4 gives 0.91% to frequency 3; Table 5 gives it to frequency 4.
- The 433-hour Table 1 row (2.4%, 0.9%) repeats the frequency-5, no-predictor run of Tables 3–4; which model it is goes unstated.
- The authors concede that visual-only accuracy trails VSP-LLM, 28.7% against 26.7% (Table 7), and that the framework is limited to AVSR (Sec. 7).

## What the field needs next

- M06: rate-conditioned against fixed-frequency queries at matched token counts, per speaking-rate group.
- M13: latency and FLOPs split by encoder, Q-Former and LLM.
- M12: seeds for 0.72% and comparators; one babble file.

## Questions for the authors

- Which Whisper size is used, and do training and test babble share a noise file?
- Which configuration produced the 433-hour Table 1 row?
- At which SNR is the Noisy column of Tables 3 and 4, and is Table 2's WER clean?
- Which data chose query frequency and checkpoints, and how is text normalized?

## Appendix: literature search

- Setting, the same for every topic: sentence-level VSR and AVSR with text output, LRS3 the shared benchmark. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09; month from the arXiv id, else year (2024 and 2025 without a month: date unresolved). Counts are full-text pattern matches, related-work mentions included, unless marked read; versions count once; the target is excluded.
- M06, generative-text-decoder-vsr (published table, appended). Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the text shortens the speech-token sequence given to the decoder (LLM decoder, Q-Former, token-length reduction, duration-scaled queries, rate-conditioned token count, unit deduplication; FLOPs and latency reporting); audio-only speech LLMs are outside the population, and those that bound the novelty claim are named: SALMONN [[2]](#ref-2) (read) and [[8]](#ref-8) (named by citation). Ledger counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match (739 without the target; prior 427, [concurrent] 60, [later] 105, date unresolved 147). Prior: LLM decoder 8 hits, 2 systems after reading [[3]](#ref-3) [[4]](#ref-4); token-length reduction 1 design (VSP-LLM deduplication); Q-Former 0; duration-scaled queries 0; rate-conditioned token count 0; FLOPs 14. [Concurrent]: LLM decoder 17, token-length reduction 3 (including [[7]](#ref-7)), Q-Former 3, rate-conditioned 0. Outside the population, full-text hits for a rate-conditioned token count are speech-perception uses of speaking rate or [later] works citing the target. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[10]](#ref-10) (prior); [[7]](#ref-7) ([concurrent]); [[5]](#ref-5), [[6]](#ref-6) (state of the art, [later]). Known-item recall 1.0 (published seeds).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the published rule and regexes (additive noise at stated SNRs, babble, run variability) over the AVSR population. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique studies pattern match (348 without the target; prior 195, [concurrent] 33, [later] 61, date unresolved 59). Prior: run-variability pattern 42 (upper bound), babble or NOISEX 71, LRS3 61, LRS3 with a variability pattern 12. Read: [[10]](#ref-10) (prior); [[9]](#ref-9) (state of the art). Known-item recall 1.0.
- M13: the FLOPs count comes from the M06 population above; state of the art read: [[6]](#ref-6).
- Lineage: frozen encoders with QLoRA follow [[3]](#ref-3); VoxCeleb2 pseudo-labels follow [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). First public as arXiv:2503.11315 (2025-03); text read: v2 (5 Jun 2025). [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
2. <a id="ref-2"></a>Tang, C., Yu, W., Sun, G., Chen, X., Tan, T., Li, W., et al. “SALMONN: Towards Generic Hearing Abilities for Large Language Models.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2310.13289](https://arxiv.org/abs/2310.13289). Prior; read (arXiv v2).
3. <a id="ref-3"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; same group; deciding prior for M06. [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
4. <a id="ref-4"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *arXiv preprint*, 2024. arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior. [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
5. <a id="ref-5"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Preprint, v1. [later] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). State of the art for token-rate flexibility and latency. [later] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
8. <a id="ref-8"></a>Yu, W., Tang, C., Sun, G., Chen, X., Tan, T., Li, W., et al. “Connecting Speech Encoder and Large Language Model for ASR.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10445874](https://doi.org/10.1109/ICASSP48485.2024.10445874). arXiv:[2309.13963](https://arxiv.org/abs/2309.13963). Prior; named by citation (target reference list).
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Values from arXiv:2406.10082v3 (2024-11-19). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
11. <a id="ref-11"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; source of the VoxCeleb2 pseudo-labelling recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)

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
- [`components/M06/generative-text-decoder-vsr.csv`](../../components/M06/generative-text-decoder-vsr.csv): M06 topic "generative-text-decoder-vsr", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (M02, new) and a NAM-video corpus (M05) are standard: Diff-NAM loses to the inherited pooled NAM-plus-text target; split and recognizer unstated.
- [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/) (2025). Lip-landmark graph plus pixel fusion is a standard design (2020 precedent); the 0.90-point low-data gain comes from one unseeded run, and LRW 91.69% stays below 95.0%.
- [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../large-language-models-are-strong-audio-visual-speech-recognition-learners/) (2025). Llama-AVSR is a strong engineering result but not a new design: VSP-LLM already had a frozen-encoder LoRA LLM decoder; SOTA margins are single-run and under 0.1 WER points.
- [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/) (2025). Diffusion decoder with per-frame MP-FiLM (M06) and audio-only pretraining (M02) are standard; quality and speaker-similarity leads rest on enhanced targets and a clean-reference enrollment.
- [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/) (2025). Mandarin lip-to-speech whose gain over Intelligible matches its English-initialization ablation; the tone components move CER little with no repeats reported, and pitch removal leaves TER at 40.9%.
- [NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing](../naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita/) (2025). DDSP prior and jointly trained vocoder (M06) are standard: joint waveform training predates it; quality leads its baselines, but LRS3 WER 30.4% trails the uncompared LipVoicer (21.4%).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
