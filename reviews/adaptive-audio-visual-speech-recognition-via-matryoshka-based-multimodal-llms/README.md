# Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs

Umberto Cappellazzo, Minsu Kim, Stavros Petridis. IEEE ASRU, 2025. [doi:10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763) [arXiv:2503.06362](https://arxiv.org/abs/2503.06362)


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
| M03 Train / calibrate | Loss over all scales; MS, SS or MSS LoRA; frozen encoders and LLM | End-to-end or full fine-tuning | 219 of 445 | ● Standard (Frozen-encoder LoRA recipe; sampled multi-rate training in [@koumparoulis2020mre]; authors concede no best layout (Sec. III-C).) |
| M04 Use-time act | Voiced; babble in training | Voiced speech |  | ● Standard (Test-time noise condition not stated.) |
| M05 Sensing | Mouth video plus audio | Camera plus microphone |  | ● Standard (Llama-AVSR encoders.) |
| M06 Decoding | One LLM for four token-rate pairs | Fixed rate per model; one prior multi-rate VSR model |  | ● Standard (Multi-rate one-model VSR in [@koumparoulis2020mre]; new here: LLM decoder, joint audio-video rates, per-rate projectors and LoRA.) |
| M07 Runtime aids | No external LM | No external LM |  | ● Standard (–) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | LRS2/LRS3 test; partition unnamed | Public split |  | ● Standard (–) |
| M12 Evaluation | No spread; Sec. III-B contradicts Tables I and II | No spread reported (at least 153 of 195) |  | ● Standard (LRS3 margins of one or two tenths without seeds.) |
| M13 Hardware & limits | TFLOPs from an assumed input; no latency | FLOPs rarely reported |  | ● Standard (Encoder share of TFLOPs not stated.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes two components. In M06 one LLM-based AVSR model serves four audio-video token-rate pairs chosen at inference; this is standard, because the MultiRate Ensemble [[2]](#ref-2) already served several frame rates from one VSR model (Sec. 3), and the design follows Matryoshka vision-language models [[3]](#ref-3), [[4]](#ref-4), as the authors state; their scoped claim, "the first Matryoshka-based Multimodal LLM" for AVSR (Abstract), holds. M03, LoRA on a frozen-encoder LLM, is standard; the authors concede that no LoRA layout wins everywhere. SS matches or beats the per-rate models in 13 of 16 cells, MSS in 8 and MS in 7 (inference), with no spread. Sec. III-B contradicts Tables I and II.

## Against the field, component by component

### M06 Processing: one model for several token rates

**Usual approach:** a rate fixed before training, as the authors say of LLM speech recognisers, which "decide the compression rate to apply beforehand" (Sec. II-B). Of 445 prior VSR/AVSR studies, 2 decode with an LLM (pattern match, Appendix); VSP-LLM [[5]](#ref-5) deduplicates by content (about 50%, Sec. 1). The same group's Llama-AVSR [[6]](#ref-6) fixes K per model (Sec. II). MMS-LLaMA [[7]](#ref-7) [concurrent] adjusts its query count per input, yet a new budget needs "retraining for each specific token rate" [[8]](#ref-8) (Sec. 2.3). One prior design serves several rates: the MultiRate Ensemble [[2]](#ref-2) samples its decimation factor "uniformly over a 1-9 range" in training (Sec. 3) and runs one VSR model at five rates, 44.86% to 53.67% WER on TCD-TIMIT (Table 2).

**State of the art:** MoME [[8]](#ref-8) [later] (2025, same group), one model on the same rates and backbone, reaches 1.8/1.7/2.9/2.9% LRS3 WER against Llama-MTSK SS's 2.3/2.2/3.3/3.6% (Table 1): 0.7 points, 19% relative, lower at (16,5) (inference).

Over two encoder–LLM setups (Tables I and IV), SS matches or beats the per-rate model in 13 of 16 cells, 9 lower and 4 tied, 8 within 0.1 point; MSS does so in 8, MS in 7 (inference). MS trails at every LRS2 pair in Table I, and MoME finds it worse than Llama-AVSR at every babble SNR on LRS2 (Table 2; rate pair not given). Verdict: standard; new are the LLM decoder, joint audio-video rates and per-rate projectors and LoRA.

### M03 Training: one loss over all scales, three LoRA layouts

**Usual approach:** of 445 prior VSR/AVSR studies, 219 name end-to-end or full fine-tuning and 5 name LoRA (pattern match, upper bounds, Appendix), among them VSP-LLM's QLoRA [[5]](#ref-5); the target keeps Llama-AVSR's LoRA-tuned decoder [[6]](#ref-6). Training one model over sampled rates was done in [[2]](#ref-2) (Sec. 3); a scale-averaged loss with scale-specific LoRA has no prior match (Appendix).

**State of the art:** MoME [[8]](#ref-8) [later] (2025) replaces LoRA with sparse Matryoshka experts on the same backbone and is lower at every rate pair, 4.3% against SS's 6.4% on LRS2 at (16,5) (Table 1).

Best layout: SS on LRS2 in Table I, MS on LRS2 in Table II (2.1% against 2.4%), MSS on LRS3 at (16,2) and (16,5) in Table I; the authors concede "no single approach is superior across all configurations" (Sec. III-C). Verdict: standard, by the frozen-encoder LoRA recipe.

### M12 Evaluation: no spread, Sec. III-B against the tables

**Usual approach:** at least 153 of 195 prior AVSR studies give WER without seeds or intervals (pattern match, Appendix); so does the target.

**State of the art:** USR 2.0 [[9]](#ref-9) [later] (2026) gives mean and standard deviation over three seeds in a low-resource LRS3 ablation (App. Table 13).

"SS outperforms all other approaches across all rates" on LRS2 (Sec. III-B), but at (4,5) the per-rate model has 4.5% and SS 4.7% (Table I). On LRS3 "its SS variant surpassing Llama-AVSR" (Sec. III-B) meets a 0.9% tie in Table II. The authors concede the LRS2 gap to systems trained on at least 1982 hours (Sec. III-B). Verdict: standard.

### M13 Cost: token counts from an assumed input

**Usual approach:** FLOPs are named in 15 and latency in 65 of 445 prior VSR/AVSR studies (pattern match, Appendix); the target gives TFLOPs (Fig. 5).

**State of the art:** MoME [[8]](#ref-8) [later] (2025) times a 23-s input on an L40 GPU: 12.75 s at 1,673 tokens, 6.74 s at 184 (Table 5).

The 8.6× is an assumed 757-token input (500 audio, 250 video, 7 prompt tokens) over 88 tokens (Sec. III-C); encoder share of TFLOPs unstated. MoME's time falls to 0.53 at a 9.1-fold token cut (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt | Text labels | – | standard |
| M03 Training and adaptation | Loss over all scales; MS, SS or MSS LoRA; frozen encoders and LLM | End-to-end or full fine-tuning (pattern match 219) | [[8]](#ref-8) 4.3% against 6.4% on LRS2 at (16,5) [later] | standard |
| M04 Use-time action | Voiced; babble in training | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | One LLM for four token-rate pairs | Fixed rate per model; one prior multi-rate VSR model | [[8]](#ref-8) 2.9% against 3.6% at (16,5), same backbone [later] | standard |
| M07 Lexicon and LM | No external LM | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2/LRS3 test; partition unnamed | Public split | – | standard |
| M12 Evaluation | No spread; Sec. III-B contradicts Tables I and II | No spread reported (at least 153 of 195) | [[9]](#ref-9) three seeds, low-resource ablation [later] | standard |
| M13 Device and cost | TFLOPs from an assumed input; no latency | FLOPs rarely reported | [[8]](#ref-8) measured latency, L40 GPU [later] | standard |

## Where the claims outrun the evidence

- The contributions claim results "consistently exceeding the performance of models independently trained at specific compression levels" [[1]](#ref-1); SS does so in 13 of 16 cells, MSS in 8, MS in 7 (inference). The authors note the ASR exception at rate 20 and SS's weaker low-rate ASR (Appendix).
- The authors attribute high-rate gains to joint training (Sec. III-C), but each example passes every scale and each baseline one, with baseline epochs unstated [[1]](#ref-1) (inference).
- Tables I and IV name no compression operator; Fig. 7 has (16,4) for (16,5) [[1]](#ref-1).

## What the field needs next

- M06: untrained rates, against per-rate models with matched compute.
- M03: seeds for MS, SS and MSS.
- M13: measured latency and memory per rate pair.
- M12: LRS2 at matched labelled hours.

## Questions for the authors

- Which compression operator produced Tables I and IV, and which LoRA projections were adapted?
- Which test partitions and seeds were used?
- Do Fig. 5 TFLOPs include the encoders?
- How many epochs did each Llama-AVSR baseline train?

## Appendix: literature search

- Setting, the same for every topic: sentence-level VSR and AVSR with text output, LRS2 and LRS3 the shared benchmarks. Dated against 2025-03: prior before 2024-09, [concurrent] 2024-09 to 2025-09, [later] after 2025-09; month from the arXiv id, else the year of any version (2024 and 2025 without a month: date unresolved). The same group's Llama-AVSR (2024-09), the target's baseline, is tallied under [concurrent]. Counts are full-text pattern matches, related-work mentions included (upper bounds); versions count once; the target is excluded.
- M06, llm-avsr-token-rate-elasticity. Inclusion rule: VSR and AVSR systems with a WER, CER or accuracy result, classified by how the full text sets the token or frame sequence length given to the decoder (LLM decoder, compression rate on tokens or frames, one model serving several token or frame rates: Matryoshka, elastic inference, multi-rate or decimation-factor wording, LoRA, FLOPs and latency); prior and [concurrent] matches count as designs once their passage is read; vision-language Matryoshka models [[3]](#ref-3), [[4]](#ref-4) are outside the population; the target cites them. Ledger counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match (739 without the target; prior 445, [concurrent] 62, [later] 103, date unresolved 129). Prior: multi-rate wording 4 hits, 1 design [[2]](#ref-2) (the others a review citing it, gesture recognition, keyword-spotting operating points); Matryoshka 0; elastic inference 0; compression rate 2 hits (0 designs); LLM decoder 8 hits (2 systems); LoRA 5; FLOPs 15; latency 65. [Concurrent]: Matryoshka 1 (Llama-SMoP [[10]](#ref-10), citing the target); elastic inference 0; compression rate 2 (Llama-AVSR; Llama-SMoP at one rate). [Later]: Matryoshka 9, elastic inference 2. Matryoshka or elastic-inference wording in any full text, all signal types: the target, Llama-SMoP and work from 2025-10 on. Read: [[2]](#ref-2), [[5]](#ref-5) (prior; VSP-LLM shares an author), [[6]](#ref-6), [[7]](#ref-7) ([concurrent]), [[8]](#ref-8) (state of the art). Known-item recall 1.0.
- M03, frozen-encoder-parameter-efficient-training-vsr (published table, appended). Inclusion rule: the published rule (training regime named in the full text of the same VSR/AVSR population), dated against 2025-03, plus a loss averaged over token scales and scale-specific LoRA; modality- or task-specific adapters do not count as scale-specific. Ledger counts: 1,526 unique studies slot-filled for M03; 740 unique studies pattern match. Prior (445): end-to-end or full fine-tuning 219, frozen encoder 20, adapters or prompt tuning 17, LoRA 5 (two same-author studies: VSP-LLM and a prompt-tuned speaker-adaptive VSR), multi-scale loss 0, scale-specific LoRA 0. Read: [[2]](#ref-2), [[6]](#ref-6) (prior), [[8]](#ref-8) (state of the art). Known-item recall 1.0.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the published rule (AVSR studies classified by additive-noise, babble and run-variability protocol named in the full text). Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique studies pattern match (348 without the target; prior 195, [concurrent] 33, [later] 61, date unresolved 59). Prior: run variability 42 (upper bound, so at least 153 without), LRS3 61, LRS2 58, babble or NOISEX 71, LRS3 with a variability hit 12. Read: [[9]](#ref-9) (state of the art), [[8]](#ref-8) (Table 2). Known-item recall 1.0.
- M13: FLOPs and latency counts come from the M06 population above; state of the art read: [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). First public as arXiv:2503.06362 (2025-03); text read: v2 (6 Aug 2025). [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
2. <a id="ref-2"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020, 3510–3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior; deciding prior for M06. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)
3. <a id="ref-3"></a>Cai, M., Yang, J., Gao, J., Lee, Y. J. “Matryoshka Multimodal Models.” *International Conference on Learning Representations (ICLR)*, 2025. arXiv:[2405.17430](https://arxiv.org/abs/2405.17430). Prior; vision-language; cited by the target (target reference list).
4. <a id="ref-4"></a>Hu, W., Dou, Z., Li, L. H., Kamath, A., Peng, N., Chang, K. “Matryoshka Query Transformer for Large Vision-Language Models.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2405.19315](https://arxiv.org/abs/2405.19315). Prior; vision-language; cited by the target (target reference list).
5. <a id="ref-5"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; shares an author (M. Kim). [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
6. <a id="ref-6"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Same group's earlier paper and the target's baseline; first public 2024-09, tallied under [concurrent]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
8. <a id="ref-8"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.52202/085713-1336](https://doi.org/10.52202/085713-1336). arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). Same group. [later] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)
9. <a id="ref-9"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
10. <a id="ref-10"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Same group. [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md)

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
- [`components/M03/frozen-encoder-parameter-efficient-training-vsr.csv`](../../components/M03/frozen-encoder-parameter-efficient-training-vsr.csv): M03 topic "frozen-encoder-parameter-efficient-training-vsr", every candidate paper with its decision (1526 slot-filled, 740 pattern match, usual design in 193, 3 read in full)
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (M02, new) and a NAM-video corpus (M05) are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource](../landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource/) (2025). Lip-landmark graph plus pixel fusion is a standard design (2020 precedent); the 0.90-point low-data gain comes from one unseeded run, and LRW 91.69% stays below 95.0%.
- [Large Language Models are Strong Audio-Visual Speech Recognition Learners](../large-language-models-are-strong-audio-visual-speech-recognition-learners/) (2025). Llama-AVSR is a strong engineering result but not a new design: VSP-LLM already had a frozen-encoder LoRA LLM decoder; SOTA margins have no spread and under 0.1 WER points.
- [LipDiffuser: Lip-to-Speech Generation with Conditional Diffusion Models](../lipdiffuser-lip-to-speech-generation-with-conditional-diffusion-models/) (2025). Diffusion decoder with per-frame MP-FiLM (M06) and audio-only pretraining (M02) are standard; quality and speaker-similarity leads rest on enhanced targets and a clean-reference enrollment.
- [LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning](../lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear/) (2025). Mandarin lip-to-speech whose gain over Intelligible matches its English-initialization ablation; the tone components move CER little with no repeats reported, and pitch removal leaves TER at 40.9%.
- [MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens](../mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens/) (2025). MMS-LLaMA cuts LLM tokens; duration-scaled Q-Former tokens and token shortening had precedents, the rate-conditioned count is untested beyond one benchmark, and SOTA margins have no spread.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
