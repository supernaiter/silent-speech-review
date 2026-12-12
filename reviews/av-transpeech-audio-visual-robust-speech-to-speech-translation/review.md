# AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation

Rongjie Huang, Huadai Liu, Xize Cheng, Yi Ren, Linjun Li, Zhenhui Ye, Jinzheng He, Lichao Zhang, Jinglin Liu, Xiang Yin, Zhou Zhao. ACL 2023 (Long Papers), 8590-8604. [doi:10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479) · [arXiv:2305.15403](https://arxiv.org/abs/2305.15403)

## Verdict

AV-TranSpeech was, as the authors claim (Sec. 1) and the literature search confirms (Appendix), the first system to translate lip or audio-visual speech directly into foreign-language speech, reaching 45.2 (En-Es) and 33.6 (En-Fr) ASR-BLEU on its own LRS3-T benchmark with 200 h of audio-visual training on an AV-HuBERT encoder [[1]](#ref-1); today AV2AV [later] reports 50.9 and 41.4 after fine-tuning on the same 200 h, with a 7,011 h multilingual audio-visual encoder and about 12k h of audio-only translation pre-training [[2]](#ref-2). The output component is ahead as a first demonstration: none of 464 earlier lip-reading and audio-visual recognition studies outputs a translation (Appendix), and the closest earlier system working from lip or face video translated the audio alone and used the video only to render the output face [[3]](#ref-3). The low-resource transfer from an audio-only translation model is standard, after distillation [[4]](#ref-4) and initialization [[5]](#ref-5) from audio models, and its gain is not label-matched: it adds wav2vec 2.0 and unit mBART pre-training plus CVSS-C pairs that run only into English [[6]](#ref-6), the reverse of LRS3-T. The robustness claim holds at low SNR (23.9 against 0.1 BLEU at −10 dB babble, En-Es, Table 3) but not at 10 dB babble, where the lead is 0.1 BLEU<!--calc-->.

## Against the field, component by component

### M08 Output: translated speech from lip or audio-visual input

**Usual approach:** Lip-reading and audio-visual recognition systems transcribe in the language spoken, as all 464 earlier studies in the collection do, AV-HuBERT among them [[7]](#ref-7) (Appendix). AV-TranSpeech emits Spanish or French speech from English video, audio or both.

**State of the art:** AV2AV (2024) [later] reaches 50.9 (En-Es) and 41.4 (En-Fr) ASR-BLEU on LRS3-T at 200 h, 5.7 and 7.8 points higher<!--calc--> [[2]](#ref-2).

Two [concurrent] systems translate lip or audio-visual input into text only: MuAViC [[8]](#ref-8) and MixSpeech, from the same group [[9]](#ref-9). Ahead as a first demonstration, including video-only translation at 25.0 (En-Es) and 19.9 (En-Fr) BLEU (Table 2). AV2AV's AV-TranSpeech row repeats this paper's numbers, so the model was evidently not rerun, and the lead may include any difference in the scoring recognizer.

### M03 Training: transfer from an audio-only translation model

**Usual approach:** Earlier audio-visual recognizers train without a model trained on audio alone: 123 of 126 first public before November 2022; 2 of 126 initialize from an audio-only model and train it further with video, Pan et al. (2022) from wav2vec 2.0 [[5]](#ref-5) (Appendix). In lip reading, the work the paper itself cites distils an ASR teacher trained on audio alone [[4]](#ref-4). AV-TranSpeech initializes its audio stream and unit decoder from a supervised audio-only translation model and adds 50% modality dropout (Sec. 3.4).

**State of the art:** AV2AV (2024) [later], pre-trained on about 12k h of audio-only translation, reaches 25.3 (En-Es) and 27.1 (En-Fr) with no LRS3-T fine-tuning, above this paper's 10 h transfer rows of 21.5 and 24.4 [[2]](#ref-2).

The transfer lifts audio-visual input from 7.2 to 21.5 (En-Es) and 6.0 to 24.4 (En-Fr) at 10 h, but video-only input gains 1.5 to 2.1 BLEU in all four conditions (Table 4)<!--calc-->. The boost to "the visual systems" thus rests on the audio stream. Its wav2vec 2.0 and unit mBART pre-training (Sec. 4.1.2) is not separated from the CVSS-C data. Standard: distillation [[4]](#ref-4) and initialization [[5]](#ref-5) from audio-only models predate the paper; transferring a supervised translation model is new but has no matched control.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Supervised speech-to-unit translation on LRS3-T | Supervised parallel training | – | standard |
| M02 Training-only supervision | Target speech units (multilingual HuBERT) | Self-supervised target units | – | standard |
| M03 Training and adaptation | AV-HuBERT start; transfer from a supervised audio-only translation model | No audio-only model reused (123 of 126 earlier) (123) | – | standard |
| M04 Use-time action | Overt speech (LRS3 TED talks) | Overt speech | – | standard |
| M05 Sensors | Lip crops and filterbanks | Mouth crop plus audio | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder, unit decoder, unit vocoder | Unit translation with a unit vocoder | – | standard |
| M07 Lexicon and LM | Beam 10, no language model | No language model | – | standard |
| M08 Output | Spanish or French speech from audio-visual, audio or video input | Transcription only (464 of 464 earlier) (464) | 50.9 / 41.4 ASR-BLEU, LRS3-T [[2]](#ref-2) | ahead |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Machine-translated references; ASR transcripts | Synthetic targets | – | standard |
| M12 Evaluation | ASR-BLEU, MOS, five SNR levels, no repeated runs | ASR-BLEU, one reference | – | standard |
| M13 Device and cost | 827 M parameters, offline | Offline GPU study | – | standard |

## Where the claims outrun the evidence

- The 7.6 BLEU average transfer gain (Abstract) does not match Table 4: its eight cells average 8.3, the audio-visual cells 14.7 and the video-only cells 1.9<!--calc-->. Sec. 4.4 assigns 21.5 and 22.2 to En-Es and En-Fr; Table 4 gives both for En-Es.
- "Under all settings" (Sec. 4.3): at 10 dB babble the lead is 0.1 BLEU (En-Es) and 1.6 (En-Fr) (Table 3)<!--calc-->, with no repeated runs and no noise-trained audio-only system.
- References are the machine translations that generated the targets (Sec. 4.1.3), and no cascade from lip reading is compared; the authors concede the synthetic targets (Sec. 6).
- Table 1 lists CVSS-C as En-Es 69.5 h and En-Fr 170 h, but CVSS holds only pairs into English [[6]](#ref-6); the paper does not say how English-to-Spanish or English-to-French models were trained from it.
- Adaptor stride: 2 in Sec. 3.4, 3 in Table 6.

## What the field needs next

- M11: interpreted or mined target speech for audio-visual translation, as the authors propose (Sec. 6).
- M12: on the same pairs, a lip-reading or audio-visual recognition cascade with translation and synthesis, and a noise-trained audio-only system, each with repeated runs.
- M03: controls that separate self-supervised pre-training, the CVSS-C data and the supervised initialization.
- M04: video-only translation of silent speech, offered as dictation (Sec. 4.2) but untested (LRS3 is audible speech).

## Questions for the authors

- Which LRS3 split and how many runs stand behind each LRS3-T number?
- Is the no-transfer row of Table 4 initialized from AV-HuBERT?
- Are the audio-only rows of Tables 2 and 3 a separate model, and was any model trained with noise?
- How is the 7.6 BLEU average computed?
- CVSS-C covers only X-to-English; how were En-to-Es and En-to-Fr models trained from it?

## Appendix: literature search

**M08 audio-visual-speech-translation-output.** Inclusion rule: the topic table's lip-reading and audio-visual recognition population, 1,049 unique studies by keyword matches over 1,478 records (3,268 unique slot-filled studies for the output component), dated against 2023-05: 464 prior (before 2022-11), 63 [concurrent], 161 date unresolved, 361 [later]. Main text searched for speech-to-text or speech-to-speech translation, speech translation, BLEU, AVST, VST or S2ST; all 20 prior, [concurrent] and date-unresolved keyword matches decided at the passage; speech-to-speech translation included for this review; BLEU as a transcription metric, related-work mentions, reviews, surveys and sign-language translation excluded. Usual design: transcription only, 464 of 464 prior studies (11 keyword matches, all excluded). [Concurrent]: 3 translation systems, 2 from lip or audio-visual input, both text output, 0 speech output. Collection-wide search (speech-to-speech translation, S2ST, visual or audio-visual speech translation, AV2A, with lip or visual speech in the text): 24 unique studies besides the target (33 records), 2 prior, both passing mentions; Morishima et al. 2001 decided by title and read. Papers read in full: [[3]](#ref-3) (prior), [[2]](#ref-2) (state of the art, [later]). Known-item recall 1.0 (3 of 3).

**M03 avsr-pretrained-audio-recognizer-extension.** Inclusion rule: the topic table's 349 audio-visual recognition studies (keyword matches over 499 records; 1,526 unique slot-filled studies for the training component), dated against 2023-05: 126 prior (before 2022-11), 24 [concurrent], 51 date unresolved, 148 [later]; design from the table's passage-level labels: does the recognizer reuse a model trained on audio alone, and is it trained further with video; transcription or filtering uses, related-work mentions and audio-visual self-supervised training from scratch excluded. Same lip-reading and audio-visual recognition setting as the output topic. Usual design: no audio-only model reused, 123 of 126 (a lower bound); trained further with video 2 (Pan et al. 2022, Wang et al. 2022); frozen audio recognizer 1 (2018); 6 prior keyword matches excluded. The target-cited lip-reading prior, Afouras et al. 2020, distils an ASR teacher (5 of 11 earlier audio-to-video transfer designs in that topic table distil from an audio or ASR teacher). Papers read in full: [[5]](#ref-5) (prior), [[4]](#ref-4) (prior). Known-item recall 1.0 (2 of 2); the table's own run recalls 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *Proc. 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 8590–8604. doi:[10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479). arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)
2. <a id="ref-2"></a>Choi, J., Park, S. J., Kim, M., Ro, Y. M. “AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27315–27327. doi:[10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580). arXiv:[2312.02512](https://arxiv.org/abs/2312.02512). [later] [wiki: arxiv-2312.02512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.02512/article.md) [wiki: cvf24-choi_av2av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-choi_av2av/article.md)
3. <a id="ref-3"></a>Morishima, S., Ogata, S., Nakamura, S. “Multimodal Translation.” *Proc. Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/morishima01_avsp.html> [wiki: isca-morishima01-mmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-morishima01-mmodal/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143–2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
5. <a id="ref-5"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proc. 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491–4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
6. <a id="ref-6"></a>Jia, Y., Tadmor Ramanovich, M., Wang, Q., Zen, H. “CVSS Corpus and Massively Multilingual Speech-to-Speech Translation.” *Proc. Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022, 6691–6703. arXiv:[2201.03713](https://arxiv.org/abs/2201.03713).
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Proc. Interspeech 2023*, 2023, 4064–4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). [concurrent] [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md)
9. <a id="ref-9"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689–15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
