# DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs

Ziwei Cheng, Zhenhua Tan, Zhuomin Zhu. ACM Multimedia (MM) 2026. [doi:10.1145/3767308.3836602](https://doi.org/10.1145/3767308.3836602) [arXiv:2607.29112](https://arxiv.org/abs/2607.29112)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED and VoxCeleb2 speech | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; Whisper pseudo-labels for VoxCeleb2 | Text labels |  | ● Standard |
| M03 Train / calibrate | Frozen Whisper-medium and AV-HuBERT; LoRA on LLaMA 3.2 3B | Frozen encoders with LoRA LLM |  | ● Standard (As in MMS-LLaMA.) |
| M04 Use-time act | Voiced speech; babble at test | Voiced speech |  | ● Standard |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard |
| M06 Decoding | Three-turn exchange; gated visually guided audio repair | Single concatenation or cross-attention; repeated exchange in 5, audio repair in 3 earlier designs |  | ● Standard (GILA [@hu2023gila] and DCIM-AVSR [@wang2025dcim] already exchange repeatedly; repair and reliability gating in [@hong2022vcafe; @xue2025adavsr; @lim2025router].) |
| M07 Runtime aids | No external LM; decoding settings not stated | No external LM |  | ● Standard (Beam, temperature and length limit not stated.) |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test, about 1 h; utterance count not stated | Public split |  | ● Standard |
| M12 Evaluation | One value per condition; comparator rows differ from their sources | One value per condition |  | ● Standard (Table 2 AVGER and Llama-AVSR rows do not match [@liu2025avger; @cappellazzo2025llamaavsr].) |
| M13 Hardware & limits | Fusion parameters and FLOPs; no latency | FLOPs without latency, as in MMS-LLaMA |  | ● Standard (LLM cost assumed at about 900 GFLOPs without a token count.) |

</details>

## Verdict

At publication, DoubleHelix's [[1]](#ref-1) 0.68% clean LRS3 WER at 1,759 labelled hours (Table 1) was level with the best earlier result, 0.69% from UASR-LLM [[2]](#ref-2) with other encoders and a 7B LLM, and 0.04 points below MMS-LLaMA's 0.72%, the paper's same-backbone comparator [[3]](#ref-3)<!--calc-->; the [concurrent] AVUR-LLM, with the same encoders and a 7B LLM, had already reported 0.68% (0.75% at 433 hours, against DoubleHelix's 0.83%) [[4]](#ref-4), and M2S-AVSR now reaches 0.65% with synthetic data [[5]](#ref-5). The one changed component, fusion before the LLM, is standard: GILA [[6]](#ref-6) and DCIM-AVSR [[7]](#ref-7) already exchange information between the streams repeatedly, and V-CAFE [[8]](#ref-8), AD-AVSR [[9]](#ref-9) and router-gated fusion [[10]](#ref-10) repair or re-weight audio from video (Appendix). The main overreach is that a shared backbone isolates iterative fusion as the gain's source (Sec. 4.2): the 0.72% row is copied from a system decoding with beam 5 at 3.5 tokens per second, and DoubleHelix states neither setting. Its noisy comparator rows do not match their sources, and its gate ablations are hard to reconcile with the reported gate (Table 3).

## Against the field, component by component

### M06 Processing: repeated cross-modal exchange and visually guided audio repair

**Usual approach:** Earlier AVSR decoders mostly join the streams once, by concatenation, as the paper says of its baseline Llama-AVSR [[11]](#ref-11) (Sec. 2.3), or by one cross-attention stage; among the 181 earlier AVSR decoders with source text (231 in all), 5 designs exchange information repeatedly and 3 repair audio features from video (Appendix).

**State of the art:** UASR-LLM (2025), 0.69% at 1,759 labelled hours [[2]](#ref-2); the [concurrent] AVUR-LLM (2026), 0.68% with the same encoders [[4]](#ref-4).

The paper says cross-attention "does one round of queries between modalities" (Sec. 1), but its own reference, GILA, uses "a bottleneck feature to recurrently collect multimodal information" [[6]](#ref-6); DCIM-AVSR, which the paper calls single-pass (Sec. 1), stacks interaction modules for "cross-modal information exchange" [[7]](#ref-7); and MLCA-AVSR fuses "at different levels of audio/visual encoders" [[12]](#ref-12). It says reliability methods "do not fix degraded audio using visual information" (Sec. 1), yet V-CAFE enhances "the input noisy audio speech with a help of audio-visual correspondence" [[8]](#ref-8), AD-AVSR uses video "to suppress redundant audio noise" and scores reliability per time step [[9]](#ref-9), and router-gated fusion detects corrupted audio without noise labels [[10]](#ref-10); the paper cites none of these three (Appendix). New are the rotation-and-pairing exchange and its place before an LLM; the turn count is tested only at -5 dB, where three turns give 11.6% against 12.8% for one (Table 3). Verdict: standard.

### M12 Evaluation: comparator rows and the gate ablation

**Usual approach:** Like most earlier AVSR decoders (Appendix), DoubleHelix reports one value per condition without run spread.

**State of the art:** The [concurrent] M2S-AVSR (2026) re-runs every compared system from official code and names each babble source (Table III caption) [[5]](#ref-5).

Three conclusions are not supported by the paper's own evaluation. First, isolation (Sec. 4.2): MMS-LLaMA names its audio encoder only as Whisper, decodes with beam 5 and passes 3.5 tokens per second [[3]](#ref-3); DoubleHelix writes both streams with one length T and no token-reduction step (Secs. 3.1, 3.6), so a 0.04-point lead with no repeated runs is not attributable to fusion<!--calc-->. Second, the "best average WER" under noise (Sec. 4.3) is unsupported as a comparison: the systems differ in training data and babble source, and AVGER's own table gives 1.10% clean, 12.3% at -5 dB and 1.9% at 5 dB, and 1.45% is its AV-HuBERT baseline [[13]](#ref-13); Table 2 lists AVGER at 1.45%, 12.5% and 1.7%. Llama-AVSR reports noise only for 433-hour models with NOISEX babble, 16.4% at -5 dB in its best row [[11]](#ref-11), yet Table 2 pairs 17.0% with the 1,759-hour clean 0.77% and gives no source. With the sources' own numbers DoubleHelix still ranks first, by margins the paper misstates<!--calc-->. Third, the ablations that "validate each component contribution" (Abstract): the no-enhancement and no-HelixReplication rows, both without repair, score 12.4% and 11.8% (Table 3); and with the repair weight about 1.0 at -5 dB (Sec. 4.3), forcing repair on scores 12.5% against 11.6%, a gap that can only come from training<!--calc-->. The authors limit noise to babble (Sec. 4.3) and concede occlusion is unsolved (Fig. 7). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; Whisper pseudo-labels for VoxCeleb2 | Text labels | – | standard |
| M03 Training and adaptation | Frozen Whisper-medium and AV-HuBERT; LoRA on LLaMA 3.2 3B | Frozen encoders with LoRA LLM | – | standard |
| M04 Use-time action | Voiced speech; babble at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Three-turn exchange; gated visually guided audio repair | Single concatenation or cross-attention; repeated exchange in 5, audio repair in 3 earlier designs | [[2]](#ref-2) 0.69% clean LRS3, 1,759 h; [[4]](#ref-4) 0.68%, same encoders [concurrent] | standard |
| M07 Lexicon and LM | No external LM; decoding settings not stated | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test, about 1 h; utterance count not stated | Public split | – | standard |
| M12 Evaluation | One value per condition; comparator rows differ from their sources | One value per condition | [[5]](#ref-5) re-runs all comparators, names each babble source [concurrent] | standard |
| M13 Device and cost | Fusion parameters and FLOPs; no latency | FLOPs without latency, as in MMS-LLaMA | – | standard |

## Where the claims outrun the evidence

- The "<4%" fusion overhead (Table 5) assumes ~900 GFLOPs for the LLM without a token count; no latency is measured.
- Avoiding representation collapse rests on PCA plots alone (Fig. 2).

## What the field needs next

- M06 and M12: DoubleHelix against MMS-LLaMA fusion in one run, matched token rate, decoding, babble source and seeds.
- M06: visually guided repair against a V-CAFE-style audio mask under one noise protocol.

## Questions for the authors

- Which decoding settings produced Tables 1-4, and how many tokens per second reach the LLM?
- Were the Table 2 comparator rows re-run, and with which babble source and Llama-AVSR model?
- How do the no-enhancement and no-HelixReplication rows differ (Table 3)?
- Which data selected checkpoints, K and the threshold?

## Appendix: literature search

- Dating and population: target first public 2026-07 (arXiv:2607.29112 v1); prior before 2026-01-31, [concurrent] 2026-01-31 to 2027-01-31, [later] after 2027-01-31; month from the arXiv id or venue, else year (2025 or earlier prior, 2026 [concurrent]). One shared population for both topics: the AVSR decoders of the fusion topic table, re-dated, versions merged by arXiv number or title, visual-only recognisers and analysis-only or benchmark studies excluded, target excluded, plus AVSR decoders the target cites: LP Conformer (arXiv:2302.10915) and [[6]](#ref-6) with source text; PCD, Unified Cross-Modal Attention, MSHF and AVWhisper with no source text. 261 unique studies: 231 prior (181 with source text), 30 [concurrent]. AV-HuBERT, MixSpeech and Lip2Vec, also cited, report no audio-visual recogniser result of their own. Same-group work: no earlier AVSR decoder by the authors. Known-item recall 1.0 (14 of 14 cited AVSR decoders with source text; 12 of 14 in the earlier topic-table population before the two were added).
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: the shared population classified by fusion design named in the main text: concatenation; cross-modal attention; repeated cross-modal exchange (iterative or recurrent refinement, cross-attention at several depths, turbo decoding); visually guided repair of audio features; a learned audio reliability or corruption score that gates fusion or repair. Keyword matches are mentions (upper bounds) until classified at the matching passage. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies with keyword matches. Prior (181 with source text): concatenation 124; cross-modal attention 39; repeated exchange 9 keyword matches, 5 designs ([[6]](#ref-6), [[7]](#ref-7), [[12]](#ref-12), two turbo-decoding systems, isca-abdelaziz17-turboav and isca-gergen16-streamw); Whisper-Flamingo's one-direction gated cross-attention in every decoder block, arXiv:2406.10082, is a borderline case not counted); visually guided audio repair 2 keyword matches, 3 designs ([[8]](#ref-8), matched by title, [[9]](#ref-9), and a lip-guided audio mask against crosstalk, apsipa-2025-p302-clinavsr); reliability or corruption score 23 keyword matches, 3 neural designs (AV-RelScore, arXiv:2303.08536; [[9]](#ref-9); [[10]](#ref-10)), the rest HMM stream weights or mentions; [[8]](#ref-8), [[9]](#ref-9) and [[10]](#ref-10) are absent from the target's reference list. [Concurrent] (23 with source text): concatenation 12; cross-modal attention 16; designs: [[4]](#ref-4) (same encoders, LLaMA2-7B), bottleneck refinement of noisy audio with video (arXiv:2601.12436), a quality-aware gate [[5]](#ref-5). Usual design: concatenation, 124 of 181 (mention count). Known-item recall 1.0. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[12]](#ref-12), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10) (prior); [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (state of the art).
- M12, avsr-noise-and-run-variability-protocol (topic table, appended). Inclusion rule: the shared population classified by run-to-run variability (seeds, repeated runs, standard deviations, intervals, significance tests), stated-SNR noise, babble and LRS3; comparator noisy rows checked against their source tables for AVGER and Llama-AVSR. Counts: 6,960 unique studies slot-filled for M12; topic table 349 unique AVSR studies with keyword matches. Prior (181 with source text): variability 43, stated-SNR noise 133, babble 79; LRS3 73, of which variability 21 and babble 48. [Concurrent] (23): variability 6, LRS3 17. Usual design: one value per condition, at least 138 of 181 (keyword matches, upper bound for variability). Known-item recall 1.0 (as above). Read in full: [[13]](#ref-13), [[11]](#ref-11) (prior); [[5]](#ref-5) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *Proceedings of the 34th ACM International Conference on Multimedia (MM 2026)*, 2026. doi:[10.1145/3767308.3836602](https://doi.org/10.1145/3767308.3836602). arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Target; first public as arXiv:2607.29112 v1 (2026-07). [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
2. <a id="ref-2"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). Prior; v1 (27 Oct 2025) titled "Adapting Speech Foundation Models with Large Language Models for Unified Speech Recognition" already reports 0.69% clean LRS3 AVSR WER at 1,759 h. [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md) [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; matched-backbone comparator of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
4. <a id="ref-4"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *arXiv preprint*, 2026. arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). Concurrent; same Whisper-medium and AV-HuBERT encoders, LLaMA2-7B. [concurrent] [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md)
5. <a id="ref-5"></a>Su, F., Li, C., Li, M., Liu, J. “M2S-AVSR: Modality-aware Multi-view Self-supervised Representation for Robust Audio-Visual Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2606.05763](https://arxiv.org/abs/2606.05763). Concurrent. [concurrent] [wiki: arxiv-2606.05763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.05763/article.md) [wiki: arxiv-2606-05763-m2savsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606-05763-m2savsr/article.md)
6. <a id="ref-6"></a>Hu, Y., Li, R., Chen, C., Zou, H., Zhu, Q., Chng, E. S. “Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition.” *Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence (IJCAI 2023)*, 2023, 5076-5084. doi:[10.24963/ijcai.2023/564](https://doi.org/10.24963/ijcai.2023/564). arXiv:[2305.09212](https://arxiv.org/abs/2305.09212). Prior; cited by the target as [17]; iterative refinement module. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition) [wiki: arxiv-2305.09212](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.09212/article.md)
7. <a id="ref-7"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272). arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). Prior; cited by the target as [28]; stacked two-way interaction modules. [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
8. <a id="ref-8"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Prior; visually driven mask on noisy audio features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-context-driven-audio-feature-enhancement-for-robust-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md)
9. <a id="ref-9"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st Workshop and Challenge on Subtle Visual Computing (SVC 2025), co-located with ACM MM 2025*, 2025, 3-11. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Prior; visual cues suppress audio noise, per-step reliability scores. [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
10. <a id="ref-10"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *arXiv preprint*, 2025. arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; token-level corruption score without noise labels. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
11. <a id="ref-11"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; the baseline the target names. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
12. <a id="ref-12"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention at several encoder depths. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
13. <a id="ref-13"></a>Liu, R., Yuan, H., Gao, G., Li, H. “Listening and Seeing Again: Generative Error Correction for Audio-Visual Speech Recognition.” *Information Fusion*, 2025, 120, 103077. doi:[10.1016/j.inffus.2025.103077](https://doi.org/10.1016/j.inffus.2025.103077). arXiv:[2501.04038](https://arxiv.org/abs/2501.04038). Prior; comparator of the target. [wiki: arxiv-2501.04038](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04038/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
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
