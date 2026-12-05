# Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition

Xichen Pan, Peiyu Chen, Yichen Gong, Helong Zhou, Xinbing Wang, Zhouhan Lin. ACL 2022 (long papers). [doi:10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308) [arXiv:2203.07996](https://arxiv.org/abs/2203.07996)

## Verdict

The paper [[1]](#ref-1) changes training (M03): audio and visual front ends pre-trained separately by self-supervision (wav2vec 2.0, MoCo v2) are transferred into LRS2 AVSR. None of the 99 prior AVSR studies pre-trains self-supervised and the [concurrent] designs pre-train jointly on audio-visual data [[2]](#ref-2) (Appendix), so the transfer was new, but it rests on one test set with no spread reported: standard. The AVSR result is an audio result: 2.6% WER against 2.7% audio-only (Table 3), so the 1.1-point gain over [[3]](#ref-3) comes from the audio front end and its unlabelled hours, not from fusion. The visual half is weak: 43.2% visual-only WER trails uncited self-supervised lip reading, 38.8% with an LM [[4]](#ref-4), and the MoCo v2 gain has no supervised ImageNet control (Tables 5, 7). M12 is standard: one WER per condition, like 11 of 13 prior LRS2 AVSR studies (Appendix). Today unified audio-visual self-supervision reaches 1.9% AVSR and 16.0% visual-only WER from the same LRS2 labels without an LM [[5]](#ref-5) [later].

## Against the field, component by component

### M03 Training: transfer of unimodal self-supervised front ends

**Usual approach:** Before 2021-09, 99 of 99 prior AVSR studies trained without self-supervised pre-training (the 2 pattern hits are citations, Appendix), bootstrapping the visual front end by word classification on LRW or MV-LRS and, in [[6]](#ref-6), a curriculum. The paper swaps the initialisation for two unimodal self-supervised checkpoints and keeps the LRW stage (Sec. 4.1).

**State of the art:** In 2026 USR 2.0 reaches 1.3% audio-visual and 12.6% visual-only WER on LRS2 without an external LM, from 656 labelled and 2,649 unlabelled hours [[7]](#ref-7) [later]. With LRS2 labels only, USR gives 1.9% and 16.0% from 1,759 unlabelled audio-visual hours [[5]](#ref-5) [later], against 2.6% and 43.2% here: 27% and 63% lower WER with 34 times fewer unlabelled hours (inference).

Self-supervised visual pre-training for LRS2 predates the paper: LiRA reached 38.8% visual-only WER with a Transformer LM [[4]](#ref-4), and audio-visual contrastive video pre-training 45.0%, with a video-frame MoCo baseline at 71.5% [[8]](#ref-8). The paper cites neither and names [[9]](#ref-9) as the precedent (Sec. 1). Its first-use claim (Sec. 1) holds only in the narrow form: no prior or [concurrent] AVSR study transfers separately pre-trained audio and image front ends (0 of 99, 0 of 12, Appendix). The audio ablation is clear (15.3% to 3.6%, Table 6); the visual one compares MoCo v2 with random weights only (+2.3 points LRW, -5.8 points LRS2 WER, Tables 5, 7). Standard.

### M12 Evaluation: comparability, noise and spread

**Usual approach:** 11 of 13 prior LRS2 AVSR studies report one WER per condition (pattern match, read, Appendix); [[10]](#ref-10) repeated each experiment five times with 95% intervals. The paper follows the majority.

**State of the art:** In 2026 the best LRS2 audio-visual WER is 1.3% without an external LM, from a work that reports mean and SD over three seeds for its low-resource models [[7]](#ref-7) [later].

Table 3 sets a no-LM system against LM-decoded rows with other extra data, as the authors flag (Sec. 4.3); the main comparator used 380 labelled hours [[7]](#ref-7), the target adds 60,000 unlabelled audio hours [[5]](#ref-5). The 0 dB babble comparison favours [[6]](#ref-6), whose models were fine-tuned with 0 dB babble always added; the target trained at 5 dB with probability 0.25 (Sec. 4.2). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC speech video (LRS2, LRW) | Voiced speech recorded for training | – | standard |
| M02 Training-only supervision | Character transcripts; LRW word labels for the visual front end | Text labels; word-level visual pre-training | – | standard |
| M03 Training and adaptation | wav2vec 2.0 and MoCo v2 front ends, then LRW, AO/VO and fusion stages | No self-supervised pre-training; of 99 prior AVSR studies (pattern match 99) | [[7]](#ref-7) 1.3% LRS2 AVSR WER, no LM | standard |
| M04 Use-time action | Voiced speech, clean or with babble or speech noise | Voiced speech at use time | – | standard |
| M05 Sensors | Raw 16 kHz audio; 112x112 mouth crop | Camera mouth region plus microphone | – | standard |
| M06 Processing and decoding | wav2vec 2.0, ResNet-50; TM-CTC back-ends; CTC/attention | CNN front end plus sequence model | – | standard |
| M07 Lexicon and LM | No external LM | LM in decoding varies | – | standard |
| M08 Output | Characters (40 classes) | Text output | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 test set; partition and size not named | Public benchmark split | – | standard |
| M12 Evaluation | One WER per condition; babble at 0 and 5 dB | One WER per condition, no run spread; of 13 prior LRS2 AVSR studies (pattern match 11) | [[7]](#ref-7) 1.3%; seeds reported | standard |
| M13 Device and cost | Four A100 GPUs, one week | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- The abstract's 30% relative gain "even without an external language model", from front ends that "cooperate well", comes from audio: audio-visual 2.6% against audio-only 2.7% clean, 3.7% relative (Table 3) (inference). At 0 dB babble vision cuts WER by 24.6% relative (32.5% to 24.5%), against 42.2% for [[6]](#ref-6) (58.0% to 33.5%, Table 8) (inference). Fusion trains on cached back-end outputs (Sec. 3.6).
- "Self-supervised learning is actually functioning" (Sec. 4.4) rests on MoCo v2 against fresh weights; ImageNet initialisation without self-supervision is untested (Tables 5, 7).
- The low-resource claim (Sec. 4.4) holds for audio only: 28 labelled hours raise audio-only WER from 2.7% to 3.4% but visual-only from 43.2% to 68.9% (Table 9), with 157 LRW hours still used. The authors concede the visual gap (Sec. 4.4).
- "The overall training time has been decreased" (Sec. 1) is not measured (Sec. 4.2 gives four A100 GPUs for one week).

## What the field needs next

- M03: unimodal transfer against joint audio-visual pre-training at matched unlabelled hours, on LRS2 and LRS3, over several seeds.
- M03: MoCo v2 against supervised ImageNet and video self-supervised initialisation of the visual front end.
- M12: AVSR minus audio-only WER across SNRs with spread, and noisy comparisons under one noise recipe.

## Questions for the authors

- How many training runs underlie each cell of Tables 3 and 5-9?
- Which LRS2 test partition and utterance count are used, and how was the checkpoint chosen?
- What is the AVSR result when front ends and back-ends are fine-tuned through fusion?
- Why were LiRA and other self-supervised lip-reading results left out of Table 3?

## Appendix: literature search

- Dating: target first public 2022-03 (arXiv:2203.07996); prior before 2021-09, [concurrent] 2021-09 to 2022-09, [later] after 2022-09; month from the arXiv id or venue, else year (2021-2022 year-only: date unresolved).
- Population: one shared population of lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting removed by title or on reading; versions merged; target excluded: 605 unique studies (239 prior, 29 [concurrent], 309 [later], 28 date unresolved); AVSR subset 256 (99 prior, 12 [concurrent], 139 [later], 6 date unresolved).
- M03, avsr-self-supervised-and-noise-augmented-training (published table, appended). Inclusion rule: AVSR decoders of the shared population, and for visual front ends the whole population, classified by whether the full text names self-supervised pre-training (self-supervised, wav2vec, HuBERT, MoCo, SimCLR, BYOL), image-style contrastive pre-training or ImageNet; prior and [concurrent] hits read as snippets and classified as used or mentioned; joint audio-visual self-supervision kept apart from transfer of unimodal front ends. Ledger counts: 1,526 unique studies slot-filled for M03; 349 unique AVSR studies pattern match in the published table. Prior AVSR (99): self-supervised 2 hits, both citations, so 0 used; ImageNet 5 hits, 0 initialise the lip stream; MoCo/SimCLR/BYOL 0. [Concurrent] AVSR (12): self-supervised 4 hits, 2 joint audio-visual designs used (arxiv-2201.01763, arxiv-2202.07428), unimodal front-end transfer 0. Whole population, prior (239): self-supervised 6 hits, 2 visual-speech pre-training designs used ([[4]](#ref-4), [[8]](#ref-8)); MoCo/SimCLR/BYOL 1 hit, a video-frame MoCo baseline; [concurrent] (29): 8 used, all audio-visual or cross-modal objectives including [[2]](#ref-2). Named by citation: [[9]](#ref-9). Read in full: [[4]](#ref-4), [[8]](#ref-8), [[2]](#ref-2) (deciding works); [[7]](#ref-7), [[5]](#ref-5) (state of the art). Known-item recall 0.5.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the 256 AVSR decoders of the shared population, classified by additive noise at stated SNRs, babble, LRS2 evaluation and run-to-run variability (seeds, repeated runs, standard deviation, intervals, significance tests); LRS2 variability hits read and kept only for spread over the study's own runs. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior AVSR (99): additive noise at stated SNRs 61, babble 38, run variability 21 (pattern match, upper bound); LRS2 13, run-variability hits 5, spread reported on reading 2 ([[10]](#ref-10); arxiv-2012.07467), so 11 of 13 without spread. [Concurrent] (12): LRS2 6, run variability 0. Read: [[6]](#ref-6), [[10]](#ref-10) (prior); [[7]](#ref-7) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition.bib](leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Target. [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Concurrent; joint audio-visual self-supervised pre-training (M03). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; the target's main LRS2 comparator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
4. <a id="ref-4"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). Prior; self-supervised visual pre-training for LRS2 lip reading; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Later; LRS2 at 223 labelled hours (Table 6). [later] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; TM-CTC lineage and 0 dB babble protocol. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
7. <a id="ref-7"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; LRS2 state of the art (Table 8). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
8. <a id="ref-8"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; self-supervised audio-visual video pre-training evaluated on LRS2 and LRW lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
9. <a id="ref-9"></a>Shukla, A., Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Visually Guided Self Supervised Learning of Speech Representations.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6299-6303. doi:[10.1109/ICASSP40776.2020.9053415](https://doi.org/10.1109/ICASSP40776.2020.9053415). arXiv:[2001.04316](https://arxiv.org/abs/2001.04316). Prior; named by citation (reference of the target).
10. <a id="ref-10"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior; repeated runs with 95% intervals on LRS2 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
