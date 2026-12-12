# AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation

Jeongsoo Choi, Se Jin Park, Minsu Kim, Yong Man Ro. CVPR 2024 (arXiv December 2023). [doi:10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580) · [arXiv:2312.02512](https://arxiv.org/abs/2312.02512)

## Verdict

On LRS3-T translation from audio-visual input to speech, AV2AV's 50.9 (En-Es) and 41.4 (En-Fr) BLEU after fine-tuning on the 200 paired hours [[1]](#ref-1) was a new best over AV-TranSpeech's 45.2 and 33.6 [[2]](#ref-2), and no later study in the Appendix population reports LRS3-T. The output is ahead as a first demonstration: none of the three earlier lip or audio-visual translators returns a talking face (Appendix). Training the translator on audio-only parallel speech is ahead on result but not on design, since u-HuBERT had shown the zero-shot transfer [[3]](#ref-3), and the lead comes with about 12,000 hours of extra parallel speech. The weakest claim is parity with text cascades: on MuAViC the system trails the audio-visual cascade by 9 to 10 BLEU into Italian and Portuguese.<!--calc-->

## Against the field, component by component

### M08 Output: translated speech with a lip-synchronised face

**Usual approach:** two of the three earlier lip or audio-visual translators output text, MuAViC [[4]](#ref-4) and MixSpeech [[5]](#ref-5); AV-TranSpeech outputs speech and leaves the video untouched [[2]](#ref-2). A translated face existed only at the end of four-stage cascades from audio (recognition, text translation, text-to-speech, face generation), the line the target cites through Prajwal et al. [[6]](#ref-6).

**State of the art:** AV-TranSpeech's 45.2 / 33.6 BLEU on LRS3-T (2023, 200 paired hours, beam 10) was the best earlier speech-output result [[2]](#ref-2); AV2AV's 50.9 / 41.4 (Table 1) is 5.7 and 7.8 points higher, and no [later] study in the Appendix population reports LRS3-T.<!--calc-->

Of 25 studies in the collection whose text names speech-to-speech translation, dubbing or face-to-face translation, one earlier system translates audio-visual input into speech and none into speech with a face (Appendix). Verdict: ahead, first direct audio-visual to audio-visual translation.

### M03 Training: audio-only parallel speech, applied to video

**Usual approach:** two of the three earlier lip or audio-visual translators train only on paired video translation data; AV-TranSpeech adds distillation from a translator trained on audio-only CoVoST, reaching 21.5 / 24.4 BLEU with 10 paired hours [[2]](#ref-2). Lip readers took audio-only corpora as an auxiliary set [[7]](#ref-7) or a pre-trained audio front end [[8]](#ref-8); u-HuBERT decoded video with a recognizer fine-tuned only on audio [[3]](#ref-3). AV2AV trains on audio-only units of its retrained AV-HuBERT encoder [[9]](#ref-9).

**State of the art:** with no paired video, AV2AV reaches 25.3 / 27.1 BLEU on LRS3-T (2023), above AV-TranSpeech's 10-hour 21.5 / 24.4 (Table 1); no later system in the Appendix population reports this setting.

The mechanism is u-HuBERT's; what is new is making it carry a translator. The sides are not matched in data: about 12,000 hours of parallel speech in 19 languages plus 7,011 hours for the encoder against 200 paired hours per pair. The paper's A5 row shows audio units on the same data give 26.15 Es-En against 26.04 (Table 2), so the unified units cost nothing on audio but do not produce the lead. Verdict: ahead on result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public multilingual video (7,011 h), audio-only parallel speech (12,000 h) | Public corpora | – | standard |
| M02 Training-only supervision | Multilingual AV-HuBERT retraining | Audio-visual self-supervised pre-training | – | standard |
| M03 Training and adaptation | Translator trained on audio-only units, run on video | Translator trained on paired video translation data only, of 3 earlier lip or audio-visual translators (2) | This paper: 25.3 BLEU with no paired video; earlier 21.5 with 10 h [[2]](#ref-2) | ahead |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Camera and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | Unit-to-unit transformer over 1,000 audio-visual units | Unit-to-unit or text-mediated translation | – | standard |
| M07 Lexicon and LM | Language tokens; source speaker d-vector and face | Speaker conditioning from a reference clip | – | standard |
| M08 Output | Translated speech plus talking face | Text output, of 3 earlier lip or audio-visual translators (2) | This paper: 50.9 BLEU (En-Es); earlier 45.2 [[2]](#ref-2) | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | TTS-synthesised target speech | Synthesised translation references | – | standard |
| M12 Evaluation | ASR-BLEU, LSE, FID, MOS; one value per cell | BLEU on transcripts of output speech | – | standard |
| M13 Device and cost | 732M parameters; 1.36 s per 2.03 s clip | Offline timing and model size | – | standard |

## Where the claims outrun the evidence

- **Parity with cascades (Sec. 4.5.2).** The X-En mean is 26.40 against 27.19 for the audio-visual cascade, but the En-X mean is 19.87 against 25.68, a 46% relative loss on En-Pt (12.35 vs 22.66, Table 2).<!--calc--> The authors say the comparison does not aim at state-of-the-art performance (Sec. 4.4); the claim holds for X-En only.
- **Comparator scored elsewhere.** The AV-TranSpeech values in Table 1 equal its own Tables 2 and 4 [[2]](#ref-2); re-scoring with the target's recogniser is not stated (Sec. 4.5.1), and BLEU on transcripts depends on it.
- **Noise.** Against the audio-visual cascade, AV2AV leads only at -5 dB (17.31 vs 15.39) and 0 dB (22.69 vs 21.93) and trails at 5 dB, 10 dB and clean (Table 3).
- **Renderer.** Sync from ground-truth units (LSE-C 7.91) is below ground-truth audio driving Wav2Lip (8.14, Table 5); speaker similarity 0.222 is below an off-the-shelf synthesizer's 0.266 (Table 6).
- **Synthetic references.** MuAViC targets are VITS speech (Sec. 4.1), so BLEU measures agreement with synthetic speech.

## What the field needs next

- M11: a test set with human-spoken, filmed translations.
- M12: one recogniser, beam and normalisation for both systems on one LRS3-T split.
- M03: paired-data systems trained on the same 12,000 hours, to separate data from design.
- M08: lip-sync and identity measured on translated outputs.

## Questions for the authors

- Were the AV-TranSpeech values re-run or copied?
- Is the LRS3-T test split identical to AV-TranSpeech's?
- How much do LRS3-T scores vary across seeds?

## Appendix: literature search

**M08 audio-visual-speech-translation-output.** Inclusion rule: whole-collection main-text keyword matches for speech-to-speech translation, S2ST, AV2A, A2AV, face-to-face translation, video translation, visual dubbing, talking-head translation or lip-synchronous translation (34 records, 25 unique studies besides the target), dated against 2023-12 (prior before 2023-06, [concurrent] to 2024-06); a study counts when it translates from lip or audio-visual input into speech, or speech with a face. All 25 decided at the matching passage: prior 12, [concurrent] 4, [later] 8, date unresolved 1; speech-output translators from lip or audio-visual input: 1 prior (AV-TranSpeech), 0 [concurrent], 0 [later]; face output: 0. With the table's two earlier text-output translators (MuAViC, MixSpeech), the prior translator population is 3, of which 2 output text. Table counts: 3,268 studies with the output slot filled; 1,049 unique studies with lip-reading keyword matches. Read in full: AV-TranSpeech [[2]](#ref-2), MuAViC [[4]](#ref-4); MixSpeech from the table's earlier reads [[5]](#ref-5). Known-item recall 1.0 (1 of 1 seed). Cascades with face output (target refs. 15-19) are outside the collection.

**M03 audio-only-speech-corpus-in-non-acoustic-recognizer-training.** Inclusion rule: the 3 prior lip or audio-visual translators above, classified by how the translator that reads video is trained: paired video data only 2, paired data plus distillation from an audio-only translator 1, audio-only translation data alone 0; zero-shot transfer in recognition: u-HuBERT (2022-07). Table counts: 1,526 studies with the training slot filled, 23 unique studies with keyword matches. Read in full: u-HuBERT [[3]](#ref-3), AV-TranSpeech Table 4 [[2]](#ref-2); earlier reads of the table: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech.bib](av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech.bib).

1. <a id="ref-1"></a>Choi, J., Park, S. J., Kim, M., Ro, Y. M. “AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27315-27327. doi:[10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580). arXiv:[2312.02512](https://arxiv.org/abs/2312.02512). Target. [wiki: arxiv-2312.02512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.02512/article.md) [wiki: cvf24-choi_av2av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-choi_av2av/article.md)
2. <a id="ref-2"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 8590-8604. doi:[10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479). arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). Prior; audio-visual input, translated speech output; best earlier LRS3-T result. [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems*, 2022, 35, 21157-21170. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; zero-shot transfer of an audio-trained recognizer to visual and audio-visual input. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; audio-visual speech-to-text translation, text output. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
5. <a id="ref-5"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Prior; translation from lip video, text output. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
6. <a id="ref-6"></a>K R, P., Mukhopadhyay, R., Philip, J., Jha, A., Namboodiri, V., Jawahar, C. V. “Towards Automatic Face-to-Face Translation.” *Proceedings of the 27th ACM International Conference on Multimedia*, 2019, 1428-1436. doi:[10.1145/3343031.3351066](https://doi.org/10.1145/3343031.3351066). Prior; cascaded translation from audio with a generated talking face; cited by the target as ref. 19.
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; auxiliary audio-only training set beside paired video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
8. <a id="ref-8"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Prior; audio front end pre-trained on Libri-Light transferred into audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md)
9. <a id="ref-9"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the audio-visual encoder the target retrains on multilingual data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
