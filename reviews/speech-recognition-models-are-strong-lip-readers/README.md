# Speech Recognition Models are Strong Lip-readers

K R Prajwal, Triantafyllos Afouras, Andrew Zisserman. Interspeech 2024. [doi:10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3, VoxCeleb2 | Voiced corpora |  | ● Standard (Voiced TED/YouTube speech, as in the field.) |
| M02 Teacher signal | Transcripts only | Text labels |  | ● Standard (Lip2Vec regresses audio latents instead [@djilali2023lip2vec].) |
| M03 Train / calibrate | Mapper into frozen Whisper; encoder tuned 2 epochs | Full fine-tuning; of 407 prior | 193 of 407 | ● Standard (Fig. 1 says only the mapper is trained; Sec. 4.2 also tunes the encoder.) |
| M04 Use-time act | Video only at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth crops | Mouth crops |  | ● Standard (Unchanged.) |
| M06 Decoding | Frozen Whisper on mapped features | Decoder trained with recognizer (CTC); of 407 prior | 146 of 407 | ● Standard (6 prior ASR-reuse designs, incl. Lip2Vec, LiteVSR, OpenSR (Appendix).) |
| M07 Runtime aids | Beam 40, no external LM | Neural LM or none |  | ● Standard (The frozen decoder carries its own language prior.) |
| M08 Output | Whisper BPE text | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline.) |
| M11 Eval reference | LRS3 transcripts | Corpus transcripts |  | ● Standard (No public language-ID benchmark (Sec. 6).) |
| M12 Evaluation | One WER per cell, no spread | No run spread; of 88 prior LRS3 | 86 of 88 | ▼ Behind (Three earlier works report run spread, e.g. ten runs [@ma2022visual].) |
| M13 Hardware & limits | Training GPUs only | Mixed |  | ✕ Not reported (Compute saving claimed without figures (Sec. 1).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06), a frozen Whisper fed with mapped AV-HuBERT features, and the training regime (M03), an interface trained through it; both are standard, since Lip2Vec and LiteVSR already decoded video with pretrained speech recognizers [[2]](#ref-2), [[3]](#ref-3), as Sec. 2.1 concedes. New is only the combination of text loss and a frozen off-the-shelf encoder-decoder ASR: Lip2Vec regressed audio latents into a CTC model, and OpenSR tuned video inputs with text loss against a frozen recognizer of its own trained on audio [[4]](#ref-4). The low-data headline fails at equal hours: RAVEn with self-training (audio-model pseudo-labels on the 1,759 unlabelled hours, no language model) reached 24.8% WER [[5]](#ref-5), below the paper's 25.5% despite Whisper's 680k weakly labelled hours; the 5.7-point gain is measured against Lip2Vec, which trains without transcripts. At 433 hours the 24.3% is 0.1 points under RAVEn's 24.4%, within the 0.3-point ten-run spread of another LRS3 lip reader [[6]](#ref-6)<!--calc-->. Evaluation (M12) is behind three earlier works reporting run spread; today USR 2.0 [later] reaches 23.7% at 30 labelled hours [[7]](#ref-7).

## Against the field, component by component

### M06 Processing: a frozen speech recognizer as decoder

**Usual approach:** a text decoder trained with the recognizer; of 407 prior VSR/AVSR studies, 146 name CTC, 136 an attention encoder-decoder, 55 hybrid CTC/attention (Appendix). A pretrained audio speech-recognition stack decodes video-derived features in 6 prior designs, a pretrained LLM in 1, VSP-LLM [[8]](#ref-8).

**State of the art:** among decoders built on a frozen speech model, UASR-LLM [[9]](#ref-9) [later] (2025), an LLM decoder, reaches 25.3% LRS3 WER at 30 labelled hours and 21.4% at 433, 0.2 and 2.9 points below the paper<!--calc-->.

Lip2Vec decodes mapped AV-HuBERT latents with a frozen Wav2Vec2.0 encoder and CTC layer [[2]](#ref-2); LiteVSR "directly reuses the top layers of the ASR model" [[3]](#ref-3); Sec. 2.1 credits both. Against Lip2Vec the departures are the text loss and the encoder-decoder; OpenSR, uncited, had combined both with a frozen recognizer [[4]](#ref-4). No experiment separates them, and the ablations are deferred to "the arXiv version" (Sec. 5.3), which has not appeared (Appendix). Verdict: standard.

### M03 Training: an interface into frozen models

**Usual approach:** end-to-end training or full fine-tuning, named in 193 of 407 prior studies; frozen encoder 17, adapters or prompt tuning 14, LoRA 3 (Appendix). Lip2Vec and OpenSR's few-shot setting train only an interface to frozen models; LiteVSR does so in pre-training only, and VSP-LLM [[8]](#ref-8) QLoRA-tunes its LLM.

**State of the art:** USR 2.0 Large [[7]](#ref-7) [later] (2026), trained throughout with pseudo-labels, reaches 23.7% at 30 labelled and 1,759 unlabelled hours without an external language model, 1.8 points (7% relative) below the paper<!--calc-->.

Fig. 1 states "Only the mapping network (specified by open lock) is trained", but Sec. 4.2 fine-tunes AV-HuBERT for two epochs, and no mapper-only result is given. Verdict: standard.

### M12 Evaluation: the LRS3 comparison and run variability

**Usual approach:** one WER per system with no training-run spread, 86 of 88 prior LRS3 lip-reading studies (main text); 14 of 88 name self-training or pseudo-labels (Appendix).

**State of the art:** at 30 labelled and 1,759 unlabelled hours without an external language model or LLM decoder, 24.8% then (RAVEn, 2023) [[5]](#ref-5) and 23.7% now (USR 2.0, 2026, [later]) [[7]](#ref-7); at 433 hours, 24.4% and 21.5% (21.4% with an LLM decoder [[9]](#ref-9)).

Table 1's "ASR-aided training" group (Sec. 5.1) omits RAVEn, cited as reference 41, which pseudo-labels with its own audio model trained on the same 30 labelled hours. Verdict: behind against the best comparable work, not field practice: three earlier LRS3 lip readers report training-run spread, Ma et al. (ten runs, 32.1 ± 0.3%) [[6]](#ref-6), Lohrenz et al. (five seeds) [[10]](#ref-10) and u-HuBERT (five runs, 29.57 ± 0.29%) [[11]](#ref-11); Table 1 gives none beside a 0.1-point lead.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, VoxCeleb2 | Voiced corpora | – | standard |
| M02 Training-only supervision | Transcripts only | Text labels | – | standard |
| M03 Training and adaptation | Mapper into frozen Whisper; encoder tuned 2 epochs | Full fine-tuning; of 407 prior (193) | [[7]](#ref-7) 23.7% WER, 30 h | standard |
| M04 Use-time action | Video only at test | Voiced speech | – | standard |
| M05 Sensors | Mouth crops | Mouth crops | – | standard |
| M06 Processing and decoding | Frozen Whisper on mapped features | Decoder trained with recognizer (CTC); of 407 prior (146) | [[9]](#ref-9) 25.3% WER, 30 h, frozen speech model | standard |
| M07 Lexicon and LM | Beam 40, no external LM | Neural LM or none | – | standard |
| M08 Output | Whisper BPE text | Subword text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One WER per cell, no spread | No run spread; of 88 prior LRS3 (86) | [[7]](#ref-7) 23.7% WER, 30 h | behind |
| M13 Device and cost | Training GPUs only | Mixed | – | not reported |

## Where the claims outrun the evidence

- Abstract: "an impressive gain of 5.7 WER in the low data regime" compares with Lip2Vec's 31.2% (Table 1), trained without transcripts [[2]](#ref-2); RAVEn at equal hours is 0.7 points better<!--calc--> [[5]](#ref-5).
- The claim of "state-of-the-art results on the standard lip-reading benchmarks" (Sec. 1) rests on LRS3 alone (Sec. 4.1) and, at 433 hours, a 0.1-point lead<!--calc--> without spread.
- Sec. 1 claims "a significant improvement" in visual language identification; Sec. 6 states the earlier splits were not released and argues its shorter clips make the test harder; 78.7% against 67.2% compares different splits, and significance is untested.
- No check excludes the TED talks behind the LRS3 test set (Sec. 4.1) from Whisper's 680k hours of weakly labelled audio<!--calc-->.

## What the field needs next

- M06: one mapper before a frozen CTC ASR and a frozen encoder-decoder ASR, each trained with text loss and with Lip2Vec's audio-latent loss.
- M03: mapper-only against mapper plus encoder fine-tuning, and frozen against LoRA-tuned Whisper, at 30 and 433 hours.
- M12: LRS3 rows grouped by labelled and unlabelled hours, self-training and LM use, with three or more seeds per cell.

## Questions for the authors

- Which validation partition selects checkpoints, and how does it relate to the 30-hour trainval set (Sec. 4.2)?
- Why are RAVEn's self-training rows absent from Table 1?
- How are references and hypotheses normalized before WER scoring?
- Where are the ablations of Sec. 5.3 and the code promised in Sec. 1 published?

## Appendix: literature search

Target first public 2024-09 (Interspeech 2024; no arXiv version found by author search up to 2026-12); prior means first public before 2024-03, [concurrent] 2024-03 to 2025-03, [later] after 2025-03; month from the arXiv id, else year. Counts are keyword matches in the main paper text (reference list and appendices after it removed), mentions included (upper bounds), one count per study.

- M06, generative-text-decoder-vsr (topic table, appended). Inclusion rule: VSR/AVSR studies with text output and their decoders; studies naming a pretrained audio speech-recognition model in a lip-reading context are classified by whether that model decodes video-derived features at test (teacher, pseudo-labeller, scorer and audio-branch uses excluded). Counts: slot-filled 7,345; keyword matches 740 unique studies, 739 without the target (407 prior, 51 [concurrent], 135 [later], 146 date unresolved). Usual design: CTC named in 146 of 407 prior, attention encoder-decoder 136, hybrid CTC/attention 55. Pretrained-ASR reuse: 17 prior matches, 4 designs (LipSound2, arXiv 2112.04748; Lip2Vec; Kim et al., arXiv 2308.09311; LiteVSR), 13 excluded (teacher distillation 1, pseudo-labelling or mentions 7, audio at test 2, scoring or synthesis loss 3); 2 more prior designs outside the matches, zero-shot transfer of an audio-trained recognizer through a shared audio-visual encoder: u-HuBERT [[11]](#ref-11) and OpenSR [[4]](#ref-4) (6 in all); pretrained LLM decoder 1 (VSP-LLM); video features fed to Whisper in 0 of 20 prior Whisper matches; [concurrent] 13 reuse matches, 1 video-only design; VALLR (arXiv 2503.21408, [concurrent]) reports 18.7% at 30 labelled hours with an LLM on predicted phonemes and no unlabelled pre-training, outside the frozen-speech-model setting. Same-group priors: Deep AVSR (2018, target reference 9), ASR-teacher distillation (2020, reference 24) [[12]](#ref-12) and VTP (2021, reference 36), all training the decoder with the recognizer. Papers read: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[12]](#ref-12), [[9]](#ref-9), [[4]](#ref-4), [[11]](#ref-11). Known-item recall 1.0 (seed set of the topic table).
- M03, frozen-encoder-parameter-efficient-training-vsr (topic table, appended). Inclusion rule: the same VSR/AVSR population classified by the training regime its text names, plus training only an interface into a frozen pretrained speech-recognition or language model. Counts: slot-filled 1,526; keyword matches 740 unique studies (407 prior). Usual design: end-to-end or full fine-tuning 193 of 407; frozen encoder 17; adapters or prompt tuning 14; LoRA 3; only an interface trained into frozen models in Lip2Vec and OpenSR (few-shot); LiteVSR in pre-training only; VSP-LLM QLoRA-tunes its LLM. Papers read: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9). Known-item recall 1.0 (seed set of the topic table).
- M12, lrs3-visual-only-wer (topic table, appended). Inclusion rule: visual-only LRS3 test WER; protocol counts over studies naming LRS3 and lip reading, VSR or AVSR (205 unique without the target: 88 prior, 30 [concurrent], 66 [later], 21 date unresolved). Counts: slot-filled 6,960. Usual design: one WER per system with no training-run spread, 86 of 88 prior (main text, so appendix-only spreads are missed); 8 run-spread matches, of which 1 is a training-run spread (Ma et al.) and 7 are frame normalization or test-sample spread; Lohrenz et al. add five seeds in an appendix; u-HuBERT (five runs on the same LRS3 visual-only test) is not in this population. Verdict yardstick: three or more comparable earlier works reporting training-run spread, the best one read. Self-training or pseudo-labels 14 of 88; text normalization stated in 1 of 88. Papers read: [[6]](#ref-6), [[10]](#ref-10), [[11]](#ref-11), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 1.0 (seed set of the topic table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech 2024*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). [wiki: isca-prajwal24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24_interspeech/article.md) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md)
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13744-13755. doi:[10.1109/ICCV51070.2023.01268](https://doi.org/10.1109/ICCV51070.2023.01268). arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
3. <a id="ref-3"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
4. <a id="ref-4"></a>Cheng, X., Jin, T., Li, L., Lin, W., Duan, X., Zhao, Z. “OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 6592-6607. doi:[10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363). arXiv:[2306.06410](https://arxiv.org/abs/2306.06410). [wiki: arxiv-2306.06410](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.06410/article.md)
5. <a id="ref-5"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
7. <a id="ref-7"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
8. <a id="ref-8"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
9. <a id="ref-9"></a>Zhang, J., Wan, G., Li, J., Gao, J., Zhao, D., Ling, Z. “Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models.” *arXiv preprint*, 2025. arXiv:[2510.22961](https://arxiv.org/abs/2510.22961). [later] [wiki: arxiv-2510.22961](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.22961/article.md) [wiki: arxiv-2510-22961-sfmavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510-22961-sfmavsr/article.md)
10. <a id="ref-10"></a>Lohrenz, T., Möller, B., Li, Z., Fingscheidt, T. “Relaxed Attention for Transformer Models.” *arXiv preprint*, 2022. arXiv:[2209.09735](https://arxiv.org/abs/2209.09735). [wiki: arxiv-2209.09735](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.09735/article.md)
11. <a id="ref-11"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)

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
- [`components/M06/generative-text-decoder-vsr.csv`](../../components/M06/generative-text-decoder-vsr.csv): M06 topic "generative-text-decoder-vsr", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 131, 2 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
