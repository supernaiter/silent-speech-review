# MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition

Umberto Cappellazzo, Minsu Kim, Pingchuan Ma, Honglie Chen, Xubo Liu, Stavros Petridis, Maja Pantic. NeurIPS, 2025. [doi:10.52202/085713-1336](https://doi.org/10.52202/085713-1336) [arXiv:2510.04136](https://arxiv.org/abs/2510.04136)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 and LRS3 speech | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; task prompt | Text labels |  | ● Standard |
| M03 Train / calibrate | Sparse experts beside a frozen LLM; one router for all rates | LoRA on a frozen LLM (Llama-AVSR, Llama-MTSK) |  | ▲ Ahead (15 of 16 matched cells lower than Llama-MTSK (Tables 1, 6).) |
| M04 Use-time act | Voiced; babble in training | Voiced speech |  | ● Standard (Noise test against Llama-MTSK MS only (Table 2).) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard |
| M06 Decoding | One LLM for four token-rate pairs; average pooling | Fixed rate per model; one prior multi-rate LLM recogniser |  | ● Standard (As in [@cappellazzo2025mtsk].) |
| M07 Runtime aids | No external LM; beam width 15 | No external LM |  | ● Standard |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2/LRS3 test sets | Public split |  | ● Standard |
| M12 Evaluation | No seeds or intervals | No spread reported |  | ● Standard (8B lead on LRS3 0.0 to 0.2 points (Table 6).) |
| M13 Hardware & limits | Active parameters, TFLOPs, timing; no memory | FLOPs and latency rarely reported |  | ● Standard (Table 8 WER column matches Table 1 (16,5).) |

</details>

## Verdict

At publication MoME [[1]](#ref-1) set the best one-model, four-rate LLM AVSR result, 2.9% LRS3 WER at the coarsest pair (16,5) against 3.5% for the best prior such model, Llama-MTSK MSS [[2]](#ref-2) (same encoders, LLM and 433 h; Table 1), still the lowest under that condition (Appendix); at its finest pair (4,2) with Whisper-medium and Llama 3.1-8B it is only level, 0.9%, with MMS-LLaMA [[3]](#ref-3) on the same 433 h, which uses a 3B LLM and about 3.5 tokens per second. The gain is carried by M03, sparse experts beside the frozen LLM with one router for all rates in place of per-scale LoRA: ahead by matched result, lower than the best Llama-MTSK variant in 15 of 16 cells over two datasets and three LLM sizes<!--calc-->; neither earlier mixture-of-experts AVSR model [[4]](#ref-4), [[5]](#ref-5) uses an LLM or several rates (Appendix). M06, one model for four rate pairs, is standard, Llama-MTSK's design. With the 8B LLM on LRS3 the lead is 0.0 to 0.2 points with no repeated runs<!--calc-->, and the abstract's "state-of-the-art performance across AVSR, ASR, and VSR tasks" holds only against the authors' own LoRA baselines; against other systems the paper claims only "competitive WER results" (Sec. 4.2).

## Against the field, component by component

### M03 Training: sparse experts beside a frozen LLM, one router for all rates

**Usual approach:** among LLM recognisers, LoRA on a frozen LLM, as in Llama-AVSR [[6]](#ref-6) and Llama-MTSK [[2]](#ref-2), Llama-MTSK per scale (SS), shared (MS) or both (MSS); of 510 earlier VSR and AVSR studies, 13 mention LoRA (Appendix). Two earlier AVSR models use experts, EVA by replicating "the FFNs from the pretrained ASR" model [[4]](#ref-4) (Sec. 3) and MoHAVE by replacing "every feed-forward network (FFN) layer" of its decoder [[5]](#ref-5) (App. A); neither has an LLM or several token rates, and none of the 510 shares a router across rates (Appendix). Outside AVSR, expert mixtures on frozen backbones predate MoME (its Sec. 2.1, refs. 13 and 54-56, one by its first author), so what is new is the AVSR use and one router across token rates.

**State of the art:** for LRS3 AVSR with an LLM recogniser, MMS-LLaMA [[3]](#ref-3) (2025) reports 0.9% with 433 h and 0.72% with 1,759 h (Table 1) at about 3.5 tokens per second; MoME matches 0.9% only at (4,2), about 24 tokens per second (560 tokens for a 23-s input, Table 5)<!--calc-->, so the single-rate prior is ahead on tokens. Llama-SMoP [[7]](#ref-7) [concurrent] puts experts in the projector, at one rate.

Against the best Llama-MTSK variant per cell, MoME-23/4-MHSA is lower in all 8 cells of Table 1, by 2.1 points (33% relative) on LRS2 at (16,5), 4.3% against 6.4%, and by 0.6 points (17%) on LRS3, 2.9% against 3.5%<!--calc-->; in Table 6 it is lower in 7 of 8 and ties at LRS3 (4,2)<!--calc-->. Labels and recipe match: same training sets, 10 epochs with AdamW (App. A.3; [[2]](#ref-2) Sec. III-A). Without joint training, fixed-rate MoME-23/4-MHSA-I has 5.3% against Llama-AVSR's 8.1% on LRS2 at (16,5), though both have 3.3% on LRS3 at (16,2) (Table 1). Separate routers cost 0.7 points at LRS2 (16,2) and 0.0 to 0.3 elsewhere (Table 7)<!--calc-->. Verdict: ahead, by matched result on two datasets and three LLM sizes; the 8B lead on LRS3 is too small to rank without run spread.

### M06 Processing: one model for four token-rate pairs

**Usual approach:** a fixed token rate per model. Of 510 earlier studies, 23 name an LLM decoder and one LLM recogniser, Llama-MTSK [[2]](#ref-2), serves several rates (Appendix); earlier, the MultiRate Ensemble sampled its decimation factor "uniformly over a 1-9 range" [[8]](#ref-8) (Sec. 3). MoME keeps Llama-MTSK's rates and pooling (Sec. 4.1).

**State of the art:** Omni-AVSR [[9]](#ref-9) [concurrent] (2025) serves three tasks and four rate pairs from one model, 1.9% LRS3 WER at (16,5) with Whisper-medium and Llama 3.2-1B (Table IV), a pairing MoME does not report.

Verdict: standard; the change lies in M03.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt | Text labels | – | standard |
| M03 Training and adaptation | Sparse experts beside a frozen LLM; one router for all rates | LoRA on a frozen LLM (Llama-AVSR, Llama-MTSK) | [[3]](#ref-3) 0.9% LRS3 at 433 h, about 3.5 tokens/s; MoME 0.9% at (4,2) | ahead |
| M04 Use-time action | Voiced; babble in training | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | One LLM for four token-rate pairs; average pooling | Fixed rate per model; one prior multi-rate LLM recogniser | – | standard |
| M07 Lexicon and LM | No external LM; beam width 15 | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test sets | Public split | – | standard |
| M12 Evaluation | No seeds or intervals | No spread reported | – | standard |
| M13 Device and cost | Active parameters, TFLOPs, timing; no memory | FLOPs and latency rarely reported | – | standard |

## Where the claims outrun the evidence

- "All three MoME variants consistently outperform Llama-MTSK" (Sec. 4.2) [[1]](#ref-1): MoME-23/4-FFN has 4.0% on LRS3 at (16,2) and (16,5), against 3.2% and 3.5% for Llama-MTSK MSS, and ties SS at (4,5) (Table 1); at (16,2) it also trails fixed-rate MoME-23/4-MHSA-I (3.3%).
- Fig. 3 compares VSR only with the authors' own LoRA baselines under an unstated LLM; its lowest value, about 29%, is above Llama-AVSR's 25.3% (Llama 3.1-8B, encoder tuned, 433 h) [[6]](#ref-6) (Table II), so no VSR state of the art is shown.
- Noise robustness (Table 2) is tested against Llama-AVSR and Llama-MTSK MS, the weakest variant in three of four clean LRS2 cells (4.8% against 3.4% for SS at (4,2), Table 1), with the rate pair unstated.
- Table 8 is stated at (4,2) (App. E), but its WER column (4.1%, 3.6%, 2.9%) equals Table 1's LRS3 (16,5) values for Llama-AVSR, Llama-MTSK SS and MoME-23/4-MHSA, while the timed model is MoME-15/3-MHSA.
- Reduced memory, the first stated design goal (App. E), is not measured; the authors concede all experts "reside in memory" and inference takes "around 1.25x" the time (App. E, G). Table 1 counts active parameters only.

## What the field needs next

- M03: repeated runs at 8B on LRS3, where the lead is smallest.
- M13: total resident parameters and GPU memory per rate pair for MoME and Llama-MTSK SS and MSS.
- M06: token rates not seen in training.
- M04: noise tests against Llama-MTSK SS and MSS.

## Questions for the authors

- Were the Llama-AVSR and Llama-MTSK rows retrained or copied, and with which compression?
- What is the total parameter count, all experts and routers included?
- Which rate pair produced Table 2, and which model and rate the WER column of Table 8?
- Which LLM produced Fig. 3?

## Appendix: literature search

- Setting, the same for both topics: sentence-level VSR and AVSR with text output, LRS2 and LRS3 the shared benchmarks. Dated against 2025-10: prior before 2025-04, [concurrent] 2025-04 to 2026-04, [later] after 2026-04; month from the arXiv id, else the year of any version. Population: 739 unique studies without the target (prior 510, [concurrent] 62, [later] 34, date unresolved 133). Counts are keyword matches in the main text, related-work mentions included (upper bounds); versions count once.
- M03, llm-avsr-sparse-expert-adaptation. Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the main text says the recogniser is adapted (end-to-end or full fine-tuning, adapters, LoRA, frozen LLM, sparse mixture-of-experts layers with routed or shared experts, a router shared across token rates); a mixture-of-experts match counts as a design once its passage is read; grant names and work outside speech recognition are excluded. Counts: 1,526 unique studies slot-filled for M03; 740 unique studies pattern match. Prior (510): end-to-end wording 252 (architecture or training, not a design count), adapters 16, LoRA 13, frozen LLM 1, mixture of experts 6 matches with 2 designs (EVA [[4]](#ref-4), MoHAVE [[5]](#ref-5); the others a comparison in Llama-MTSK, two related-work mentions and a grant name), routed or shared experts 3 (EVA, MoHAVE, one outside speech recognition), shared router 0. [Concurrent]: mixture of experts 10 matches, designs Llama-SMoP [[7]](#ref-7) and a thesis containing MoHAVE; shared router 1, an attribution study describing Llama-SMoP. Recall sample: 22 studies outside the population with mixture-of-experts wording, none sharing experts across token rates of a recogniser. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (prior), [[7]](#ref-7) ([concurrent]), [[3]](#ref-3) (state of the art). Known-item recall 1.0.
- M06, llm-avsr-token-rate-elasticity. Inclusion rule: the same VSR and AVSR population classified by how the main text sets the token or frame sequence length given to the decoder, dated against 2025-10, plus sparse experts that run inside the LLM at every rate. Counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match. Prior (510): LLM decoder 23, Matryoshka 1 and elastic inference 1 (both Llama-MTSK), FLOPs 19, latency 75; one-model multi-rate designs 2 (Llama-MTSK, MultiRate Ensemble [[8]](#ref-8)). [Concurrent]: Matryoshka 7 matches (Omni-AVSR [[9]](#ref-9), Llama-SMoP and reference-list citations), elastic inference 1 (Omni-AVSR). [Later]: Matryoshka 2, none with a matched comparison. Read: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3) (prior), [[9]](#ref-9) (state of the art, [concurrent]). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.52202/085713-1336](https://doi.org/10.52202/085713-1336). arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). First public as arXiv:2510.04136 (2025-10); text read: v1 (5 Oct 2025). [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
2. <a id="ref-2"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Prior; same group; deciding prior for M03 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
3. <a id="ref-3"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). Prior; state of the art for full-rate LRS3 AVSR with an LLM recogniser. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
4. <a id="ref-4"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Prior; deciding prior for M03. [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
5. <a id="ref-5"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Prior; deciding prior for M03. [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; same group; the target's fixed-rate baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Same group. [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md)
8. <a id="ref-8"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior; earlier one-model multi-rate VSR design. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)
9. <a id="ref-9"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). Same group. [concurrent] [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md) [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md)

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
- [`components/M03/llm-avsr-sparse-expert-adaptation.csv`](../../components/M03/llm-avsr-sparse-expert-adaptation.csv): M03 topic "llm-avsr-sparse-expert-adaptation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
