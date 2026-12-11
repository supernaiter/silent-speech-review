# Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping

Yasser Abdelaziz Dahou Djilali, Sanath Narayan, Haithem Boussaid, Ebtessam Almazrouei, Merouane Debbah. ICCV 2023 (first public August 2023). [doi:10.1109/ICCV51070.2023.01268](https://doi.org/10.1109/ICCV51070.2023.01268) · [arXiv:2308.06112](https://arxiv.org/abs/2308.06112)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Found voiced talking-face video: LRS3, VoxCeleb2-en | Recorded or found voiced video |  | ● Standard (No new recording.) |
| M02 Teacher signal | No lip-video text; targets from a frozen wav2vec 2.0 on paired audio | Video-text labels; audio-derived targets common in pre-training |  | ● Standard (Text-free lip reading shown before (u-HuBERT, Afouras et al.).) |
| M03 Train / calibrate | Frozen encoder and recogniser; mapping trained with progressive audio masking | Self-supervised pre-training, then fine-tuning with text |  | ● Standard (Masking schedule needed: 75.2% without, 31.2% with.) |
| M04 Use-time act | Voiced speech, video only at test | Voiced speech video |  | ● Standard (No audio at test.) |
| M05 Sensing | Mouth crops from LRS3 landmarks; 5-point detector on VoxCeleb2 | Mouth crops |  | ● Standard (Inherited preprocessing.) |
| M06 Decoding | Video latents mapped into a frozen wav2vec 2.0, decoded by its CTC head | Text decoder trained from video-text pairs; 380 of 382 prior | 380 of 382 | ▲ Ahead (Ahead by design: latent mapping into a frozen recogniser; result lead only for Large encoder with 433 h.) |
| M07 Runtime aids | CTC over 32 characters, no language model | Beam search, optional language model |  | ● Standard (No language model on any side of the main comparison.) |
| M08 Output | English text, characters | Text |  | ● Standard (Text output.) |
| M09 Confirmation | None | None offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | None offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Human LRS3 transcripts; Whisper labels for VoxCeleb2, two folds filtered by wav2vec 2.0 | Human test transcripts |  | ● Standard (VoxCeleb2 folds selected by the decoder's own recogniser; best model trails on the unfiltered fold.) |
| M12 Evaluation | WER, one run per row | One WER per system |  | ● Standard (Large 433 h lead exceeds the 0.2-0.5 point spread; the 30 h lead does not.) |
| M13 Hardware & limits | 0.07-0.09 s per 100 frames on one A100 | Hardware stated or omitted |  | ● Standard (Speed comes from CTC decoding.) |

</details>

## Verdict

When it appeared, the 26.0% LRS3 lip-reading word error rate (WER) [[1]](#ref-1) was the best for a Large encoder pre-trained on 1,759 h whose decoder stage used only the 433 h LRS3 set (no pseudo-labelled VoxCeleb2) and no language model, against 27.8% for RAVEn [[2]](#ref-2), and the best of any system trained without lip-video transcripts (Appendix), against 31.6% for u-HuBERT [[3]](#ref-3); RAVEn with self-training stood at 24.4%, and today Whisperer, with video-text labels, reaches 24.3% [[4]](#ref-4) [later] and USR, with pseudo-labelled VoxCeleb2, 22.3% [[5]](#ref-5) [later]. The one component the paper changes, mapping video into the latent space of a frozen, separately trained speech recogniser, is ahead by design: earlier systems that decoded video with a recogniser fine-tuned it on text or fed it synthesised speech (Appendix), and the paper cites neither u-HuBERT nor LipSound2 [[6]](#ref-6). The result lead beyond run spread holds in one configuration only, the Large encoder with 433 h (1.8 points over RAVEn)<!--calc-->. Calling the method free of labelled data overstates it: the recogniser's transcribed fine-tuning data are not named (Sec. 3.1, Sec. 4). On the VoxCeleb2 fold not filtered by that recogniser, the best model trails RAVEn (48.1% against 47.5%, Table 5).

## Against the field, component by component

### M06 Processing and decoding: a frozen speech recogniser as the lip-reading decoder

**Usual approach:** 380 of 382 earlier lip-reading and audio-visual recognisers train their text decoder from video-text or audio-visual-text pairs (Appendix), as RAVEn [[2]](#ref-2) and VATLM [[7]](#ref-7) do. The paper instead freezes the video encoder and a wav2vec 2.0 recogniser, trains only a mapping from video latents to the recogniser's audio latents on video-audio pairs, and decodes with the recogniser's own CTC head.

**State of the art:** Whisperer (2024) [[4]](#ref-4) [later] keeps Whisper (680k hours of weakly labelled audio) frozen behind an AV-HuBERT Large encoder it fine-tunes for two epochs and reaches 24.3% WER with 433 h and 25.5% with 30 h of video-text labels, 1.7 and 5.7 points below this paper<!--calc-->. With pseudo-labelled VoxCeleb2 and no frozen recogniser, USR (2024) [[5]](#ref-5) [later] reaches 22.3%.

u-HuBERT [[3]](#ref-3) fine-tunes one audio-visual model on audio-text pairs and reads video zero-shot at 31.6% on LRS3; LipSound2 [[6]](#ref-6) fine-tunes a LibriSpeech-pretrained acoustic model on generated speech, on GRID, TCD-TIMIT and CMLR. Lip2Wav [[8]](#ref-8) transcribes speech synthesised from video with an off-the-shelf recogniser, at 14.08% WER on GRID. None of the 382 earlier studies maps video features into the latent space of a frozen, separately trained recogniser without lip-video text (Appendix), so the verdict is ahead by design. The result is narrower: with the Large encoder and 433 h the paper beats RAVEn by 1.8 points (6.5% relative) and u-HuBERT by 5.6<!--calc-->, well outside run-to-run standard deviations of 0.2 to 0.5 points over ten runs on LRS3 [[9]](#ref-9). At 30 h the lead over the best prior, VATLM at 31.6%, is 0.4 points, within that spread, and the [concurrent] AV-data2vec reaches 30.8% (Table 2; [[5]](#ref-5)); with the Base encoder RAVEn stays ahead, 33.1% against 34.1% and 40.2% against 40.6% (Tables 2 and 3)<!--calc-->. The sides are not label-matched: RAVEn uses LRS3 video transcripts, u-HuBERT the same transcripts on audio. The authors concede it "suffers when the pretrained video encoder is not generalizable" (Sec. 4.1): 50.1% against 41.6% with a Large encoder pre-trained on LRS3 alone (Table 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Found voiced talking-face video: LRS3, VoxCeleb2-en | Recorded or found voiced video | – | standard |
| M02 Training-only supervision | No lip-video text; targets from a frozen wav2vec 2.0 on paired audio | Video-text labels; audio-derived targets common in pre-training | – | standard |
| M03 Training and adaptation | Frozen encoder and recogniser; mapping trained with progressive audio masking | Self-supervised pre-training, then fine-tuning with text | – | standard |
| M04 Use-time action | Voiced speech, video only at test | Voiced speech video | – | standard |
| M05 Sensors | Mouth crops from LRS3 landmarks; 5-point detector on VoxCeleb2 | Mouth crops | – | standard |
| M06 Processing and decoding | Video latents mapped into a frozen wav2vec 2.0, decoded by its CTC head | Text decoder trained from video-text pairs; 380 of 382 prior (380) | [[4]](#ref-4) [later] 24.3% WER with 433 h video-text labels; [[5]](#ref-5) [later] 22.3% with pseudo-labels | ahead |
| M07 Lexicon and LM | CTC over 32 characters, no language model | Beam search, optional language model | – | standard |
| M08 Output | English text, characters | Text | – | standard |
| M09 Confirmation | None | None offline | – | not applicable |
| M10 Correction | None | None offline | – | not applicable |
| M11 Reference construction | Human LRS3 transcripts; Whisper labels for VoxCeleb2, two folds filtered by wav2vec 2.0 | Human test transcripts | – | standard |
| M12 Evaluation | WER, one run per row | One WER per system | – | standard |
| M13 Device and cost | 0.07-0.09 s per 100 frames on one A100 | Hardware stated or omitted | – | standard |

## Where the claims outrun the evidence

- The gain over RAVEn is overstated. The arXiv version compares with RAVEn's first preprint (28.2%, 33.1%, 24.9%), superseded in April 2023 by the version that gives 27.8%, 32.5% and 24.4% [[2]](#ref-2); the ICCV version updates the 433 h rows but keeps 33.1% at 30 h and a 2.2-point gain in its text, where the difference is 1.8<!--calc-->.
- The claim of better generalisation on VoxCeleb2-en (Sec. 1) rests on Whisper transcripts as references and on two folds kept where wav2vec 2.0, the recogniser Lip2Vec decodes with, scores below 30 and 20 WER (Sec. 4.1). On the unfiltered fold the lead is 3.1 points for the Base 1,759 h model (58.1% against 61.2% for RAVEn) and reverses for the Large 1,759 h model (48.1% against 47.5%); for that model the margin grows from -0.6 to 3.4 and 6.2 points across the filtered folds (Table 5)<!--calc-->.
- Training without labelled video-text data is presented as an advantage over supervised fine-tuning (Table 3 caption), yet only the recogniser's 53k hours of unlabelled pre-training are named, not the transcribed fine-tuning data of the fairseq checkpoint (Sec. 3.1, Sec. 4), so the label budget behind 26.0% is unknown.

## What the field needs next

- M02: a recogniser fine-tuned on a stated number of transcribed audio hours against lip-reading fine-tuning on as many transcribed video hours.
- M11: a VoxCeleb2 test with human transcripts, or folds selected by a recogniser the model does not decode with.

## Questions for the authors

- Which wav2vec 2.0 checkpoint is used, and on how many hours of which transcribed speech was it fine-tuned?
- Will the Whisper-labelled VoxCeleb2 test set promised in Sec. 4 be released, with its fold lists?

## Appendix: literature search

**M06, pretrained-speech-recognizer-decoding-visual-features.** Inclusion rule: visual and audio-visual speech recognisers with text output, versions merged by record key, labelled by whether a separately pretrained audio speech recogniser decodes the video-derived input and whether video-text labels are used; a recogniser used only as teacher, pseudo-labeller or scorer is excluded from the design, and the target is excluded. Dating against the first public version (2023-08): prior before 2023-02, [concurrent] 2023-02 to 2024-02, [later] after.

Counts: 7,345 unique studies slot filled for this component; keyword population (lip-reading or audio-visual recognition terms with an error-rate metric) 740 unique studies, of which 380 prior, 50 [concurrent], 227 [later], 81 date unresolved and 1 undated (an AAAI 2025 record, later). Two known studies outside that population were added: u-HuBERT [[3]](#ref-3) and Sheng et al. [[10]](#ref-10) (cited by the target; counted under the usual design: a word-level recogniser trained with labels). Lip-to-speech systems scored with an off-the-shelf recogniser (Lip2Wav [[8]](#ref-8) and the earlier systems in its tables) output speech, not text, and stay outside the population; they are the nearest precedents for a frozen recogniser that never sees lip-video text, decoding synthesised waveforms rather than mapped latents. Usual design: a text decoder trained from video-text or audio-visual-text pairs, 380 of 382 prior studies (pattern match, decided per study in the main text, non-matching studies counted under the usual design); reuse of a pretrained audio recogniser, 2 of 382 (u-HuBERT, LipSound2), neither frozen and free of lip-video text. A keyword search of the whole collection's main texts before 2023-02 for a pretrained, frozen or off-the-shelf speech recogniser near lip-reading terms returned 15 studies; apart from LipSound2 each uses the recogniser as teacher, auxiliary target, enhancer or labeller. Of the 16 recognisers the target cites, 15 are in the population and Sheng et al. was added (recall 0.94); the topic table's own known-item recall is 1.0. [Concurrent] designs: AVFormer, OpenSR, Kim et al. 2023, LiteVSR and an adaptive fusion module for a pretrained recogniser; [later]: Whisperer [[4]](#ref-4), Whisper-Flamingo [[11]](#ref-11) and others.

Papers read in full or at the matching passage: [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8), [[12]](#ref-12), [[2]](#ref-2) (deciding priors; RAVEn in both arXiv versions), [[4]](#ref-4) and [[5]](#ref-5) (state of the art), [[9]](#ref-9) (run spread). Earlier entries of this topic table, read for audio-visual recognition: [[7]](#ref-7), [[13]](#ref-13), [[14]](#ref-14), [[11]](#ref-11), [[15]](#ref-15) [later].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13744-13755. doi:[10.1109/ICCV51070.2023.01268](https://doi.org/10.1109/ICCV51070.2023.01268). arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
2. <a id="ref-2"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Prajwal, K. R., Afouras, T., Zisserman, A. “Speech Recognition Models are Strong Lip-readers.” *Proc. Interspeech*, 2024, 2425-2429. doi:[10.21437/Interspeech.2024-2290](https://doi.org/10.21437/Interspeech.2024-2290). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-recognition-models-are-strong-lip-readers) [wiki: isca-prajwal24-lipreaders](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-prajwal24-lipreaders/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
6. <a id="ref-6"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
7. <a id="ref-7"></a>Zhu, Q., Zhou, L., Zhang, Z., Liu, S., Jiao, B., Zhang, J., et al. “VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning.” *IEEE Transactions on Multimedia*, 2024, 26, 1055-1064. doi:[10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873). arXiv:[2211.11275](https://arxiv.org/abs/2211.11275). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni) [wiki: arxiv-2211.11275](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.11275/article.md)
8. <a id="ref-8"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md)
9. <a id="ref-9"></a>Ma, P., Petridis, S., Pantic, M. “Visual Speech Recognition for Multiple Languages in the Wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
10. <a id="ref-10"></a>Sheng, C., Pietikäinen, M., Tian, Q., Liu, L. “Cross-modal Self-Supervised Learning for Lip Reading: When Contrastive Learning meets Adversarial Training.” *Proceedings of the 29th ACM International Conference on Multimedia (MM '21)*, 2021, 2456-2464. doi:[10.1145/3474085.3475415](https://doi.org/10.1145/3474085.3475415).
11. <a id="ref-11"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
12. <a id="ref-12"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
13. <a id="ref-13"></a>Wang, J., Qian, X., Li, H. “Predict-and-Update Network: Audio-Visual Speech Recognition Inspired by Human Speech Perception.” *IEEE Transactions on Audio, Speech and Language Processing*, 2025, 11-22. doi:[10.1109/TASLP.2024.3507575](https://doi.org/10.1109/TASLP.2024.3507575). arXiv:[2209.01768](https://arxiv.org/abs/2209.01768). [wiki: arxiv-2209.01768](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01768/article.md)
14. <a id="ref-14"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md)
15. <a id="ref-15"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st Workshop & Challenge on Subtle Visual Computing (SVC '25), co-located with the 33rd ACM International Conference on Multimedia*, 2025, 3-11. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). [later] [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)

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
- [`components/M06/pretrained-speech-recognizer-decoding-visual-features.csv`](../../components/M06/pretrained-speech-recognizer-decoding-visual-features.csv): M06 topic "pretrained-speech-recognizer-decoding-visual-features", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 429, 6 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
