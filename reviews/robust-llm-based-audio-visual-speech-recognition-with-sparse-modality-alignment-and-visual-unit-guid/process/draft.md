# Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement

Fei Su, Cancan Li, Juan Liu, Wei Ju, Hongbin Suo, Ming Li. arXiv preprint, 2026. [arXiv:2603.03811](https://arxiv.org/abs/2603.03811)

## Verdict

On LRS3 with 433 hours of labelled data, the headline 0.75% clean audio-visual WER [[1]](#ref-1) was below the best earlier result on the same split and metric, 0.56% from AVWhisper-LoRA with Whisper Large-V2 [[2]](#ref-2), and still is; it leads earlier LLM-decoded systems (0.90% [[3]](#ref-3)), and its 0.68% at 1,759 hours is level with the [concurrent] DoubleHelix [[4]](#ref-4). Both changed components are standard: the uncertainty-gated visual injection (M06) follows the token-wise reliability gate of Lim et al. [[5]](#ref-5), and the LLM rescoring of N-best lists (M07) follows LipGER and AVGER [[6]](#ref-6), [[7]](#ref-7). The rescoring stage carries nearly all of the gain (0.97% to 0.75% clean, 5.50% to 1.70% at 0 dB, Table 3), but with no text-only rescoring run, list size or oracle WER, the credit given to visual units is unsupported. The 37% noise claim does not hold: the 2.7% it beats is an ablation row of MMS-LLaMA, which uses NOISEX babble, not its 2.4% headline [[3]](#ref-3), and the target tests on MUSAN babble, the easiest of three babble sources in Whisper-Flamingo's measurements [[8]](#ref-8).

## Against the field, component by component

### M06 Fusion: reliability-gated visual injection into Whisper

**Usual approach:** 44 of 244 earlier audio-visual studies name stream weights or a reliability measure; the rest fuse with fixed gates or plain attention (Appendix), as Whisper-Flamingo does [[8]](#ref-8).

**State of the art:** AVWhisper-LoRA (2025), gated cross-attention in the first Whisper Large-V2 encoder layers, reaches 0.56% clean WER at 433 hours, and 0.94% with Whisper Medium, the target's size [[2]](#ref-2).

The fusion multiplies a tanh direction gate by a token-wise amplitude (Sec. 2.2); Lim et al. modulate the visual cross-attention output of every decoder layer by a tanh scalar times a token-wise audio-reliability vector, with a tanh feed-forward gate (Sec. III-D) [[5]](#ref-5); the target does not cite them. Only the reliability signal is new, the entropy of a stop-gradient attention probe, and entropy as a fusion reliability measure dates to Lee and Park [[9]](#ref-9). Without refinement the fusion gives 0.97% clean (Table 3), level with the 0.95% Llama-AVSR row of the same table. Verdict: standard.

### M07 Second pass: LLM rescoring of N-best lists with visual units

**Usual approach:** 32 of 244 earlier audio-visual studies name such a model and 3 correct N-best hypotheses with an LLM: UADF [[10]](#ref-10), LipGER [[6]](#ref-6) and AVGER [[7]](#ref-7) (Appendix).

**State of the art:** AVGER (2025), LLaMA-7B over AV-HuBERT N-best lists, lowers 1.45% to 1.10% clean and 4.9% to 3.7% at 0 dB MUSAN babble on LRS3 (Table 1) [[7]](#ref-7); the target's 0.75% is lower.

The refinement selects rather than generates, and conditions on 2000-cluster AV-HuBERT unit tokens instead of continuous features (Secs. 2.3, 3.2); its 0-dB gain, 5.50% to 1.70% or 69% relative<!--calc-->, is nearly three times AVGER's 24.5% with the same noise corpus and LLM size [[7]](#ref-7). A selector cannot beat the best hypothesis in its list, so the lists must hold candidates at or below 1.70% WER when the first stage scores 5.50%<!--calc-->; the list size, beam and oracle WER are not reported (Secs. 2.2–3.2). No run drops the units (Fig. 2 varies layer and codebook only), so plain text rescoring, which took 1.45% to 1.31% in AVGER's table [[7]](#ref-7), is not separated from the visual contribution. Verdict: standard.

### M12 Evaluation: noisy comparators from different noise files

**Usual approach:** 93 of 244 earlier audio-visual studies test with babble; 29 name MUSAN and 34 NOISEX (Appendix), so noise differs between papers.

**State of the art:** Whisper-Flamingo (2024) reports one model under each babble source, 6.3% with LRS3 babble and 5.8% with MUSAN babble at 0 dB (Table A2) [[8]](#ref-8).

Sec. 3.1 says its MUSAN babble follows Whisper-Flamingo, but Table 2's Whisper-Flamingo row (6.3% at 0 dB) is that paper's LRS3-babble column, not its MUSAN column (5.8%, Table A2) [[8]](#ref-8). The MMS-LLaMA row is its query-frequency-4 ablation (Table 5), from a NOISEX-babble setup (Sec. 4.2.1); its 433-hour headline is 2.4% at 0 dB (Table 1) [[3]](#ref-3), against which the lead is 29% relative<!--calc-->, across different noise files. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; closest N-best candidate as rescoring target | Text labels | – | standard |
| M03 Training and adaptation | Frozen encoders; trained fusion blocks; LoRA LLM; two stages | Frozen encoders with adapters or LoRA | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Upper-encoder cross-attention; entropy-gated visual injection | No reliability signal; of 244 prior (44 name one) (44) | [[2]](#ref-2) 0.56% clean, 433 h | standard |
| M07 Lexicon and LM | LLaMA2-7B LoRA rescoring of N-best with visual unit tokens | External or n-gram LM; of 244 prior (32); LLM N-best correction in 3 (32) | [[7]](#ref-7) 1.10% clean after LLM correction | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 original test set | Public split | – | standard |
| M12 Evaluation | Babble 10 to -10 dB; comparator rows from other noise files | Babble test, source varies; of 244 prior (93) (93) | [[8]](#ref-8) per-source babble, 5.8% MUSAN at 0 dB | standard |
| M13 Device and cost | No FLOPs, latency or memory | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- "State-of-the-art results for AVSR" (Abstract) holds only among LLM-decoded systems, as Sec. 3.3.1 words it; AVWhisper-LoRA's 0.56% on the same split is absent from Table 1 [[2]](#ref-2).
- "Data efficiency" (Sec. 4) rests on one audio-only 30-hour result, 1.3% (Table 1), while fine-tuned audio-only Whisper Medium reaches 1.02% at 30 hours [[2]](#ref-2).
- The LLM's computational load motivates the design (Abstract) and the conclusion claims "limiting the burden on the LLM" (Sec. 4), yet no FLOPs, latency or memory are given for a 7B LLM that scores every N-best list.

## What the field needs next

- M07: rescore the same N-best lists with and without visual units, and report list size and oracle WER.
- M12: re-test comparator checkpoints under the target's own babble file.
- M06: the entropy gate against the router gate of [[5]](#ref-5) at a matched Whisper size.

## Questions for the authors

- What are N, the beam size and the oracle WER of the N-best lists, clean and at 0 dB?
- Is training audio noise-augmented, and with which noise files?
- Which data selected checkpoints, unit layer and codebook size?

## Appendix: literature search

- Setting, the same for every topic: audio-visual speech recognition systems, LRS3 the shared benchmark. Population: 349 unique studies whose record names audio-visual speech recognition (pattern match), 347 after removing both copies of the target; dated against 2026-03: prior before 2025-09 (244), [concurrent] 2025-09 to 2026-09 (48), [later] 1, date unresolved 54. Counts are keyword matches in the main text, related-work mentions included (upper bounds), unless named as designs after reading. AVWhisper (Interspeech 2025, August) is prior by its venue date.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: the published AVSR population classified by how the paper weights the visual stream (stream or modality weights and reliability measures; entropy as a reliability signal, cross-entropy excluded; gated cross-attention). Slot-filled for M06: 7,345 unique studies; pattern match 349. Prior: stream weights or reliability 44; entropy reliability 8 (designs in [[9]](#ref-9) and three others; the rest cite Gravier 2002); gated cross-attention 4, among them [[5]](#ref-5) and [[8]](#ref-8). [Concurrent]: gated cross-attention 6, entropy reliability 1. Read: [[5]](#ref-5), [[9]](#ref-9) (prior); [[2]](#ref-2) (state of the art). Known-item recall 1.0.
- M07, avsr-llm-nbest-rescoring (new topic table). Inclusion rule: the same population classified by the use-time second pass the paper names (external or n-gram language model; N-best or lattice rescoring; LLM correction or rescoring of N-best lists; visual units). Slot-filled for M07: 119 unique studies; pattern match 349. Prior: external or n-gram LM 32; N-best or lattice rescoring 17; LLM N-best correction 3, all systems after reading ([[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7)); visual units 6, one used for rescoring ([[11]](#ref-11), viseme posteriors on lattices). [Concurrent]: LLM N-best correction 5. Read: [[7]](#ref-7), [[6]](#ref-6), [[11]](#ref-11) (prior); [[7]](#ref-7) (state of the art). Known-item recall 1.0 (3 seeds).
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: the published AVSR population classified by the babble source the paper names (MUSAN, NOISEX, LRS3 speakers) and by run variability. Slot-filled for M12: 6,960 unique studies; pattern match 349. Prior: babble or NOISEX 93, MUSAN 29, NOISEX 34, LRS3 94, a run-variability keyword 54. Read: [[8]](#ref-8), [[3]](#ref-3) (prior); [[4]](#ref-4) ([concurrent], standing). Known-item recall 1.0.
- M13: no topic table; the absence of cost figures is a finding about the paper (Secs. 3–4).

## References

Numbered by first citation. BibTeX in the same order and keys: [robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid.bib](robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid.bib).

1. <a id="ref-1"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *arXiv preprint*, 2026. arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Preprint v1 (4 Mar 2026), submitted to Interspeech 2026. [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
2. <a id="ref-2"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025, 4938–4942. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). Prior; best earlier LRS3 433-hour AVSR result. [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md) [wiki: isca-yang25e-visadaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e-visadaptive/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
4. <a id="ref-4"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Preprint, v1. [concurrent] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
5. <a id="ref-5"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *arXiv preprint*, 2025. arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; deciding prior for M06; not cited by the target. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
6. <a id="ref-6"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). Prior; deciding prior for M07. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md)
7. <a id="ref-7"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior; deciding prior for M07; values from arXiv v1. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Values from arXiv:2406.10082v3 (2024-11-19), Tables 3 and A2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
9. <a id="ref-9"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech book chapter)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
10. <a id="ref-10"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
11. <a id="ref-11"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
