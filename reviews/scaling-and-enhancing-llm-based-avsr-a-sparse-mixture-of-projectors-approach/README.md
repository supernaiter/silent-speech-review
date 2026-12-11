# Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach

Umberto Cappellazzo, Minsu Kim, Stavros Petridis, Daniele Falavigna, Alessio Brutti. Interspeech, 2025. [doi:10.21437/Interspeech.2025-111](https://doi.org/10.21437/Interspeech.2025-111) [arXiv:2505.14336](https://arxiv.org/abs/2505.14336)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 speech | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; task prompt | Text labels |  | ● Standard |
| M03 Train / calibrate | Frozen encoders; LoRA on the LLM; projector trained with load-balancing and router z-loss | LoRA on a frozen LLM, as in Llama-AVSR |  | ● Standard (Recipe as in [@cappellazzo2025llamaavsr].) |
| M04 Use-time act | Voiced; babble noise at test; training noise not stated | Voiced speech |  | ● Standard (No training noise listed (Sec. 3.1).) |
| M05 Sensing | Mouth video plus audio; Whisper-base or -medium, AV-HuBERT Large | Camera plus microphone |  | ● Standard |
| M06 Decoding | Routed expert projectors (top-2), one pool and router per modality | One dense projector (linear or MLP) | 5 of 5 | ▲ Ahead (Design new among 5 earlier systems; lower WER than matched baselines with 1B and 3B LLMs (Table 1); level with published Llama-AVSR at 8B.) |
| M07 Runtime aids | No external LM; beam width 15 | No external LM |  | ● Standard |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test set | Public split |  | ● Standard |
| M12 Evaluation | No seeds or intervals; 8B baseline at a less favourable compression than its published best | No spread reported |  | ● Standard (1.09% at 3/3 against 0.95% published at 4/2.) |
| M13 Hardware & limits | No parameter, FLOPs, latency or memory figures | FLOPs and latency rarely reported |  | ✕ Not reported (Efficiency is the stated premise (Abstract).) |

</details>

## Verdict

At publication Llama-SMoP [[1]](#ref-1) was level with the best earlier LLM-based result on LRS3 audio-visual recognition with 433 h of labels, 0.96% WER (Whisper-medium, AV-HuBERT Large, Llama 3.1-8B; Table 1) against 0.95% for Llama-AVSR [[2]](#ref-2) with the same encoders and LLM, and today it trails the [later] AVUR-LLM [[3]](#ref-3), 0.75% on the same 433 h with Whisper-medium and LLaMA2-7B. The paper changes one component, the projector into the LLM (M06), replacing one MLP with routed expert projectors per modality, and it is ahead by design: none of the five earlier VSR or AVSR systems that feed a language-model decoder routes tokens among expert projectors (Appendix), and with Llama 3.2-1B and 3.2-3B it lowers WER by 13% and 18% relative against the authors' matched Llama-AVSR baseline<!--calc-->. At 8B every method runs at compression 3 and 3, where Llama-AVSR itself reports 1.1% (its Table III) against 0.95% published at 4 and 2, so "outperforming previous methods" holds only within that setting, and the efficiency premise, "minimal additional inference overhead" (Sec. 4), is not measured in any table.

## Against the field, component by component

### M06 Processing: a sparse mixture of projectors in place of one MLP

**Usual approach:** one dense mapping into the language model, used by all five earlier VSR or AVSR systems with a language-model decoder (Appendix): VSP-LLM a learnable embedding layer [[4]](#ref-4) (Sec. 3.1), SynesLM an MLP connector [[5]](#ref-5), Personalized Lip Reading one projector [[6]](#ref-6), LipGER multimodal adapters [[7]](#ref-7), and Llama-AVSR "two linear layers with ReLU activation in between" [[2]](#ref-2) (Sec. III-A). The one earlier expert-based AVSR model, EVA [[8]](#ref-8), replicates "the FFNs from the pretrained ASR" encoder (Sec. 3.3) and keeps "a visual projection layer" (Sec. 3.2); [concurrent] MoHAVE [[9]](#ref-9) puts experts in its decoder (App. A). Expert projectors predate the paper in vision-language and chart models (its Sec. 1, refs. 41-42), so the design is a transfer, new to visual and audio-visual recognition with a language-model decoder.

**State of the art:** for LRS3 AVSR with 433 h and an LLM, the [later] AVUR-LLM [[3]](#ref-3) (2026) reports 0.75% (Table 1), with Whisper Medium and LLaMA2-7B; with the target's own encoder-plus-LLM-decoder layout, the [later] DoubleHelix [[10]](#ref-10) reports 0.83% with Llama 3.2-3B (Table 1), and [concurrent] MMS-LLaMA [[11]](#ref-11) 0.9%. Llama-SMoP's best, 0.96%, is 0.21 points behind AVUR-LLM<!--calc-->. A [concurrent] fine-tuned Whisper large-v2 reports 0.56% [[12]](#ref-12) with 0.54% audio-only (Table 1), on scoring not comparable.

The matched evidence is Table 1; DCI and MM-Fuser are the authors' own AVSR adaptations (Sec. 3.1). With Llama 3.2-1B, SMoP-3 DEDR has 3.31% against 3.81% for Llama-AVSR and 3.45% for MM-Fuser; with Llama 3.2-3B, 2.29% against 2.80% and 2.60% for DCI. Both sides share encoders, compression rate 3, labels and recipe. The authors state that the gain shrinks with scale: at 8B "neither exploiting intermediate features ... nor using SMoP leads to improvements, except for SMoP-3 DEDR" (Sec. 3.2). The 3B model closes 30% of the 1.71-point gap between the 3B and 8B baselines, whose audio encoders also differ (Base against Medium)<!--calc-->, which bounds the claim that SMoP "enables the use of smaller LLMs while maintaining strong performance". Verdict: ahead by design (Appendix), with consistent matched gains at 1B and 3B on one dataset; the 1B lead over MM-Fuser, 0.14 points<!--calc-->, has no reported run spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt | Text labels | – | standard |
| M03 Training and adaptation | Frozen encoders; LoRA on the LLM; projector trained with load-balancing and router z-loss | LoRA on a frozen LLM, as in Llama-AVSR | – | standard |
| M04 Use-time action | Voiced; babble noise at test; training noise not stated | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio; Whisper-base or -medium, AV-HuBERT Large | Camera plus microphone | – | standard |
| M06 Processing and decoding | Routed expert projectors (top-2), one pool and router per modality | One dense projector (linear or MLP) (5) | [[3]](#ref-3) 0.75% LRS3 AVSR, 433 h, LLaMA2-7B | ahead |
| M07 Lexicon and LM | No external LM; beam width 15 | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test set | Public split | – | standard |
| M12 Evaluation | No seeds or intervals; 8B baseline at a less favourable compression than its published best | No spread reported | – | standard |
| M13 Device and cost | No parameter, FLOPs, latency or memory figures | FLOPs and latency rarely reported | – | not reported |

## Where the claims outrun the evidence

- The 8B comparison uses a less favourable compression than the baseline's best: Llama-AVSR reports 1.1% at 3 and 3 and 0.9% at 4 and 2 (its Table III), 0.95% in Table I, trained with babble noise (Sec. III-A); the target uses 3 and 3 (Sec. 3.1). Against the published value SMoP-3 DEDR, 0.96%, is level, so "outperforming previous methods across different-sized Llama-based LLMs" (Sec. 1) holds at 8B only within the paper's setting.
- The router comparison is confounded with expert count: DEDR has 3 experts per modality, 6 in total, while JEJR and JEDR share 4 (Sec. 3.1); the expert-count ablation (Fig. 4) uses one router and one pool (Sec. 3.4) and tests only 4 to 16 experts. The inference that "learning experts and routers independently is more" effective (Sec. 3.2) is not isolated from capacity.
- "Scale model capacity without increasing inference costs" (Abstract) has no parameter count, FLOPs, latency or memory in Tables 1-2 or Figs. 3-5, though 6 expert MLPs replace one projector (Sec. 3.1).
- In noise (Table 2, Whisper-base, Llama 3.2-3B), SMoP-3 DEDR leads the better of DCI and MM-Fuser by 0.2 to 0.4 points at four SNRs and ties at 5 dB, and in the audio-only rows SMoP-4 trails MM-Fuser at 7.5, 5 and 2.5 dB<!--calc-->, against "For both tasks" (Sec. 3.3).
- VSR "superior performance" (Abstract) means 51.71% and 39.71% WER (Fig. 3), against 25.3% for Llama-AVSR at 8B [[2]](#ref-2) (Table I).

## What the field needs next

- M06: DEDR against one pool of 6 experts with equal active parameters.
- M06: SMoP at 8B with Llama-AVSR's own compression (4 and 2) and noise-augmented training, against the published 0.95%.
- M12: repeated runs at 8B, where the lead over the rerun baseline is 0.13 points<!--calc-->.

## Questions for the authors

- Was noise added in training, for SMoP and for the Llama-AVSR rerun?
- Why does DEDR use 3 experts per pool when Fig. 4 tests only 4 to 16?

## Appendix: literature search

- Setting: sentence-level VSR and AVSR with a WER, CER or accuracy result. Dated against 2025-05: prior before 2024-11, [concurrent] 2024-11 to 2025-11, [later] after 2025-11; month from the arXiv id or venue, else the year. Population: 739 unique studies without the target (prior 505, date unresolved 34, [concurrent] or [later] 200); versions count once.
- M06, llm-avsr-modality-projector. Inclusion rule: VSR and AVSR systems classified by how the main text maps encoder features into a language-model decoder (one linear or MLP layer, adapters, an attention-based connector, routed expert projectors); a study counts as a design only after the passage describing its mapping is read; related-work mentions, audio-only recognisers, recognisers with a Whisper or other non-language-model decoder, and synthesis work are excluded. Counts: 7,345 unique studies slot-filled for M06; 740 unique studies pattern match. Prior (505): language-model keyword matches in the main text 14; after reading, 5 are VSR or AVSR systems feeding a language-model decoder ([[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2)), 5 of 5 with one dense mapping, expert projectors 0 of 5; the other 9 are excluded (mentions only, audio-only, Whisper decoders, synthesis). Mixture-of-experts keyword matches 3: one AVSR design (EVA [[8]](#ref-8), experts in the encoder), a grant name and an analogy in a 2007 paper. Date unresolved (34): none feeds a language-model decoder or uses expert layers. Expert-projector keywords over the whole population, all dates: 14 matches outside the target's records, all citations or results-table entries for Llama-SMoP. Outside the population, the target's ref. 57 (Cheng et al., NeurIPS 2024) is an audio-visual mixture-of-experts design that is not a speech recogniser and is not in the collection. Read: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (prior); [[11]](#ref-11), [[13]](#ref-13), [[9]](#ref-9), [[12]](#ref-12) ([concurrent]); [[3]](#ref-3) (state of the art, [later]), [[10]](#ref-10) ([later]). Known-item recall 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-111](https://doi.org/10.21437/Interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). First public as arXiv:2505.14336 (2025-05); text read: v2 (21 May 2025). [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md) [wiki: isca-cappellazzo25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25_interspeech/article.md)
2. <a id="ref-2"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; same group; best earlier LRS3 AVSR result at 433 h and the target's baseline; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
3. <a id="ref-3"></a>Su, F., Li, C., Liu, J., Ju, W., Suo, H., Li, M. “Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement.” *Interspeech*, 2026. doi:[10.21437/Interspeech.2026-1277](https://doi.org/10.21437/Interspeech.2026-1277). arXiv:[2603.03811](https://arxiv.org/abs/2603.03811). State of the art for LLM-based LRS3 AVSR at 433 h. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-llm-based-audio-visual-speech-recognition-with-sparse-modality-alignment-and-visual-unit-guid) [wiki: arxiv-2603.03811](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03811/article.md) [wiki: arxiv-2603-03811-sparseavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-03811-sparseavsr/article.md) [wiki: isca-su26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su26_interspeech/article.md)
4. <a id="ref-4"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Prior; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md)
5. <a id="ref-5"></a>Lu, Y., Song, J., Chang, X., Bian, H., Maiti, S., Watanabe, S. “SynesLM: A Unified Approach for Audio-visual Speech Recognition and Translation via Language Model and Synthetic Data.” *Synthetic Data's Transformative Role in Foundational Speech Models (SynData4GenAI)*, 2024. doi:[10.21437/syndata4genai.2024-7](https://doi.org/10.21437/syndata4genai.2024-7). arXiv:[2408.00624](https://arxiv.org/abs/2408.00624). Prior; M06 design count. [wiki: arxiv-2408.00624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.00624/article.md)
6. <a id="ref-6"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2025. doi:[10.1609/aaai.v39i9.33026](https://doi.org/10.1609/aaai.v39i9.33026). arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). Prior; M06 design count. [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
7. <a id="ref-7"></a>Ghosh, S., Kumar, S., Seth, A., Chiniya, P., Tyagi, U., Duraiswami, R., et al. “LipGER: Visually-Conditioned Generative Error Correction for Robust Automatic Speech Recognition.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-1918](https://doi.org/10.21437/Interspeech.2024-1918). arXiv:[2406.04432](https://arxiv.org/abs/2406.04432). Prior; M06 design count. [wiki: in24-lipger](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-lipger/article.md)
8. <a id="ref-8"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Prior; deciding prior for M06. [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
9. <a id="ref-9"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Expert layers in the decoder. [concurrent] [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
10. <a id="ref-10"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *Proceedings of the 34th ACM International Conference on Multimedia (MM)*, 2026. doi:[10.1145/3767308.3836602](https://doi.org/10.1145/3767308.3836602). arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Best LRS3 AVSR result at 433 h with the target's encoder-plus-LLM-decoder layout and a 3B LLM. [later] [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
11. <a id="ref-11"></a>Yeo, J. H., Rha, H., Park, S. J., Ro, Y. M. “MMS-LLaMA: Efficient LLM-based Audio-Visual Speech Recognition with Minimal Multimodal Speech Tokens.” *Findings of the Association for Computational Linguistics: ACL 2025*, 2025. doi:[10.18653/v1/2025.findings-acl.1065](https://doi.org/10.18653/v1/2025.findings-acl.1065). arXiv:[2503.11315](https://arxiv.org/abs/2503.11315). LLM-based LRS3 AVSR at 433 h. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mms-llama-efficient-llm-based-audio-visual-speech-recognition-with-minimal-multimodal-speech-tokens) [wiki: arxiv-2503.11315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.11315/article.md) [wiki: acl-2025-mms-llama](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2025-mms-llama/article.md)
12. <a id="ref-12"></a>Yang, Z., Jiang, R., Yeo, Y. H., Fu, X., Xi, W., Zhao, J. “Visually-Adaptive Guided Robust Speech Recognition with Parameter-Efficient Adaptation.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-606](https://doi.org/10.21437/Interspeech.2025-606). Best reported LRS3 AVSR WER at 433 h without an LLM decoder. [concurrent] [wiki: isca-yang25e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang25e_interspeech/article.md)
13. <a id="ref-13"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Same group. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)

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
- [`components/M06/llm-avsr-modality-projector.csv`](../../components/M06/llm-avsr-modality-projector.csv): M06 topic "llm-avsr-modality-projector", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
