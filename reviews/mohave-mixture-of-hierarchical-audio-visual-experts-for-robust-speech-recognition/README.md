# MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition

Sungnyun Kim, Kangwook Jang, Sangmin Bae, Sungwoo Cho, Se-Young Yun. ICML (PMLR 267), 2025. [arXiv:2502.10447](https://arxiv.org/abs/2502.10447)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED and TEDx speech (LRS3, MuAViC) | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; English translations for the translation task | Text labels |  | ● Standard |
| M03 Train / calibrate | AV-HuBERT encoder pretrained on noise-augmented audio; 120K fine-tuning steps; noise on 25% and audio or video dropped on 25% of samples | Fine-tuning a pretrained audio-visual encoder with noise augmentation |  | ● Standard (Whether the dense and plain-expert baselines also drop a modality is not stated.) |
| M04 Use-time act | Voiced; noise added in training | Voiced speech |  | ● Standard |
| M05 Sensing | Lip video plus audio | Camera plus microphone |  | ● Standard |
| M06 Decoding | Decoder experts split into audio and visual groups; learned router weights the groups per token; load-biasing loss | Dense decoder with no expert layers | 173 of 173 | ▲ Ahead (Plain experts 5.7, fixed equal group weights 4.8, learned group router 4.5 N-WER at equal active parameters (Table 2).) |
| M07 Runtime aids | Beam 50, no external LM, no CTC | No external LM |  | ● Standard |
| M08 Output | Text; English translation | Text |  | ● Standard |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 and MuAViC test sets with added noise | Public split |  | ● Standard |
| M12 Evaluation | One run per cell; N-WER over four noise types and five SNRs | No spread reported |  | ● Standard (Test set matched with CMA (MUSAN babble); alone the lead is 0.1 point, recipes differ.) |
| M13 Hardware & limits | Active and total parameters, GFLOPs; no latency or memory | FLOPs and latency rarely reported |  | ● Standard (1.0B weights held for 553M active (Table 1).) |

</details>

## Verdict

At publication MoHAVE [[1]](#ref-1) set the best result under the common noisy-LRS3 protocol (N-WER over four noise types at -10 to 10 dB, AV-HuBERT Large encoder, 433 h labelled): 4.2% combined with CMA and 4.5% alone, against 4.6% for the best prior system, CMA [[2]](#ref-2), still unbeaten under that protocol (Appendix); on noisy MuAViC it lowers the eight-language average WER from 41.2% (XLAVS-R 2B [[3]](#ref-3)) to 37.4%. The gain is carried by M06, decoder experts split into an audio and a visual group: ahead, since none of 173 earlier AVSR decoders uses sparse expert layers (Appendix) and, at equal active parameters, grouping lowers N-WER from 5.7% (plain experts) to 4.5%. Most of that comes from the grouping, not from the learned group router the title names: fixed equal group weights reach 4.8% (Table 2). The strongest confound is that grouped variants drop audio or video on 25% of training samples and the baselines' recipe is not stated. Alone, the lead over CMA is 0.1 point with no repeated runs.

## Against the field, component by component

### M06 Processing: audio and visual expert groups with a learned group router

**Usual approach:** a dense attention decoder over fused encoder features; of 173 earlier AVSR decoders none uses sparse expert layers, 114 name feature concatenation and 66 name reliability or stream weighting (Appendix), learned in AV-RelScore [[4]](#ref-4). MoHAVE replaces every decoder FFN with experts in two modality groups weighted per token by a router (App. A.1).

**State of the art:** this paper (2025), 4.2% N-WER with CMA's losses and 4.5% alone, against 4.6% for CMA (2024) [[2]](#ref-2) at the same encoder and labelled data; no later study reports lower under this protocol (Appendix); the first author's [later] dissertation [[5]](#ref-5) tests occluded video instead (CAV-MoHAVE 4.9% against MoHAVE 5.0%).

The design is new to AVSR at its date. Both nearest expert-layer recognisers are [concurrent]: EVA [[6]](#ref-6) copies a pretrained ASR encoder's FFNs into one shared pool without modality groups, and Llama-SMoP [[7]](#ref-7) adds "modality-specific routers and experts" before an LLM three months later. MoHAVE's hard-routing variant is taken from vision-language expert models such as V/T-MoE (Sec. 3.2); the learned group router with its load-biasing loss is the addition.

The grouping evidence is clean (same encoder, 433 h, 553M active parameters): plain experts gain nothing over the dense model (5.7% both), grouping gives 4.8% and the router 4.5% (Table 2), a 21% reduction<!--calc-->. Without load biasing it falls back to 5.6%. The router itself adds 0.3 point (Large) and 0.1 point (Base) on LRS3; on MuAViC fixed grouping is worse than none (39.3% against 38.9%) and the router gives 37.4%. Verdict: ahead, by design (Appendix); the 1.2-point gain over plain experts at equal active parameters<!--calc--> shows that the grouping, not the extra capacity, carries the gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED and TEDx speech (LRS3, MuAViC) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; English translations for the translation task | Text labels | – | standard |
| M03 Training and adaptation | AV-HuBERT encoder pretrained on noise-augmented audio; 120K fine-tuning steps; noise on 25% and audio or video dropped on 25% of samples | Fine-tuning a pretrained audio-visual encoder with noise augmentation | – | standard |
| M04 Use-time action | Voiced; noise added in training | Voiced speech | – | standard |
| M05 Sensors | Lip video plus audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Decoder experts split into audio and visual groups; learned router weights the groups per token; load-biasing loss | Dense decoder with no expert layers (173) | [[1]](#ref-1) 4.2% N-WER with CMA; prior best 4.6% [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | Beam 50, no external LM, no CTC | No external LM | – | standard |
| M08 Output | Text; English translation | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 and MuAViC test sets with added noise | Public split | – | standard |
| M12 Evaluation | One run per cell; N-WER over four noise types and five SNRs | No spread reported | – | standard |
| M13 Device and cost | Active and total parameters, GFLOPs; no latency or memory | FLOPs and latency rarely reported | – | standard |

## Where the claims outrun the evidence

- **The lead over CMA is within one step.** Table 3 matches the test set: CMA's 4.6% is its MUSAN-babble value (its Table 1 marks the LRS3-babble 4.9% in green) [[2]](#ref-2), and MoHAVE uses MUSAN babble (App. A.2). The recipe is not: CMA fine-tunes 60K steps with 0 dB noise on every sample [[2]](#ref-2), MoHAVE 120K steps with noise on 25%. Alone the lead is 0.1 point, one run each; the combined 4.2% is the firmer claim.
- **Modality dropping.** Grouped variants drop audio or video "in 25% probability" (Sec. 5.1); the dense and plain-expert recipe is not stated (Sec. 3.2, 5.1, App. A). Part of the 0.9-point grouping gain<!--calc--> may be the dropping.
- **The 56.1% headline** at speech noise -10 dB (App. A.2) uses an AV-HuBERT Large cell of 11.4%, equal to AV-HuBERT's published value [[2]](#ref-2) and worse than the Base model's 8.6% (Table 5); against 8.6 it is 42%<!--calc-->.
- **EVA is described as captioning.** App. B says EVA addresses "audio captioning for visual contexts"; EVA reports speech-recognition WER on How2 (9.5%), VisSpeech and Ego4D [[6]](#ref-6); "likely cannot achieve comparable robustness" is untested.
- **Scaling and clean speech.** The authors concede no significant clean-speech gain (App. D.2; 1.5% against 1.4% on LRS3). Of the 3.8-point MuAViC gain over XLAVS-R 2B, 2.3 points come from the stronger encoder<!--calc-->, as their own Table 4 shows. 1.0B weights are held for 553M active, at 22% more GFLOPs than the dense model<!--calc-->, with no latency or memory.

## What the field needs next

- M06: seeded dense, plain-expert, fixed-group and router variants with identical modality dropping.
- M06: grouped experts inside LLM decoders, where Llama-SMoP [[7]](#ref-7) places them only before the LLM.
- M12: a shared noisy-LRS3 harness fixing babble set and noise files.
- M13: memory and latency at batch size one.

## Questions for the authors

- Were the dense and plain-expert baselines fine-tuned for 120K steps with the same 25% modality dropping?
- What is the run-to-run N-WER spread of the router and hard-routing variants?
- Is the AV-HuBERT Large speech-noise row re-run with your noise files or copied from Shi et al., given that Large is worse than Base at -10 dB (11.4% against 8.6%)?
- Table 4's XLAVS-R 300M row (average 45.5%) differs from the 300M audio-visual noisy row of XLAVS-R's own table [[3]](#ref-3); which configuration was used?

## Appendix: literature search

- M06, avsr-modality-grouped-sparse-experts. Inclusion rule: AVSR decoders of one filtered population (349 unique AVSR studies by title or record text; the target and 33 surveys, corpora, datasets, benchmarks or perception studies excluded by title, leaving 315), classified by sparse expert layers, modality-tied expert groups and a learned router, and by how the main text weights the two streams; a mixture-of-experts keyword match counts as a design only after its passage is read; expert-group models outside speech recognition that the target cites are antecedents, not counted. Counts: 7,345 unique studies slot-filled for M06; 349 unique studies pattern match. Dated against 2025-02: prior 173, [concurrent] 31, [later] 56, no resolvable month 55 (their 3 mixture-of-experts matches are 2025 or later). Prior: mixture of experts 1 match, 0 designs (an articulatory-feature classifier compared with the architecture); expert groups 0; router 0; concatenation 114, reliability or stream weighting 66, cross-attention 25, modality dropping 17 (keyword matches, mention counts, upper bounds). [Concurrent] designs: EVA [[6]](#ref-6), Llama-SMoP [[7]](#ref-7). Usual design: dense decoder without expert layers, 173 of 173 prior. Read: [[2]](#ref-2), [[4]](#ref-4) (prior), [[5]](#ref-5) ([later]), [[6]](#ref-6), [[7]](#ref-7) ([concurrent]), [[3]](#ref-3) (state of the art, MuAViC). Known-item recall 1.0. Recall check outside the population (first public before 2024-08, main text): 18 studies with mixture-of-experts or expert-group wording, none a speech recogniser with expert layers (grant names, a variational autoencoder, a facial-expression synthesiser, neuroscience and statistics uses).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). Target. First public as arXiv:2502.10447 (2025-02); text read: v2 (21 May 2025). [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
2. <a id="ref-2"></a>Kim, S., Jang, K., Bae, S., Kim, H., Yun, S. “Learning Video Temporal Dynamics with Cross-Modal Attention for Robust Audio-Visual Speech Recognition.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/SLT61566.2024.10832305](https://doi.org/10.1109/SLT61566.2024.10832305). arXiv:[2407.03563](https://arxiv.org/abs/2407.03563). Prior; same group; best prior result on the noisy LRS3 protocol. [wiki: arxiv-2407.03563](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.03563/article.md)
3. <a id="ref-3"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (ACL)*, 2024. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). Prior; best prior noisy MuAViC result. [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
4. <a id="ref-4"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; deciding prior for M06 (learned stream reliability). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
5. <a id="ref-5"></a>Kim, S. “Scalable Frameworks for Real-World Audio-Visual Speech Recognition.” *PhD dissertation, Korea Advanced Institute of Science and Technology (arXiv preprint)*, 2025. doi:[10.48550/arXiv.2512.14083](https://doi.org/10.48550/arXiv.2512.14083). arXiv:[2512.14083](https://arxiv.org/abs/2512.14083). Later; first author's dissertation including MoHAVE. [later] [wiki: arxiv-2512.14083](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083/article.md) [wiki: arxiv-2512.14083-scalableavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.14083-scalableavsr/article.md)
6. <a id="ref-6"></a>Wu, Y., Peng, Y., Lu, Y., Chang, X., Song, R., Watanabe, S. “Robust Audiovisual Speech Recognition Models with Mixture-of-Experts.” *IEEE Spoken Language Technology Workshop (SLT)*, 2024. doi:[10.1109/SLT61566.2024.10832196](https://doi.org/10.1109/SLT61566.2024.10832196). arXiv:[2409.12370](https://arxiv.org/abs/2409.12370). Concurrent; closest expert-layer AVSR design. [concurrent] [wiki: arxiv-2409.12370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12370/article.md)
7. <a id="ref-7"></a>Cappellazzo, U., Kim, M., Petridis, S., Falavigna, D., Brutti, A. “Scaling and Enhancing LLM-based AVSR: A Sparse Mixture of Projectors Approach.” *Interspeech*, 2025. doi:[10.21437/interspeech.2025-111](https://doi.org/10.21437/interspeech.2025-111). arXiv:[2505.14336](https://arxiv.org/abs/2505.14336). Concurrent; modality-specific routers and experts before an LLM. [concurrent] [wiki: arxiv-2505.14336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.14336/article.md) [wiki: isca-cappellazzo25-smop](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25-smop/article.md) [wiki: isca-cappellazzo25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cappellazzo25_interspeech/article.md)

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
- [`components/M06/avsr-modality-grouped-sparse-experts.csv`](../../components/M06/avsr-modality-grouped-sparse-experts.csv): M06 topic "avsr-modality-grouped-sparse-experts", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
