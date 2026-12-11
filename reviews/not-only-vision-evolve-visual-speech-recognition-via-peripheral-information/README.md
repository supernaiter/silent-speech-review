# Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information

Zhaoxin Yuan, Shuang Yang, Shiguang Shan, Xilin Chen. ICCV 2025. [doi:10.1109/ICCV51701.2025.00296](https://doi.org/10.1109/ICCV51701.2025.00296)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED and YouTube speech | Voiced speech corpora |  | – Not applicable |
| M02 Teacher signal | Transcripts; random text inserted into prompts in training | Text labels |  | ● Standard |
| M03 Train / calibrate | Synergy LoRA: vision LoRA plus 4 routed LoRA experts | LoRA named, of 491 prior | 12 of 491 | ▲ Ahead (Gain over one LoRA only with side text.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard |
| M05 Sensing | Lip video (96x96 crops) | RGB lip video |  | ● Standard |
| M06 Decoding | AV-HuBERT Large, projector, Llama 3.1-8B | LLM decoder on AV-HuBERT features |  | ● Standard |
| M07 Runtime aids | Talk title, description, speaker information at test time | No side text, of 433 prior | 430 of 433 | ▲ Ahead (First visual-only recognizer given talk information.) |
| M08 Output | Word transcript | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable |
| M10 Correction | None | Mostly absent |  | – Not applicable |
| M11 Eval reference | LRS3 transcripts; Whisper for AVSpeech | No field count |  | ● Standard |
| M12 Evaluation | LRS3 test WER; no repeated runs | LRS3 test WER |  | ● Standard (Side-text and no-side-text systems ranked together.) |
| M13 Hardware & limits | 8B LLM decoder | Compute often unreported |  | ● Standard |

</details>

## Verdict

At publication the paper's 22.03% LRS3 visual-only WER [[1]](#ref-1) sat between USR's 22.3% without and 21.5% with a language model at the same 433 labelled and 1,326 unlabelled hours [[2]](#ref-2), but only with each talk's title, description and speaker notes at test time (24.92-25.03% without, Table 2); [concurrent] UASR-LLM-L reaches 21.4% without side text [[3]](#ref-3). Giving a visual-only recognizer talk information (M07) is ahead as a first demonstration: the 3 of 433 earlier lip-reading and audio-visual recognition studies with test-time side text all feed slides to recognizers that hear the audio (Appendix), and the gain repeats on two datasets; the idea comes from audio recognition [[4]](#ref-4) (Supp. Sec. 9.2). Synergy LoRA (M03), a vision-only LoRA path plus routed experts sharing one A matrix as in HydraLoRA [[5]](#ref-5), is ahead by design within lip reading (Appendix) and beats one LoRA of equal rank by 1.89 points with side text<!--calc-->, not without it (Table 2). Table 1 ranks it against systems fed no side text and omits USR's language-model row, so the claim to outperform methods "trained on similar amounts of lip-reading data" (Sec. 1) fails at matched inputs.

## Against the field, component by component

### M07 Use-time auxiliary information: talk information as input

**Usual approach:** the recognizer receives only the utterance; context enters through a language model (named in 62 of 433 earlier sentence-level lip-reading and audio-visual recognition studies; Appendix). Side text at test time appears in 3 of the 433, all with audio input and slide text: LCB-net [[6]](#ref-6), DocWhisper [[7]](#ref-7) and M3AV's contextual recognizer [[8]](#ref-8).

**State of the art:** without side text, the best prior result at the same hours is USR with a language model, 21.5% (2024) [[2]](#ref-2); today [concurrent] UASR-LLM-L reaches 21.4% (2025) [[3]](#ref-3) and USR 2.0 Large 21.5% without a language model [[9]](#ref-9). With side text the paper is 0.53 points behind the prior best and 0.63 behind the best today<!--calc-->. Prior VALLR reaches 18.7% on the same test from 30 labelled hours, no unlabelled video and a phoneme-to-text LLM stage [[10]](#ref-10): unmatched, but lower with less data.

Talk information alone lowers LRS3 WER from 25.03% to 22.99% (Table 3), 8% relative<!--calc-->, and AVSpeech WER from 46.24% to 41.35% (Table 6), 11% relative<!--calc-->. Not all of the gain is word copying: in an early Llama 2 setup, not the 22.03% system, the context lowers WER from 26.6% to 24.7%, of which the authors attribute 0.7 points to words shared with the context (Supp. Sec. 9.1), content-word overlap is 8.1% (Supp. Table 12), and text-only rewriting gains 0.4 points against 1.9 with visual features (Supp. Table 8). Verdict: ahead as a first demonstration (Appendix), repeated on two datasets.

### M03 Adaptation: Synergy LoRA

**Usual approach:** LLM recognizers of lip video train one LoRA module shared by all tokens, as in VSP-LLM [[11]](#ref-11) and Llama-AVSR [[12]](#ref-12); LoRA is named in 12 of 491 earlier VSR and AVSR studies (Appendix). Llama-MTSK selects one LoRA module per compression scale, with no router over tokens [[13]](#ref-13); MoHAVE [[14]](#ref-14) and EVA [[15]](#ref-15) place experts in recognizers without an LLM. None of the 491 routes tokens among LoRA experts or gives visual tokens their own LoRA path inside an LLM (Appendix). Routed LoRA experts come from text and vision-language LLMs (HydraLoRA [[5]](#ref-5), LLaVA-MoLE [[16]](#ref-16)) and audio recognition (SAML [[17]](#ref-17)); new is their use beside a vision-only path in a lip-reading LLM.

**State of the art:** with an LLM decoder at the same hours and no side text, [concurrent] UASR-LLM-L (2025) reaches 21.4% [[3]](#ref-3) and [later] DLLM-VSR 21.9% with the same encoder [[18]](#ref-18), against 24.92-25.03% for this paper's variants (Table 2).

At equal total rank, Synergy LoRA gives 22.03% against 23.92% for one LoRA with side text (Table 2) and 40.23% against 44.58% on AVSpeech (Table 6). The routed experts add 0.75 points over a vision path plus one shared LoRA (22.78% to 22.03%)<!--calc-->, shown once, on LRS3 only. Verdict: ahead by design; the gain over one LoRA repeats on both datasets, only with side text.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and YouTube speech | Voiced speech corpora | – | not applicable |
| M02 Training-only supervision | Transcripts; random text inserted into prompts in training | Text labels | – | standard |
| M03 Training and adaptation | Synergy LoRA: vision LoRA plus 4 routed LoRA experts | LoRA named, of 491 prior (12) | [[3]](#ref-3) 21.4% LRS3, no side text | ahead |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Lip video (96x96 crops) | RGB lip video | – | standard |
| M06 Processing and decoding | AV-HuBERT Large, projector, Llama 3.1-8B | LLM decoder on AV-HuBERT features | – | standard |
| M07 Lexicon and LM | Talk title, description, speaker information at test time | No side text, of 433 prior (430) | [[3]](#ref-3) 21.4% LRS3, 1,759 h / 433 h, no side text | ahead |
| M08 Output | Word transcript | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 transcripts; Whisper for AVSpeech | No field count | – | standard |
| M12 Evaluation | LRS3 test WER; no repeated runs | LRS3 test WER | [[3]](#ref-3) 21.4% LRS3, 1,759 h / 433 h, no side text | standard |
| M13 Device and cost | 8B LLM decoder | Compute often unreported | – | standard |

## Where the claims outrun the evidence

- Table 1 omits USR's 21.5% with a language model (USR Table 5 [[2]](#ref-2)), though the paper marks its own row as using one (Table 1 caption); without side text the system trails USR by 2.6 points or more<!--calc-->. Sec. 4.3 says USR self-trains "on much more data", but Table 1 lists it at the same 1,759 and 433 hours.
- The with/without pair in Sec. 4.3 (22.03% and 24.92%) comes from two designs (Table 2 e and b); one system gives 22.03% and 25.03%.
- "The first attempt to extend VSR beyond visual signals" (Sec. 1) holds only for visual-only recognizers (Appendix).
- "Task expertise shows consistent improvement" (Sec. 4.4.2) rests on 0.28 and 0.37 point gains over 23.46% (Table 4)<!--calc--> and perturbation on 0.34 (23.12%, Table 5)<!--calc-->, with no repeated runs.
- AVSpeech WER is scored against Whisper transcripts (Sec. 4.1).
- Every reported test uses the correct talk's information (Tables 3-6). The authors concede that context misleads when an utterance strays from the topic (Supp. Sec. 9.3); speaker descriptions exist for 31% of LRS3 samples (Supp. Table 7).

## What the field needs next

- M07: LRS3 results with another talk's information.
- M12: separate side-text and no-side-text columns in LRS3 tables [[9]](#ref-9).
- M03: repeated runs isolating the router.
- M11: a human-transcribed AVSpeech test subset.

## Questions for the authors

- What is the run-to-run spread of Tables 2 and 4?
- What is the WER when test utterances receive another talk's information?

## Appendix: literature search

Target first public 2025-10 (ICCV 2025, no earlier preprint); prior means first public before 2025-04, [concurrent] 2025-04 to 2026-04, [later] after 2026-04; month from the arXiv id, else year.

- M07, vsr-test-time-side-context (new table). Inclusion rule: sentence-level lip-reading, VSR and AVSR systems (the population of the use-time language table, 632 unique studies without the target), classified by whether text outside the utterance (video or talk title, description, topic, speaker information, slide text, a contextual biasing list) is given to the recognizer at test time; a keyword match counts as a design only after its passage is read; datasets that only collect such text are excluded from the design count. Counts: 119 unique studies slot-filled for M07; 633 unique studies by keyword match. Dated: prior 433, [concurrent] 65, [later] 34, date unresolved 100. Prior keyword matches: side text 10, neural language model 62, LLM 32 (main text, mentions included, upper bounds). Side-text designs after reading the 10 matches: 3, all audio recognizers with slide text ([[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8)); the other 7 are speaker names stored with a dataset, video description or related-work wording. [Concurrent]: Chinese-LiPS adds slides to lip and audio input [[19]](#ref-19). Usual design: no side text at test time, 430 of 433 prior. Read: [[6]](#ref-6), [[7]](#ref-7) (prior); [[2]](#ref-2), [[9]](#ref-9) (state of the art). Known-item recall 1.0.
- M03, llm-avsr-sparse-expert-adaptation (topic table, appended). Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the LLM or recognizer is adapted: one LoRA module for all tokens, LoRA experts with a router, scale-selected LoRA modules, a modality-specific LoRA path, expert layers outside an LLM. Counts: 1,526 unique studies slot-filled for M03; 740 unique studies by keyword match. Dated: prior 491, [concurrent] 62, [later] 34, date unresolved 152. Prior keyword matches (the 152 undated studies excluded): LoRA 12, LLM 22, mixture of experts 6 (2 designs, MoHAVE and EVA), LoRA near expert or router wording 1 (Llama-MTSK, scale-selected), modality-specific adapter 1 (a recognizer without an LLM). Usual design: one LoRA module shared by all tokens among LLM recognizers; LoRA named in 12 of 491 prior. Read: [[13]](#ref-13), [[14]](#ref-14), [[12]](#ref-12), [[15]](#ref-15) (prior), [[20]](#ref-20) ([concurrent]), [[3]](#ref-3) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yuan, Z., Yang, S., Shan, S., Chen, X. “Not Only Vision: Evolve Visual Speech Recognition via Peripheral Information.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 3091-3100. doi:[10.1109/ICCV51701.2025.00296](https://doi.org/10.1109/ICCV51701.2025.00296). Target. CVF Open Access version and supplementary material. [wiki: cvf-yuan25-notonlyvision](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yuan25-notonlyvision/article.md) [wiki: iccv25-yuan-notonlyvision](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yuan-notonlyvision/article.md)
2. <a id="ref-2"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; best earlier LRS3 VSR result at the same labelled and unlabelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
3. <a id="ref-3"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.22961](https://doi.org/10.48550/arXiv.2510.22961). arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [concurrent] [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md) [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md)
4. <a id="ref-4"></a>Lakomkin, E., Wu, C., Fathullah, Y., Kalinli, O., Seltzer, M. L., Fuegen, C. “End-to-End Speech Recognition Contextualization with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10446898](https://doi.org/10.1109/ICASSP48485.2024.10446898). arXiv:[2309.10917](https://arxiv.org/abs/2309.10917). Audio speech recognition with video title and description given to an LLM; credited by the target (Supp. Sec. 9.2).
5. <a id="ref-5"></a>Tian, C., Shi, Z., Guo, Z., Li, L., Xu, C. “HydraLoRA: An Asymmetric LoRA Architecture for Efficient Fine-Tuning.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024, 37, 9565-9584. arXiv:[2404.19245](https://arxiv.org/abs/2404.19245). Text-only LLM adaptation; the shared-A design credited by the target (Sec. 3.2.2).
6. <a id="ref-6"></a>Yu, F., Wang, H., Shi, X., Zhang, S. “LCB-net: Long-Context Biasing for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. arXiv:[2401.06390](https://arxiv.org/abs/2401.06390). [wiki: arxiv-2401.06390](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06390/article.md)
7. <a id="ref-7"></a>Wang, H., Kurita, S., Shimizu, S., Kawahara, D. “SlideAVSR: A Dataset of Paper Explanation Videos for Audio-Visual Speech Recognition.” *3rd Workshop on Advances in Language and Vision Research (ALVR)*, 2024. arXiv:[2401.09759](https://arxiv.org/abs/2401.09759). [wiki: arxiv-2401.09759](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09759/article.md)
8. <a id="ref-8"></a>Chen, Z., Liu, H., Yu, W., Sun, G., Liu, H., Wu, J., et al. “M3AV: A Multimodal, Multigenre, and Multipurpose Audio-Visual Academic Lecture Dataset.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 9041-9060. doi:[10.18653/v1/2024.acl-long.489](https://doi.org/10.18653/v1/2024.acl-long.489). [wiki: acl-2024-acl-long-489-m3av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024-acl-long-489-m3av/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
12. <a id="ref-12"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
13. <a id="ref-13"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
14. <a id="ref-14"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
15. <a id="ref-15"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43-48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
16. <a id="ref-16"></a>Chen, S., Jie, Z., Ma, L. “LLaVA-MoLE: Sparse Mixture of LoRA Experts for Mitigating Data Conflicts in Instruction Finetuning MLLMs.” *arXiv preprint*, 2024. arXiv:[2401.16160](https://arxiv.org/abs/2401.16160).
17. <a id="ref-17"></a>Zhao, Q., Sun, G., Zhang, C., Xu, M., Zheng, T. F. “SAML: Speaker Adaptive Mixture of LoRA Experts for End-to-End ASR.” *arXiv preprint*, 2024. arXiv:[2406.19706](https://arxiv.org/abs/2406.19706).
18. <a id="ref-18"></a>Yeo, J. H., Kim, C. W., Rha, H., Ro, Y. M. “Diffusion Large Language Models for Visual Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2605.28456](https://doi.org/10.48550/arXiv.2605.28456). arXiv:[2605.28456](https://arxiv.org/abs/2605.28456). [later] [wiki: arxiv-2605-28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-28456-dllmvsr/article.md) [wiki: arxiv-2605.28456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456/article.md) [wiki: arxiv-2605.28456-dllmvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.28456-dllmvsr/article.md)
19. <a id="ref-19"></a>Zhao, J., Jia, Y., Wang, S., Zhou, J., Wang, H., Qin, Y. “Chinese-LiPS: A Chinese Audio-Visual Speech Recognition Dataset with Lip-Reading and Presentation Slides.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2025. arXiv:[2504.15066](https://arxiv.org/abs/2504.15066). [concurrent] [wiki: arxiv-2504.15066](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.15066/article.md)
20. <a id="ref-20"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md)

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
- [`components/M03/llm-avsr-sparse-expert-adaptation.csv`](../../components/M03/llm-avsr-sparse-expert-adaptation.csv): M03 topic "llm-avsr-sparse-expert-adaptation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/vsr-test-time-side-context.csv`](../../components/M07/vsr-test-time-side-context.csv): M07 topic "vsr-test-time-side-context", every candidate paper with its decision (119 slot-filled, 633 pattern match, usual design in 430, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
