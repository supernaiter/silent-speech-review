# Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models

Umberto Cappellazzo, Xubo Liu, Pingchuan Ma, Stavros Petridis, Maja Pantic. IEEE ICASSP, 2026. [doi:10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431) [arXiv:2511.07253](https://arxiv.org/abs/2511.07253)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 and LRS3 speech | Voiced speech |  | ● Standard (Llama-AVSR data lineage.) |
| M02 Teacher signal | Transcripts; task prompt per input type | Text labels |  | ● Standard (No pseudo-labels.) |
| M03 Train / calibrate | One LoRA-adapted LLM for ASR, VSR and AVSR | Separate models per input; 5 earlier one-model designs | 5 of 564 | ● Standard (VSR 26.8% against 22.3% for [@haliassos2024usr], same video pre-training; Whisper and LLM added.) |
| M04 Use-time act | Voiced; babble noise at test | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Mouth video plus audio; Whisper medium, AV-HuBERT Large | Camera plus microphone |  | ● Standard (Checkpoint named only in the code.) |
| M06 Decoding | One model for all rate pairs; one pair sampled per step | Fixed rate per model; 2 earlier multi-rate designs | 2 of 564 | ● Standard (Each half has earlier designs; combination first (Appendix).) |
| M07 Runtime aids | No external LM; beam 15 | No external LM |  | ● Standard (–) |
| M08 Output | Text | Text |  | ● Standard (–) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline recognition.) |
| M11 Eval reference | LRS2 and LRS3 test sets | Public test split |  | ● Standard (Table V weights appear chosen on the LRS2 test set.) |
| M12 Evaluation | No repeated runs | No spread reported |  | ● Standard (Leads over baselines are 0.1-point averages; no spread.) |
| M13 Hardware & limits | Model and LLM-pass counts; no time or memory | Parameter counts |  | ● Standard (Table IV hours and parameters on different bases.) |

</details>

## Verdict

