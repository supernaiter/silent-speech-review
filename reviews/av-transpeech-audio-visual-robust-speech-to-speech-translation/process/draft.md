# AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation

Rongjie Huang, Huadai Liu, Xize Cheng, Yi Ren, Linjun Li, Zhenhui Ye, Jinzheng He, Lichao Zhang, Jinglin Liu, Xiang Yin, Zhou Zhao. ACL 2023 (Long Papers), 8590-8604. [doi:10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479) · [arXiv:2305.15403](https://arxiv.org/abs/2305.15403)

## Verdict

AV-TranSpeech was the first system to translate lip or audio-visual speech directly into speech in another language, reaching 45.2 (En-Es) and 33.6 (En-Fr) ASR-BLEU on its own LRS3-T benchmark with 200 h of audio-visual training and no earlier comparable result (Appendix) [[1]](#ref-1); today AV2AV [later] reports 50.9 and 41.4 on the same pairs after about 12k h of audio-only translation pre-training [[2]](#ref-2). The output component is ahead as a first demonstration: none of 464 earlier lip-reading and audio-visual recognition studies outputs a translation (Appendix), and the closest earlier audio-visual translation system translated the audio alone and used video only to render the output face [[3]](#ref-3). The low-resource transfer from an audio-only translation model is standard, since TaLNet transferred an external decoder in 2021 [[4]](#ref-4), and its gain is not label-matched: the transferred model brings 69.5 h (En-Es) or 170 h (En-Fr) of translation pairs the baselines never see (Table 1). The robustness claim holds at low SNR, 23.9 against 0.1 BLEU at −10 dB babble (En-Es, Table 3), but not "under all settings": at 10 dB babble the lead is 0.1 BLEU<!--calc-->, with no repeated runs. With no cascaded lip-reading plus translation baseline, the value of the direct route is unmeasured.

## Against the field, component by component

### M08 Output: translated speech from lip or audio-visual input

**Usual approach:** Lip-reading and audio-visual recognition systems transcribe in the language spoken, as all 464 earlier studies in the collection do, AV-HuBERT among them [[5]](#ref-5) (Appendix). AV-TranSpeech emits Spanish or French speech units from English video, audio or both.

**State of the art:** AV2AV (2024) [later] reaches 50.9 (En-Es) and 41.4 (En-Fr) ASR-BLEU on LRS3-T at 200 h, 5.7 and 7.8 points higher<!--calc-->, and 25.3 and 27.1 with no LRS3-T fine-tuning, above this paper's 10 h results of 21.5 and 24.4 [[2]](#ref-2).

The 11 earlier studies naming BLEU or speech translation score transcripts with BLEU, mention translation in passing, or are surveys (Appendix). Two [concurrent] systems translate lip or audio-visual input into text, not speech: MuAViC [[6]](#ref-6) and MixSpeech, from the same group [[7]](#ref-7). Ahead as a first demonstration, including video-only translation at 25.0 (En-Es) and 19.9 (En-Fr) BLEU (Table 2). AV2AV copies this paper's numbers instead of rerunning it, so its lead also contains any difference in the recognizer used for scoring.

### M03 Training: transfer from an audio-only translation model

**Usual approach:** Earlier systems that generate speech from articulatory or visual signals train the generator only on the paired corpus: 33 of 43 first public before November 2022, while 2 of 43 transfer a decoder trained on external speech, TaLNet first [[4]](#ref-4) (Appendix). AV-TranSpeech initializes its audio stream and unit decoder from an audio-only translation model and adds 50% modality dropout (Sec. 3.4).

**State of the art:** AV2AV (2024) [later] pre-trains on about 12k h of audio-only translation and, with no LRS3-T fine-tuning, beats both low-resource rows of this paper [[2]](#ref-2).

The transfer lifts audio-visual input from 7.2 to 21.5 (En-Es) and 6.0 to 24.4 (En-Fr) at 10 h, but video-only input gains 1.5 to 2.1 BLEU in all four conditions (Table 4)<!--calc-->. The claimed boost to "the visual systems" therefore rests on the audio stream, whose weights come from the audio-only model. No row adds the CVSS-C pairs to training without the initialization. Standard: TaLNet's external decoder cut WER from 55.9% to 36.5% two years earlier [[4]](#ref-4), and transferring translation instead of synthesis has no matched control.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Supervised speech-to-unit translation on LRS3-T | Supervised parallel training | – | standard |
| M02 Training-only supervision | Target speech units (multilingual HuBERT) | Self-supervised target units | – | standard |
| M03 Training and adaptation | AV-HuBERT start; transfer from an audio-only translation model | Paired corpus only (33 of 43 earlier) (33) | – | standard |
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

- The 7.6 BLEU average transfer gain (Abstract) does not match Table 4: its eight cells average 8.3, the audio-visual cells 14.7 and the video-only cells 1.9<!--calc-->. Sec. 4.4 also assigns 21.5 and 22.2 to En-Es and En-Fr, while Table 4 gives both for En-Es (10 h and 30 h).
- "Under all settings" (Sec. 4.3): at 10 dB babble the lead is 0.1 BLEU (En-Es) and 1.6 (En-Fr) (Table 3)<!--calc-->, with no repeated runs. No noise-trained audio-only system is compared.
- References are the machine translations that generated the targets (Sec. 4.1.3), and the one cascade in Table 2 starts from ground-truth transcripts; the authors concede the synthetic targets and ASR-dependent BLEU (Sec. 6).
- The modality adaptor has stride 2 in Sec. 3.4 and stride 3 in Table 6.
- Silent dictation is offered as an application (Sec. 4.2), but every input is video of audible speech.

## What the field needs next

- M11: interpreted or mined target speech for audio-visual translation, as the authors propose (Sec. 6).
- M12: on the same pairs, a lip-reading or audio-visual recognition cascade with translation and synthesis, and a noise-trained audio-only system, each with repeated runs.
- M03: a control that adds the CVSS-C pairs to training without the initialization.
- M04: video-only translation of silent or whispered speech.

## Questions for the authors

- Which LRS3 split forms the LRS3-T test set, how large is it, and how many runs stand behind each number?
- Is the no-transfer row of Table 4 initialized from AV-HuBERT?
- Are the audio-only rows of Tables 2 and 3 a separately trained model, and was any model trained with noise?
- How is the 7.6 BLEU average computed?

## Appendix: literature search

**M08 audio-visual-speech-translation-output.** Inclusion rule: the topic table's lip-reading and audio-visual recognition population, 1,049 unique studies by keyword matches over 1,478 records (3,268 unique slot-filled studies for the output component), dated against 2023-05: 464 prior (before 2022-11), 63 [concurrent], 161 date unresolved, 361 [later]. Main text searched for speech-to-text or speech-to-speech translation, speech translation, BLEU, AVST, VST or S2ST; all 20 prior, [concurrent] and date-unresolved keyword matches decided at the passage; speech-to-speech translation included for this review; BLEU as a transcription metric, related-work mentions, reviews, surveys and sign-language translation excluded. Usual design: transcription only, 464 of 464 prior studies (11 keyword matches, all excluded). [Concurrent]: 3 translation systems, 2 from lip or audio-visual input, both text output, 0 speech output. Collection-wide search (speech-to-speech translation, S2ST, visual or audio-visual speech translation, AV2A, with lip or visual speech in the text): 24 unique studies besides the target (33 records), 2 prior, both passing mentions; Morishima et al. 2001 decided by title and read. Papers read in full: [[3]](#ref-3) (prior), [[2]](#ref-2) (state of the art, [later]). Known-item recall 1.0 (3 of 3).

**M03 audio-only-decoder-pretraining.** Inclusion rule: systems that generate speech from a measured articulatory, visual or audio-visual signal, first public before 2022-11: the topic table's 35 labelled systems of 2015-01 to 2020-07 plus 8 of 2020-08 to 2022-10 (43; the table's keyword population is 30 unique studies, 1,526 unique slot-filled studies for the training component); design labelled at the passage on how the speech generator is trained. Usual design: paired corpus only, 33 of 43 (confirmed per-study labels); corpus audio autoencoder 2; decoder trained on corpus speech alone 1; external vocoder only 2; paired audio-visual pre-training 1; external speech-only decoder transferred 2 (TaLNet 2021-02, Zainko et al. 2021-07); no source text 2. Papers read in full: [[4]](#ref-4) (prior). Known-item recall 1.0 (3 of 3) for this population; the table's keyword population recalls 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [av-transpeech-audio-visual-robust-speech-to-speech-translation.bib](av-transpeech-audio-visual-robust-speech-to-speech-translation.bib).

1. <a id="ref-1"></a>Huang, R., Liu, H., Cheng, X., Ren, Y., Li, L., Ye, Z., et al. “AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation.” *Proc. 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 8590–8604. doi:[10.18653/v1/2023.acl-long.479](https://doi.org/10.18653/v1/2023.acl-long.479). arXiv:[2305.15403](https://arxiv.org/abs/2305.15403). [wiki: arxiv-2305.15403](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.15403/article.md)
2. <a id="ref-2"></a>Choi, J., Park, S. J., Kim, M., Ro, Y. M. “AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27315–27327. doi:[10.1109/CVPR52733.2024.02580](https://doi.org/10.1109/CVPR52733.2024.02580). arXiv:[2312.02512](https://arxiv.org/abs/2312.02512). [later] [wiki: arxiv-2312.02512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.02512/article.md) [wiki: cvf24-choi_av2av](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-choi_av2av/article.md)
3. <a id="ref-3"></a>Morishima, S., Ogata, S., Nakamura, S. “Multimodal Translation.” *Proc. Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/morishima01_avsp.html> [wiki: isca-morishima01-mmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-morishima01-mmodal/article.md)
4. <a id="ref-4"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proc. AAAI Conference on Artificial Intelligence*, 2021, 35(16), 14402–14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/talnet-voice-reconstruction-from-tongue-and-lip-articulation-with-transfer-learning-from-text-to-spe) [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Proc. Interspeech 2023*, 2023, 4064–4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). [concurrent] [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md)
7. <a id="ref-7"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689–15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
