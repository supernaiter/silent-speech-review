# Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models

Jing-Xuan Zhang, Genshun Wan, Jin Li, Jianqing Gao, Duo Zhao, Zhen-Hua Ling. arXiv preprint, 2025. [arXiv:2510.22961](https://arxiv.org/abs/2510.22961)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and VoxCeleb2 speech | Voiced speech |  | ● Standard (LRS3 and VoxCeleb2 English data.) |
| M02 Teacher signal | Transcripts (Whisper-large-v2 for VoxCeleb2); clean-audio speech-model targets in visual pre-training | Text labels |  | ● Standard (Distillation target follows the same group's DistillAV [@zhang2025distillav].) |
| M03 Train / calibrate | One LoRA-tuned LLM over a frozen speech model for ASR, VSR and AVSR | Separate models per input; 5 earlier one-model designs, none with an LLM | 5 of 560 | ● Standard (21.4/0.87/0.80% against USR Large 22.3/1.2/1.1% at equal audio-visual hours, with WavLM-large and Qwen 2.5-7B added; LLM decoder after Llama-AVSR.) |
| M04 Use-time act | Voiced; MUSAN noise at test | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Full-face video plus audio; DistillAV visual encoder, WavLM-large | Camera plus microphone |  | ● Standard (No lip crop.) |
| M06 Decoding | Gated cross-attention to face-video features before every frozen speech-model block; no token reduction | Separate encoders concatenated or fused before the LLM |  | ● Standard (Whisper-Flamingo gating moved into the encoder; position not ablated.) |
| M07 Runtime aids | LLM decoder; no external LM | No external LM |  | ● Standard (–) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | LRS3 test set; own noisy test sets | Public test split |  | ● Standard (Noise type and SNR of the noisy columns not stated.) |
| M12 Evaluation | No repeated runs | No spread reported |  | ● Standard (AVSR margins of 0.03 to 0.10 points over MMS-LLaMA.) |
| M13 Hardware & limits | Trainable parameter counts; no time or memory | Parameter counts |  | ● Standard (Efficiency left to future work by the authors.) |

</details>

## Verdict

At first release UASR-LLM-L was the best one-model LRS3 system at 1,759 h of audio-visual pre-training and 433 h of labels, 21.4/0.87/0.80% VSR/ASR/AVSR WER against USR Large's 22.3/1.2/1.1% [[1]](#ref-1) [[2]](#ref-2); today the [concurrent] USR 2.0 ties it on VSR (21.5%) and trails on ASR and AVSR (1.3/1.0%) at 433 labelled hours, and leads at 30 hours (23.7/2.3 against 25.3/2.5% VSR/ASR) [[3]](#ref-3). The lead is not tied to a new component: one model for three inputs (M03) follows five earlier designs (Appendix), the LLM decoder that carries the gain follows Llama-AVSR [[4]](#ref-4), and WavLM-large and Qwen 2.5-7B come on top of the hours USR used, so M03 is standard. Visual injection into every frozen encoder block (M06) is standard: Whisper-Flamingo's gated cross-attention [[5]](#ref-5) moved into the encoder, never ablated. The introduction's claim of consistent superiority fails on ASR with 1,759 labelled hours (0.84% against Llama-AVSR's own 0.79% [[4]](#ref-4)), and the omitted MMS-LLaMA's 0.72% AVSR at 1,759 labelled hours [[6]](#ref-6) is 0.03 points behind UASR-LLM-L's 0.69%<!--calc-->.

## Against the field, component by component

### M03 Training: one LLM-decoded model over a frozen speech model for three inputs

**Usual approach:** separate models per input type. Of 560 earlier VSR/AVSR studies, five train one set of weights for audio, video and audio-visual input (Appendix): Makino et al. [[7]](#ref-7), u-HuBERT [[8]](#ref-8), AV-CPL [[9]](#ref-9), Burchi et al. [[10]](#ref-10) and USR [[2]](#ref-2); none decodes with an LLM. Earlier LLM systems train one model per task [[4]](#ref-4) or serve AVSR only [[6]](#ref-6). An LLM decoder on the one-model recipe joins two earlier designs, as in the [concurrent] Omni-AVSR [[11]](#ref-11).

**State of the art:** at 433 labelled hours the paper itself (2025) and the [concurrent] USR 2.0 (2026), 21.5/1.3/1.0% without external audio models or LLM [[3]](#ref-3); at 30 labelled hours USR 2.0's 23.7/2.3/2.2% against UASR-LLM-L's 25.3/2.5/1.9% (Table I).

Against USR Large the margins are 0.9 VSR points (4% relative), 0.33 ASR and 0.30 AVSR points<!--calc-->, with WavLM-large, Qwen 2.5-7B and a visual encoder distilled from speech models [[12]](#ref-12) that USR lacks; USR instead pseudo-labels VoxCeleb2 in fine-tuning [[2]](#ref-2). USR 2.0 reports a seed spread of 0.5 VSR points for its Base model (Table 13) [[3]](#ref-3), larger than the 0.1-point VSR gap to UASR-LLM<!--calc-->. Against Llama-AVSR, which also adds a pre-trained audio model and an LLM, 25.3/1.1/0.95% becomes 21.4/0.87/0.80% (Table II); no ablation separates visual encoder, injection and LLM. Replacing the LLM by a 6-layer decoder gives 28.0/2.6/1.7% at 433 labelled hours with visual-injection pre-training on 433 h only (Table V), so the decoder carries much of the gain. Verdict: standard.

### M06 Processing: visual features injected into every block of a frozen speech model

**Usual approach:** in LLM-based AVSR, separate audio and visual encoders concatenated (Llama-AVSR [[4]](#ref-4)) or fused per frame and compressed by a Q-Former (MMS-LLaMA [[6]](#ref-6)). Vision already entered frozen audio models through adaptors (AVFormer [[13]](#ref-13)) and gated cross-attention in Whisper's decoder [[5]](#ref-5), whose gating the authors adopt (Sec. III-A2).

**State of the art:** clean LRS3 AVSR with 1,759 labelled hours: [later] DoubleHelix (2026) 0.68% [[14]](#ref-14), level with UASR-LLM's 0.69%; prior MMS-LLaMA (2025) 0.72% [[6]](#ref-6).

No experiment fixes the speech model and LLM while varying where vision enters, so the encoder position is untested against concatenation or decoder-side injection; noisy results compare only with DistillAV [[12]](#ref-12) on the authors' test sets. WavLM's 50 frames per second go unreduced into a 7B LLM (Sec. III-A3); the authors name token pooling as future work (Sec. V). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and VoxCeleb2 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts (Whisper-large-v2 for VoxCeleb2); clean-audio speech-model targets in visual pre-training | Text labels | – | standard |
| M03 Training and adaptation | One LoRA-tuned LLM over a frozen speech model for ASR, VSR and AVSR | Separate models per input; 5 earlier one-model designs, none with an LLM (5) | [[1]](#ref-1) 21.4/0.87/0.80%; [[3]](#ref-3) 21.5/1.3/1.0% [concurrent] | standard |
| M04 Use-time action | Voiced; MUSAN noise at test | Voiced speech | – | standard |
| M05 Sensors | Full-face video plus audio; DistillAV visual encoder, WavLM-large | Camera plus microphone | – | standard |
| M06 Processing and decoding | Gated cross-attention to face-video features before every frozen speech-model block; no token reduction | Separate encoders concatenated or fused before the LLM | [[14]](#ref-14) 0.68% AVSR, 1,759 h [later] | standard |
| M07 Lexicon and LM | LLM decoder; no external LM | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test set; own noisy test sets | Public test split | – | standard |
| M12 Evaluation | No repeated runs | No spread reported | – | standard |
| M13 Device and cost | Trainable parameter counts; no time or memory | Parameter counts | – | standard |

## Where the claims outrun the evidence

- Sec. IV-B hedges the 1,759-hour results as "rivaling or surpassing state-of-the-art methods" [[1]](#ref-1), but the introduction's "consistently outperforms state-of-the-art baselines across ASR, VSR, and AVSR when trained with comparable amounts of audio-visual data" fails on ASR: 0.84% against Llama-AVSR's 0.79% [[4]](#ref-4), listed as 0.81% in Table II.
- MMS-LLaMA is cited (Sec. II-C) but absent from Table II; its 0.9% at 433 h and 0.72% at 1,759 h [[6]](#ref-6) cut the AVSR leads to 0.10 and 0.03 points<!--calc-->, with no repeated runs.
- "all configurations surpassing baseline performance" (Sec. I): Whisper with Qwen at 30 h gives 2.6% ASR against DistillAV's 2.5% (Table III) [[1]](#ref-1).
- The authors concede that separate models give "better ASR performance but worse VSR performance" (Sec. IV-E2) [[1]](#ref-1); "comparable" still hides a noisy-ASR loss of 4.2 points when shared (32.8 against 37.0%, Table V), against a 0.13-point clean AVSR gain (0.78 against 0.91%)<!--calc-->.

## What the field needs next

- M03: a one-model baseline given the same WavLM-large and Qwen 2.5-7B, with repeated runs, to split the lead over USR between speech model, LLM and sharing.
- M06: injection before every encoder block against Llama-AVSR concatenation and decoder-side gated cross-attention, same speech model and LLM, on a shared noisy protocol.
- M13: latency and memory against token-reduced MMS-LLaMA at equal WER.

## Questions for the authors

- Which noise type and SNR give the ASR (Noisy) and AVSR (Noisy) columns of Tables I to V?
- How many runs and seeds stand behind each cell, and will code and checkpoints be released?
- Why are MMS-LLaMA and Whisper-Flamingo, both cited, missing from Table II?

## Appendix: literature search

- Population: 742 VSR and AVSR studies with a WER, CER or accuracy result (the 740-study population of the topic table llm-avsr-token-rate-elasticity, versions merged by real title, plus u-HuBERT and Ma et al., cited by the target), dated against 2025-10: prior (before 2025-04) 560, [concurrent] (2025-04 to 2026-04) 62, [later] 34, date unresolved 86; month from the arXiv or preprint id, else the year. Every study has an include decision; the target is excluded; BRAVEn and LP-Conformer, cited and outside the collection, are included as separate-model systems; the target's audio-only ASR and general multimodal LLM citations are excluded.
- M03, topic modality-dropout-training. Inclusion rule: one set of weights trained to recognise audio-only, video-only and audio-visual input (modality dropout, summed per-modality losses or joint task losses), and whether it decodes with an LLM; shared pre-training with separate fine-tuning (as in AV-HuBERT [[15]](#ref-15)), one LLM per task, or audio-only plus audio-visual without video-only does not count. Counts for the topic table: slot-filled 1,526 unique studies; pattern match 21. In the population, prior: one-model keyword matches 19 (main text), of which 3 designs ([[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2)) and 16 mentions; [[7]](#ref-7) (whose shared dropout-trained model reached 50.3% on video, against the modality-specific 33.6% listed in the target's Table II) and [[8]](#ref-8) found at their passages; 5 designs, 0 with an LLM decoder; 4 prior matches combine one-model and LLM wording, all mentions. [Concurrent] designs: MultiAVSR, a sign, lip and audio LLM model, [[11]](#ref-11), [[3]](#ref-3). Read: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[12]](#ref-12), [[13]](#ref-13), [[3]](#ref-3), [[14]](#ref-14). Known-item recall 0.875 (7 of 8). Recall sample over the whole collection: 21 keyword matches outside the population examined; 1 earlier one-model design (u-HuBERT), none with an LLM decoder.
- M06 has no topic table of its own; deciding priors: [[13]](#ref-13) and [[5]](#ref-5) (method sections).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.22961](https://doi.org/10.48550/arXiv.2510.22961). arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). First public as arXiv:2510.22961v1 (27 Oct 2025), titled 'Adapting Speech Foundation Models with Large Language Models for Unified Speech Recognition'; v2 27 Feb 2026. [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md) [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md)
2. <a id="ref-2"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; best earlier one-model result at the same hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
4. <a id="ref-4"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
5. <a id="ref-5"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
7. <a id="ref-7"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
8. <a id="ref-8"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
9. <a id="ref-9"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior. [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
10. <a id="ref-10"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
11. <a id="ref-11"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431). arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). First public as arXiv:2511.07253v1 (10 Nov 2025). [concurrent] [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md) [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md)
12. <a id="ref-12"></a>Zhang, J., Wan, G., Gao, J., Ling, Z. “Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models.” *Pattern Recognition*, 2025, 162, 111432. doi:[10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). arXiv:[2502.05766](https://arxiv.org/abs/2502.05766). Prior; same group. [wiki: arxiv-2502.05766](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05766/article.md)
13. <a id="ref-13"></a>Seo, P. H., Nagrani, A., Schmid, C. “AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 22922-22931. doi:[10.1109/CVPR52729.2023.02195](https://doi.org/10.1109/CVPR52729.2023.02195). arXiv:[2303.16501](https://arxiv.org/abs/2303.16501). Prior. [wiki: cvf-seo23-avformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-seo23-avformer/article.md)
14. <a id="ref-14"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). [later] [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
15. <a id="ref-15"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)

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
- [`components/M03/modality-dropout-training.csv`](../../components/M03/modality-dropout-training.csv): M03 topic "modality-dropout-training", every candidate paper with its decision (1526 slot-filled, 21 pattern match, usual design in 38, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication](../decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication/) (2025). First decoder of attempted Chinese handwriting into text (91.1% in a closed 1000-character library, offline); open-vocabulary output reaches 52.2%; code selects checkpoints on the test character.
- [Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined](../distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined/) (2025). Exploratory comparison of EEG theta-band functional connectivity across perceived, spoken, whispered and imagined speech in ten healthy subjects; no recognition performance is measured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
