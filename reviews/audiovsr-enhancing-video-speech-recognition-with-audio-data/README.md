# AudioVSR: Enhancing Video Speech Recognition with Audio Data

Xiaoda Yang, Xize Cheng, Jiaqi Duan, Hongshun Qiu, Minjie Hong, Minghui Fang, Shengpeng Ji, Jialung Zuo, Zhiqing Hong, Zhimeng Zhang, Tao Jin. EMNLP 2024, 15352-15361, 2024. [doi:10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3, LRS2, VoxCeleb2, CMLR | Recorded or broadcast corpora |  | ● Standard (61 h Mandarin, over 1,700 h Indo-European.) |
| M02 Teacher signal | Corpus transcripts; audio as pre-training target | Corpus transcripts |  | ● Standard (As AV-HuBERT [@shi2022avhubert].) |
| M03 Train / calibrate | Wav2Lip video from corpus audio, 1:1 with real Audio-only fine-tuning 61 h Mandarin in pre-training | Recorded video only | 487 of 496 | ● Standard (Label-matched 2.6-point gain; zero-shot trails OpenSR [@cheng2023opensr].) |
| M04 Use-time act | Voiced speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth video plus audio | Mouth-region video |  | ● Standard (Unchanged.) |
| M06 Decoding | AV-HuBERT-style encoder-decoder | Pre-trained Transformer encoder-decoder |  | ● Standard (Encoder frozen, then unfrozen (Fig. 1).) |
| M07 Runtime aids | Not stated | External language model or none |  | ✕ Not reported (No LM or beam setting.) |
| M08 Output | Text transcript | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard (CMLR unit not stated.) |
| M12 Evaluation | One WER per configuration; Tables 2 and 5 disagree | One WER per system |  | ● Standard (Tables 2 and 5 disagree on LRS2 (39.8 vs 25.0).) |
| M13 Hardware & limits | Not stated | Parameter count or compute |  | ✕ Not reported (No compute or code.) |

</details>

## Verdict

On LRS3 lip reading with 433 labelled hours and no language model, AudioVSR's 26.0% word error rate (WER) [[1]](#ref-1) was level with the best earlier result without self-training at 1,759 pre-training hours, Lip2Vec's 26.0% [[2]](#ref-2), but below RAVEn's 24.4% with self-training at those hours [[3]](#ref-3) and BRAVEn's 20.9% with 2,649 unlabelled hours [[4]](#ref-4); at 1,759 pre-training hours the best today is 21.5% [[5]](#ref-5) [later]. Zero-shot on LRS2 it trails the same group's OpenSR in lip reading (39.8% against 39.2%, Table 2) and leads only audio-visually, where audio carries the result (5.4% against 6.3%) [[6]](#ref-6). Both changes to the training data (M03) are standard: Wav2Lip renderings of LRS2 and LRS3 clips were used in training before [[7]](#ref-7), and cross-family pre-training too. What holds is a label-matched gain: rendering the same 433 hours of LRS3 audio as video lowers WER from 28.6% to 26.0% with no new transcripts (Table 4). The strongest overreach is the zero-shot setting: Wav2Lip is trained only on LRS2 video [[8]](#ref-8), so the target domain enters training through the generator. The lip-reading state-of-the-art claims and the cross-language claim fail, as does the claim to be first to study language families [[9]](#ref-9), a prior study the paper does not cite.

## Against the field, component by component

### M03 Training data: video rendered from the corpus audio

**Usual approach:** Recorded video only, in 487 of 496 earlier lip-reading and audio-visual recognisers (Appendix). Of the other 9, 5 train on video generated from text or speech, among them Wav2Lip renderings of LRS2 and LRS3 [[7]](#ref-7) and SynthVSR's mix with recorded LRS3 video [[10]](#ref-10).

**State of the art:** With generated video, SynthVSR [[10]](#ref-10) (2023): 16.9% on LRS3 with 3,068 labelled hours and a language model; at 438 labelled hours without one, 36.7% to 28.4%.

Rows V and VII of Table 4 share 433 hours of transcripts, so the 2.6-point gain (9% relative) is label-matched<!--calc-->, where SynthVSR's 8.3-point gain needed 3,652 hours of extra transcribed speech [[10]](#ref-10)<!--calc-->. It far exceeds the 0.29-point standard deviation u-HuBERT reports over five fine-tuning runs [[11]](#ref-11). Limits: the real-only baseline equals AV-HuBERT Large's published 28.6% [[12]](#ref-12), with no sign of a rerun; if the 1,700-hour pre-training of Sec. 4.4 also underlies Table 4, self-training gave more at the same hours, RAVEn moving from 27.8% to 24.4% [[3]](#ref-3)<!--calc-->. Wav2Lip augmentation did not help lip reading in He et al. [[7]](#ref-7). The 0.5 mixing ratio rests on fitted curves (Fig. 3) and on four random samplings at each of four ratios, all four better than the original only at 50% (Fig. 2).

Reading video with a decoder fine-tuned only on audio is not new: u-HuBERT read LRS3 video at 39.4% with LibriSpeech transcripts alone [[11]](#ref-11). Table 1's 40.8% (29 hours) and 37.6% (224) trail OpenSR's 39.2% and 36.0% at the same LRS2 audio hours [[6]](#ref-6), although AudioVSR also trains on 30 or 433 hours of labelled LRS3 video. Verdict: standard (Appendix).

### M03 Training data: pre-training across language families

**Usual approach:** 13 of 23 earlier multilingual lip-reading and audio-visual decoders span two or more language families (Appendix), 2 of them with self-supervised pre-training across families [[9]](#ref-9) [[13]](#ref-13), and the authors' own MixSpeech reported CMLR lip reading at 11.1% [[14]](#ref-14).

**State of the art:** Zinonos et al. [[9]](#ref-9) (2023): six-language pre-training including Mandarin gives 15.8% character error rate on CMLR against 22.6% with Mandarin-only pre-training, fine-tuned on labelled video.

Table 5 shows data coverage, not a cross-family method: without Mandarin in pre-training CMLR reads at 132.9; adding 61 hours of CMLR gives 50.6, while LRS2 moves from 25.0 to 25.6. The 50.6 is fine-tuned on CMLR audio only, with no unit stated, so no earlier CMLR result is matched and the claimed cross-language state of the art has no compared system. The authors concede it covers two families only (Sec. 5). Verdict: standard (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, LRS2, VoxCeleb2, CMLR | Recorded or broadcast corpora | – | standard |
| M02 Training-only supervision | Corpus transcripts; audio as pre-training target | Corpus transcripts | – | standard |
| M03 Training and adaptation | Wav2Lip video from corpus audio, 1:1 with real; Audio-only fine-tuning; 61 h Mandarin in pre-training | Recorded video only (487) | 16.9% with generated video, 3,068 labelled h and LM; 28.4% at 438 labelled h without LM [[10]](#ref-10) | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus audio | Mouth-region video | – | standard |
| M06 Processing and decoding | AV-HuBERT-style encoder-decoder | Pre-trained Transformer encoder-decoder | – | standard |
| M07 Lexicon and LM | Not stated | External language model or none | – | not reported |
| M08 Output | Text transcript | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | One WER per configuration; Tables 2 and 5 disagree | One WER per system | – | standard |
| M13 Device and cost | Not stated | Parameter count or compute | – | not reported |

## Where the claims outrun the evidence

- "no video data in the target domain is involved in the training phase" (Sec. 4.3) fails for the LRS2 rows of Table 1: Wav2Lip is trained only on LRS2 [[8]](#ref-8), and the checkpoint and driving faces are not stated.
- The lip-reading claims of Sec. 1 are contradicted by Table 2, where OpenSR leads; OpenSR's 36.0% at 224 audio hours is left out, and OpenSR is missing from the reference list [[6]](#ref-6).
- Table 4's four comparison rows match SynthVSR's Table 2, which also lists Auto-AVSR at 19.1% and SynthVSR at 16.9% [[10]](#ref-10); row IV credits Seo et al. 2023 with AV-HuBERT's 26.9% [[12]](#ref-12).
- Table 2 (39.8%) and Table 5 Exp. I (25.0%) both report audio-only fine-tuning tested on LRS2 video and differ by 14.8 points<!--calc-->; the 25.0% equals OpenSR's full-shot LRS2 result [[6]](#ref-6). The text's "2.3% improvement" is 2.5 points in Table 1<!--calc-->.
- Sec. 4.3 cites Tab. 1 for a comparison with Shi et al. (2022); Table 1 has none, and Table 2 compares with OpenSR.

## What the field needs next

- M03: zero-shot lip reading with a generator and faces from outside the target domain, against OpenSR at matched audio hours.
- M03: rendering against self-training at equal hours, with repeated runs.

## Questions for the authors

- Which Wav2Lip checkpoint and faces produced the videos?
- What pre-training data underlie Tables 1 and 4, and was the 28.6% baseline retrained?
- Which configuration gives 39.8% in Table 2, and why does Table 5 give 25.0%?
- Is the CMLR error counted over characters, and do CMLR test clips enter pre-training?
- Which language model and how many runs were used?

## Appendix: literature search

Target first public 2024-11 (EMNLP 2024 proceedings; no arXiv version). Prior: first public before 2024-05; [concurrent]: 2024-05 to 2025-05; [later]: after; month from the arXiv id or earliest version, else year (2024 and 2025 without a month: date unresolved). Versions merged by record key and real title.

- M03, topic synthetic-biosignal-training-data (topic table, appended). Inclusion rule: lip-reading or audio-visual recognisers trained on visual input generated by a model (lip or face video driven by speech or text, visual features generated from audio, or real clips re-rendered in new poses), alone or with recorded video; human perception studies, frames used only inside a loss, and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; keyword matches 13 unique studies. Lip-reading and audio-visual population: 1,039 unique studies; 639 prior plus one undated study dated by venue, 144 removed (99 without a decoding task, 29 dataset or observational only, 12 surveys, 4 perception), leaving 496 decoders<!--calc-->. Prior main-text keyword matches, every one decided: 9 included (lip or face video from text or speech 5, among them [[10]](#ref-10) and [[7]](#ref-7); re-rendered real clips 1; generated visual features 3), the rest excluded as perception studies, super-resolution, table mentions or talking-face tool mentions. Usual design: recorded video only, 487 of 496 (keyword matches, every match decided). [concurrent]: 1 included (LipGen, 2025-01). Known-item recall over the generated-video recognisers the target cites: 1 of 1 [[10]](#ref-10). Read: [[10]](#ref-10), [[7]](#ref-7), [[6]](#ref-6), [[11]](#ref-11), [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8).
- M03, topic single-shared-model-multilingual-lip-reading (topic table, appended). Inclusion rule: lip-reading, VSR and AVSR decoders with text output whose own experiments train or test on two or more languages, merged by real title, dated against 2024-11 and labelled by whether those languages span more than one family (Indo-European with Sino-Tibetan, Afro-Asiatic or Japonic languages) and whether a self-supervised encoder is pre-trained across families; corpus listings and related-work mentions do not count. Counts: slot-filled 1,526 and keyword matches 79 unique studies. Prior design counts over 23 decoders: two or more families 13 (8 with Mandarin, Cantonese or other Chinese-language video, 5 with Arabic, among them [[15]](#ref-15), nine-language pre-training of discretised visual units), one family 9, unclear 1 (multilingual pre-training with English output, languages not listed [[12]](#ref-12)); self-supervised pre-training across families 2 [[9]](#ref-9) [[13]](#ref-13) (keyword matches, every study decided). Known-item recall over the multilingual decoders the target cites: 3 of 3, among them [[13]](#ref-13); over the topic table's own seed list: 0.86. Read: [[9]](#ref-9), [[16]](#ref-16), [[13]](#ref-13), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, X., Cheng, X., Duan, J., Qiu, H., Hong, M., Fang, M., et al. “AudioVSR: Enhancing Video Speech Recognition with Audio Data.” *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2024, 15352-15361. doi:[10.18653/v1/2024.emnlp-main.858](https://doi.org/10.18653/v1/2024.emnlp-main.858). Target. [wiki: acl-2024emnlp858-audiovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl-2024emnlp858-audiovsr/article.md)
2. <a id="ref-2"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13790-13801. arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-Supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 11431-11435. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098).
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Cheng, X., Jin, T., Li, L., Lin, W., Duan, X., Zhao, Z. “OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 6592-6607. doi:[10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363). arXiv:[2306.06410](https://arxiv.org/abs/2306.06410). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/opensr-open-modality-speech-recognition-via-maintaining-multi-modality-alignment) [wiki: arxiv-2306.06410](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.06410/article.md)
7. <a id="ref-7"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multimodal-sensor-input-architecture-with-deep-learning-for-audio-visual-speech-recognition-in-wild) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md) [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md)
8. <a id="ref-8"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “A Lip Sync Expert Is All You Need for Speech to Lip Generation In the Wild.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 484-492. doi:[10.1145/3394171.3413532](https://doi.org/10.1145/3394171.3413532). arXiv:[2008.10010](https://arxiv.org/abs/2008.10010).
9. <a id="ref-9"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
10. <a id="ref-10"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
11. <a id="ref-11"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer) [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
12. <a id="ref-12"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
13. <a id="ref-13"></a>Han, H., Anwar, M., Pino, J., Hsu, W., Carpuat, M., Shi, B., et al. “XLAVS-R: Cross-Lingual Audio-Visual Speech Representation Learning for Noise-Robust Speech Perception.” *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2024, 12896-12911. doi:[10.18653/v1/2024.acl-long.697](https://doi.org/10.18653/v1/2024.acl-long.697). arXiv:[2403.14402](https://arxiv.org/abs/2403.14402). [wiki: arxiv-2403.14402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.14402/article.md)
14. <a id="ref-14"></a>Cheng, X., Li, L., Jin, T., Huang, R., Lin, W., Wang, Z., et al. “MixSpeech: Cross-Modality Self-Learning with Audio-Visual Stream Mixup for Visual Speech Translation and Recognition.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 15689-15699. doi:[10.1109/ICCV51070.2023.01442](https://doi.org/10.1109/ICCV51070.2023.01442). arXiv:[2303.05309](https://arxiv.org/abs/2303.05309). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mixspeech-cross-modality-self-learning-with-audio-visual-stream-mixup-for-visual-speech-translation) [wiki: arxiv-2303.05309](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.05309/article.md) [wiki: cvf23-cheng_mixspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-cheng_mixspeech/article.md)
15. <a id="ref-15"></a>Kim, M., Yeo, J. H., Park, S. J., Rha, H., Ro, Y. M. “Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation.” *Proceedings of the 32nd ACM International Conference on Multimedia (MM)*, 2024, 1311-1320. doi:[10.1145/3664647.3681221](https://doi.org/10.1145/3664647.3681221). arXiv:[2401.09802](https://arxiv.org/abs/2401.09802). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s) [wiki: arxiv-2401.09802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.09802/article.md)
16. <a id="ref-16"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synchronous-bidirectional-learning-for-multilingual-lip-reading) [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)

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
- [`components/M03/single-shared-model-multilingual-lip-reading.csv`](../../components/M03/single-shared-model-multilingual-lip-reading.csv): M03 topic "single-shared-model-multilingual-lip-reading", every candidate paper with its decision (1526 slot-filled, 79 pattern match, usual design in 9, 5 read in full)
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading](../cross-attention-fusion-of-visual-and-geometric-features-for-large-vocabulary-arabic-lipreading/) (2024). A smaller landmark set performs better when paired with mouth images, despite doing worse on its own. The gain from cross-attention over separate attention needs testing on new speakers.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
