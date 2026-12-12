# A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer

Wei-Ning Hsu, Bowen Shi. Advances in Neural Information Processing Systems 35 (NeurIPS), 2022. [doi:10.52202/068431-1538](https://doi.org/10.52202/068431-1538) [arXiv:2207.07036](https://arxiv.org/abs/2207.07036)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and VoxCeleb2-En video; 452 h TED-LIUM3 audio | Voiced speech recorded for training |  | ● Standard (AV-HuBERT lineage.) |
| M02 Teacher signal | LRS3 transcripts (433 h); LibriSpeech transcripts in one test | Transcripts of the recorded data |  | ● Standard (Audio-only labels for video counted under M03.) |
| M03 Train / calibrate | Joint masked-cluster pre-training with audio-only TED-LIUM3; audio-only fine-tuning run on video | No audio-only corpus in recognizer training (upper bound) | 257 of 261 | ▲ Ahead (Joint pre-training with audio-only data and video decoded from audio-only labels: 0 of 261 prior each.) |
| M04 Use-time act | Voiced speech at test; video only for VSR | Voiced speech at use time |  | ● Standard (Unchanged.) |
| M05 Sensing | Lip region at 25 Hz; filterbank audio | Camera mouth region plus microphone |  | ● Standard (Unchanged (AV-HuBERT input pipeline).) |
| M06 Decoding | AV-HuBERT Large encoder, 9-layer Transformer decoder | CNN front end plus sequence model |  | ● Standard (Unchanged (AV-HuBERT lineage).) |
| M07 Runtime aids | No external language model | Language model use varies |  | ● Standard (Unchanged.) |
| M08 Output | Text, 1,000 subword units | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | LRS3 test split; VoxCeleb1 test | Public benchmark split |  | ● Standard (LRS3 test-talk overlap with TED-LIUM3 not stated.) |
| M12 Evaluation | Five runs (mean and SD) for the two audio-visual fine-tuned models; one value elsewhere | One value per condition |  | ● Standard (Audio-fine-tuned zero-shot rows have one run each.) |
| M13 Hardware & limits | 64 V100 GPUs, 1M pre-training updates | Offline GPU training |  | ● Standard (Unchanged.) |

</details>

## Verdict

At first public in July 2022, one fine-tuned u-HuBERT model reached 1.2% / 1.4% / 27.2% LRS3 WER on audio-visual / audio / video input with 433 labelled hours and no language model [[1]](#ref-1): level with the best earlier audio-visual (1.4% [[2]](#ref-2)) and audio (1.3% [[3]](#ref-3)) results, but 0.3 points behind the best earlier video result, AV-HuBERT with self-training at 26.9% [[3]](#ref-3)<!--calc-->; [concurrent] RAVEn reached 24.4% with self-training [[4]](#ref-4), and today one USR 2.0 model reaches 21.5% / 1.3% / 1.0% [[5]](#ref-5). The paper changes training, and it is ahead there: none of 261 earlier lip-reading and audio-visual decoders pre-trained one self-supervised encoder on audio-visual pairs plus audio-only speech, or decoded video with a head trained only on audio transcripts (Appendix). The zero-shot result is the strongest: with LibriSpeech transcripts only, it reads LRS3 video at 39.4% WER [[1]](#ref-1), where the best earlier lip reader trained without video transcripts reached 61.7% [[6]](#ref-6). The video headline rests on TED-LIUM3 audio from the TED domain of the LRS3 test set, with test-talk overlap unstated.

## Against the field, component by component

### M03 Training: audio-only speech in self-supervised pre-training and zero-shot modality transfer

**Usual approach:** 257 of 261 earlier lip-reading, VSR and AVSR decoders train only on recordings that contain the video; the other 4 add audio-only corpora in supervised training (Appendix), such as the auxiliary audio-only set of WLAS [[7]](#ref-7) or a LibriSpeech-trained recognition stage [[8]](#ref-8). Self-supervised pre-training used audio-visual pairs alone, with modality dropout [[3]](#ref-3). u-HuBERT adds TED-LIUM3 audio to masked-cluster pre-training and runs a model fine-tuned on audio transcripts alone on video.

**State of the art:** USR 2.0 (2026) [later] reaches 21.5% / 1.3% / 1.0% VSR / ASR / AVSR WER with one model at 433 labelled hours, against u-HuBERT's 29.1% / 1.5% / 1.3% without TED-LIUM3 in the same table [[5]](#ref-5). It uses pseudo-labelling and no audio-only corpus; the two have not been combined. [Concurrent] RAVEn reached 27.8% / 24.4% without / with self-training [[4]](#ref-4), VATLM 28.4% / 26.2% [[9]](#ref-9).

No earlier decoder in the population pre-trained one encoder jointly on audio-visual and audio-only data (Appendix); [concurrent] work transferred a separately pre-trained audio front end [[10]](#ref-10) or followed with GigaSpeech audio [[9]](#ref-9). The gain is label-matched and stable: at the same 433 h of audio-visual labels, adding TED-LIUM3 moves the five-run mean from 1.34 / 1.47 / 29.57 to 1.24 / 1.37 / 27.30 (App. B.4), 2.3 video points<!--calc--> against standard deviations of 0.29 and 0.12. Whole-modality dropout came from supervised training [[7]](#ref-7), [[11]](#ref-11), [[12]](#ref-12) and from AV-HuBERT pre-training [[3]](#ref-3), which u-HuBERT reuses. What the paper adds is that this dropout lets audio-only data and video share one target space: without it, the audio-fine-tuned model reads video at 96.8% instead of 31.6% (Table 2).

The closest earlier route to zero-shot transfer trains the lip reader on outputs of a LibriSpeech-trained recognizer over unlabelled video [[6]](#ref-6); u-HuBERT trains no task head on video. The 39.4% against 61.7% compares systems, not mechanisms. OpenSR [later] claimed the first zero-shot lip reader [[13]](#ref-13). Verdict: ahead, by design and as a first demonstration.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and VoxCeleb2-En video; 452 h TED-LIUM3 audio | Voiced speech recorded for training | – | standard |
| M02 Training-only supervision | LRS3 transcripts (433 h); LibriSpeech transcripts in one test | Transcripts of the recorded data | – | standard |
| M03 Training and adaptation | Joint masked-cluster pre-training with audio-only TED-LIUM3; audio-only fine-tuning run on video | No audio-only corpus in recognizer training (upper bound) (257) | [[5]](#ref-5) 21.5% / 1.3% / 1.0% VSR / ASR / AVSR WER, one model, 433 h labels | ahead |
| M04 Use-time action | Voiced speech at test; video only for VSR | Voiced speech at use time | – | standard |
| M05 Sensors | Lip region at 25 Hz; filterbank audio | Camera mouth region plus microphone | – | standard |
| M06 Processing and decoding | AV-HuBERT Large encoder, 9-layer Transformer decoder | CNN front end plus sequence model | – | standard |
| M07 Lexicon and LM | No external language model | Language model use varies | – | standard |
| M08 Output | Text, 1,000 subword units | Text output | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test split; VoxCeleb1 test | Public benchmark split | – | standard |
| M12 Evaluation | Five runs (mean and SD) for the two audio-visual fine-tuned models; one value elsewhere | One value per condition | – | standard |
| M13 Device and cost | 64 V100 GPUs, 1M pre-training updates | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- Sec. 4.1 describes TED-LIUM3 only as audio "from the same domain as LRS3" and does not say whether LRS3 test talks are in it. The authors' memorisation check (Table 3) concerns fine-tuning data, not pre-training audio against the test set, so part of the 2.3-point video gain and the 4.8-point noisy-audio gain (20.25% to 15.43%, App. B.4)<!--calc--> may be in-domain exposure.
- Sec. 1 calls u-HuBERT "the first single model for many speech modalities that yields performance on par with the state-of-the-art modality-specific models and is capable of zero-shot modality generalization", and Sec. 1 and 2 cite two earlier attempts. WLAS already trained one network on audio only, lips only or both, with an auxiliary audio-only set [[7]](#ref-7); it undercuts the bare "single model" wording, not the qualified claim.
- "On par or better" (Sec. 4.3) holds on audio and audio-visual input, with margins of 0.1 to 0.2 points<!--calc-->; on video it needs TED-LIUM3, since the matched model averages 29.57% over five runs against 28.6% for AV-HuBERT [[3]](#ref-3), and even with it the model trails 26.9% with self-training.
- The abstract claims zero-shot speaker verification; the authors report that video-only use is much worse (17.90% against 5.01% EER, Sec. 4.4).

## What the field needs next

- M03: pre-train with an out-of-domain audio-only corpus, and with LRS3 test talks removed from TED-LIUM3.
- M03: add audio-only pre-training to pseudo-labelling, the route that now leads [[5]](#ref-5).
- M12: repeated runs for the audio-fine-tuned zero-shot rows (31.6% against 28.7%, Table 2), which the five-run check of App. B.4 does not cover.

## Questions for the authors

- Do LRS3 test talks occur in TED-LIUM3 release 3, and what is the VSR WER without them?
- Which validation input selected each Table 2 row's hyperparameters?

## Appendix: literature search

- Dating and population: target first public 14 July 2022 (arXiv:2207.07036 v1); prior before 2022-01-14, [concurrent] 2022-01-14 to 2023-01-14, [later] after that; arXiv day for studies in the boundary months (the same group's AV-HuBERT papers [[3]](#ref-3), [[2]](#ref-2) of 5 January 2022 are prior), else month from the arXiv id or venue, else year (2022 or 2023 without a month: date unresolved). One shared population, that of the published lip-reading reviews: lip-reading, VSR and AVSR decoders, with surveys, datasets, perception, enhancement, synthesis and keyword spotting removed, versions merged, target excluded: 606 unique studies (261 prior, 26 [concurrent], 276 [later], 43 date unresolved).
- M03, audio-only-speech-corpus-in-non-acoustic-recognizer-training (topic table, appended). Inclusion rule: decoders of the shared population classified by whether speech audio with no video enters recognizer training, in three designs: (a) an audio-only corpus through a shared encoder, front end, joint training or cascade stage; (b) joint self-supervised pre-training of one encoder on audio-visual pairs plus audio-only data with shared targets; (c) a text head trained only on audio transcripts and applied to video with no transcribed video. Language-model corpora, teachers, labellers, filters, interfering speech and synthetic video are excluded; distillation is the closest design to (c) but not (c). Counts: 1,526 unique studies slot-filled for M03; the topic table holds 23 unique studies by pattern match. Prior (261): 19 keyword matches for (a) in the main text, decided at the matching passage; (a) 4 include ([[7]](#ref-7), [[14]](#ref-14), [[15]](#ref-15), [[8]](#ref-8)), all supervised; (b) 0; (c) 0, closest [[6]](#ref-6); whole-modality dropout or selection 4 ([[7]](#ref-7), [[11]](#ref-11), [[12]](#ref-12), and in pre-training [[3]](#ref-3)). [Concurrent] (26): (a) 2 ([[10]](#ref-10), [[9]](#ref-9)), (b) 1 [[9]](#ref-9). Usual design 257 of 261 (pattern match, upper bound). Recall sample: 30 prior decoders without a match, none with the design. Known-item recall 0.8 (4 of 5). Read in full: [[7]](#ref-7), [[12]](#ref-12), [[11]](#ref-11), [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2) (prior); [[4]](#ref-4), [[9]](#ref-9) ([concurrent], at the result passages); [[5]](#ref-5) (state of the art); [[13]](#ref-13) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hsu, W., Shi, B. “A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer.” *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*, 2022, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Target; published as u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Same-group prior; best earlier LRS3 audio-visual WER at 433 labelled hours. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md)
3. <a id="ref-3"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Same-group prior; the pre-training method the target extends. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
4. <a id="ref-4"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Concurrent; 27.8 / 24.4% LRS3 VSR without / with self-training at 433 h labels. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; state of the art for one model on LRS3. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; lip reading without human video transcripts by distillation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; one network for audio, lips and both, with an auxiliary audio-only set. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
8. <a id="ref-8"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35, 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; recognizer stage pre-trained on LibriSpeech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md)
9. <a id="ref-9"></a>Zhu, Q., Zhou, L., Zhang, Z., Liu, S., Jiao, B., Zhang, J., et al. “VATLM: Visual-Audio-Text Pre-Training with Unified Masked Prediction for Speech Representation Learning.” *IEEE Transactions on Multimedia*, 2024, 26, 1055-1064. doi:[10.1109/TMM.2023.3275873](https://doi.org/10.1109/TMM.2023.3275873). arXiv:[2211.11275](https://arxiv.org/abs/2211.11275). Concurrent; audio-only GigaSpeech in a unified masked-prediction objective; 28.4 / 26.2% LRS3 VSR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vatlm-visual-audio-text-pre-training-with-unified-masked-prediction-for-speech-representation-learni) [wiki: arxiv-2211.11275](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.11275/article.md)
10. <a id="ref-10"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Concurrent; audio front end pre-trained on Libri-Light, transferred into AVSR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md) [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md)
11. <a id="ref-11"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the Boundaries of Audiovisual Word Recognition Using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; whole-modality dropout in supervised word recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms) [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
12. <a id="ref-12"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; supervised modality dropout in one audio-visual recognizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md)
13. <a id="ref-13"></a>Cheng, X., Jin, T., Li, L., Lin, W., Duan, X., Zhao, Z. “OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 6592-6607. doi:[10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363). arXiv:[2306.06410](https://arxiv.org/abs/2306.06410). Later; zero-shot lip reading from audio labels. [later] [wiki: arxiv-2306.06410](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.06410/article.md)
14. <a id="ref-14"></a>Kalantari, S., Dean, D., Ghaemmaghami, H., Sridharan, S., Fookes, C. “Cross Database Training of Audio-Visual Hidden Markov Models for Phone Recognition.” *Interspeech*, 2015. doi:[10.21437/Interspeech.2015-202](https://doi.org/10.21437/Interspeech.2015-202). Prior; audio-stream models trained on external audio-only databases. [wiki: isca-kalantari15-xdb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15-xdb/article.md) [wiki: isca-kalantari15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kalantari15_interspeech/article.md)
15. <a id="ref-15"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-spectrogram Reconstruction for Lip Reading.” *Interspeech*, 2019. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). Prior; recognizer stage pre-trained on LibriSpeech. [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md)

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
- [`components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv`](../../components/M03/audio-only-speech-corpus-in-non-acoustic-recognizer-training.csv): M03 topic "audio-only-speech-corpus-in-non-acoustic-recognizer-training", every candidate paper with its decision (1526 slot-filled, 23 pattern match, usual design in 1254, 2 read in full)


## More reviews in Lip & face video

- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
