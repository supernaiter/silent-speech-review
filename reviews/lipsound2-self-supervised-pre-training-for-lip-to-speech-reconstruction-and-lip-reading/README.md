# LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading

Leyuan Qu, Cornelius Weber, Stefan Wermter. IEEE Transactions on Neural Networks and Learning Systems 35(2):2772-2782, 2024 (early access 2022; arXiv December 2021). [doi:10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677) · [arXiv:2112.04748](https://arxiv.org/abs/2112.04748)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced audio-visual speech video | Voiced speech video |  | ● Standard (Interviews and read speech.) |
| M02 Teacher signal | Video's own audio as mel target | Paired audio of the same video |  | ● Standard (No text for synthesis.) |
| M03 Train / calibrate | 2,442 h VoxCeleb2 pre-training, then fine-tuning per corpus | Trained from scratch on the evaluation corpus, of 15 prior | 15 of 15 | ▲ Ahead (No run without pre-training.) |
| M04 Use-time act | Ordinary speech, audio muted at test | Voiced speech, audio muted |  | ● Standard (Not silent articulation.) |
| M05 Sensing | RGB face crop, 112 x 112 | Lip or face video crop |  | ● Standard (Whole face, as Lip2Wav.) |
| M06 Decoding | Generated speech decoded by a fine-tuned pretrained recognizer | Text decoder trained from video-text pairs, of 290 prior | 289 of 290 | ● Standard (Cascade repeats LipSound 2019.) |
| M07 Runtime aids | 6-gram language model in beam search | n-gram or no language model |  | ● Standard (Gain 0.4 points on GRID.) |
| M08 Output | Waveform (WaveGlow, one-voice training); text | Spectrogram plus vocoder |  | ● Standard (No voice-similarity measure.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Original audio track and transcripts | Original audio and transcripts |  | ● Standard (Gold-standard recognizer rows.) |
| M12 Evaluation | PESQ, ESTOI, WER, CER; seen and unseen speakers | Objective scores, seen-speaker splits |  | ● Standard (Copied comparator rows; no repeated runs.) |
| M13 Hardware & limits | About 25 days on 4 GPUs; 100M or 8.5M parameters | Model size and compute |  | ● Standard (Two parameter counts given.) |

</details>

## Verdict

On the 33-speaker unseen-speaker GRID split, LipSound2's ESTOI of 0.363 and PESQ of 1.72 (Table IV) [[1]](#ref-1) were the best reported at publication, above 0.289 and 1.37 for an uncited April 2021 system as re-scored later [[2]](#ref-2), [[3]](#ref-3) [later]; today the best later figures from video alone are ESTOI 0.342 and PESQ 1.45 [[4]](#ref-4) [later], and ESTOI 0.373 needs reference speech of the test speaker [[5]](#ref-5) [later]. The component that carries this is the training regime (M03), ahead of the 15 earlier video-to-speech systems, none of which pre-trained on external audio-visual data, let alone 2,442 h of VoxCeleb2 (Appendix). The paper never trains LipSound2 without it, so the gain cannot be separated from the new front end, attention and vocoder (Tables III-VII). The lip-reading cascade (M06) is standard: the same group's LipSound already fine-tuned a LibriSpeech-pretrained recognizer on generated spectrograms [[6]](#ref-6). Its state-of-the-art lip-reading claim fails against earlier results absent from Tables VI and VII: 1.3% WER on GRID [[7]](#ref-7) against 1.9% (1.5% with a language model), and 22.0% CER on CMLR, tabulated by a [concurrent] study [[8]](#ref-8), against 25.03% (22.93%).

## Against the field, component by component

### M03 Training: audio-visual pre-training before fine-tuning

**Usual approach:** All 15 earlier video-to-speech systems train from scratch on the corpus they are tested on (Appendix): eleven on GRID [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), three on OuluVS2 [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), Lip2Wav on about 20 h per speaker [[18]](#ref-18); the largest set is 157.49 h of LRW [[2]](#ref-2). LipSound2 pre-trains on 2,442 h (Table II), about 15 times that<!--calc-->.

**State of the art:** On the GRID unseen-speaker split, later systems reach ESTOI 0.342 and PESQ 1.45 from video alone (2023) [[4]](#ref-4) [later], and ESTOI 0.373 (PESQ 1.437) when reference speech of the test speaker sets the voice (2023) [[5]](#ref-5) [later]; LipSound2's PESQ 1.72 remains the highest reported, and its ESTOI 0.363 the highest without reference audio.

Verdict ahead, by design and by result. The boundary is video-to-speech: audio-visual self-supervision on unlabelled video already served retrieval and synchronization (Section II-C); the closest synthesis design, [concurrent] SVTS, trains on LRS3 plus VoxCeleb2, more than 1,500 h [[19]](#ref-19). The result rests on ESTOI, which later tables reproduce exactly for copied rows: 0.363 against 0.289 for the 2021 system on the same split, over 10 unseen test speakers with one run each [[3]](#ref-3), [[5]](#ref-5)<!--calc-->. The PESQ lead is self-scored with an unstated variant; 1.72 sits 0.27 above every later video-only system<!--calc-->. The authors credit pre-training for the unseen-speaker result (Sec. V-A2), but no table reports LipSound2 trained on GRID alone. They note that unseen speakers sometimes receive a training-set voice (Sec. VI).

### M06 Processing: lip reading through a pretrained speech recognizer

**Usual approach:** Of 290 visual and audio-visual recognizers first public before 2021-06, the one that fine-tunes a pretrained recognizer on generated speech is LipSound, 2.525% WER on GRID [[6]](#ref-6) (Appendix); video-to-speech papers already transcribed their output with off-the-shelf recognizers, without fine-tuning [[18]](#ref-18), [[2]](#ref-2). LipSound2 repeats the route with Jasper pre-trained on 960 h of LibriSpeech and 1,000 h of AISHELL-2 (Sec. III-F).

**State of the art:** On CMLR, a [concurrent] 2022 lip reader reaches 9.1% CER trained on CMLR alone and 8.1% with external audio-visual data [[8]](#ref-8), against 25.03% here (Table VII).

Verdict standard: the design is the authors' 2019 one, and an earlier direct lip reader is better on GRID (1.3% against 1.9%, LipNet split [[7]](#ref-7)) and on CMLR (22.0% against 25.03% [[8]](#ref-8)). The comparison is not label-matched: the recognizer has seen 960 h of transcribed LibriSpeech before fine-tuning on generated speech (Sec. IV-C4), labelled speech absent from the other rows of Tables VI and VII. The authors name error propagation between the two steps as open (Sec. VII).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced audio-visual speech video | Voiced speech video | – | standard |
| M02 Training-only supervision | Video's own audio as mel target | Paired audio of the same video | – | standard |
| M03 Training and adaptation | 2,442 h VoxCeleb2 pre-training, then fine-tuning per corpus | Trained from scratch on the evaluation corpus, of 15 prior (15) | GRID unseen, video only: ESTOI 0.342, PESQ 1.45, 2023 [[4]](#ref-4) | ahead |
| M04 Use-time action | Ordinary speech, audio muted at test | Voiced speech, audio muted | – | standard |
| M05 Sensors | RGB face crop, 112 x 112 | Lip or face video crop | – | standard |
| M06 Processing and decoding | Generated speech decoded by a fine-tuned pretrained recognizer | Text decoder trained from video-text pairs, of 290 prior (289) | CMLR, CMLR-only training: 9.1% CER, 2022 [[8]](#ref-8); 8.1% with external data | standard |
| M07 Lexicon and LM | 6-gram language model in beam search | n-gram or no language model | – | standard |
| M08 Output | Waveform (WaveGlow, one-voice training); text | Spectrogram plus vocoder | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Original audio track and transcripts | Original audio and transcripts | – | standard |
| M12 Evaluation | PESQ, ESTOI, WER, CER; seen and unseen speakers | Objective scores, seen-speaker splits | – | standard |
| M13 Device and cost | About 25 days on 4 GPUs; 100M or 8.5M parameters | Model size and compute | – | standard |

## Where the claims outrun the evidence

- "state-of-the-art performance on both GRID and TCD-TIMIT" (Sec. V-B1): STFC's 1.3% on the same GRID split [[7]](#ref-7) is below both LipSound2 rows of Table VI.
- "highest scores on both PESQ and ESTOI" (Sec. V-A1): on the three TCD-TIMIT lipspeakers with a seen-speaker split, [[2]](#ref-2) reports PESQ 1.61, above 1.490 (Table III). On GRID, LipSound2 tests speakers S1-S4 (Sec. V-A1), Vougioukas et al. 1, 2, 4 and 29 [[13]](#ref-13): Table III mixes test speakers.
- Sec. IV-C3 gives "around 100M parameters", Table III 8.5M, and Sec. V-A1 uses the table value to claim the result stays "well in the existing range of numbers of parameters" [[1]](#ref-1).

## What the field needs next

- M03: the same network trained with and without VoxCeleb2, and on fractions of it, on the unseen GRID split.
- M12: one PESQ scorer applied to released samples of LipSound2 and later systems on the same split.
- M06: the cascade against a direct lip reader given the same transcribed audio, on GRID and CMLR.

## Questions for the authors

- Is the model 8.5M or about 100M parameters?
- What does LipSound2 reach on GRID and TCD-TIMIT without VoxCeleb2?
- How was the fine-tuning stopping point chosen (Sec. VI)?
- Which PESQ variant and sample rate were used, and how many runs stand behind each entry?

## Appendix: literature search

**M03, training-data-scale-video-to-speech.** Inclusion rule: video-to-speech synthesizers (speech from lip or face video alone at test) among the topic's keyword matches, first public before 2021-06 (target arXiv v1 2021-12-09; [concurrent] 2021-06 to 2022-06), each labelled, on its main text, by training corpus and by whether the video-to-speech network is pre-trained on an external audio-visual corpus; ImageNet image classifiers, audio-only autoencoders, speaker embeddings and pretrained audio losses do not count; tongue-ultrasound-plus-lip systems (TaLNet) excluded; versions counted once. Counts: 1,526 unique studies slot-filled for M03; 165 unique studies by keyword matches (main text); 15 prior video-to-speech systems after per-study decisions, 15 of 15 trained from scratch on the evaluation corpus (confirmed tier); corpora GRID 11, OuluVS2 3, TCD-TIMIT 3, LRW 1, Lip2Wav sets 1, self-recorded 1. Keyword check over the 15 texts (pre-training, VoxCeleb, LRS, LRW, transfer learning, hours): 10 matching studies, none an audio-visual pre-training of the network. Read in full or at the matching passage: [[2]](#ref-2), [[18]](#ref-18), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[19]](#ref-19). Known-item recall 1.0 (10 of 10 video-to-speech systems cited by the target).

**M06, pretrained-speech-recognizer-decoding-visual-features.** Inclusion rule: lip readers and audio-visual recognizers with text output in the topic population (740 unique studies by keyword matches), first public before 2021-06 by arXiv month or record year, classified by whether a pretrained audio recognizer decodes video-derived input; LipSound was read and moved from the usual design to the pretrained-recognizer design. Counts: 7,345 unique studies slot-filled for M06; 290 prior, dated before 2021-06 (a further 52 date unresolved, 6 undated and 21 [concurrent] are not among them); 1 of 290 fine-tunes a pretrained recognizer on generated speech; 289 of 290 with the usual design (keyword matches decided per study; pattern match tier). Read at the matching passage: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Known-item recall 0.67 (4 of 6 lip readers cited by the target; WAS and MobiLipNet are not in the population); the topic table's own recall was 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Target. arXiv v1 2021-12-09; early access 2022; issue 2024. [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
2. <a id="ref-2"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
3. <a id="ref-3"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-Scale Unsupervised Audio Pre-Training for Video-to-Speech Synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
4. <a id="ref-4"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Audio-visual video-to-speech synthesis with synthesized input audio.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2307.16584](https://doi.org/10.48550/arXiv.2307.16584). arXiv:[2307.16584](https://arxiv.org/abs/2307.16584). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio) [wiki: arxiv-2307.16584-av2acascade](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.16584-av2acascade/article.md)
5. <a id="ref-5"></a>Sheng, Z., Ai, Y., Ling, Z. “Zero-Shot Personalized Lip-To-Speech Synthesis with Face Image Based Voice Control.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096464](https://doi.org/10.1109/ICASSP49357.2023.10096464). arXiv:[2305.14359](https://arxiv.org/abs/2305.14359). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control) [wiki: arxiv-2305.14359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14359/article.md)
6. <a id="ref-6"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-Spectrogram Reconstruction for Lip Reading.” *Proc. Interspeech 2019*, 2019, 2768-2772. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md) [wiki: isca-qu19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19_interspeech/article.md)
7. <a id="ref-7"></a>Zhang, X., Cheng, F., Wang, S. “Spatio-Temporal Fusion Based Convolutional Sequence Learning for Lip Reading.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2019, 713-722. doi:[10.1109/ICCV.2019.00080](https://doi.org/10.1109/ICCV.2019.00080). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading) [wiki: cvf-zhang19-stfcsl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang19-stfcsl/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
9. <a id="ref-9"></a>Le Cornu, T., Milner, B. “Reconstructing intelligible audio speech from visual speech features.” *Proc. Interspeech 2015*, 2015, 3355-3359. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features) [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md)
10. <a id="ref-10"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
11. <a id="ref-11"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *Proc. IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017, 455-462. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
12. <a id="ref-12"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2Audspec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
13. <a id="ref-13"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction Using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
14. <a id="ref-14"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
15. <a id="ref-15"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *Proc. 26th ACM International Conference on Multimedia*, 2018, 1976-1983. doi:[10.1145/3240508.3241911](https://doi.org/10.1145/3240508.3241911). arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)
16. <a id="ref-16"></a>Kumar, Y., Jain, R., Salik, K. M., Shah, R. R., Yin, Y., Zimmermann, R. “Lipper: Synthesizing Thy Speech Using Multi-View Lipreading.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33(01), 2588-2595. doi:[10.1609/aaai.v33i01.33012588](https://doi.org/10.1609/aaai.v33i01.33012588). arXiv:[1907.01367](https://arxiv.org/abs/1907.01367). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading) [wiki: arxiv-1907.01367](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01367/article.md)
17. <a id="ref-17"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
18. <a id="ref-18"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md)
19. <a id="ref-19"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)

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
- [`components/M03/training-data-scale-video-to-speech.csv`](../../components/M03/training-data-scale-video-to-speech.csv): M03 topic "training-data-scale-video-to-speech", every candidate paper with its decision (1526 slot-filled, 165 pattern match, usual design in 59, 2 read in full)
- [`components/M06/pretrained-speech-recognizer-decoding-visual-features.csv`](../../components/M06/pretrained-speech-recognizer-decoding-visual-features.csv): M06 topic "pretrained-speech-recognizer-decoding-visual-features", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 429, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
