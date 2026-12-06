# Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition

Xichen Pan, Peiyu Chen, Yichen Gong, Helong Zhou, Xinbing Wang, Zhouhan Lin. ACL 2022 (long papers). [doi:10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308) [arXiv:2203.07996](https://arxiv.org/abs/2203.07996)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC speech video (LRS2, LRW) | Voiced speech recorded for training |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Character transcripts; LRW word labels for the visual front end | Text labels; word-level visual pre-training |  | ● Standard (Unchanged; LRW word classification follows earlier LRS2 systems.) |
| M03 Train / calibrate | wav2vec 2.0 and MoCo v2 front ends, then LRW, AO/VO and fusion stages | No self-supervised pre-training: 0 of 99 prior AVSR studies use it; read | 99 of 99 | ● Standard (Unimodal front-end transfer absent from 99 prior and 12 concurrent AVSR studies; one LRS2 test set, no spread reported, so not ahead.) |
| M04 Use-time act | Voiced speech, clean or with babble or speech noise | Voiced speech at use time |  | ● Standard (Unchanged.) |
| M05 Sensing | Raw 16 kHz audio; 112x112 mouth crop | Camera mouth region plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | wav2vec 2.0, ResNet-50; TM-CTC back-ends; CTC/attention | CNN front end plus sequence model |  | ● Standard (Unchanged; back-end and fusion follow TM-CTC, decoder follows hybrid CTC/attention.) |
| M07 Runtime aids | No external LM | LM in decoding varies |  | ● Standard (Unchanged; comparators in Table 3 use external LMs.) |
| M08 Output | Characters (40 classes) | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS2 test set; partition and size not named | Public benchmark split |  | ● Standard (Unchanged; test partition implied by the benchmark.) |
| M12 Evaluation | One WER per condition; babble at 0 and 5 dB | One WER per condition, no WER spread; of 13 prior LRS2 AVSR studies | 12 of 13 | ● Standard (Matches the field; WER spread over runs was reported by 1 of 13 prior LRS2 AVSR studies.) |
| M13 Hardware & limits | Four A100 GPUs, one week | Offline GPU training |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training (M03): audio and visual front ends pre-trained separately by self-supervision (wav2vec 2.0, MoCo v2) are transferred into LRS2 AVSR. None of the 99 prior AVSR studies pre-trains self-supervised and the [concurrent] designs pre-train jointly on audio-visual data [[2]](#ref-2) (Appendix), so the transfer was new, but it rests on one test set with no spread reported: standard. The AVSR result is an audio result: 2.6% WER against 2.7% audio-only (Table 3), so the 1.1-point gain over [[3]](#ref-3) comes from the audio pipeline (wav2vec 2.0 plus hybrid CTC/attention, Table 6), not from fusion. The visual side lacks a supervised ImageNet control (Tables 5, 7) and collapses at 28 labelled hours (Table 9); the paper misses self-supervised lip-reading priors [[4]](#ref-4), [[5]](#ref-5). M12 is standard: one WER per condition, like 12 of 13 prior LRS2 AVSR studies (Appendix). Today self- and semi-supervised training reaches 1.9% AVSR and 16.0% visual-only WER from 223 labelled hours without an LM [[6]](#ref-6) [later].

## Against the field, component by component

### M03 Training: transfer of unimodal self-supervised front ends

**Usual approach:** Before 2021-09, 0 of 99 prior AVSR studies (0 of the 13 on LRS2) used self-supervised pre-training (the 2 pattern hits are citations, Appendix); the visual front end was bootstrapped by word classification on LRW or MV-LRS and, in [[7]](#ref-7), a curriculum. The paper swaps the initialisation for two unimodal checkpoints and keeps the LRW stage (Sec. 4.1).

**State of the art:** In 2026 USR 2.0 reaches 1.3% audio-visual and 12.6% visual-only LRS2 WER without an external LM, from 656 labelled and 2,649 unlabelled hours [[8]](#ref-8) [later]. USR gives 1.9% and 16.0% from 223 labelled hours, against the target's 224 h of LRS2 plus 157 h of LRW and 2.6% and 43.2%: 27% and 63% lower WER from 34 times fewer, but in-domain audio-visual, unlabelled hours [[6]](#ref-6) [later] (inference).

Self-supervised visual pre-training for LRS2 predates the paper: LiRA reached 38.8% with a Transformer LM (39.1% for its supervised baseline) [[4]](#ref-4), and audio-visual contrastive video pre-training 45.0% without an LM, with a video-frame MoCo baseline at 71.5% [[5]](#ref-5). The paper cites neither and names [[9]](#ref-9) (Sec. 1). Its claim (Sec. 1, Appendix), "To our best knowledge, this is the first work that successfully applies unimodal pre-trained models in the multimodal setting of AVSR", holds in that form: 0 of 99 prior and 0 of 12 [concurrent] AVSR studies transfer separate audio and image front ends (Appendix). The authors concede the visual gain is smaller and lacks temporal pre-training (Sec. 4.5). Standard.

### M12 Evaluation: comparability, noise and spread

**Usual approach:** 12 of 13 prior LRS2 AVSR studies report one WER per condition (pattern match, read, Appendix); [[10]](#ref-10) repeated each experiment five times with 95% intervals. The paper follows the majority.

**State of the art:** In 2026 the best LRS2 audio-visual WER is 1.3% without an external LM and without spread; its authors give mean and SD over three seeds only for LRS3 low-resource models [[8]](#ref-8) [later].

Table 3 sets a no-LM system against LM-decoded rows, as the authors flag (Sec. 4.3); target and main comparator both use about 380 labelled hours (LRS2 plus LRW) [[8]](#ref-8), and the target adds 60,000 unlabelled audio hours [[6]](#ref-6). The 0 dB comparison favours [[7]](#ref-7), fine-tuned with 0 dB babble always added; the target trained at 5 dB with probability 0.25 (Sec. 4.2). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC speech video (LRS2, LRW) | Voiced speech recorded for training | – | standard |
| M02 Training-only supervision | Character transcripts; LRW word labels for the visual front end | Text labels; word-level visual pre-training | – | standard |
| M03 Training and adaptation | wav2vec 2.0 and MoCo v2 front ends, then LRW, AO/VO and fusion stages | No self-supervised pre-training: 0 of 99 prior AVSR studies use it; read (pattern match 99) | [[8]](#ref-8) 1.3% LRS2 AVSR WER, no LM | standard |
| M04 Use-time action | Voiced speech, clean or with babble or speech noise | Voiced speech at use time | – | standard |
| M05 Sensors | Raw 16 kHz audio; 112x112 mouth crop | Camera mouth region plus microphone | – | standard |
| M06 Processing and decoding | wav2vec 2.0, ResNet-50; TM-CTC back-ends; CTC/attention | CNN front end plus sequence model | – | standard |
| M07 Lexicon and LM | No external LM | LM in decoding varies | – | standard |
| M08 Output | Characters (40 classes) | Text output | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS2 test set; partition and size not named | Public benchmark split | – | standard |
| M12 Evaluation | One WER per condition; babble at 0 and 5 dB | One WER per condition, no WER spread; of 13 prior LRS2 AVSR studies (pattern match 12) | [[8]](#ref-8) 1.3%, no spread (seeds only for LRS3 low-resource models) | standard |
| M13 Device and cost | Four A100 GPUs, one week | Offline GPU training | – | standard |

## Where the claims outrun the evidence

- The abstract's 30% gain "even without an external language model", from front ends that "cooperate well", comes from audio: audio-visual 2.6% against audio-only 2.7%, 3.7% relative (Table 3) (inference). At 0 dB babble vision cuts WER by 24.6% (32.5% to 24.5%), against 38.1% (TM-seq2seq, 58.0% to 35.9%) or 48.2% (TM-CTC, 64.7% to 33.5%) in [[7]](#ref-7) (inference); the target's Table 8 pairs TM-seq2seq audio-only with TM-CTC audio-visual. Fusion trains on cached back-end outputs (Sec. 3.6).
- "self-supervised learning is actually functioning" (Sec. 4.4) rests on MoCo v2 against random weights; supervised ImageNet initialisation had already helped word-level lip reading [[11]](#ref-11) and is not tested (Tables 5, 7).
- The low-resource claim (Sec. 4.4) holds for audio only: 28 labelled hours raise audio-only WER from 2.7% to 3.4% but visual-only from 43.2% to 68.9% (Table 9), as the authors concede (Sec. 4.4).
- "the overall training time has been decreased" (Sec. 1; repeated without figures in Sec. 4.4) is not measured.

## What the field needs next

- M03: unimodal transfer against joint audio-visual pre-training at matched unlabelled hours, on LRS2 and LRS3, over several seeds.
- M03: MoCo v2 against supervised ImageNet and video self-supervised initialisation of the visual front end.
- M12: AVSR minus audio-only WER across SNRs with spread, and noisy comparisons under one noise recipe.

## Questions for the authors

- How many training runs underlie each cell of Tables 3 and 5-9?
- Which LRS2 test partition is used, and how was the checkpoint chosen?
- Was the LRW stage kept for the 28-hour models?
- Why were LiRA and other self-supervised lip-reading results left out of Table 3?

## Appendix: literature search

- Dating: target first public 2022-03 (arXiv:2203.07996); prior before 2021-09, [concurrent] 2021-09 to 2022-09, [later] after 2022-09; month from the arXiv id or venue, else year (2021-2022 year-only: date unresolved).
- Population: one shared population of lip-reading, VSR and AVSR decoders named in title or ledger, with surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis and keyword spotting removed by title or on reading; versions merged; target excluded: 605 unique studies (239 prior, 29 [concurrent], 309 [later], 28 date unresolved); AVSR subset 256 (99 prior, 12 [concurrent], 139 [later], 6 date unresolved).
- M03, avsr-self-supervised-and-noise-augmented-training (published table, appended). Inclusion rule: AVSR decoders of the shared population, and for visual front ends the whole population, classified by whether the full text names self-supervised pre-training (self-supervised, wav2vec, HuBERT, MoCo, SimCLR, BYOL), image-style contrastive pre-training or ImageNet; prior and [concurrent] hits read in the matching passage and classified as used or mentioned; joint audio-visual self-supervision kept apart from transfer of unimodal front ends. Ledger counts: 1,526 unique studies slot-filled for M03; 349 unique AVSR studies pattern match in the published table. Prior AVSR (99, 13 on LRS2): self-supervised 2 hits, both citations, so 0 used; ImageNet 5 hits, 0 initialise the lip stream; MoCo/SimCLR/BYOL 0. [Concurrent] AVSR (12): self-supervised 4 hits, 2 joint audio-visual designs used ([[12]](#ref-12); [[13]](#ref-13)), unimodal front-end transfer 0. Whole population, prior (239): self-supervised 6 hits, 2 visual-speech pre-training designs used ([[4]](#ref-4), [[5]](#ref-5)); MoCo/SimCLR/BYOL 1 hit, a video-frame MoCo baseline; ImageNet 27 hits, 5 initialise the visual front end from supervised ImageNet weights on reading (including [[11]](#ref-11)); [concurrent] (29): 8 used, all audio-visual or cross-modal objectives including [[2]](#ref-2). Named by citation: [[9]](#ref-9). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[11]](#ref-11) (prior); [[2]](#ref-2) ([concurrent] comparator); [[8]](#ref-8), [[6]](#ref-6) (state of the art). Known-item recall 0.5.
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the 256 AVSR decoders of the shared population, classified by additive noise at stated SNRs, babble, LRS2 evaluation and run-to-run variability (seeds, repeated runs, standard deviation, intervals, significance tests); LRS2 variability hits read and kept only for spread over the study's own runs. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior AVSR (99): additive noise at stated SNRs 61, babble 38, run variability 21 (pattern match, upper bound); LRS2 13, run-variability hits 5; on reading 1 reports spread on WER (95% intervals, [[10]](#ref-10)) and 1 on character error rate in an auxiliary experiment [[14]](#ref-14), so 12 of 13 report one WER per condition. [Concurrent] (12): LRS2 6, run variability 0. Read: [[7]](#ref-7), [[10]](#ref-10), [[14]](#ref-14) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pan, X., Chen, P., Gong, Y., Zhou, H., Wang, X., Lin, Z. “Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition.” *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2022, 4491-4503. doi:[10.18653/v1/2022.acl-long.308](https://doi.org/10.18653/v1/2022.acl-long.308). arXiv:[2203.07996](https://arxiv.org/abs/2203.07996). Target. [wiki: doi-10.18653-v1-2022.acl-long.308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2022.acl-long.308/article.md) [wiki: arxiv-2203.07996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.07996/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Concurrent; joint audio-visual self-supervised pre-training (M03). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; the target's main LRS2 comparator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
4. <a id="ref-4"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). Prior; self-supervised visual pre-training for LRS2 lip reading; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md)
5. <a id="ref-5"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; self-supervised audio-visual video pre-training evaluated on LRS2 and LRW lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Later; LRS2 at 223 labelled hours (Table 6). [later] [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018, 44, 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; early access 2018, issue 2022 (vol. 44); TM-CTC lineage and 0 dB babble protocol. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
8. <a id="ref-8"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; LRS2 state of the art (Table 8). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
9. <a id="ref-9"></a>Shukla, A., Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Visually Guided Self Supervised Learning of Speech Representations.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6299-6303. doi:[10.1109/ICASSP40776.2020.9053415](https://doi.org/10.1109/ICASSP40776.2020.9053415). arXiv:[2001.04316](https://arxiv.org/abs/2001.04316). Prior; named by citation (reference of the target).
10. <a id="ref-10"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior; repeated runs with 95% intervals on LRS2 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/how-to-teach-dnns-to-pay-attention-to-the-visual-modality-in-speech-recognition) [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
11. <a id="ref-11"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; ImageNet-initialised 3-D lip-reading front end (M03). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
12. <a id="ref-12"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Concurrent; joint audio-visual self-supervised AVSR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
13. <a id="ref-13"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition.” *arXiv preprint*, 2022. arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). Concurrent; joint audio-visual self-supervised AVSR. [concurrent] [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)
14. <a id="ref-14"></a>Sterpu, G., Harte, N. “AV Taris: Online Audio-Visual Speech Recognition.” *arXiv preprint*, 2020. arXiv:[2012.07467](https://arxiv.org/abs/2012.07467). Prior; spread over five initialisations in an auxiliary experiment (M12). [wiki: arxiv-2012.07467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.07467/article.md)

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
- [`components/M03/avsr-self-supervised-and-noise-augmented-training.csv`](../../components/M03/avsr-self-supervised-and-noise-augmented-training.csv): M03 topic "avsr-self-supervised-and-noise-augmented-training", every candidate paper with its decision (1526 slot-filled, 349 pattern match, usual design in 141, 4 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors (M05) and a prototype head (M06) are standard; a shuffled split with one described participant and no spread reported is behind (M12).
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end (M06) are standard; 9.14x mel speedup is real, but evaluation (M12) drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). AV-HuBERT's masked audio-visual cluster pre-training (M03) was a large step past distillation, but its LRS3 gains lack repeated runs and later work beats it at matched budgets.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.
- [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../lipreading-architecture-based-on-multiple-convolutional-neural-networks/) (2022). Stacked 3D CNN, 3D DenseNet and fused head on GRID: standard, as D3D (2018) and branch fusion (2019) came first; no spread, dropout and capacity confounds leave the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
