# Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement

Fei Su, Cancan Li, Juan Liu, Wei Ju, Hongbin Suo, Ming Li. Interspeech 2026. [doi:10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277) [arXiv:2603.03811](https://arxiv.org/abs/2603.03811)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED and VoxCeleb2 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts; closest N-best candidate as rescoring target | Text labels |  | ● Standard (Second-stage label follows N-best correction practice [@liu2025avger].) |
| M03 Train / calibrate | Frozen encoders; trained fusion blocks; LoRA LLM; two stages | Frozen encoders with adapters or LoRA |  | ● Standard (Noise augmentation in training not stated.) |
| M04 Use-time act | Voiced speech; babble at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Upper-encoder cross-attention; entropy-gated visual injection | Fusion without a reliability signal; at most 44 of 244 prior mention one |  | ● Standard (Token-wise reliability gate times tanh scalar per decoder layer in [@lim2025routergated]; entropy as reliability since at least [@lee2008adaptive].) |
| M07 Runtime aids | LLaMA2-7B LoRA rescoring of N-best with visual unit tokens | One-pass decoding; LLM N-best correction in 3 of 244 prior | 3 of 244 | ▲ Ahead (Ahead by result: 0.75% vs earlier 0.90% at 433 h; design follows [@ghosh2024lipger] and [@liu2025avger]; no text-only control, N or oracle WER.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 original test set | Public split |  | ● Standard (Unchanged.) |
| M12 Evaluation | Babble 10 to -10 dB; comparator rows from other noise files | Babble test, source varies by paper |  | ● Standard (Whisper-Flamingo row is its LRS3-babble column; MMS-LLaMA row is a NOISEX ablation row.) |
| M13 Hardware & limits | No FLOPs, latency or memory | Rarely reported |  | ✕ Not reported (Efficiency is a stated motivation (Abstract; Sec. 4) but is not measured.) |

</details>

## Verdict

On LRS3 with 433 hours of labelled data, the headline 0.75% clean audio-visual WER [[1]](#ref-1) was a new best against the best earlier result under the same scoring, 0.90% [[2]](#ref-2),, ahead of the [concurrent] 0.82% and 0.83% [[3]](#ref-3), [[4]](#ref-4); at 1,759 hours its 0.68% against 0.72% is level with the best within the run spread. The lead comes from the LLM rescoring of N-best lists (M07), ahead by result at 433 hours although its design follows LipGER and AVGER [[5]](#ref-5), [[6]](#ref-6); the uncertainty-gated visual injection (M06) is standard, following the token-wise reliability gate of Lim et al. [[7]](#ref-7). Rescoring gives most of the 0-dB gain (5.50% to 1.70%, about three quarters of the staged reduction) but under half of the clean gain (0.97% to 0.75%, Table 3)<!--calc-->, and with no text-only rescoring run, list size or oracle WER, the credit given to visual units is unsupported. The 37% noise gain is not shown: the 2.7% it beats is an ablation row of MMS-LLaMA, not its 2.4% headline, and the two were tested on different babble files, MUSAN against NOISEX [[2]](#ref-2). The efficiency that motivates the design is not measured (Abstract; Sec. 4).

## Against the field, component by component

### M06 Fusion: reliability-gated visual injection into Whisper

**Usual approach:** fusion without a reliability signal, as in Whisper-Flamingo's fixed gates [[8]](#ref-8); at most 44 of 244 earlier audio-visual studies mention stream weights or a reliability measure (Appendix).

**State of the art:** at 433 hours the paper's 0.75% is the lowest result under the shared scoring. AVWhisper-LoRA (2025) reports 0.56% with Whisper Large-V2 [[9]](#ref-9), but its scorer puts zero-shot Whisper Large-V2 at 4.22% where Whisper-Flamingo has 2.3% [[8]](#ref-8), so the figures are not comparable.

The fusion multiplies a tanh direction gate by a token-wise amplitude (Sec. 2.2); Lim et al. modulate the visual cross-attention output of every decoder layer by a tanh scalar times a token-wise audio-reliability vector, with a tanh feed-forward gate (Sec. III-D) [[7]](#ref-7), and the target does not cite them. Only the reliability signal is new, the entropy of a stop-gradient attention probe; entropy has served as a fusion reliability measure since at least Lee and Park [[10]](#ref-10). Verdict: standard.

### M07 Second pass: LLM rescoring of N-best lists with visual units

**Usual approach:** one-pass decoding; 3 of 244 earlier audio-visual studies correct N-best hypotheses with an LLM, UADF [[11]](#ref-11), LipGER [[5]](#ref-5) and AVGER [[6]](#ref-6), and at most 32 mention an external or n-gram language model (Appendix).

**State of the art:** the paper's 0.75% at 433 hours; the best earlier LLM correction, AVGER (2025, 270-hour re-split, AV-HuBERT first pass), lowers 1.45% to 1.10% clean and 4.9% to 3.7% at 0 dB MUSAN babble (Table 1) [[6]](#ref-6).

Without refinement the system gives 0.97%, above the earlier 0.90%; with it, 0.75% (Table 3). That 0.15-point lead exceeds the 0.1-point standard deviation over three seeds reported for low-resource LRS3 audio-visual WER [[12]](#ref-12); the 0.04-point lead at 1,759 hours does not<!--calc-->. The refinement's 0-dB gain, 5.50% to 1.70% or 69% relative<!--calc-->, is nearly three times AVGER's 24.5% on a different first pass and training set [[6]](#ref-6). A selector cannot beat its best candidate, so the lists must hold hypotheses at or below 1.70% WER<!--calc-->; list size and oracle WER are not reported (Secs. 2.2–3.2). No run drops the units (Fig. 2 varies layer and codebook only), so plain text rescoring, which took 1.45% to 1.31% in AVGER's table [[6]](#ref-6), is not separated from the visual contribution. Verdict: ahead, by result at 433 hours.

### M12 Evaluation: noisy comparators from different noise files

**Usual approach:** babble tests whose source differs between papers; at most 29 of 244 earlier audio-visual studies mention MUSAN and 34 NOISEX (Appendix).

**State of the art:** no shared noise file exists; the best earlier 0-dB MUSAN-babble result is AVGER's 3.7% (2025, 270-hour re-split) [[6]](#ref-6).

Sec. 3.1 says its MUSAN babble follows Whisper-Flamingo, but Table 2's Whisper-Flamingo row (6.3% at 0 dB) is that paper's LRS3-babble column, not its MUSAN column (5.8%, Table A2) [[8]](#ref-8). The MMS-LLaMA row is its query-frequency-4 ablation (Table 5), from a NOISEX-babble setup (Sec. 4.2.1); against its 433-hour headline of 2.4% at 0 dB (Table 1) [[2]](#ref-2) the lead is 29% relative<!--calc-->, still across different noise files. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; closest N-best candidate as rescoring target | Text labels | – | standard |
| M03 Training and adaptation | Frozen encoders; trained fusion blocks; LoRA LLM; two stages | Frozen encoders with adapters or LoRA | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Upper-encoder cross-attention; entropy-gated visual injection | Fusion without a reliability signal; at most 44 of 244 prior mention one | – (paper lowest at 433 h; [[3]](#ref-3) 0.82% [concurrent]) | standard |
| M07 Lexicon and LM | LLaMA2-7B LoRA rescoring of N-best with visual unit tokens | One-pass decoding; LLM N-best correction in 3 of 244 prior (3) | Paper 0.75% at 433 h; earlier [[6]](#ref-6) 1.10% (270 h re-split) | ahead |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 original test set | Public split | – | standard |
| M12 Evaluation | Babble 10 to -10 dB; comparator rows from other noise files | Babble test, source varies by paper | – | standard |
| M13 Device and cost | No FLOPs, latency or memory | Rarely reported | – | not reported |

## Where the claims outrun the evidence

- Table 2 is captioned "433 h setting" yet lists AVGER, trained on a 270-hour re-split [[6]](#ref-6).
- "Data efficiency" (Sec. 4) rests on one audio-only 30-hour result, 1.3% (Table 1); no audio-visual 30-hour result is given.
- The LLM's computational load motivates the design (Abstract) and the conclusion claims "limiting the burden on the LLM" (Sec. 4), yet no FLOPs, latency or memory are given for a 7B LLM that scores every N-best list.

## What the field needs next

- M07: rescore the same N-best lists with and without visual units, report list size and oracle WER, and repeat runs at 433 hours.
- M12: re-test comparator checkpoints under the target's own babble file.
- M06: the entropy gate against the router gate of [[7]](#ref-7) at a matched Whisper size.

## Questions for the authors

- What are N, the beam size and the oracle WER of the N-best lists, clean and at 0 dB?
- Is training audio noise-augmented, and with which noise files?

## Appendix: literature search

- Setting, the same for every topic: audio-visual speech recognition systems, LRS3 the shared benchmark. Population: 349 unique studies whose record names audio-visual speech recognition (pattern match), 347 after removing both copies of the target; dated against 2026-03: prior before 2025-09 (244), [concurrent] 2025-09 to 2026-09 (48), [later] 1, date unresolved 54. Counts are keyword matches in the main text, related-work mentions included (upper bounds), unless named as designs after reading. AVWhisper (Interspeech 2025, August) is prior by its venue date.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: the published AVSR population classified by how the paper weights the visual stream (stream or modality weights and reliability measures; entropy as a reliability signal, cross-entropy excluded; gated cross-attention). Slot-filled for M06: 7,345 unique studies; pattern match 349. Prior: stream weights or reliability 44; entropy reliability 8 (designs in [[10]](#ref-10) and three others; the rest cite Gravier 2002); gated cross-attention 4, among them [[7]](#ref-7) and [[8]](#ref-8). [Concurrent]: gated cross-attention 6, entropy reliability 1. Read: [[7]](#ref-7), [[10]](#ref-10) (prior); [[9]](#ref-9) (prior, scored differently, Table 1). Known-item recall 1.0.
- M07, avsr-llm-nbest-rescoring (new topic table). Inclusion rule: the same population classified by the use-time second pass the paper names (external or n-gram language model; N-best or lattice rescoring; LLM correction or rescoring of N-best lists; visual units). Slot-filled for M07: 119 unique studies; pattern match 349. Prior: external or n-gram LM 32; N-best or lattice rescoring 17; LLM N-best correction 3, all systems after reading ([[11]](#ref-11), [[5]](#ref-5), [[6]](#ref-6)); visual units 6, one used for rescoring ([[13]](#ref-13), viseme posteriors on lattices). [Concurrent]: LLM N-best correction 5. Read: [[6]](#ref-6), [[5]](#ref-5), [[13]](#ref-13) (prior); [[6]](#ref-6) (state of the art). Known-item recall 1.0 (3 seeds).
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: the published AVSR population classified by the babble source the paper names (MUSAN, NOISEX, LRS3 speakers) and by run variability. Slot-filled for M12: 6,960 unique studies; pattern match 349. Prior: babble or NOISEX 93, MUSAN 29, NOISEX 34, LRS3 94, a run-variability keyword 54. Read: [[8]](#ref-8), [[2]](#ref-2), [[6]](#ref-6) (prior); [[4]](#ref-4), [[3]](#ref-3), [[12]](#ref-12) ([concurrent], standing and run spread). Known-item recall 1.0.
- M13: no topic table; the absence of cost figures is a finding about the paper (Secs. 3–4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026, 7506–7510. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). First public as arXiv:2603.03811v1 (4 Mar 2026); text read: v1. [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
2. <a id="ref-2"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Same group; values from v2, Table III. [concurrent] [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md)
4. <a id="ref-4"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Preprint, v1. [concurrent] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
5. <a id="ref-5"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). Prior; deciding prior for M07. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md)
6. <a id="ref-6"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior; deciding prior for M07; values from arXiv v1. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)
7. <a id="ref-7"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *arXiv preprint*, 2025. arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; deciding prior for M06; not cited by the target. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024. doi:[10.21437/interspeech.2024-322](https://doi.org/10.21437/interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Values from arXiv:2406.10082v3 (2024-11-19), Tables 3 and A2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md)
9. <a id="ref-9"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025, 4938–4942. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). Prior; scored with a different protocol (zero-shot Whisper Large-V2 4.22%). [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md) [wiki: isca-yang25e-visadaptive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e-visadaptive/article.md)
10. <a id="ref-10"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech book chapter)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
11. <a id="ref-11"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
12. <a id="ref-12"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Run spread over three seeds (App. Table 13). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
13. <a id="ref-13"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M07/avsr-llm-nbest-rescoring.csv`](../../components/M07/avsr-llm-nbest-rescoring.csv): M07 topic "avsr-llm-nbest-rescoring", every candidate paper with its decision (119 slot-filled, 349 pattern match, usual design in 32, 3 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
