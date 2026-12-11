# Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation

Jing-Xuan Zhang, Genshun Wan, Zhen-Hua Ling, Jia Pan, Jianqing Gao, Cong Liu. ICASSP 2023 (arXiv 2022). [doi:10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). [arXiv:2212.02782](https://arxiv.org/abs/2212.02782)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 video | Voiced speech |  | ● Standard (433 h of LRS3 for pre-training; 30 h or 433 h labelled.) |
| M02 Teacher signal | Clean audio plus video in teacher targets | Paired audio in training |  | ● Standard (A teacher without one modality raises clean audio-visual WER from 5.6% to 8.9-9.9% (Table 2).) |
| M03 Train / calibrate | Momentum-teacher latent regression in one audio-visual encoder; optional cluster loss | Contrastive (4 of 10 prior); cluster prediction 3; momentum teacher 0 | 4 of 8,995 | ▲ Ahead (First multimodal momentum teacher (0 of 10 prior); lip reading 45.1% against 47.1% (noise-matched AV-HuBERT, 30 h), one run per cell; 0.4-point gain at 433 h.) |
| M04 Use-time act | Voiced speech video | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Lip ROI or whole face; filterbanks | Mouth ROI plus microphone |  | ● Standard (Face input from the authors' earlier study [@zhang2022lipsufficient].) |
| M06 Decoding | 3D-CNN ResNet, 12-block Transformer, 6-layer decoder | CNN + Transformer |  | ● Standard (AV-HuBERT Base configuration.) |
| M07 Runtime aids | No language model stated | LM or none |  | ✕ Not reported (Decoding search and LM not stated.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test; MUSAN noise at five SNRs | Public split |  | ● Standard (Noise protocol of robust AV-HuBERT [@shi2022robust].) |
| M12 Evaluation | LRS3 test WER, one run per cell | No run spread |  | ● Standard (AV2vec-MLM's 0.0-0.2-point leads carry no spread.) |
| M13 Hardware & limits | 8 A100 GPUs, about 8 days per 400k updates | Offline GPUs |  | ● Standard (Cost ratio against AV-HuBERT estimated, not measured.) |

</details>

## Verdict

On LRS3 lip reading with a Base encoder, 433 h of unlabelled and 30 h of labelled video and lip-region input, AV2vec's 45.1% WER [[1]](#ref-1) was the best Base-size result when it appeared (AV-HuBERT Large reached 44.8% with the same data [[2]](#ref-2)), against 47.7% for the authors' own earlier AV-HuBERT run [[3]](#ref-3) and 51.8% as published [[2]](#ref-2); today USR reaches 36.0% with the same data, a narrower encoder and in-training pseudo-labels [[4]](#ref-4) [later]. The paper changes pre-training (M03), ahead by design: none of the 10 earlier audio-visual or visual-speech pre-training studies uses a momentum teacher (Appendix), and the single-modality objective is data2vec's [[5]](#ref-5), as the authors credit; its 2.0-point lead over a noise-matched AV-HuBERT at 30 h rests on one run per cell. The gain stays in low-label lip reading: 0.4 points at 433 h labelled, clean ASR worse (6.1% against 5.7% at 30 h), as the authors concede, and the [concurrent] AV-data2vec reached 45.2% with the same data and size [[6]](#ref-6). AV2vec-MLM, called best in the abstract, leads in noisy recognition but ties or trails AV2vec in lip reading, and its targets come from AV-HuBERT's 4th iteration. The claim that training time falls to "less than one-fifth" is an estimate (Sec. 4.2), not a measured run.

## Against the field, component by component

### M03 Training: momentum-teacher targets in one audio-visual encoder

**Usual approach:** Of 10 earlier audio-visual or visual-speech pre-training studies with a decoder (Appendix), 4 use contrastive objectives, among them [[7]](#ref-7); 3 predict offline k-means cluster targets refined over iterations, all of the AV-HuBERT line [[2]](#ref-2) [[8]](#ref-8) [[3]](#ref-3); 2 regress audio features and 1 distils from a frozen recogniser. None uses a momentum teacher (Appendix). AV2vec replaces offline clustering by online targets, averaged last-8-block outputs of a momentum (EMA) teacher that sees clean audio and full video, the data2vec recipe for single modalities [[5]](#ref-5) (Sec. 2).

**State of the art:** With the same data, USR (2024) reaches 36.0% lip-reading WER (512-wide Base, pseudo-labels) and BRAVEn (2024) 43.4% without pseudo-labels, as listed by USR [[4]](#ref-4) [later]; AV2vec is 9.1 points behind USR<!--calc-->.

Against the authors' noise-matched AV-HuBERT, lip-reading WER falls at 30 h labelled (47.1% to 45.1% with lip input, 42.5% to 39.4% with the face; 4.2% and 7.3% relative) and barely at 433 h (40.3% to 39.9%, 34.8% to 34.3%; 1.0% and 1.4%) (Table 1)<!--calc-->. The direction holds in all four lip-reading settings, but each cell is one run and the 433 h margins are under 0.6 points<!--calc-->. The multimodal teacher matters: a teacher that drops a modality raises clean audio-visual WER from 5.6% to 8.9% or 9.9% (Table 2, 30 h only). Clean ASR is worse at both label sizes (6.1% against 5.7%; 2.9% against 2.8%), and audio-visual recognition gains only at 0 dB and below, and not at all with lip input at 30 h (Table 1).

Three momentum-teacher designs appeared within ten weeks<!--calc-->: separate per-modality teachers in RAVEn, 47.0% [[9]](#ref-9), and an audio-only teacher in AV-data2vec, 45.2% [[6]](#ref-6), both [concurrent] at Base, 433 h unlabelled and 30 h labelled; VATLM reported 48.0% [[4]](#ref-4). Verdict: ahead by design. AV2vec is the first pre-training with a multimodal momentum teacher among the 10 earlier studies (Appendix), and the teacher ablation (Table 2) shows that teacher input matters; the lip-reading margin over the best earlier result (47.7%, no noise augmentation [[3]](#ref-3)) is not replicated beyond one run per cell.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 video | Voiced speech | – | standard |
| M02 Training-only supervision | Clean audio plus video in teacher targets | Paired audio in training | – | standard |
| M03 Training and adaptation | Momentum-teacher latent regression in one audio-visual encoder; optional cluster loss | Contrastive (4 of 10 prior); cluster prediction 3; momentum teacher 0 (4) | USR 36.0% (Base, 433 h unlabelled, 30 h labelled, pseudo-labels) [[4]](#ref-4) | ahead |
| M04 Use-time action | Voiced speech video | Voiced speech | – | standard |
| M05 Sensors | Lip ROI or whole face; filterbanks | Mouth ROI plus microphone | – | standard |
| M06 Processing and decoding | 3D-CNN ResNet, 12-block Transformer, 6-layer decoder | CNN + Transformer | – | standard |
| M07 Lexicon and LM | No language model stated | LM or none | – | not reported |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test; MUSAN noise at five SNRs | Public split | – | standard |
| M12 Evaluation | LRS3 test WER, one run per cell | No run spread | – | standard |
| M13 Device and cost | 8 A100 GPUs, about 8 days per 400k updates | Offline GPUs | – | standard |

## Where the claims outrun the evidence

- **"Best performance" for AV2vec-MLM (Abstract).** It leads AV-HuBERT in noisy audio-visual recognition (26.8% against 28.0% at -10 dB, 30 h; 23.4% against 25.0%, 433 h) and AV2vec in ASR (5.6% against 6.1%), but in lip reading it ties AV2vec at 30 h (39.4%) and trails it at 433 h (34.4% against 34.3%), and its clean leads over AV-HuBERT are 0.0 to 0.2 points, all without repeated runs (Table 1).
- **Training cost.** "Less than one-fifth" (Abstract) rests on one iteration (about 8 days on 8 A100 GPUs) extrapolated to five plus clustering; the authors' own 5-6 times gives one-fifth to one-sixth (Sec. 4.2), and the baseline reuses the released 4th-iteration checkpoint rather than a measured five-iteration run (Sec. 4.1). AV2vec-MLM uses AV-HuBERT's 4th-iteration targets (Sec. 4.1), so it has no cost advantage, as the authors concede (Sec. 3.4).
- **Face baseline.** The face-input AV-HuBERT keeps lip-derived cluster targets. The authors' earlier face-target run reached 39.9% and 33.8% [[3]](#ref-3), against AV2vec's 39.4% and 34.3%, so the 3.1-point face gain at 30 h shrinks to 0.5 and becomes a 0.5-point deficit at 433 h<!--calc-->, though that earlier run used one more iteration and no noise augmentation.

## What the field needs next

- M03: AV2vec, RAVEn and AV-data2vec under one preprocessing, decoder, noise schedule and labelled split, with several seeds, at 30 h and 433 h labelled.
- M03 with M13: measured wall-clock time to a fixed WER for AV2vec, AV-HuBERT from MFCC features, and AV2vec-MLM with AV2vec-derived targets.
- M05: face input compared against face-derived cluster targets, not lip-derived ones.

## Questions for the authors

- Which unlabelled data trained the released 4th-iteration AV-HuBERT checkpoint used for the baseline and the MLM targets?
- How many fine-tuning runs and seeds stand behind each Table 1 cell, and what is their spread?
- Why does the face-input baseline use lip-derived targets rather than the face-target model of your earlier study?

## Appendix: literature search

- M03, self-supervised-pretraining. Inclusion rule: self-supervised or teacher-generated pre-training on unlabelled non-audio-only input before supervised fine-tuning for speech or text decoding; audio-only self-supervised ASR and checkpoint reuse without a new objective excluded; versions merged; the target's cited works enter the population. Prior means first public before 2022-06, [concurrent] 2022-06 to 2023-06. Counts: 1,526 unique studies slot-filled for M03; 123 unique studies by keyword matches in the main text; 15 further entries with momentum-teacher wording anywhere in the paper (recall sample of 15), none first public before 2022-06. Population: 153 unique candidates plus 3 studies outside the matches (the target group's face study, cited as its reference 30; [[7]](#ref-7); [[10]](#ref-10)), each with an include, exclude or version-merge decision. 10 prior studies in scope: contrastive 4 ([[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[7]](#ref-7)); audio-feature regression 2 ([[14]](#ref-14), [[15]](#ref-15)); frozen-recogniser distillation 1 ([[10]](#ref-10)); masked cluster prediction 3 ([[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3), the last by the target group); momentum teacher 0. [concurrent] in scope: 6, of which 3 use a momentum teacher ([[9]](#ref-9), [[6]](#ref-6), one cross-lingual visual-speech study). Cited by the target and excluded: audio-video synchronisation and clustering for action recognition (AVTS, XDC), and single-modality momentum-teacher methods (BYOL, DINO, mean teacher, momentum pseudo-labelling for ASR, data2vec [[5]](#ref-5)). Read at the matching passage: [[2]](#ref-2), [[8]](#ref-8), [[7]](#ref-7), [[3]](#ref-3), [[14]](#ref-14), [[10]](#ref-10), [[11]](#ref-11) (prior); [[9]](#ref-9), [[6]](#ref-6) ([concurrent]); state of the art [[4]](#ref-4). The topic table also holds an intracranial study [[16]](#ref-16) [later], outside this population. Known-item recall: 0.75 (3 of 4 audio-visual pre-training studies cited by the target; the face study is outside the matches and was added); 1.0 for the topic table's own known items.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). Target. arXiv v1 posted 2022-12-06. [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
2. <a id="ref-2"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
3. <a id="ref-3"></a>Zhang, J., Wan, G., Pan, J. “Is Lip Region-of-Interest Sufficient for Lipreading?.” *International Conference on Multimodal Interaction (ICMI)*, 2022, 368-372. doi:[10.1145/3536221.3556571](https://doi.org/10.1145/3536221.3556571). arXiv:[2205.14295](https://arxiv.org/abs/2205.14295). Prior, same group. [wiki: arxiv-2205.14295](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.14295/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Later; state of the art. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
5. <a id="ref-5"></a>Baevski, A., Hsu, W., Xu, Q., Babu, A., Gu, J., Auli, M. “data2vec: A General Framework for Self-supervised Learning in Speech, Vision and Language.” *International Conference on Machine Learning (ICML), PMLR 162*, 2022, 1298-1312. arXiv:[2202.03555](https://arxiv.org/abs/2202.03555). Prior; single-modality momentum-teacher objective credited by the target (Sec. 2).
6. <a id="ref-6"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ) [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
7. <a id="ref-7"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-Visual Representations for Audio-Visual Speech Recognition.” *IEEE International Conference on Image Processing (ICIP)*, 2022, 1346-1350. doi:[10.1109/ICIP46576.2022.9897235](https://doi.org/10.1109/ICIP46576.2022.9897235). arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). Prior. [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)
8. <a id="ref-8"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2118-2122. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
9. <a id="ref-9"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
11. <a id="ref-11"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-Modal Embeddings for Audio-Visual Synchronisation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 3965-3969. doi:[10.1109/ICASSP.2019.8682524](https://doi.org/10.1109/ICASSP.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
12. <a id="ref-12"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
13. <a id="ref-13"></a>Wang, J., Gu, N., Yu, M., Li, X., Fang, Q., Liu, L. “An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech.” *Interspeech 2021*, 2021, 626-630. doi:[10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440). arXiv:[2106.14016](https://arxiv.org/abs/2106.14016). [wiki: arxiv-2106.14016](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.14016/article.md)
14. <a id="ref-14"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech 2021*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md) [wiki: isca-ma21c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c_interspeech/article.md)
15. <a id="ref-15"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
16. <a id="ref-16"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024, 37, 79996-80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). [later] [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)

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
- [`components/M03/self-supervised-pretraining.csv`](../../components/M03/self-supervised-pretraining.csv): M03 topic "self-supervised-pretraining", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