At first release Omni-AVSR's one model reached 26.8% VSR, 1.2% ASR and 1.0% AVSR WER on LRS3 at rates (4,2) [[1]](#ref-1), 4.5 VSR points behind the best earlier one-model system whose video path saw the same audio-visual pre-training, USR Large at 22.3/1.2/1.1% [[2]](#ref-2)<!--calc-->; its ASR and AVSR ties add a Whisper medium audio encoder and a pre-trained LLM that USR lacks. Today the [concurrent] UASR-LLM reaches 21.4/0.87/0.80% on the same labelled hours, with its own speech model and LLM [[3]](#ref-3). Both changed components are standard: one LoRA-adapted LLM for audio, video and audio-visual input (M03), which five earlier designs without an LLM already trained (Appendix), and token rates chosen at inference across the three tasks (M06), Llama-MTSK's rates [[4]](#ref-4) trained with one sampled rate per step as in the MultiRate Ensemble [[5]](#ref-5); the scoped claim that no earlier audio-visual LLM combines both holds (Appendix). The strongest overreach is Table IV, which labels Omni-AVSR with 433 hours despite pre-trained Whisper, AV-HuBERT (LRS3 plus VoxCeleb2, per the code) and Llama weights, and compares with USR's LRS3-only Base row (34.3% VSR). Margins over the authors' per-task and per-rate baselines are 0.1-point averages with no repeated runs or spread reported<!--calc-->.

## Against the field, component by component

### M03 Training: one LLM for audio, video and audio-visual input

**Usual approach:** separate models per input type. Of 564 earlier VSR/AVSR studies, five train one set of weights for all three inputs (Appendix): Makino et al. [[6]](#ref-6), u-HuBERT [[7]](#ref-7), AV-CPL [[8]](#ref-8), Burchi et al. [[9]](#ref-9) and USR [[2]](#ref-2); none decodes with an LLM. Omni-AVSR moves the idea onto the Llama-AVSR recipe [[10]](#ref-10): Whisper medium and AV-HuBERT Large encoders, LoRA on Llama 3.2-1B, task prompts and weighted task losses.

**State of the art:** UASR-LLM [[3]](#ref-3) [concurrent] (2025), one model with 433 labelled hours and LRS3 plus VoxCeleb2 audio-visual pre-training but WavLM-large and Qwen 2.5-7B: 21.4/0.87/0.80% LRS3 VSR/ASR/AVSR WER (Table II); USR 2.0 [[11]](#ref-11) [concurrent] (2026), without external audio models, reaches 21.5/1.3/1.0% (Table 2).

The paper names only the encoder size (Sec. III-A); the code downloads AV-HuBERT Large "pretrained on LRS3 + VoxCeleb2" (README), as Llama-AVSR did [[10]](#ref-10) (Sec. III). At that pre-training USR Large obtains 22.3/1.2/1.1% [[2]](#ref-2) (Table 4), also pseudo-labelling VoxCeleb2 in fine-tuning, against 26.8/1.2/1.0% (Table IV): 4.5 VSR points, 20% relative, worse<!--calc-->. Table IV instead lists USR's LRS3-only Base row, 34.3/1.9/1.6% (Table 4). Verdict: standard.

### M06 Processing: token rates chosen at inference across three tasks

**Usual approach:** one fixed token rate per trained model. Two of the 564 earlier studies serve several rates from one model (Appendix): the MultiRate Ensemble, whose "decimation factor is selected uniformly over a 1-9 range" in training [[5]](#ref-5) (Sec. 3), and Llama-MTSK, one LLM model per task over four rate pairs [[4]](#ref-4) (Sec. I). None of the 564 combines several rates with one model for three inputs (Appendix), so the scoped first claim holds; each half has an earlier design in its own component (M03 five, M06 two), so neither is ahead by design.

**State of the art:** Llama-MTSK [[4]](#ref-4) (2025), same encoders with Llama 3.1-8B, reports 1.6% LRS3 AVSR WER at (16,5) (Table IV), and MoME [[12]](#ref-12) [concurrent] 1.5% under that condition (Table 6); Omni-AVSR reaches 1.9% with Llama 3.2-1B, where the authors' re-run of Llama-MTSK gives 2.0% (Table I).

On LRS3 the average WER is 7.9 for S and ST against 8.0 for Llama-MTSK and Llama-MT; on LRS2 Llama-MTSK's 9.3 beats every variant (9.4 to 9.8) (Table I). The efficiency case counts LLM passes, three per step instead of eight<!--calc-->, with no time or memory measured (Table II). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt per input type | Text labels | – | standard |
| M03 Training and adaptation | One LoRA-adapted LLM for ASR, VSR and AVSR | Separate models per input; 5 earlier one-model designs (5) | [[3]](#ref-3) 21.4/0.87/0.80%, WavLM-large and Qwen 2.5-7B [concurrent] | standard |
| M04 Use-time action | Voiced; babble noise at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio; Whisper medium, AV-HuBERT Large | Camera plus microphone | – | standard |
| M06 Processing and decoding | One model for all rate pairs; one pair sampled per step | Fixed rate per model; 2 earlier multi-rate designs (2) | [[4]](#ref-4) 1.6% at (16,5) with Llama 3.1-8B | standard |
| M07 Lexicon and LM | No external LM; beam 15 | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 test sets | Public test split | – | standard |
| M12 Evaluation | No repeated runs | No spread reported | – | standard |
| M13 Device and cost | Model and LLM-pass counts; no time or memory | Parameter counts | – | standard |

## Where the claims outrun the evidence

- "all Omni-AVSR variants consistently outperform Llama-AVSR" [[1]](#ref-1) is contradicted on both datasets (Table I): on LRS2 Llama-AVSR's 4.3% ASR at rate 16 beats 5.0%, 4.5% and 4.8%; on LRS3 its 2.0% beats S's 2.4% there.
- The text credits "Omni-AVSR-S and -T" with 7.9 average WER on LRS3 [[1]](#ref-1); Table I gives 7.9 to S and ST, 8.0 to T.
- Table V's chosen weights repeat the LRS2 Omni-AVSR-T test cells of Table I in five of six columns (4.4 against 4.5 at rate 16) [[1]](#ref-1), so the weights appear selected on the reported test set<!--calc-->.
- The paper states LoRA rank 64 [[1]](#ref-1); the released commands use rank 32 with alpha 4 and pass the LRS3 test transcripts as the validation file, though the checkpoint kept is the last epoch.

## What the field needs next

- M03: Omni-AVSR against USR Large and UASR-LLM with every pre-training corpus, audio model and LLM listed.
- M06: measured training time and memory for sampled rates against Llama-MTSK at the same LLM, and accuracy at unseen rates.
- M12: repeated runs for Table I, where S, T, ST and Llama-MTSK differ by 0.1 point.

## Questions for the authors

- Which AV-HuBERT Large checkpoint produced Tables I to V, and does the 433 in Table IV exclude all pre-training data?
- Does "Par. (M)" in Table IV count trainable parameters only, for every row?
- Which LoRA rank produced the reported results, 64 or 32?
- Were the Table V loss weights chosen on the LRS2 test set, and why does its rate-16 ASR cell differ from Table I?
- How many runs and seeds stand behind each cell of Tables I and III?

## Appendix: literature search

- Population, the same for both topics: 742 VSR and AVSR studies with a WER, CER or accuracy result (the 740-study population of the topic table, versions merged by real title, plus u-HuBERT and Mroueh et al., cited by the target), dated against 2025-11: prior (before 2025-05) 564, [concurrent] (2025-05 to 2026-05) 61, [later] 31, date unresolved 86; month from the arXiv or preprint id, else the year. Keyword matches cover the main text with the reference list removed and include mentions (upper bounds); every match before 2025-05 was read at the matching passage; the target is excluded. Every study has an include decision; LRS3-TED (a dataset) is excluded.
- M03, topic modality-dropout-training. Inclusion rule: one set of weights trained to recognise audio-only, video-only and audio-visual input (modality dropout, summed per-modality losses or joint task losses), with or without an LLM decoder; shared pre-training with separate fine-tuning, or one LLM per task, does not count. Counts for the topic table: slot-filled 1,526 unique studies; pattern match 21. In the population, prior: one-model keyword matches 19, of which 3 designs ([[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2)) and 16 mentions; [[6]](#ref-6) and [[7]](#ref-7) found at their passages; 5 designs, 0 with an LLM decoder. [Concurrent] designs: [[3]](#ref-3), MultiAVSR, [[11]](#ref-11). Read: [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[11]](#ref-11). Known-item recall 0.857 (6 of 7). Recall sample over the whole collection: 21 keyword matches outside the population examined; 1 earlier design (u-HuBERT), 0 earlier studies with several rates.
- M06, topic llm-avsr-token-rate-elasticity. Inclusion rule: one trained model serving several token or frame rates chosen at inference (Matryoshka, elastic inference, multi-rate or decimation-factor wording), and whether it also serves three input types; a fixed rate per model or content-dependent merging does not count. Counts for the topic table: slot-filled 7,345 unique studies; pattern match 740. In the population, prior: Matryoshka or elastic-inference matches 1 ([[4]](#ref-4)); multi-rate wording 13, 1 design ([[5]](#ref-5)); both with three inputs 0. Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431). arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). First public as arXiv:2511.07253v1 (10 Nov 2025). [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md) [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md)
2. <a id="ref-2"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; best earlier one-model result at the same pre-training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
3. <a id="ref-3"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [concurrent] [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
4. <a id="ref-4"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
5. <a id="ref-5"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020, 3510–3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)
6. <a id="ref-6"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
7. <a id="ref-7"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior. [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
9. <a id="ref-9"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
10. <a id="ref-10"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
12. <a id="ref-12"></a>Cappellazzo, U., Kim, M., Ma, P., Chen, H., Liu, X., Petridis, S., et al. “MoME: Mixture of Matryoshka Experts for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. doi:[10.52202/085713-1336](https://doi.org/10.52202/085713-1336). arXiv:[2510.04136](https://arxiv.org/abs/2510.04136). [concurrent] [wiki: arxiv-2510.04136](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.04136/article.md) [wiki: arxiv-2510-04136-mome](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-04136-mome/article.md)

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
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
