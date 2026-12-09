# Speech Recognition Models are Strong Lip-readers

K R Prajwal, Triantafyllos Afouras, Andrew Zisserman. Interspeech 2024. [doi:10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06), a frozen Whisper fed with mapped AV-HuBERT features, and the training regime (M03), an interface trained through it; both are standard, since Lip2Vec and LiteVSR already decoded video with pretrained speech recognizers [[2]](#ref-2), [[3]](#ref-3), as Sec. 2.1 concedes. New is the route, text cross-entropy through a frozen encoder-decoder ASR, whereas the 4 prior reuse designs in the Appendix train against audio-derived targets. The low-data headline fails like-for-like: at 30 labelled and 1,759 unlabelled hours without a language model, RAVEn with self-training reached 24.8% WER [[4]](#ref-4), below the paper's 25.5%, while the 5.7-point gain is measured against Lip2Vec, which trains without transcripts. At 433 hours the 24.3% is 0.1 points under RAVEn's 24.4% (inference), below the 0.3-point ten-run standard deviation of Ma et al. [[5]](#ref-5), with no spread reported. Evaluation (M12) is behind the best comparable work on run variability; today USR 2.0 [later] reaches 23.7% at 30 labelled hours [[6]](#ref-6).

## Against the field, component by component

### M06 Processing: a frozen speech recognizer as decoder

**Usual approach:** a text decoder trained with the recognizer; of 407 prior VSR/AVSR studies, 146 name CTC, 136 an attention encoder-decoder, 55 hybrid CTC/attention (keyword matches, Appendix). A pretrained audio speech-recognition stack decodes video-derived features in 4 prior designs, a pretrained LLM in 1, VSP-LLM [[7]](#ref-7).

**State of the art:** UASR-LLM [[8]](#ref-8) [later] (2025), a frozen speech foundation model with a LoRA-tuned LLM decoder, reaches 25.3% LRS3 WER at 30 labelled hours and 21.4% at 433, 0.2 and 2.9 points below the paper (inference).

Lip2Vec decodes mapped AV-HuBERT latents with a frozen Wav2Vec2.0 encoder and CTC layer [[2]](#ref-2); LiteVSR "directly reuses the top layers of the ASR model" [[3]](#ref-3); the authors credit both: "previous methods [26, 27] have shown that ASR models can be adapted for lip-reading" (Sec. 2.1). The departures are the training signal (text loss, not audio latents) and the decoder type (attention encoder-decoder, not CTC); no experiment separates them, and the ablations are deferred to "the arXiv version" (Sec. 5.3), which the paper does not identify. Verdict: standard.

### M03 Training: an interface into frozen models

**Usual approach:** end-to-end training or full fine-tuning, named in 193 of 407 prior studies; frozen encoder 17, adapters or prompt tuning 14, LoRA 3 (keyword matches, Appendix). Lip2Vec, LiteVSR and VSP-LLM [[7]](#ref-7) train interfaces to frozen models.

**State of the art:** USR 2.0 Large [[6]](#ref-6) [later] (2026), trained throughout with pseudo-labels, reaches 23.7% at 30 labelled and 1,759 unlabelled hours without an external language model, 1.8 points (7% relative) below the paper (inference).

Fig. 1 states "Only the mapping network (specified by open lock) is trained", but Sec. 4.2 fine-tunes AV-HuBERT for two epochs, and no mapper-only result is given. "Much faster to train" (Sec. 2.1) has no baseline timing beside "a few hours on 4 Tesla V100 GPUs" (Sec. 4.2). Verdict: standard.

### M12 Evaluation: the LRS3 comparison and run variability

**Usual approach:** one WER per system with no training-run spread, 86 of 88 prior LRS3 lip-reading studies; 14 of 88 name self-training or pseudo-labels (keyword matches, Appendix).

**State of the art:** at 30 labelled and 1,759 unlabelled hours without an external language model, 24.8% then (RAVEn, 2023) [[4]](#ref-4) and 23.7% now (USR 2.0, 2026, [later]); at 433 hours, 24.4% and 21.5% [[6]](#ref-6).

Table 1's second group covers "ASR-aided training" (Sec. 5.1), yet omits RAVEn, which the paper cites as reference 41 and which pseudo-labels with its own model trained on the same 30 labelled hours. VSP-LLM (prior; 29.8% at 30 hours) is also absent [[7]](#ref-7). Verdict: behind on run variability against the best comparable work: ten runs per LRS3 experiment in Ma et al. (32.1 ± 0.3%) [[5]](#ref-5), five seeds in Lohrenz et al. [[9]](#ref-9), five runs in u-HuBERT (29.57 ± 0.29%) [[10]](#ref-10); Table 1 gives no spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, VoxCeleb2 | Voiced corpora | – | not applicable |
| M02 Training-only supervision | Transcripts only | Text labels | – | standard |
| M03 Training and adaptation | Mapper into frozen Whisper; encoder tuned 2 epochs | Full fine-tuning; of 407 prior (pattern match 193) | [[6]](#ref-6) 23.7% WER, 30 h | standard |
| M04 Use-time action | Video only at test | Voiced speech | – | standard |
| M05 Sensors | Mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | Frozen Whisper on mapped features | Decoder trained with recognizer (CTC); of 407 prior (pattern match 146) | [[8]](#ref-8) 25.3% WER, 30 h | standard |
| M07 Lexicon and LM | Beam 40, no external LM | Neural LM or none | – | standard |
| M08 Output | Whisper BPE text | Subword text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One WER per cell, no spread | No run spread; of 88 prior LRS3 (pattern match 86) | [[6]](#ref-6) 23.7% WER, 30 h | behind |
| M13 Device and cost | Training GPUs only | Mixed | – | not reported |

## Where the claims outrun the evidence

- Abstract: "an impressive gain of 5.7 WER in the low data regime" is measured against Lip2Vec's 31.2% (Table 1), trained without transcripts [[2]](#ref-2); against RAVEn at identical hours the paper is 0.7 points worse (inference) [[4]](#ref-4).
- "State-of-the-art results on the standard lip-reading benchmarks" (Sec. 1) rests on LRS3 alone (Sec. 4.1) and, at 433 hours, a 0.1-point lead (inference) without spread.
- Sec. 1 claims "a significant improvement" in visual language identification; Sec. 6 concedes the earlier splits were not released and test clips can be shorter than 5 seconds, so 78.7% against 67.2% is unmatched and untested for significance.
- No check excludes the TED talks behind the LRS3 test set (Sec. 4.1) from Whisper's 680k hours of web audio (inference).

## What the field needs next

- M06: one mapper before a frozen CTC ASR and a frozen encoder-decoder ASR, each trained with text loss and with Lip2Vec's audio-latent loss.
- M03: mapper-only against mapper plus encoder fine-tuning, and frozen against LoRA-tuned Whisper, at 30 and 433 hours.
- M12: LRS3 rows grouped by labelled and unlabelled hours, self-training and LM use, with three or more seeds per cell.

## Questions for the authors

- Which validation partition selects checkpoints, and how does it relate to the 30-hour trainval set (Sec. 4.2)?
- What WER does the model reach without the AV-HuBERT fine-tuning?
- Why are RAVEn's self-training rows absent from Table 1?
- How are references and hypotheses normalized before WER scoring?
- Where are the ablations of Sec. 5.3 published?

## Appendix: literature search

Target first public 2024-09 (Interspeech 2024; no earlier preprint); prior means first public before 2024-03, [concurrent] 2024-03 to 2025-03, [later] after 2025-03; month from the arXiv id, else year. Counts are keyword matches in the paper text with the reference list removed, mentions included (upper bounds), one count per study.

- M06, generative-text-decoder-vsr (published table, appended). Inclusion rule: VSR/AVSR studies with text output and their decoders; studies naming a pretrained audio speech-recognition model in a lip-reading context are classified by whether that model decodes video-derived features at test (teacher, pseudo-labeller, evaluator and audio-branch uses excluded). Counts: slot-filled 7,345; keyword matches 740 unique studies, 739 without the target (407 prior, 51 [concurrent], 135 [later], 146 date unresolved). Usual design: CTC named in 146 of 407 prior, attention encoder-decoder 136, hybrid CTC/attention 55. Pretrained-ASR reuse: 17 prior matches, 4 designs (LipSound2, Lip2Vec, Kim et al., LiteVSR), 13 excluded (teacher distillation 1, pseudo-labelling or mentions 7, audio at test 2, scoring or synthesis loss 3); pretrained LLM decoder 1 (VSP-LLM); video features fed to Whisper in 0 of 20 prior Whisper matches; [concurrent] 13 reuse matches, 1 video-only design. Same-group prior: ASR-teacher distillation (2020) [[11]](#ref-11), cited by the target as reference 24. Papers read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[11]](#ref-11), [[8]](#ref-8). Known-item recall 1.0 (seed set of the published table).
- M03, frozen-encoder-parameter-efficient-training-vsr (published table, appended). Inclusion rule: the same VSR/AVSR population classified by the training regime its text names, plus training only an interface into a frozen pretrained speech-recognition or language model. Counts: slot-filled 1,526; keyword matches 740 unique studies (407 prior). Usual design: end-to-end or full fine-tuning 193 of 407; frozen encoder 17; adapters or prompt tuning 14; LoRA 3; frozen recognizer with a trained interface in 3 read designs (Lip2Vec, LiteVSR, VSP-LLM). Papers read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8). Known-item recall 1.0 (seed set of the published table).
- M12, lrs3-visual-only-wer (published table, appended). Inclusion rule: visual-only LRS3 test WER; protocol counts over studies naming LRS3 and lip reading, VSR or AVSR (205 unique without the target: 88 prior, 30 [concurrent], 66 [later], 21 date unresolved). Counts: slot-filled 6,960. Usual design: one WER per system with no training-run spread, 86 of 88 prior; 8 run-spread matches, of which 1 is a training-run spread (Ma et al.) and 7 are frame normalization or test-sample spread; Lohrenz et al. add five seeds in an appendix; u-HuBERT (five runs) is not in this population. Self-training or pseudo-labels 14 of 88; text normalization stated in 1 of 88. Papers read: [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10), [[4]](#ref-4), [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6). Known-item recall 1.0 (seed set of the published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-recognition-models-are-strong-lip-readers.bib](speech-recognition-models-are-strong-lip-readers.bib).

1. <a id="ref-1"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech 2024*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md)
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13744-13755. doi:[10.1109/ICCV51070.2023.01268](https://doi.org/10.1109/ICCV51070.2023.01268). arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
3. <a id="ref-3"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
4. <a id="ref-4"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
5. <a id="ref-5"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
8. <a id="ref-8"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [later] [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
9. <a id="ref-9"></a>Lohrenz, T., Möller, B., Li, Z., Fingscheidt, T. “Relaxed Attention for Transformer Models.” *arXiv preprint*, 2022. arXiv:[2209.09735](https://arxiv.org/abs/2209.09735). [wiki: arxiv-2209.09735](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.09735/article.md)
10. <a id="ref-10"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
11. <a id="ref-11"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
