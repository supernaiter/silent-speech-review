# MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition

Xize Cheng, Linjun Li, Tao Jin, Rongjie Huang, Wang Lin, Zehan Wang, Huadai Liu, Ye Wang, Aoxiong Yin, Zhou Zhao. ICCV 2023 (arXiv, March 2023). [doi:10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442) · [arXiv:2303.05309](https://arxiv.org/abs/2303.05309)

## Verdict

MixSpeech was the first system to translate lip video into another language's text, 18.5 BLEU English-to-Spanish on its own AVMuST-TED with no earlier system to compare [[1]](#ref-1), but its lip reading sat below earlier results: 28.0% WER on LRS3 against 26.9% for its own backbone with self-training and 17.0% with non-public video [[2]](#ref-2), [[3]](#ref-3), and 11.1 on CMLR against a 9.1% character error rate [[4]](#ref-4); LRS3 now stands at 12.8% (non-public data) and 17.6% (public data) [[5]](#ref-5), [[6]](#ref-6). The output, target-language text from video, is ahead as a first demonstration: none of the 460 earlier lip-reading and audio-visual recognition studies translates (Appendix). The training scheme, audio frames swapped into the video stream under a Jensen-Shannon loss, is standard: STEMM's speech-text recipe [[7]](#ref-7) moved to audio and video, adding 0.3 to 0.8 BLEU over plain audio regularisation (Fig. 3). The gain over the AV-HuBERT translation baseline, +1.4 to +4.3 BLEU with the same labels (Table 2), holds; the state-of-the-art lip-reading claim fails on all three benchmarks.

## Against the field, component by component

### M08 Output: target-language text from lip video

**Usual approach:** all 460 earlier lip-reading and audio-visual recognition studies transcribe in the spoken language (Appendix).

**State of the art:** no later system reports on AVMuST-TED; on MuAViC's test, VSP-LLM (2024) [later] reaches 22.7 BLEU English-to-Spanish from video with 433 labelled hours [[8]](#ref-8), a different test set.

The [concurrent] MuAViC, public eight days earlier, translates from audio or audio-visual input only [[9]](#ref-9). The end-to-end AV-HuBERT beats a lip-reader-plus-translation cascade by 1.3 to 1.6 BLEU (Sec. 4.3); the abstract's "+4.2" disagrees with Table 2, where 18.5 against 14.2 gives 4.3<!--calc-->. Verdict: ahead, as a first demonstration; the closest earlier route, a lip reader followed by text translation, is built and beaten in Table 2.

### M02 Training-only supervision: audio frames mixed into the visual stream

**Usual approach:** 5 of 11 earlier studies that use audio only in training to improve a video-only recognizer distil from an audio or ASR teacher [[10]](#ref-10); the rest regress audio features, recall an audio memory, or drop whole streams in pretraining [[2]](#ref-2); none mixes audio and visual frames inside one sequence (Appendix).

**State of the art:** with the same backbone and data, AV-HuBERT's self-training reached 26.9% on LRS3 (2022) [[2]](#ref-2); MixSpeech's audio-mixed fine-tuning reaches 28.0% (Table 3).

STEMM [[7]](#ref-7), the paper's reference 18, already mixed two modalities segment by segment, regularised unimodal and mixed outputs with Jensen-Shannon divergence and set the ratio from mean prediction entropy, MixSpeech's Eq. 4; the claim that earlier works used fixed ratios or mapping functions (Sec. 2.3) misdescribes it. New are the modality pair and frame-level swapping (AV-HuBERT drops streams per sequence). Jensen-Shannon regularisation adds 0.6 BLEU over mixed cross-entropy (Table 4), from one training run. Verdict: standard.

### M12 Evaluation: the comparison behind the lip-reading claim

**Usual approach:** LRS3 results are compared at matched labelled and unlabelled hours, as AV-HuBERT's table does [[2]](#ref-2); Ma et al. report mean and spread over ten runs [[4]](#ref-4).

**State of the art:** 12.8% WER on LRS3 (2023) with about 100,000 hours of non-public video [[5]](#ref-5) ([concurrent]); 17.6% with public data (2026) [[6]](#ref-6).

Table 3 quotes AV-HuBERT at 28.6 (433 h) and 32.5 (30 h) but omits its self-training rows, 26.9 and 28.6 [[2]](#ref-2), which MixSpeech's 28.0 and low-resource 28.6 do not beat. Its LRS2 25.5 equals Ma et al.'s best of ten runs (mean 25.8 ± 0.4), and on CMLR Ma et al. report 9.1% character error rate from CMLR alone [[4]](#ref-4); Table 3's CMLR column is headed WER, yet CTCH's 22.0 there is a character error rate in Ma et al.'s Table 3. The low-resource rows are not label-matched: Table 3 counts labelled video hours, while the first stage runs 160K steps on a "labeled audio corpus" of unstated size (App. B). This undoes the lip-reading claim (Abstract), not the translation result. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TED talks, broadcast TV | Overt-speech corpora | – | standard |
| M02 Training-only supervision | Audio frames swapped into the video stream, Jensen-Shannon consistency | Audio-teacher distillation (5) | 26.9% LRS3, same data [[2]](#ref-2) | standard |
| M03 Training and adaptation | AV-HuBERT LARGE; audio stage, then video | Pretrain, then fine-tune | – | standard |
| M04 Use-time action | Video only at test | Video only | – | standard |
| M05 Sensors | Lip-crop RGB video | Mouth-crop video | – | standard |
| M06 Processing and decoding | AV-HuBERT encoder-decoder | Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | Beam and LM not stated | LM stated per row | – | not reported |
| M08 Output | Es, Fr, It, Pt text from English lip video | Spoken-language transcription (460) | – | ahead |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | TED subtitles and translations | Corpus transcripts | – | standard |
| M12 Evaluation | One value per system; strong priors omitted | Matched-hours comparison | 12.8% LRS3 [[5]](#ref-5); 17.6% public [[6]](#ref-6) | standard |
| M13 Device and cost | One RTX 3090 | Cost stated | – | standard |

## Where the claims outrun the evidence

- "Enhances speech translation in noisy environments" (Abstract) rests on noisy-audio means over SNRs from -20 to 20 dB (Table 2 caption); at 0 dB the AV-HuBERT audio model reaches 22.3 BLEU English-to-Spanish (Table 8), above MixSpeech's 18.5.
- Eq. 3 takes a video frame when p < φ, so φ is the video share, yet Sec. 3.4 says raising φ raises the audio share and Fig. 3 reads φ = 1 as audio only.
- Test sentences are sampled at random (Sec. 4.1); overlap of test talks or speakers with training or with the TED-based LRS3 pretraining is not stated (Sec. 4.1).
- No video result carries a training-run spread (Table 2, Table 3, Table 4).

## What the field needs next

- M08: video-only translation on a shared, speaker-disjoint test set such as MuAViC's.
- M02: frame mixing against AV-HuBERT self-training at equal labels, with repeated runs.
- M12: low-resource rows with the audio-stage label budget stated and matched.

## Questions for the authors

- Which labelled audio corpus, and how many transcribed hours, train the first stage for the 12, 29 and 30-hour rows?
- Is φ in Eq. 3 the video share or the audio share, and which way does the schedule move it?
- Is the CMLR column a character error rate, and what decoding is used?
- How many training runs lie behind Tables 2 to 4?

## Appendix: literature search

**M08, topic audio-visual-speech-translation-output.** Topic table population: 3,268 slot-filled, 1,049 pattern match (unique studies). Inclusion rule: the topic table's VSR/AVSR studies, dated against 2023-03 (prior before 2022-09, [concurrent] 2022-09 to 2023-09); main text searched for speech-to-text translation, speech translation, BLEU, AVST or VST; every prior, [concurrent] and date-unresolved hit decided at the matching passage on whether the system outputs a translation and from which input; BLEU as a transcription or captioning metric, related work, reviews, sign-language and speech-to-speech translation excluded. Prior 460 (9 keyword matches, 0 translation systems); [concurrent] 57 (6 matches; 2 translation systems, MuAViC from audio and audio-visual input and Whisper prompting from audio); date unresolved 161 (3 matches, 0); [later] 370. Usual design: transcription only, 460 of 460 prior studies (confirmed per-study labels over keyword matches). Recall step over the whole collection outside the population: 6 records, none a lip-to-text translation system. Read: [[9]](#ref-9) ([concurrent]), [[8]](#ref-8) ([later]). Known-item recall of this run 1.0 (5 of 5 known lip or audio-visual translation systems); earlier run of the topic table 1.0.

**M02, topic audio-knowledge-transfer-to-video.** Topic table population: 31 slot-filled, 54 pattern match (unique studies), plus AV-HuBERT, cited by the target. Inclusion rule: video-only recognizers or video-to-speech systems that use paired audio or a speech model only in training, labelled by how audio enters training; models needing audio at test, visual teachers, audio as output, voice activity detection, perception and animation studies excluded. Dated against 2023-03: prior 22 decided, 11 included (distillation from an audio or ASR teacher 5, audio feature or unit regression 3, audio memory 2, per-sequence stream dropout 1, frame mixing 0), 11 excluded. Keyword step over the whole collection for mixing, interpolating or swapping audio with visual streams, cross-modal mixup and frame-level modality dropout: 110 prior records, none mixing audio and visual frames in one recognition training sequence. Outside the collection: STEMM [[7]](#ref-7). Read: [[10]](#ref-10), [[2]](#ref-2), [[7]](#ref-7). Known-item recall of this run 0.6 (3 of 5 cited audio-to-video works; LiRA and AV-HuBERT lie outside the topic population and were added); earlier run of the topic table 1.0.

**M12, topic lrs3-visual-only-wer.** Topic table population: 6,960 slot-filled, 258 pattern match (unique studies). Inclusion rule: published rule (visual-only LRS3 WER); for this review, the matched-condition reference points for the target's LRS3, LRS2 and CMLR claims at 2023-03 (same backbone and data, any data, the LRS2 and CMLR results its table leaves out, and today's best), each read at its table; CMLR values are character error rates. Read: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5) ([concurrent]), [[6]](#ref-6) ([later]). Known-item recall of this run 0.83 (5 of 6 LRS2/LRS3 comparators of the target's Table 3; Conv-seq2seq lies outside the population); earlier run of the topic table 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation.bib](mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation.bib).

1. <a id="ref-1"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). Target. [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; the target's backbone; 26.9% LRS3 WER with self-training at 433 h, 28.6% at 30 h. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
3. <a id="ref-3"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Prior; 17.0% LRS3 WER with non-public video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
4. <a id="ref-4"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; CMLR 9.1% CER and LRS2 25.5% WER, ten runs each. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
5. <a id="ref-5"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Concurrent; 12.8% LRS3 WER with about 100,000 h of non-public video. [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; 17.6% LRS3 WER with public data. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Fang, Q., Ye, R., Li, L., Feng, Y., Wang, M. “STEMM: Self-learning with Speech-text Manifold Mixup for Speech Translation.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL)*, 2022, 7050-7062. doi:[10.18653/v1/2022.acl-long.486](https://doi.org/10.18653/v1/2022.acl-long.486). arXiv:[2203.10426](https://arxiv.org/abs/2203.10426). Prior; cited by the target as [18]; speech-text mixup with Jensen-Shannon self-learning and an uncertainty-aware mixup ratio.
8. <a id="ref-8"></a>Yeo, J. H., Han, S., Kim, M., Ro, Y. M. “Where Visual Speech Meets Language: VSP-LLM Framework for Efficient and Context-Aware Visual Speech Processing.” *Findings of the Association for Computational Linguistics: EMNLP 2024*, 2024, 11391-11406. doi:[10.18653/v1/2024.findings-emnlp.666](https://doi.org/10.18653/v1/2024.findings-emnlp.666). arXiv:[2402.15151](https://arxiv.org/abs/2402.15151). Later; video-only En-X translation on MuAViC. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/where-visual-speech-meets-language-vsp-llm-framework-for-efficient-and-context-aware-visual-speech-p) [wiki: arxiv-2402.15151](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.15151/article.md) [wiki: acl-emnlp24-vspll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-emnlp24-vspll/article.md)
9. <a id="ref-9"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Concurrent; speech-to-text translation from audio and audio-visual input. [concurrent] [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
10. <a id="ref-10"></a>Mabrouk, H., Abugabal, O., Sakr, N., Eraqi, H. M. “Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models.” *arXiv preprint*, 2022. arXiv:[2207.05692](https://arxiv.org/abs/2207.05692). Prior; audio-teacher distillation for word-level lip reading; mixup between video samples. [wiki: arxiv-2207.05692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.05692/article.md)
