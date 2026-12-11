# Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs

Anand, Umberto Cappellazzo, Stavros Petridis, Maja Pantic. IEEE ICASSP, 2026. [doi:10.1109/icassp55912.2026.11463794](https://doi.org/10.1109/icassp55912.2026.11463794) [arXiv:2510.22603](https://arxiv.org/abs/2510.22603)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 and LRS3 speech | Voiced speech |  | ● Standard (Llama-AVSR data lineage.) |
| M02 Teacher signal | Transcripts; task prompt | Text labels |  | ● Standard (No pseudo-labels or extra corpora.) |
| M03 Train / calibrate | LoRA fine-tuning plus a squared-cosine penalty between BOS and every other token, layers 2 to L-1 | Next-token cross-entropy alone on the LLM decoder | 8 of 8 | ▲ Ahead (No earlier LLM-decoder VSR/AVSR recogniser has a loss on LLM hidden states; gains at the highest rate of each task, measured against weak per-rate baselines.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard (No noise condition tested.) |
| M05 Sensing | Mouth video plus audio; AV-HuBERT and Whisper, sizes not stated | Camera plus microphone |  | ● Standard (Encoders from Llama-AVSR.) |
| M06 Decoding | Average pooling at fixed rates; LLM decoder | Fixed rate per model |  | ● Standard (Llama-AVSR compression; one model per rate.) |
| M07 Runtime aids | No external LM | No external LM |  | ● Standard (LLM decoder only.) |
| M08 Output | Text | Text |  | ● Standard (Transcripts.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 test for ASR and AVSR; LRS3 test for VSR | Public split |  | ● Standard (Partition and labelled hours not stated.) |
| M12 Evaluation | One run per cell; weight chosen as best of three on unnamed data | No run spread (8 of 8 LLM recognisers) |  | ● Standard (Selection by result undoes the low-rate improvement claim (Sec. 1).) |
| M13 Hardware & limits | No inference cost; training overhead called negligible, not measured | Cost rarely measured |  | ● Standard (No training time or memory reported.) |

</details>

## Verdict

At its headline condition, LRS2 AVSR at audio-video compression (16,5) with Llama 3.2-3B, the paper's 3.72% WER [[1]](#ref-1) has no matched earlier result: the best earlier values at (16,5), both from the same group, are 6.4% with Whisper Small and the same LLM and 2.9% with Whisper medium and Llama 3.1-8B [[2]](#ref-2), and the paper does not state its Whisper size, though following the Llama-AVSR recipe (Sec. 5) implies Whisper medium, which makes 2.9% with a larger LLM the nearest earlier value<!--calc-->; today [concurrent] MoME reaches 2.2% under the second condition [[3]](#ref-3). The one changed component, a training penalty that pushes every non-BOS hidden state of the LLM away from the BOS direction, is ahead by design: none of the eight earlier LLM-decoder VSR/AVSR recognisers has a loss on LLM hidden states (Appendix). Its benefit is weaker than claimed: the 11.11-point VSR gain starts from a 45.19% baseline that [concurrent] Omni-AVSR reports at 29.5% with a smaller LLM [[4]](#ref-4). The weight λ is the best of three values on unnamed data with one run per cell, so the 0.01 to 0.04-point low-rate gains do not support "improves WER across ASR, VSR, and AVSR, even under high compression" (Sec. 1; the abstract limits it to high compression), and a loss acting on every token (Sec. 4.1) leaves untested the claim that intermediate sinks are detrimental (Sec. 5.1).

## Against the field, component by component

### M03 Training: a BOS-decorrelation loss during LoRA fine-tuning

**Usual approach:** next-token cross-entropy alone on the LLM decoder, in all eight earlier LLM-decoder VSR/AVSR recognisers, none with a loss on LLM hidden states or attention (Appendix). Llama-AVSR [[5]](#ref-5), the target's baseline, trains only projectors and LoRA (Sec. II); extra losses elsewhere sit outside the LLM, on a speech-rate predictor in MMS-LLaMA [[6]](#ref-6) or as encoder CTC in Zero-AVSR [[7]](#ref-7) and VALLR [[8]](#ref-8).

**State of the art:** [concurrent] MoME [[3]](#ref-3) (2025) reaches 2.2% at (16,5) on LRS2 with Whisper medium and Llama 3.1-8B (Table 6) and 4.2% with Whisper-small and Llama 3.2-3B (Table 1); the target's 3.72% sits between, matched to neither.

ACT [[9]](#ref-9), training-free but with inference overhead (Sec. 1), gives 12.81% against the loss's 11.50% on ASR at rate 32 and 4.08% against 3.72% on AVSR at (16,5) (Table 2). At the highest rate of each task the loss gains 1.42 points on ASR (11% relative), 0.43 on AVSR (10%) and 11.11 on VSR (25%)<!--calc-->, with one LLM over three tasks and two datasets. Verdict: ahead by design (Appendix); the gain on a sound baseline is not shown.

### M12 Evaluation: λ chosen by result, one run per cell

**Usual approach:** none of the eight earlier LLM-decoder recognisers reports a spread over runs (Appendix); the target follows them.

**State of the art:** [concurrent] USR 2.0 [[10]](#ref-10) (2026) reports mean and standard deviation over three seeds for its low-resource LRS3 results (App. Table 13).

This undoes a named conclusion. λ is the value in {10, 100, 10,000} "that yields the best performance" (Sec. 4.2), on unnamed data, so each decorrelation cell is the best of three trained models against one base model<!--calc-->. Gains of 0.01 points on ASR at rate 4 and 0.04 and 0.02 on AVSR at (1,1) and (4,2) (Table 1) are within what picking the best of three trained models could yield with no effect at all<!--calc-->, and do not carry "improves WER across ASR, VSR, and AVSR, even under high compression" or "consistent WER improvements" (Secs. 1, 6); the authors themselves say performance "remains comparable to the baseline at lower compression rates" (Sec. 5.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt | Text labels | – | standard |
| M03 Training and adaptation | LoRA fine-tuning plus a squared-cosine penalty between BOS and every other token, layers 2 to L-1 | Next-token cross-entropy alone on the LLM decoder (8) | [[3]](#ref-3) 2.2% LRS2 AVSR at (16,5), Whisper medium, Llama 3.1-8B [concurrent] | ahead |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio; AV-HuBERT and Whisper, sizes not stated | Camera plus microphone | – | standard |
| M06 Processing and decoding | Average pooling at fixed rates; LLM decoder | Fixed rate per model | – | standard |
| M07 Lexicon and LM | No external LM | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 test for ASR and AVSR; LRS3 test for VSR | Public split | – | standard |
| M12 Evaluation | One run per cell; weight chosen as best of three on unnamed data | No run spread (8 of 8 LLM recognisers) | [[10]](#ref-10) three seeds, low-resource ablation [concurrent] | standard |
| M13 Device and cost | No inference cost; training overhead called negligible, not measured | Cost rarely measured | – | standard |

## Where the claims outrun the evidence

- The VSR gain is measured from a weak baseline. Llama-MTSK [[2]](#ref-2) already cut per-rate Llama-AVSR VSR WER by more than 10 points at the highest rate on LRS3 with Llama 3.2-3B (Sec. III-C); [concurrent] Omni-AVSR [[4]](#ref-4) reports Llama-AVSR at LRS3 VSR rate 5 at 29.5% with Llama 3.2-1B (Table I), 15.69 points below the target's base<!--calc-->, and below its 34.08% after the loss.
- "Intermediate attention sinks are detrimental to model robustness under compression" (Sec. 5.1) is untested: the loss penalises every non-BOS token (Sec. 4.1), sinks after training are called mitigated with no measure (Sec. 5.1), and no ablation penalises sink tokens only. v3 adds a hedged mechanism, "potentially contributing to degraded performance" (Sec. 3.1), yet keeps "These results demonstrate" for this claim in Sec. 5.1.
- Attention maps cover three settings (Fig. 1a-c), but the massive-activation, cosine and rotation analyses that carry the causal account are shown only for Llama-AVSR (16,5) (Figs. 1d, 2-4); "similar trends" for two other LLMs (Sec. 5) come without numbers.
- "Negligible computational overhead" (Sec. 4.2) is not measured.

## What the field needs next

- M03: the loss on a sound baseline (Llama-MTSK or MoME), on LRS2 and LRS3 for all three tasks, not one dataset per task (Sec. 5.1).
- M03: a sink-only penalty against the all-token penalty, with sink counts after training, to test the causal claim.
- M12: λ chosen on a validation split and three seeds per cell.

## Questions for the authors

- Which Whisper size, labelled hours and test partitions produced Tables 1 and 2?
- On which data was λ selected, and which value won in each cell?
- Why is the rate-5 VSR baseline at 45.19% when the same group's Llama-AVSR reaches 29.5% at that rate with Llama 3.2-1B [[4]](#ref-4)?

## Appendix: literature search

- Setting, the same for every slot: sentence-level VSR and AVSR with text output, LRS2 and LRS3 the shared benchmarks. Dated against 26 Oct 2025: prior before 26 Apr 2025, [concurrent] 26 Apr 2025 to 26 Apr 2026, [later] after; month from the arXiv id, with the four April 2025 studies of the population dated before 26 April by arXiv id and counted prior; else the year of any version (2025 and 2026 without a month: date unresolved). The target's three records are excluded.
- M03, llm-decoder-hidden-state-regularisation-avsr. Inclusion rule: VSR/AVSR systems with a WER, CER or accuracy result; the prior studies whose main text names an LLM are labelled one by one as LLM-decoder recogniser, LLM post-hoc correction, training-free prompting, or no LLM decoder, and each recogniser by the losses applied in training. Boundary: post-hoc correction and prompting are excluded; losses on encoders or separate predictors are not LLM hidden-state losses; versions count once. Record counts: 1,526 unique studies slot-filled for M03; 740 unique studies pattern match for the VSR/AVSR population, 739 without the target (514 prior, 58 [concurrent], 34 [later], 133 date unresolved); 51 prior studies name an LLM, an LLM family or GPT (keyword matches), labelled: 8 LLM-decoder recognisers [[5]](#ref-5), [[2]](#ref-2), [[11]](#ref-11), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[12]](#ref-12), [[13]](#ref-13); 3 post-hoc correction; 1 training-free prompting; 39 without an LLM decoder (GPT-2 or GPT-3 rescoring, LLM-generated glosses or filters, mentions); 0 unclassified. Usual design (confirmed, 8 of 8): next-token cross-entropy on the LLM; LLM hidden-state loss 0 of 8. Attention sinks or massive activations: 0 of 514 prior studies. Cosine-similarity or decorrelation losses: 3 prior keyword matches, labelled as an audio-memory reconstruction loss, a speaker-embedding loss in video-to-speech and a siamese encoder loss in disfluency detection; none on decoder tokens. Whole-collection check (7,388 unique studies, main text): attention sink, massive activation or decorrelation loss outside the target in 6 records, all examined: an attribution study citing the target (2026-03), a neural speech decoder with a decorrelation loss between encoders (2026-05), and an fMRI study using "massive activations" for brain responses. Target reference list: its LLM recognisers are among the eight or [concurrent] (Llama-SMoP [[14]](#ref-14), MoME [[3]](#ref-3)); its sink remedies are text-only LLM work, ACT [[9]](#ref-9) the closest, applied at inference. Read: [[5]](#ref-5), [[2]](#ref-2) (prior); [[3]](#ref-3), [[4]](#ref-4) (state of the art, [concurrent]); the other six recognisers at the matching passage. Known-item recall 1.0 (3 of 3).
- M12: the same 8 labelled recognisers; run spread reported in 0 of 8. State of the art read: [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Anand, Cappellazzo, U., Petridis, S., Pantic, M. “Mitigating Attention Sinks and Massive Activations in Audio-Visual Speech Recognition with LLMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 17942–17946. doi:[10.1109/icassp55912.2026.11463794](https://doi.org/10.1109/icassp55912.2026.11463794). arXiv:[2510.22603](https://arxiv.org/abs/2510.22603). First public as arXiv:2510.22603v1 (26 Oct 2025); v3 (27 Jan 2026) keeps the Table 1 and 2 values. [wiki: arxiv-2510-22603-atsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-atsink/article.md) [wiki: arxiv-2510-22603-attsink](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22603-attsink/article.md) [wiki: arxiv-2510.22603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22603/article.md)
2. <a id="ref-2"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Prior; same group; best earlier results at the target's rate pair; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
3. <a id="ref-3"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.52202/085713-1336](https://doi.org/10.52202/085713-1336). arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). Same group; state of the art at (16,5). [concurrent] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
4. <a id="ref-4"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). Same group. [concurrent] [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md)
5. <a id="ref-5"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; same group; the target's baseline; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; LLM recogniser labelled for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, M., Kim, C. W., Petridis, S., Ro, Y. M. “Zero-AVSR: Zero-Shot Audio-Visual Speech Recognition with LLMs by Learning Language-Agnostic Speech Representations.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/iccv51701.2025.00630](https://doi.org/10.1109/iccv51701.2025.00630). arXiv:[2503.06273](https://arxiv.org/abs/2503.06273). Prior; LLM recogniser labelled for M03; shares authors. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-avsr-zero-shot-audio-visual-speech-recognition-with-llms-by-learning-language-agnostic-speech-r) [wiki: arxiv-2503.06273](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06273/article.md) [wiki: cvf-yeo25-zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-yeo25-zeroavsr/article.md) [wiki: iccv25-yeo_zeroavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-yeo_zeroavsr/article.md)
8. <a id="ref-8"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. doi:[10.1109/iccv51701.2025.00273](https://doi.org/10.1109/iccv51701.2025.00273). arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). Prior; LLM recogniser labelled for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
9. <a id="ref-9"></a>Yu, Z., Wang, Z., Fu, Y., Shi, H., Shaikh, K., Lin, Y. C. “Unveiling and Harnessing Hidden Attention Sinks: Enhancing Large Language Models without Training through Attention Calibration.” *International Conference on Machine Learning (ICML)*, 2024. arXiv:[2406.15765](https://arxiv.org/abs/2406.15765). Prior; text-only LLMs; the target's comparison method (target Table 2).
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Shares an author (S. Petridis). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; LLM recogniser labelled for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
12. <a id="ref-12"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *Interspeech 2024 Satellite Workshop on Synthetic Data's Transformative Role in Foundational Speech Models (SynData4GenAI)*, 2024. doi:[10.21437/syndata4genai.2024-7](https://doi.org/10.21437/syndata4genai.2024-7). arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior; LLM recogniser labelled for M03. [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
13. <a id="ref-13"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *AAAI Conference on Artificial Intelligence*, 2025, 9472–9480. doi:[10.1609/aaai.v39i9.33026](https://doi.org/10.1609/aaai.v39i9.33026). arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Prior; LLM recogniser labelled for M03. [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
14. <a id="ref-14"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Same group. [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md)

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
- [`components/M03/llm-decoder-hidden-state-regularisation-avsr.csv`](../../components/M03/llm-decoder-hidden-state-regularisation-avsr.csv): M03 topic "llm-decoder-hidden-state-regularisation-avsr", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
