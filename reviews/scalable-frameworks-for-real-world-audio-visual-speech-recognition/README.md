# Scalable Frameworks for Real-World Audio-Visual Speech Recognition

Sungnyun Kim. PhD dissertation, KAIST (arXiv preprint), 2025. [arXiv:2512.14083](https://arxiv.org/abs/2512.14083)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech (LRS3, LRS2, MuAViC) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts; clean teacher targets during pretraining | Transcripts |  | ● Standard (Clean teacher targets.) |
| M03 Train / calibrate | Clean targets predicted from jointly corrupted audio and video (CAV2vec) | No corrupted-input pretraining (242 of 245); audio-only in 2, audio-visual in 1 | 242 of 245 | ● Standard (Same design as the author's earlier paper.) |
| M04 Use-time act | Voiced speech; synthetic corruption at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Face video plus one microphone | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Audio and visual expert groups in the decoder (MoHAVE) on the CAV2vec encoder | Dense recogniser (242 of 245); routed experts in 3 | 242 of 245 | ● Standard (5.0% to 4.9% over MoHAVE, one run each.) |
| M07 Runtime aids | LLM composes 5-best lists of an AVSR head and a VSR head | No LLM second pass (242 of 245); LLM correction of one list in 3 | 242 of 245 | ▲ Ahead (9.0% to 7.9% (LRS2), 3.7% to 3.4% (LRS3) over one-list correction.) |
| M08 Output | Word sequence; X-to-English text in MuAViC | Word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Dataset transcripts | Dataset transcripts |  | ● Standard (Test-split speaker counts not given.) |
| M12 Evaluation | WER and N-WER with synthetic corruption; no run spread | WER on LRS2 or LRS3 with added noise |  | ● Standard (Table 6.1 leads of 0.1 to 0.2 points.) |
| M13 Hardware & limits | GFLOPs for the decoder; no latency | Often not reported |  | ✕ Not reported (Authors concede LLM latency, no streaming.) |

</details>

## Verdict

On LRS3 with occluded, noisy video and four audio noise types at −10 to 10 dB, the dissertation's CAV-MoHAVE [[1]](#ref-1) reaches 4.9% N-WER against 5.1% for the best prior result, the author's own CAV2vec [[2]](#ref-2), and no later study reports this protocol (Appendix); with a dual-hypothesis LLM pass it reports 3.4% WER on LRS3 and 7.9% on LRS2 under a related protocol (Tables 6.2, 6.3). Chapters 3 to 5 republish three of the author's papers: the corrupted-prediction pretraining (M03) and the hierarchical expert decoder (M06) are standard here because both appeared months earlier [[2]](#ref-2), [[3]](#ref-3), while LLM composition of hypotheses from separate recognisers (M07) is ahead, absent from all 245 earlier AVSR studies (Appendix) and shared only with the [concurrent] DualHyp paper [[4]](#ref-4). The new Chapter 6 claim that the two lower levels are complementary rests on 0.1 to 0.2 points from one run each (Table 6.1). On a strong head, most of the LRS2 gain comes from one-list correction, not from the second list.

## Against the field, component by component

### M03 Training: pretraining on corrupted audio-visual input

**Usual approach:** 242 of 245 earlier AVSR studies do not pretrain on corrupted input; two corrupt only the audio, such as Robust AV-HuBERT [[5]](#ref-5), and one, CAV2vec, predicts clean targets from jointly corrupted audio and video [[2]](#ref-2) (Appendix). Chapter 3 is that paper.

**State of the art:** 4.9% N-WER on the LRS3 occlusion protocol, CAV-MoHAVE (2025, Table 6.1), against 5.1% for CAV2vec.

CAV2vec led the reimplemented AV-RelScore (5.9%) by 0.8 points<!--calc--> and held on hand occlusion and pixelated faces unseen in training (5.2% and 5.1%, Table 3.1). Standard: the design is the author's earlier work.

### M06 Decoder: hierarchical mixture of audio and visual experts

**Usual approach:** a dense recogniser in 242 of 245 earlier AVSR studies; the three with routed experts are EVA, one pool over audio-visual tokens [[6]](#ref-6), MoHAVE, modality-grouped experts [[3]](#ref-3), and Llama-SMoP, expert projectors into an LLM [[7]](#ref-7) (Appendix).

**State of the art:** the same 4.9% N-WER (2025, Table 6.1); with audio noise only, MoHAVE-Large reported 4.5% [[3]](#ref-3).

The new step is CAV-MoHAVE, the CAV2vec encoder feeding the expert decoder. Against CAV2vec the gain is 5.1% to 4.9% with a 681M-parameter decoder in place of a 152M one; against MoHAVE it is 5.0% to 4.9%, while speech-noise WER rises from 3.1% to 3.3% and clean WER from 1.4% to 1.5% (Table 6.1). Standard.

### M07 Second pass: LLM composition of separate recogniser hypotheses

**Usual approach:** no LLM pass over recogniser output in 242 of 245 earlier AVSR studies; UADF, LipGER and AVGER let an LLM correct one recogniser's N-best list [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10); UADF also late-fuses a separate lip-reading model at the token level, below the text level. None of the 245 gives an LLM the text hypotheses of separate recognisers (Appendix).

**State of the art:** 3.4% WER on LRS3 and 7.9% on LRS2, this dissertation (2025), CAV-MoHAVE and BRAVEn heads, LLM named only for the one-list row (Sec. 6.2.2, Tables 6.2, 6.3); the [concurrent] DualHyp paper, with Whisper heads, reported 10.5% and 13.2% [[4]](#ref-4).

Chapter 6 adds an end-to-end head trained on the same corrupted data; alone it scores 4.0% on LRS3, 2.6 times lower than DualHyp with Whisper<!--calc-->. On it one-list correction cuts LRS2 WER from 13.6% to 9.0% and the second list takes it to 7.9%, a further 12%<!--calc-->; on LRS3, 4.0%, 3.7%, 3.4% (Tables 6.2, 6.3). Ahead by design, credit shared with Chapter 5, the [concurrent] DualHyp paper two months earlier [[4]](#ref-4); the dissertation adds the robust head.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech (LRS3, LRS2, MuAViC) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; clean teacher targets during pretraining | Transcripts | – | standard |
| M03 Training and adaptation | Clean targets predicted from jointly corrupted audio and video (CAV2vec) | No corrupted-input pretraining (242 of 245); audio-only in 2, audio-visual in 1 (242) | 4.9% N-WER, LRS3 occlusion protocol [[1]](#ref-1) | standard |
| M04 Use-time action | Voiced speech; synthetic corruption at test | Voiced speech | – | standard |
| M05 Sensors | Face video plus one microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Audio and visual expert groups in the decoder (MoHAVE) on the CAV2vec encoder | Dense recogniser (242 of 245); routed experts in 3 (242) | 4.9% N-WER, LRS3 occlusion protocol [[1]](#ref-1) | standard |
| M07 Lexicon and LM | LLM composes 5-best lists of an AVSR head and a VSR head | No LLM second pass (242 of 245); LLM correction of one list in 3 (242) | 3.4% WER LRS3, 7.9% LRS2, DualHyp protocol [[1]](#ref-1) | ahead |
| M08 Output | Word sequence; X-to-English text in MuAViC | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | WER and N-WER with synthetic corruption; no run spread | WER on LRS2 or LRS3 with added noise | – | standard |
| M13 Device and cost | GFLOPs for the decoder; no latency | Often not reported | – | not reported |

## Where the claims outrun the evidence

- Sec. 6.2.1 says CAV-MoHAVE "surpasses the performance of either component used in isolation" on N-WER leads of 0.1 and 0.2 points, one run each, while two of six columns move the other way (Table 6.1).
- Table 6.2 places Whisper rows (TinyLlama, Table 5.3a) beside CAV-MoHAVE rows; if the two-list row also uses Llama-3.2-3B, as the one-list row does (Sec. 6.2.2), the drop from 13.2% to 7.9% mixes a new head with a larger LLM, which alone gives 12.3% (Table 5.5).
- In Table 6.2 the second list comes from the same video the AVSR head reads; with 5 + 5 hypotheses against one list, part of the gain may be list length.
- The authors concede a sequential LLM pass and no streaming (Sec. 5.7); Chapter 6 reports no latency for its three-model chain.

## What the field needs next

- M06: repeat Table 6.1 over seeds before crediting the combination.
- M07: on one robust head, compare 10 hypotheses from one recogniser against 5 + 5 from two, same LLM.
- M13: measure latency of both heads plus the LLM pass against CAV-MoHAVE alone.

## Questions for the authors

- Which LLM produced the DualHyp rows of Tables 6.2 and 6.3?
- How many hypotheses did the one-list GER rows of Tables 6.2 and 6.3 receive?
- Was CAV-MoHAVE fine-tuned on corrupted LRS2 for Table 6.2, and with which noise and occlusion draws?
- Which MoHAVE size and active-parameter count does the Table 6.1 row use, and how many runs stand behind each value?

## Appendix: literature search

- Population for all three topics. Inclusion rule: AVSR and lip-reading decoders whose study record names audio-visual speech recognition (349 unique studies; the target, non-decoders and duplicate records excluded; 321 included). Dated against 2025-12: 245 prior (before 2025-06), 48 [concurrent], 23 [later], 5 date unresolved.
- M07, topic "avsr-separate-recognizer-hypothesis-composition". Inclusion rule: the population above, labelled by the use-time second pass on recogniser output (none or external language model; LLM correction of one N-best list; LLM composition of separate lists). Slot-filled in M07: 12 of 321. Design labels, prior: no LLM correction 242 of 245 (keyword absence); LLM correction of one list 3 (read: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10)); composition of separate lists 0. [Concurrent]: DualHyp [[4]](#ref-4). A phrase search for an LLM over hypotheses from visual recognisers matched 0 of 4 known LLM-correction systems and is not used; known-item recall of the design labels 1.0 (3 of 3).
- M03, topic "avsr-corrupted-input-pretraining". Inclusion rule: the population above, labelled by whether the study pretrains on corrupted audio or video and whether clean targets are predicted from the corrupted input; corruption only at fine-tuning, enhancement front ends and borrowed checkpoints do not count. Slot-filled in M03: 152 of 321. All 9 prior keyword matches read at the matching passage: corrupted-input pretraining in 3 of 245 (audio only: [[5]](#ref-5) and one distillation study; joint audio-visual: [[2]](#ref-2)); 242 of 245 by keyword absence. Known-item recall 1.0 (2 of 2).
- M06, topic "avsr-mixture-of-experts-capacity". Inclusion rule: the population above, labelled by whether the recogniser contains a routed mixture-of-experts layer and whether experts are grouped by modality; mentions do not count. Slot-filled in M06: 319 of 321. All 7 prior keyword matches read at the matching passage: expert layers in 3 of 245 ([[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7)), mentions in 4; 242 of 245 by keyword absence. Known-item recall 1.0 (2 of 2).
- Standing: the N-WER protocol term appears in 8 records of the whole collection, all prior or the target (Robust AV-HuBERT, three papers of the target's author and their versions); no later result on the occlusion protocol.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S. “Scalable Frameworks for Real-World Audio-Visual Speech Recognition.” *PhD dissertation, Korea Advanced Institute of Science and Technology (arXiv preprint)*, 2025. doi:[10.48550/arXiv.2512.14083](https://doi.org/10.48550/arXiv.2512.14083). arXiv:[2512.14083](https://arxiv.org/abs/2512.14083). Target; arXiv v1. [wiki: arxiv-2512.14083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083/article.md) [wiki: arxiv-2512.14083-scalableavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083-scalableavsr/article.md)
2. <a id="ref-2"></a>Kim, S., Cho, S., Bae, S., Jang, K., Yun, S. “Multi-Task Corrupted Prediction for Learning Robust Audio-Visual Speech Representation.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2504.18539](https://arxiv.org/abs/2504.18539). Prior; Chapter 3 of the target. [wiki: arxiv-2504.18539](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.18539/article.md)
3. <a id="ref-3"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *International Conference on Machine Learning (ICML)*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; Chapter 4 of the target. [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
4. <a id="ref-4"></a>Kim, S., Jang, K., Cho, S., Chung, J. S., Kim, H., Yun, S. “Two Heads Are Better Than One: Audio-Visual Speech Error Correction with Dual Hypotheses.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026, 544–564. doi:[10.18653/v1/2026.findings-acl.26](https://doi.org/10.18653/v1/2026.findings-acl.26). arXiv:[2510.13281](https://arxiv.org/abs/2510.13281). Chapter 5 of the target. [concurrent] [wiki: arxiv-2510-13281-twoheads](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-13281-twoheads/article.md) [wiki: arxiv-2510.13281](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.13281/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech*, 2022, 2118–2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
6. <a id="ref-6"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024, 43–48. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Prior. [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025, 1823–1827. doi:[10.21437/Interspeech.2025-111](https://doi.org/10.21437/Interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Prior. [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md) [wiki: isca-cappellazzo25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25_interspeech/article.md)
8. <a id="ref-8"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's Never Too Late: Fusing Acoustic Information into Large Language Models for Automatic Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). Prior. [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
9. <a id="ref-9"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024, 1920–1924. doi:[10.21437/interspeech.2024-1918](https://doi.org/10.21437/interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Prior. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md) [wiki: isca-ghosh24b-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b-lipger/article.md) [wiki: isca-ghosh24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh24b_interspeech/article.md)
10. <a id="ref-10"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)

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
- [`components/M03/avsr-corrupted-input-pretraining.csv`](../../components/M03/avsr-corrupted-input-pretraining.csv): M03 topic "avsr-corrupted-input-pretraining", every candidate paper with its decision (152 slot-filled, 349 pattern match, usual design in 242, 3 read in full)
- [`components/M06/avsr-mixture-of-experts-capacity.csv`](../../components/M06/avsr-mixture-of-experts-capacity.csv): M06 topic "avsr-mixture-of-experts-capacity", every candidate paper with its decision (319 slot-filled, 349 pattern match, usual design in 242, 4 read in full)
- [`components/M07/avsr-separate-recognizer-hypothesis-composition.csv`](../../components/M07/avsr-separate-recognizer-hypothesis-composition.csv): M07 topic "avsr-separate-recognizer-hypothesis-composition", every candidate paper with its decision (119 slot-filled, 349 pattern match, usual design in 234, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
