# Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models

Umberto Cappellazzo, Xubo Liu, Pingchuan Ma, Stavros Petridis, Maja Pantic. IEEE ICASSP, 2026. [doi:10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431) [arXiv:2511.07253](https://arxiv.org/abs/2511.07253)

## Verdict

At first release Omni-AVSR's one model reached 26.8% VSR, 1.2% ASR and 1.0% AVSR WER on LRS3 at rates (4,2) [[1]](#ref-1), 4.5 VSR points behind the best earlier one-model system at the same pre-training data, USR at 22.3/1.2/1.1% [[2]](#ref-2), and level on ASR and AVSR<!--calc-->; today the [concurrent] UASR-LLM reaches 21.4/0.87/0.80% with the same hours [[3]](#ref-3). Both changed components are standard: one LoRA-adapted LLM for audio, video and audio-visual input (M03), which five earlier designs without an LLM already trained (Appendix), and elastic token rates across the three tasks (M06), Llama-MTSK's rate grid [[4]](#ref-4) trained with one sampled rate per step as in the MultiRate Ensemble [[5]](#ref-5). The scoped claim that no earlier audio-visual LLM combines both holds (Appendix). The strongest overreach is Table IV, which labels Omni-AVSR with 433 hours although the released code loads an AV-HuBERT encoder pre-trained on LRS3 plus VoxCeleb2, and compares with USR's LRS3-only Base row (34.3% VSR) instead of its Large row. Margins over the same group's per-task baselines are 0.1-point averages from one run each<!--calc-->.

## Against the field, component by component

### M03 Training: one LLM for audio, video and audio-visual input

**Usual approach:** separate models per input type. Of 564 earlier VSR/AVSR studies, five train one set of weights for all three inputs (Appendix): Makino et al. [[6]](#ref-6), u-HuBERT [[7]](#ref-7), AV-CPL [[8]](#ref-8), Burchi et al. [[9]](#ref-9) and USR [[2]](#ref-2); none decodes with an LLM. Omni-AVSR moves the idea onto the Llama-AVSR recipe [[10]](#ref-10): pre-trained Whisper medium and AV-HuBERT Large encoders, LoRA on Llama 3.2-1B, task prompts and weighted task losses.

**State of the art:** UASR-LLM [[3]](#ref-3) [concurrent] (2025), one LLM-based model with 1,759 unlabelled and 433 labelled hours: 21.4/0.87/0.80% LRS3 VSR/ASR/AVSR WER (Table II), 5.4 VSR points below Omni-AVSR<!--calc-->; USR 2.0 [[11]](#ref-11) [concurrent] (2026) reaches 21.5/1.3/1.0% with the same hours (Table 2).

The paper names only the encoder size (Sec. III-A); the released code downloads the AV-HuBERT Large model "pretrained on LRS3 + VoxCeleb2" (README), as Llama-AVSR did [[10]](#ref-10) (Sec. III). At that pre-training USR Large obtains 22.3/1.2/1.1% [[2]](#ref-2) (Table 4) against 26.8/1.2/1.0% (Table IV): 4.5 points, 20% relative, worse on VSR, tied on ASR, 0.1 lower on AVSR<!--calc-->. Table IV instead lists USR's Base model pre-trained on LRS3 alone, 34.3/1.9/1.6% [[2]](#ref-2) (Table 4), and counts the 1,759 hours of LRS3 plus VoxCeleb2 only for u-HuBERT and AV-CPL. The claim of the best result "across all tasks" at (4,2) (Sec. III-B) holds only against the rows Table IV chose. Verdict: standard.

### M06 Processing: elastic token rates across three tasks

**Usual approach:** one fixed token rate per trained model. Two of the 564 earlier studies serve several rates from one model (Appendix): the MultiRate Ensemble, whose "decimation factor is selected uniformly over a 1-9 range" in training [[5]](#ref-5) (Sec. 3), and Llama-MTSK, one LLM model per task over four rate pairs [[4]](#ref-4) (Sec. I). Omni-AVSR serves all three tasks at those rates from one set of weights, sampling one audio and one video rate per step. None of the 564 combines several rates with one model for three inputs (Appendix), so the scoped first claim holds.

**State of the art:** no one-model, multi-rate system with the same encoders reports lower LRS3 WER than the paper's own 1.9% AVSR at (16,5) (2025), level with the per-rate multi-task Llama-MT and 0.1 below Llama-MTSK (Table I)<!--calc-->.

The gain over the same group's baselines is within rounding: LRS3 average WER 7.9 for S and ST against 8.0 for Llama-MTSK and Llama-MT; on LRS2 Llama-MTSK's 9.3 beats every variant (9.4 to 9.8), and its 3.9% ASR at rate 16 beats 4.5% to 5.0% (Table I). The efficiency case counts LLM passes, three per step instead of eight<!--calc-->, with no time or memory measured (Table II). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; task prompt per input type | Text labels | – | standard |
| M03 Training and adaptation | One LoRA-adapted LLM for ASR, VSR and AVSR | Separate models per input; 5 earlier one-model designs (5) | [[3]](#ref-3) 21.4/0.87/0.80% [concurrent] | standard |
| M04 Use-time action | Voiced; babble noise at test | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio; Whisper medium, AV-HuBERT Large | Camera plus microphone | – | standard |
| M06 Processing and decoding | One model for all rate pairs; one pair sampled per step | Fixed rate per model; 2 earlier multi-rate designs (2) | – | standard |
| M07 Lexicon and LM | No external LM; beam 15 | No external LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 test sets | Public test split | – | standard |
| M12 Evaluation | No repeated runs | No spread reported | – | standard |
| M13 Device and cost | Model and LLM-pass counts; no time or memory | Parameter counts | – | standard |

## Where the claims outrun the evidence

- "all Omni-AVSR variants consistently outperform Llama-AVSR" [[1]](#ref-1) is contradicted on LRS2 (Table I): Llama-AVSR's 4.3% ASR at rate 16 beats 5.0%, 4.5% and 4.8%, and its 26.9% VSR at rate 2 beats S and ST at 27.8%.
- The text credits "Omni-AVSR-S and -T" with 7.9 average WER on LRS3 [[1]](#ref-1); Table I gives 7.9 to S and ST, 8.0 to T.
- Table IV lists Omni-AVSR at 433 hours and 58 M parameters [[1]](#ref-1), though its encoders were pre-trained on LRS3 plus VoxCeleb2 and its decoder alone is Llama 3.2-1B; the column does not say whether frozen weights count.
- The paper states LoRA rank 64 [[1]](#ref-1); the released commands use rank 32 with alpha 4 and pass the LRS3 test transcripts as the validation file. The checkpoint kept is the last epoch, so none is picked on test data.

## What the field needs next

- M03: Omni-AVSR against USR Large and UASR-LLM at the same pre-trained encoders and labelled hours, with every pre-training corpus in the table.
- M06: measured training time and memory for sampled rates against Llama-MTSK, and accuracy at rates unseen in training.
- M12: repeated runs for Table I, where the ranking of S, T and ST and the margin over Llama-MTSK are 0.1-point differences.

## Questions for the authors

- Which AV-HuBERT Large checkpoint produced Tables I to V, and does the 433 in Table IV exclude its pre-training data?
- Does "Par. (M)" in Table IV count trainable parameters only, for every row?
- Which LoRA rank produced the reported results, 64 or 32?
- On which LRS2 partition were the loss weights of Table V chosen?
- How many runs and seeds stand behind each cell of Tables I and III?

## Appendix: literature search

- Population, the same for both topics: 742 VSR and AVSR studies with a WER, CER or accuracy result (the 740-study population of the topic table, versions merged by real title, plus u-HuBERT and Mroueh et al., cited by the target), dated against 2025-11: prior (before 2025-05) 564, [concurrent] (2025-05 to 2026-05) 61, [later] 31, date unresolved 86; month from the arXiv or preprint id, else the year. Keyword matches cover the main text with the reference list removed and include mentions (upper bounds); every match before 2025-05 was read at the matching passage; the target is excluded. Every study has an include decision; LRS3-TED (a dataset) is excluded.
- M03, topic modality-dropout-training. Inclusion rule: one set of weights trained to recognise audio-only, video-only and audio-visual input (modality dropout, summed per-modality losses or joint task losses), with or without an LLM decoder; shared pre-training with separate fine-tuning, or one LLM per task, does not count. Counts for the topic table: slot-filled 1,526 unique studies; pattern match 21. In the population, prior: one-model keyword matches 19, of which 3 designs ([[8]](#ref-8), [[9]](#ref-9), [[2]](#ref-2)) and 16 mentions; [[6]](#ref-6) and [[7]](#ref-7) found at their passages; 5 designs, 0 with an LLM decoder. [Concurrent] designs: [[3]](#ref-3), MultiAVSR, [[11]](#ref-11). Read: [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[3]](#ref-3), [[11]](#ref-11). Known-item recall 0.857 (6 of 7; u-HuBERT added). Recall sample over the whole collection: 21 keyword matches outside the population examined; 1 earlier design (u-HuBERT), 0 earlier studies with several rates.
- M06, topic llm-avsr-token-rate-elasticity. Inclusion rule: one trained model serving several token or frame rates chosen at inference (Matryoshka, elastic inference, multi-rate or decimation-factor wording), and whether it also serves three input types; a fixed rate per model or content-dependent merging does not count. Counts for the topic table: slot-filled 7,345 unique studies; pattern match 740. In the population, prior: Matryoshka or elastic-inference matches 1 ([[4]](#ref-4)); multi-rate wording 13, 1 design ([[5]](#ref-5)); both with three inputs 0. Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models.bib](omni-avsr-towards-unified-multimodal-speech-recognition-with-large-language-models.bib).

1. <a id="ref-1"></a>Cappellazzo, U., Liu, X., Ma, P., Petridis, S., Pantic, M. “Omni-AVSR: Towards Unified Multimodal Speech Recognition with Large Language Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026. doi:[10.1109/ICASSP55912.2026.11461431](https://doi.org/10.1109/ICASSP55912.2026.11461431). arXiv:[2511.07253](https://arxiv.org/abs/2511.07253). First public as arXiv:2511.07253v1 (10 Nov 2025). [wiki: arxiv-2511-07253-omniavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-07253-omniavsr/article.md) [wiki: arxiv-2511.07253](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07253/article.md)
2. <a id="ref-2"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; best earlier one-model result at the same pre-training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
3. <a id="ref-3"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [concurrent] [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
4. <a id="ref-4"></a>Cappellazzo, U., Kim, M., Petridis, S. “Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/asru65441.2025.11434763](https://doi.org/10.1109/asru65441.2025.11434763). arXiv:[2503.06362](https://arxiv.org/abs/2503.06362). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms) [wiki: arxiv-2503.06362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.06362/article.md)
5. <a id="ref-5"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. “Resource-adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020, 3652–3656. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md) [wiki: isca-koumparoulis20-resource](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20-resource/article.md)
6. <a id="ref-6"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
7. <a id="ref-7"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
8. <a id="ref-8"></a>Rouditchenko, A., Collobert, R., Likhomanenko, T. “AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2309.17395](https://arxiv.org/abs/2309.17395). Prior. [wiki: arxiv-2309.17395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.17395/article.md)
9. <a id="ref-9"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Prior. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
10. <a id="ref-10"></a>Cappellazzo, U., Kim, M., Chen, H., Ma, P., Petridis, S., Falavigna, D., et al. “Large Language Models are Strong Audio-Visual Speech Recognition Learners.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10889251](https://doi.org/10.1109/ICASSP49660.2025.10889251). arXiv:[2409.12319](https://arxiv.org/abs/2409.12319). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-language-models-are-strong-audio-visual-speech-recognition-learners) [wiki: arxiv-2409.12319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.12319/article.md) [wiki: doi-10.1109-icassp49660.2025.10889251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp49660.2025.10889251/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
