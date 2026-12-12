# SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization

Young Jin Ahn, Jungwoo Park, Sangha Park, Jonghyun Choi, Kee-Eung Kim. Interspeech 2024. [doi:10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432) · [arXiv:2406.12233](https://arxiv.org/abs/2406.12233)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech, public corpora | Voiced speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | vq-wav2vec tokens, 4 per frame, cross-entropy on all frames, joint loss | Discrete audio-unit prediction, among 24 prior | 9 of 24 | ● Standard (Same target type in 3 prior video-to-speech systems.) |
| M03 Train / calibrate | Single-stage joint training; VoxCeleb2 with automatic transcripts at 1,992 h | Supervised benchmark training |  | ● Standard (Seeds and checkpoint selection not given.) |
| M04 Use-time act | Voiced speech video | Voiced speech at use time |  | ● Standard (Unchanged.) |
| M05 Sensing | MediaPipe mouth ROI, 96x96 crop; landmarks for pointcloud | Camera mouth ROI |  | ● Standard (Unchanged.) |
| M06 Decoding | ResNet-18 + Transformer (word); Conformer CTC/attention (sentence) | CNN front end + sequence model |  | ● Standard (Pointcloud variant follows Another Point of View.) |
| M07 Runtime aids | External LM in some rows, unspecified | LM in sentence decoding |  | ● Standard (LM type, data and weight not stated.) |
| M08 Output | Word class; transcript | Word class or transcript |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline output | No confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | Offline output | No correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset labels; automatic VoxCeleb2 transcripts | Dataset transcripts |  | ● Standard (Labeller hours not counted.) |
| M12 Evaluation | Three-seed means; rows grouped by video hours | One WER per system without run spread, among 31 prior | 28 of 31 | ● Standard (Auto-AVSR 1,902 h row absent.) |
| M13 Hardware & limits | Training on 4×A100; inference cost not quantified | Offline benchmark studies |  | ✕ Not reported (Forward-pass cost claim unquantified.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02): cross-entropy on pretrained vq-wav2vec tokens at every video frame, added to the recognition loss. Against 24 prior studies that bring audio into a video-only model (Appendix) this is standard: video-to-speech systems already use frame-level cross-entropy on discrete audio units [[2]](#ref-2), [[3]](#ref-3), and recognizers already train on all-frame audio-derived targets, frame-wise cross-entropy on ASR posteriors [[4]](#ref-4) and L1 on ASR features [[5]](#ref-5). The authors' own control shows the acoustic tokens are not what helps: frame-aligned ASR character labels reach 93.1% on LRW against 93.2% (Table 1), and they call the indicator type "trivial" (Sec. 4). The LRW result is a three-run mean from LRW video alone, 1.5 points above the best earlier Table 1 row<!--calc-->. At about 1,900 h the sentence-level lead shrinks to 2.0 points against the same-size Auto-AVSR row that Table 3 omits [[6]](#ref-6), and the ninefold figure has no stated comparison.

## Against the field, component by component

### M02 Training-only supervision: frame-level audio-token targets

**Usual approach:** Of 24 prior studies that train a video-only model on targets from the paired audio (screened; Appendix), 9 predict discrete audio units, 6 continuous audio features or latents, 5 distil and 4 recall an audio memory; the 5 recognizers among the 9 weight masked frames by default, as Kim et al. do [[7]](#ref-7). SyncVSR predicts four tokens on every frame, jointly with the task loss (Sec. 2).

**State of the art:** on LRW, Ma et al. reach 93.5% top-1 with word boundaries and extra pre-training data (2022) [[8]](#ref-8); SyncVSR reports 95.0% with word boundaries and 93.2% without, from LRW alone (Table 1).

VCVTS [[2]](#ref-2) and Choi et al. [[3]](#ref-3) already train lip-video networks with frame-level cross-entropy on discrete audio units. In recognition, KD + CTC applies frame-wise cross-entropy on ASR character posteriors at every frame [[4]](#ref-4), and CM-Aux an all-frame L1 loss on ASR features [[5]](#ref-5); adding AV-HuBERT's unit loss on unmasked frames gives 55.7% against 55.3% LRS3 WER [[9]](#ref-9) (App. D). The token type is not shown to matter: ASR character pseudo-labels on the same Transformer give 93.1% and 94.8% against 93.2% and 95.0% (Table 1). On LRS2 the loss moves WER from 43.2% to 30.7% (Table 4; data and language model not stated). Verdict: standard. The target type has 3 prior instances (Appendix), and the driver is dense frame-level supervision from audio-derived labels.

### M12 Evaluation: run spread and matched comparators

**Usual approach:** 28 of 31 prior LRS3 lip-reading systems report one WER with no spread over training runs (screened; Appendix). SyncVSR averages three seeds (Sec. 3), with standard deviations on LRW (Table 1) and a bound below 0.5 for Table 3.

**State of the art:** USR 2.0 Huge, 17.6% LRS3 WER without a language model from 3,305 h of public video (2026) [[10]](#ref-10) [later], 5.8 points below SyncVSR's 23.4% without one; lower WERs (SynthVSR 16.9%, LP Conformer 12.8%) use 6,720 to 100,000 h [[10]](#ref-10)<!--calc-->. USR reaches 21.5% with a language model (2024) [[11]](#ref-11) [concurrent], equal to SyncVSR with 233 fewer hours and no external-ASR labels<!--calc-->.

The 1,992 h row includes 1,323 h of VoxCeleb2 with automatic transcriptions (Sec. 3), made with WhisperX in code released in 2024-08; the audio behind that labeller and the vq-wav2vec quantizer is not counted. The matched comparator is Auto-AVSR at 1,902 h, 23.5% with a language model, a 768-dimension Conformer of 250.4 M parameters [[6]](#ref-6): SyncVSR gains 2.0 points (8.5% relative), against 5.1 at 438 h<!--calc-->. The sentence configuration released in 2024-10 is that size, against 328 M for RAVEn Large [[12]](#ref-12), so "base-size" beating "large-size" (Sec. 4) compares similar sizes<!--calc-->. Verdict: standard; 3 of 31 priors also report run spread (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech, public corpora | Voiced speech corpora | – | standard |
| M02 Training-only supervision | vq-wav2vec tokens, 4 per frame, cross-entropy on all frames, joint loss | Discrete audio-unit prediction, among 24 prior (9) | [[8]](#ref-8) LRW 93.5% (word boundaries, extra data, 2022) | standard |
| M03 Training and adaptation | Single-stage joint training; VoxCeleb2 with automatic transcripts at 1,992 h | Supervised benchmark training | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech at use time | – | standard |
| M05 Sensors | MediaPipe mouth ROI, 96x96 crop; landmarks for pointcloud | Camera mouth ROI | – | standard |
| M06 Processing and decoding | ResNet-18 + Transformer (word); Conformer CTC/attention (sentence) | CNN front end + sequence model | – | standard |
| M07 Lexicon and LM | External LM in some rows, unspecified | LM in sentence decoding | – | standard |
| M08 Output | Word class; transcript | Word class or transcript | – | standard |
| M09 Confirmation | Offline output | No confirmation step | – | not applicable |
| M10 Correction | Offline output | No correction loop | – | not applicable |
| M11 Reference construction | Dataset labels; automatic VoxCeleb2 transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | Three-seed means; rows grouped by video hours | One WER per system without run spread, among 31 prior (28) | [[10]](#ref-10) LRS3 17.6%, no LM, 3,305 h (2026) | standard |
| M13 Device and cost | Training on 4×A100; inference cost not quantified | Offline benchmark studies | – | not reported |

## Where the claims outrun the evidence

- "Up to ninefold" (Abstract) names no comparison; the nearest ratio in Table 1 is LRW with word boundaries against Training Strategy + CM-Aux, 1,459 h against 157 h, 9.3 times<!--calc-->, a row that also differs in backbone.
- Table 1 has no same-Transformer LRW run without audio-derived targets; the vanilla model appears only as the reference for relative F1 gains in Fig. 3.
- The landmark gain (75.1% against 62.7%, Table 2) mixes encoder and supervision; the "first instance" of landmark sentence-level recognition (Table 4) is 74.6% WER.

## What the field needs next

- M02: one backbone and data set comparing no audio target, continuous features, ASR character labels and discrete tokens, masked and all-frame, with seeds.
- M12: hours behind every pretrained component (quantizer, labeller, language model) and parameter counts in every row.

## Questions for the authors

- Is the public vq-wav2vec k-means checkpoint named in the code the source of the targets?
- What LRW accuracy does the same Transformer reach without any audio-derived target?
- Which data, language model and decoding does Table 4 use?
- Which comparison gives "up to ninefold", and why is Auto-AVSR's 1,902 h result absent from Table 3?
- Which corpora and hours make up the 1,992 h row, given that Auto-AVSR lists VoxCeleb2 at 1,307 h?

## Appendix: literature search

- **M02, audio-knowledge-transfer-to-video.** Inclusion rule: lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model in training to enrich the visual model (published rule); for this review dated against 2024-06 (prior before 2023-12, [concurrent] 2023-12 to 2024-12), widened to self-supervised audio-visual pre-training whose targets come from audio, and bounded to targets computed from the audio by a quantizer, encoder or recognizer; mel-spectrogram or waveform reconstruction alone is excluded for recognizers and video-to-speech systems alike (LipSound, LipSound2, Lip2Wav). Counts: 31 slot-filled, 54 unique studies by pattern match, all 54 classified (0 unclassified): 14 prior included, 18 prior excluded, 8 [concurrent], 14 [later]. Added outside the pattern: 10 prior studies (the target's citations, earlier dated tables, text search, Lip2Vec and ReVISE), giving 24 prior studies: discrete audio-unit prediction 9, continuous feature or latent prediction 6, distillation 5, memory recall 4 (one design each). Same design as the target (cross-entropy on discrete audio units at every frame): 3, all video-to-speech (VCVTS, Choi et al., ReVISE [[13]](#ref-13)); RobustL2S maps visual cluster IDs to audio units sequence-to-sequence and is not counted. The 5 recognizers with discrete units weight masked frames by default; AV-HuBERT's all-frame variant is an ablation (App. D, Table D.1). Text search: 43 unique studies matched (mention counts, all years), 16 prior, 8 of them in the unit-prediction family. Known-item recall on the target's cited priors: 7 of 12 (0.58); the published seed set: 1.0. Same-group search: one earlier lip-reading study, multi-view lip reading by Lee, Lee and Kim (2016), with no audio-derived target; no same-group prior in either topic. Read in full: [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10); read for the cited passages: [[9]](#ref-9), [[4]](#ref-4), [[13]](#ref-13), [[8]](#ref-8).
- **M12, lrs3-visual-only-wer.** Inclusion rule: studies reporting visual-only WER on the LRS3 test set, any training regime; for this review, prior LRS3 lip-reading systems before 2023-12 classified by run-spread reporting. Counts: 6,960 slot-filled, 258 unique studies by pattern match. Target-time population: 31 prior systems (pattern match, screened): 16 before 2022-06 from the published screen of 20, less a survey, an enhancement, a separation and a word-level LRW system; 15 from 2022-06 to 2023-11 (53 window candidates excluded); run spread in 3 (CM-Aux, relaxed attention, u-HuBERT). Known-item recall (published seed set): 1.0. Read in full: [[6]](#ref-6), [[12]](#ref-12), [[11]](#ref-11), [[10]](#ref-10), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
2. <a id="ref-2"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)
3. <a id="ref-3"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Interspeech 2023*, 2023. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
5. <a id="ref-5"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
6. <a id="ref-6"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
7. <a id="ref-7"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md)
8. <a id="ref-8"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
12. <a id="ref-12"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
13. <a id="ref-13"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Regeneration.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)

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
- [`components/M02/audio-knowledge-transfer-to-video.csv`](../../components/M02/audio-knowledge-transfer-to-video.csv): M02 topic "audio-knowledge-transfer-to-video", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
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
