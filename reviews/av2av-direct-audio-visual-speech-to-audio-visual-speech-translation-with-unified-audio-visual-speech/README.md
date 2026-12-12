# AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation

Jeongsoo Choi, Se Jin Park, Minsu Kim, Yong Man Ro. CVPR 2024 (arXiv December 2023). [doi:10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580) · [arXiv:2312.02512](https://arxiv.org/abs/2312.02512)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Public multilingual video (7,011 h), audio-only parallel speech (12,000 h) | Public corpora |  | ● Standard (Unchanged corpora.) |
| M02 Teacher signal | Multilingual AV-HuBERT retraining | Audio-visual self-supervised pre-training |  | ● Standard (English units: 17.63 vs 26.57 Es-En (Table 4).) |
| M03 Train / calibrate | Translator trained on audio-only units, run on video | Translator trained on paired video translation data only, of 3 earlier lip or audio-visual translators | 2 of 3 | ● Standard (Applies u-HuBERT's zero-shot transfer [@hsu2022uhubert] to translation; LRS3-T lead confounded by about 12,000 h of extra parallel speech.) |
| M04 Use-time act | Voiced speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Camera and microphone | Camera and microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Unit-to-unit transformer over 1,000 audio-visual units | Unit-to-unit or text-mediated translation |  | ● Standard (Same group's unit translator (target ref. 11).) |
| M07 Runtime aids | Language tokens; source speaker d-vector and face | Speaker conditioning from a reference clip |  | ● Standard (Speaker similarity 0.222 vs 0.266 (Table 6).) |
| M08 Output | Translated speech plus talking face | Four-stage cascade (ASR, MT, TTS, face generation) for face output; text output in 2 of 3 lip or audio-visual translators | 2 of 3 | ▲ Ahead (First direct audio-visual output; AV-TranSpeech outputs speech only [@huang2023avtranspeech].) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | TTS-synthesised target speech | Synthesised translation references |  | ● Standard (Synthetic references.) |
| M12 Evaluation | ASR-BLEU, LSE, FID, MOS; one value per cell | BLEU on transcripts of output speech |  | ● Standard (Comparator values copied, not re-scored.) |
| M13 Hardware & limits | 732M parameters; 1.36 s per 2.03 s clip | Offline timing and model size |  | ● Standard (Offline timing.) |

</details>

## Verdict

On LRS3-T translation from audio-visual input to speech, AV2AV's 50.9 (En-Es) and 41.4 (En-Fr) BLEU after fine-tuning on the 200 paired hours [[1]](#ref-1) was a new best over AV-TranSpeech's 45.2 and 33.6 [[2]](#ref-2), with about 12,000 hours of extra parallel speech and comparator values copied from AV-TranSpeech's paper; it remains the best LRS3-T En-X figure, while the [later] MAVFlow adds at most 0.46 BLEU on MuAViC X-En through a new renderer [[3]](#ref-3).<!--calc--> The output is ahead as a first demonstration: none of the three earlier lip or audio-visual translators returns a talking face (Appendix). Training the translator on audio-only parallel speech is standard: it applies u-HuBERT's zero-shot transfer [[4]](#ref-4) to translation, and its LRS3-T lead is confounded by the extra data. The weakest claim is parity with text cascades: on MuAViC the system trails the audio-visual cascade by 9.1 BLEU into Italian and 10.3 into Portuguese.<!--calc-->

## Against the field, component by component

### M08 Output: translated speech with a lip-synchronised face

**Usual approach:** two of the three earlier lip or audio-visual translators output text, MuAViC [[5]](#ref-5) and MixSpeech [[6]](#ref-6); AV-TranSpeech outputs speech and leaves the video untouched [[2]](#ref-2). A translated face existed only at the end of four-stage cascades from audio (recognition, text translation, text-to-speech, face generation), the line the target cites through Prajwal et al. [[7]](#ref-7).

**State of the art:** AV-TranSpeech's 45.2 / 33.6 BLEU on LRS3-T (2023, 200 paired hours, beam 10) was the best earlier speech-output result [[2]](#ref-2); AV2AV's 50.9 / 41.4 (Table 1) is 5.7 and 7.8 points higher.<!--calc--> The [later] direct systems build on AV2AV rather than replace it: MAVFlow (2025) reaches 26.97 vs 26.57 on MuAViC Es-En with a flow-matching renderer [[3]](#ref-3), and Goncalves et al. (2025) keep ASR-BLEU level (35.18 vs 35.13 En-Es on their LRS3 setup) while cutting LSE-D by 9.2% on average [[8]](#ref-8).

Of 25 studies in the collection whose text names speech-to-speech translation, dubbing or face-to-face translation, one earlier system translates audio-visual input into speech and none into speech with a face (Appendix). Verdict: ahead, first direct audio-visual to audio-visual translation.

### M03 Training: audio-only parallel speech, applied to video

**Usual approach:** two of the three earlier lip or audio-visual translators train only on paired video translation data; AV-TranSpeech adds distillation from a translator trained on audio-only CoVoST, reaching 21.5 / 24.4 BLEU with 10 paired hours [[2]](#ref-2). Lip readers used audio-only corpora as an auxiliary set [[9]](#ref-9) or a pre-trained audio front end [[10]](#ref-10); u-HuBERT decoded video with a recognizer fine-tuned only on audio [[4]](#ref-4). AV2AV trains on audio-only units of its retrained AV-HuBERT encoder [[11]](#ref-11).

**State of the art:** at matched 10 paired hours on LRS3-T (2023), AV2AV reaches 39.8 / 34.7 BLEU against AV-TranSpeech's 21.5 / 24.4 (Table 1), but with about 12,000 hours of parallel speech and the group's pre-trained unit translator (Sec. 4.3) against CoVoST distillation [[2]](#ref-2).

The sides are not matched in data: about 12,000 hours of parallel speech in 19 languages plus 7,011 hours for the encoder against 200 paired hours per pair. The paper's A5 row shows audio units on the same data give 26.15 Es-En against 26.04 (Table 2), so the unified units cost nothing on audio but do not produce the lead. Verdict: standard; the zero-shot design is u-HuBERT's and the result comparison is not matched in data.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public multilingual video (7,011 h), audio-only parallel speech (12,000 h) | Public corpora | – | standard |
| M02 Training-only supervision | Multilingual AV-HuBERT retraining | Audio-visual self-supervised pre-training | – | standard |
| M03 Training and adaptation | Translator trained on audio-only units, run on video | Translator trained on paired video translation data only, of 3 earlier lip or audio-visual translators (2) | – | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Camera and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | Unit-to-unit transformer over 1,000 audio-visual units | Unit-to-unit or text-mediated translation | – | standard |
| M07 Lexicon and LM | Language tokens; source speaker d-vector and face | Speaker conditioning from a reference clip | – | standard |
| M08 Output | Translated speech plus talking face | Four-stage cascade (ASR, MT, TTS, face generation) for face output; text output in 2 of 3 lip or audio-visual translators (2) | This paper: 50.9 BLEU (speech output, LRS3-T En-Es, 200 h); earlier 45.2 [[2]](#ref-2) | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | TTS-synthesised target speech | Synthesised translation references | – | standard |
| M12 Evaluation | ASR-BLEU, LSE, FID, MOS; one value per cell | BLEU on transcripts of output speech | – | standard |
| M13 Device and cost | 732M parameters; 1.36 s per 2.03 s clip | Offline timing and model size | – | standard |

## Where the claims outrun the evidence

- **Parity with cascades (Sec. 4.5.2).** The X-En mean is 26.40 against 27.19 for the audio-visual cascade, but the En-X mean is 19.87 against 25.68, a 46% relative loss on En-Pt (12.35 vs 22.66, Table 2).<!--calc--> The authors say the comparison does not aim at state-of-the-art performance (Sec. 4.4); the claim holds for X-En only.
- **Comparator scored elsewhere.** The AV-TranSpeech values in Table 1 equal its own Tables 2 and 4 [[2]](#ref-2); re-scoring with the target's recogniser is not stated (Sec. 4.5.1), and BLEU on transcripts depends on it.
- **Noise.** Against the audio-visual cascade, AV2AV leads only at -5 dB (17.31 vs 15.39) and 0 dB (22.69 vs 21.93) and trails at 5 dB, 10 dB and clean (Table 3).
- **Renderer.** From ground-truth units, LSE-C 7.91, LSE-D 6.65 and FID 3.18 against 8.14, 6.68 and 3.56 for ground-truth audio driving Wav2Lip (Table 5): sync on par, not better; speaker similarity 0.222 is below an off-the-shelf synthesizer's 0.266 (Table 6).
- **Synthetic references.** MuAViC targets are VITS speech (Sec. 4.1) and LRS3-T targets are text-to-speech renderings of translated transcripts (Suppl. Sec. 7), so every BLEU, the headline included, measures agreement with synthetic speech.

## What the field needs next

- M11: a test set with human-spoken, filmed translations.
- M12: one recogniser, beam and normalisation for both systems on one LRS3-T split.
- M03: paired-data systems trained on the same 12,000 hours, to separate data from design.
- M08: lip-sync and identity measured on translated outputs.

## Questions for the authors

- Were the AV-TranSpeech values re-run or copied?
- Is the LRS3-T test split identical to AV-TranSpeech's?

## Appendix: literature search

**M08 audio-visual-speech-translation-output.** Inclusion rule: whole-collection main-text keyword matches for speech-to-speech translation, S2ST, AV2A, A2AV, face-to-face translation, video translation, visual dubbing, talking-head translation or lip-synchronous translation (34 records, 25 unique studies besides the target), dated against 2023-12 (prior before 2023-06, [concurrent] to 2024-06); a study counts when it translates from lip or audio-visual input into speech, or speech with a face. All 25 decided at the matching passage: prior 12, [concurrent] 4, [later] 8, date unresolved 1; speech-output translators from lip or audio-visual input: 1 prior (AV-TranSpeech), 0 [concurrent], 0 [later]; face output: 0. With the table's two earlier text-output translators (MuAViC, MixSpeech), the prior translator population is 3, of which 2 output text. Table counts: 3,268 studies with the output slot filled; 1,049 unique studies with lip-reading keyword matches. Read in full: AV-TranSpeech [[2]](#ref-2), MuAViC [[5]](#ref-5); also read in full: MixSpeech [[6]](#ref-6). [Later] direct audio-visual to audio-visual systems outside the collection, read at their result tables: MAVFlow [[3]](#ref-3), Goncalves et al. [[8]](#ref-8). Known-item recall 1.0 (1 of 1 seed). Cascades with face output (target refs. 15-19) are outside the collection.

**M03 audio-only-speech-corpus-in-non-acoustic-recognizer-training.** Inclusion rule: the 3 prior lip or audio-visual translators above, classified by how the translator that reads video is trained: paired video data only 2, paired data plus distillation from an audio-only translator 1, audio-only translation data alone 0; zero-shot transfer in recognition: u-HuBERT (2022-07). Table counts: 1,526 studies with the training slot filled, 23 unique studies with keyword matches. Read in full: u-HuBERT [[4]](#ref-4), AV-TranSpeech Table 4 [[2]](#ref-2); also read in full: [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Choi, J., Park, S. J., Kim, M., Ro, Y. M. “AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27315-27327. doi:[10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580). arXiv:[2312.02512](https://arxiv.org/abs/2312.02512). Target. [wiki: arxiv-2312.02512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.02512/article.md) [wiki: cvf24-choi_av2av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-choi_av2av/article.md)
2. <a id="ref-2"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 8590-8604. doi:[10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479). arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). Prior; audio-visual input, translated speech output; best earlier LRS3-T result. [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)
3. <a id="ref-3"></a>Cho, S., Choi, J., Kim, S., Yun, S. “MAVFlow: Preserving Paralinguistic Elements with Conditional Flow Matching for Zero-Shot AV2AV Multilingual Translation.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025, 13151-13161. doi:[10.1109/ICCV51701.2025.01222](https://doi.org/10.1109/ICCV51701.2025.01222). arXiv:[2503.11026](https://arxiv.org/abs/2503.11026). Later; direct AV-to-AV translation built on AV2AV's unit translator. [later]
4. <a id="ref-4"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems*, 2022, 35, 21157-21170. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; zero-shot transfer of an audio-trained recognizer to visual and audio-visual input. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
5. <a id="ref-5"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; audio-visual speech-to-text translation, text output. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
6. <a id="ref-6"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Prior; translation from lip video, text output. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
7. <a id="ref-7"></a>K R, P., Mukhopadhyay, R., Philip, J., Jha, A., Namboodiri, V., Jawahar, C. V. “Towards Automatic Face-to-Face Translation.” *Proceedings of the 27th ACM International Conference on Multimedia*, 2019, 1428-1436. doi:[10.1145/3343031.3351066](https://doi.org/10.1145/3343031.3351066). Prior; cascaded translation from audio with a generated talking face; cited by the target as ref. 19.
8. <a id="ref-8"></a>Goncalves, L., Mathur, P., Niu, X., Houston, B., Lavania, C., Vishnubhotla, S., et al. “Improving Lip-synchrony in Direct Audio-Visual Speech-to-Speech Translation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890684](https://doi.org/10.1109/ICASSP49660.2025.10890684). arXiv:[2412.16530](https://arxiv.org/abs/2412.16530). Later; AV2AV-based system with lip-synchrony duration modelling. [later]
9. <a id="ref-9"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; auxiliary audio-only training set beside paired video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
10. <a id="ref-10"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; audio front end pre-trained on Libri-Light transferred into audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md)
11. <a id="ref-11"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the audio-visual encoder the target retrains on multilingual data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)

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
- [`components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](../../components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv): M03 topic "audio-only-speech-corpus-in-non-acoustic-recognizer-training", every candidate paper with its decision (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)
- [`components/M08/audio-visual-speech-translation-output.csv`](../../components/M08/audio-visual-speech-translation-output.csv): M08 topic "audio-visual-speech-translation-output", every candidate paper with its decision (3268 slot-filled, 1049 pattern match, usual design in 552, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits](../deep-learning-based-audio-visual-speech-recognition-for-bosnian-digits/) (2024). No shared benchmark: 72% lip-only on five speakers' Bosnian digits, 12.9 points below the same design on a larger English corpus; 100% audio-visual only ties audio, on an apparently leaky split.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
