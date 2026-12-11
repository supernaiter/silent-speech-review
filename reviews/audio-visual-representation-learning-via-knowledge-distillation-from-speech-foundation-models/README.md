# Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models

Jing-Xuan Zhang, Genshun Wan, Jianqing Gao, Zhen-Hua Ling. Pattern Recognition 162, 111432 (2025). DOI: [10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). [arXiv:2502.05766](https://arxiv.org/abs/2502.05766)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 and VoxCeleb2-English video | Voiced talking-face video |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Frozen WavLM and supervised iFLYTEK-speech teachers, one audio-visual student | Targets from the same audio-visual corpus | 13 of 20 | ▲ Ahead (Ahead by result against outside-data comparators at 433 h / 30 h (33.3% with WavLM alone against Lip2Vec 55.4%); repeats at 433 h unlabelled only.) |
| M03 Train / calibrate | Regression plus soft-label KL on all frames | No single usual design (units 8, regression 9, contrastive 3 of 20) |  | ● Standard (Soft over hard labels 40.2% to 38.1%; other changes 0.1 to 0.5 points.) |
| M04 Use-time act | Voiced speech; video, audio or both at test | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Whole-face video; Mel filterbanks | Mouth crop plus microphone |  | ● Standard (Whole faces, worth 2.8 to 3.8 points (Table 5) against mouth-crop baselines.) |
| M06 Decoding | ResNet-18 3D-CNN front end, concatenation, Transformer | AV-HuBERT-style encoder |  | ● Standard (Unchanged.) |
| M07 Runtime aids | Not stated | Beam search, often no external LM |  | ✕ Not reported (Beam width and language model not stated.) |
| M08 Output | Subword text, 1,000 units | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test; held-out validation split; constructed noisy test sets | LRS3 public test split |  | ● Standard (Settings chosen on a held-out validation split.) |
| M12 Evaluation | One WER per cell, no spread | One WER per system |  | ● Standard (Typical of the field.) |
| M13 Hardware & limits | 8 A100 GPUs, 5.3 to 10.3 days | GPU-days reported for pre-training |  | ● Standard (Teacher training not counted in the cost comparison.) |

</details>

## Verdict

At publication this was the best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels: 33.2% WER at Large with both teachers and 33.3% with label-free WavLM alone, against 40.5% for AV-data2vec [[1]](#ref-1), [[2]](#ref-2); no later work reports this setting, and with 1,759 h of unlabelled video its 30.2% was already behind RAVEn with self-training (24.8%, 2022) [[3]](#ref-3) and is now behind USR 2.0 (23.7%) [[4]](#ref-4) [later]. The teachers carry the gain (training-only supervision, ahead): Lip2Vec, which also uses an outside speech model, scores 55.4% there [[5]](#ref-5). The design is not new: 3 of 20 earlier self-supervised lip-reading encoders regress a frozen speech model (Appendix); the loss changes are standard. The strongest confound is data: the teachers bring 94,000 h of audio and over 200,000 h of proprietary speech for a supervised recognizer, and the student sees whole faces while AV-data2vec and Lip2Vec see mouth crops, worth 2.8 to 3.8 points in the paper's Base ablation (Table 5)<!--calc-->. The lead shrinks to 0.6 points at 1,759 h with 30 h of labels and is gone at 1,759 h with 433 h (26.2% against Lip2Vec's 26.0%), which suggests outside audio substitutes for audio-visual data rather than adding to it<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: frozen speech foundation model teachers

**Usual approach:** 13 of 20 earlier self-supervised lip-reading encoders (Appendix) build targets from the same audio-visual corpus, by iterated cluster units as in AV-HuBERT [[6]](#ref-6) or a momentum teacher as in the authors' AV2vec [[7]](#ref-7) and BRAVEn [[8]](#ref-8). 3 of 20 regress a frozen speech model trained elsewhere, PASE+ in LiRA [[9]](#ref-9), wav2vec 2.0 in Lip2Vec, a Conformer ASR encoder in LiteVSR [[10]](#ref-10), all with a visual-only student. The paper distils frozen WavLM and the supervised iFLYTEK-speech into one audio-visual student.

**State of the art:** USR 2.0 (2026), 23.7% VSR WER at Large, 1,759 h unlabelled, 30 h labelled, with pseudo-labels from its own model [[4]](#ref-4) [later], 6.5 points below the paper<!--calc-->; USR [concurrent] reports 26.9% there [[11]](#ref-11).

Ahead by result, on the comparisons matched in outside data: at 433 h unlabelled and 30 h labelled, Lip2Vec (frozen wav2vec 2.0, an ASR model) scores 55.4% at Large against 33.3% here, and VATLM (3,846 h extra audio) 48.0% at Base against 37.2%. The 7.2-point gap to AV-data2vec is not data-matched<!--calc-->. The lead repeats at 433 h unlabelled (Base and Large with 30 h; Large with 433 h, 31.5% against 37.4%), not at Base with 433 h labels (34.3% against AV2vec's 34.4%) or at 1,759 h. The joint audio-visual student has a precedent: AVFusion-Whisper trained an audio-visual module on clean-audio targets from frozen Whisper [[12]](#ref-12), for audio-visual recognition only. Multi-teacher distillation is earlier [[13]](#ref-13), [[14]](#ref-14), though none of the 20 encoders pre-trains on several (Appendix); here it is mixed (Table 3): at Large, 33.3% to 33.2% with 30 h labels, 31.2% to 31.5% with 433 h.

### M03 Training: distillation objective and its use in fine-tuning

**Usual approach:** no single design among the 20 encoders: 8 predict discrete units on masked frames, 9 regress teacher or audio features, 3 are contrastive (Appendix). The paper adds a KL loss to soft assignments over 2,000 k-means centroids of teacher features, on all frames, and keeps it in fine-tuning on 433 h.

**State of the art:** USR 2.0 (2026), as above [[4]](#ref-4) [later].

Standard. Frame-level KL to a frozen ASR teacher's soft outputs on unlabelled video goes back to Afouras et al. [[15]](#ref-15); the step here is soft centroid assignments inside a pre-training stage. Soft over hard labels is the one clear gain (40.2% to 38.1%, Base, 30 h; Table 4); regression alone gives 38.5% against 38.0%, fine-tuning distillation 34.8% to 34.7%, one run each.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 and VoxCeleb2-English video | Voiced talking-face video | – | standard |
| M02 Training-only supervision | Frozen WavLM and supervised iFLYTEK-speech teachers, one audio-visual student | Targets from the same audio-visual corpus (13) | [[4]](#ref-4) 23.7% (Large, 1,759 h, 30 h) | ahead |
| M03 Training and adaptation | Regression plus soft-label KL on all frames | No single usual design (units 8, regression 9, contrastive 3 of 20) | [[4]](#ref-4) 23.7% (Large, 1,759 h, 30 h) | standard |
| M04 Use-time action | Voiced speech; video, audio or both at test | Voiced speech | – | standard |
| M05 Sensors | Whole-face video; Mel filterbanks | Mouth crop plus microphone | – | standard |
| M06 Processing and decoding | ResNet-18 3D-CNN front end, concatenation, Transformer | AV-HuBERT-style encoder | – | standard |
| M07 Lexicon and LM | Not stated | Beam search, often no external LM | – | not reported |
| M08 Output | Subword text, 1,000 units | Subword text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRS3 test; held-out validation split; constructed noisy test sets | LRS3 public test split | – | standard |
| M12 Evaluation | One WER per cell, no spread | One WER per system | – | standard |
| M13 Device and cost | 8 A100 GPUs, 5.3 to 10.3 days | GPU-days reported for pre-training | – | standard |

## Where the claims outrun the evidence

- The student is tabled as a "Self-supervised model" (Tables 1, 2), yet iFLYTEK-speech is a supervised recognizer (Sec. 4.1). Only the WavLM rows of Table 3 avoid it; at Base it lowers ASR WER (3.8% with WavLM, 3.1% with iFLYTEK-speech, 30 h).
- Input region is not matched: whole faces beat mouth crops by 2.8 and 3.8 points (Table 5, Base, iFLYTEK-speech teacher), while AV-data2vec crops the mouth [[2]](#ref-2)<!--calc-->. With mouth crops the Base student scores 40.8%, still 4.4 points ahead of AV-data2vec's 45.2%, about half the tabled lead<!--calc-->.
- Table 1 lists RAVEn at Large, 1,759 h, 30 h as 33.1%; RAVEn reports 32.5%, and 24.8% with self-training [[3]](#ref-3), a row the comparison leaves out.
- The 0.6-point lead at 1,759 h, 30 h is within the seed spread USR 2.0 reports at 30 h (standard deviations 0.5 and 0.7, three seeds) [[4]](#ref-4); u-HuBERT's fine-tuning standard deviations at 433 h are 0.12 and 0.29 [[16]](#ref-16)<!--calc-->.
- The ensemble claim (Sec. 4.3.1) fails at Large with 433 h labels. The authors concede the gap to supervised models (12.8%, Table 2) and the failure under speech noise at -10 dB (Sec. 5).

## What the field needs next

- M02: teachers matched in audio hours, with and without transcripts.
- M05: baselines and the proposed model on one input crop.
- M03: speech-model distillation combined with self-training at 1,759 h.

## Questions for the authors

- What does the WavLM-only student reach with 1,759 h of unlabelled video?
- What trained iFLYTEK-speech, and does it include TED or VoxCeleb2 audio?

## Appendix: literature search

Target first public 2025-02 (arXiv:2502.05766v1, 9 February 2025; Pattern Recognition, 2025). Prior: before 2024-08-09; [concurrent]: 2024-08-09 to 2025-08-09; [later]: after. One population serves both topics.

- M03, topic audio-visual-self-supervised-pretraining-for-lip-reading. Inclusion rule: lip-reading systems whose visual encoder is pre-trained with a self-supervised objective on unlabelled video or audio-visual data (no transcripts) and evaluated on visual-only recognition; AVSR-only evaluation, label-supervised training, auxiliary losses during supervised training and checkpoint reuse without a new objective excluded; every work the target cites decided; versions merged by title. Counts: slot-filled 1,526 unique studies; keyword matches 123 unique studies (main text); every candidate of the topic table decided. Included, re-dated: 19 prior with a record plus BRAVEn [[8]](#ref-8) (prior, not cited by the target, values as listed by USR), 20 in all; 2 [concurrent]. Prior design labels per study: masked prediction of audio-derived discrete units 8, regression to teacher or audio features 9, contrastive 3 [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19), pixel reconstruction 0; loss on all frames with soft cluster assignments 0. Read: [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[16]](#ref-16), [[3]](#ref-3), [[11]](#ref-11), [[4]](#ref-4) (state of the art). Known-item recall for this review 1.0 (11 of 11 cited encoders with a record); the topic table's earlier seed set 0.8.
- M02, topic frozen-speech-model-teachers-for-lip-reading-pretraining. Inclusion rule: the same population, classified by the source of the pre-training targets, by student input and by teacher count; AVSR-only systems and label-supervised distillation excluded and named when they share the teacher design. Counts: slot-filled 31 unique studies; keyword matches 123 unique studies (shared population). Prior design labels: targets built from the same audio-visual corpus 13 of 20 (iterated cluster units 8, momentum teacher 5); frozen speech model trained elsewhere 3 [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), audio-visual student 0; raw acoustic features 1; contrastive 3; several teachers in pre-training 0. Outside the population: [[12]](#ref-12) (AVSR only), [[15]](#ref-15) (frozen ASR teacher on unlabelled video, frame-level KL and CTC, no separate pre-training stage), [[13]](#ref-13) (audio student). Two teachers in a supervised baseline of a study inside the population: [[14]](#ref-14). Whole-collection keyword recall over lip-reading main texts naming a speech model near "teacher" or "distil": 38 records, all read at the matching passage, 0 earlier same-design studies. Read: [[9]](#ref-9), [[5]](#ref-5), [[10]](#ref-10), [[12]](#ref-12), [[14]](#ref-14), [[4]](#ref-4) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, J., Wan, G., Gao, J., Ling, Z. “Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models.” *Pattern Recognition*, 2025, 162, 111432. doi:[10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). arXiv:[2502.05766](https://arxiv.org/abs/2502.05766). Target. [wiki: arxiv-2502.05766](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05766/article.md)
2. <a id="ref-2"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ) [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13790-13801. arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
8. <a id="ref-8"></a>Haliassos, A., Zinonos, A., Mira, R., Petridis, S., Pantic, M. “BRAVEn: Improving Self-Supervised Pre-training for Visual and Auditory Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10448473](https://doi.org/10.1109/ICASSP48485.2024.10448473). arXiv:[2404.02098](https://arxiv.org/abs/2404.02098). Prior; not cited by the target; values as listed by USR.
9. <a id="ref-9"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md) [wiki: isca-ma21c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c_interspeech/article.md)
10. <a id="ref-10"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. doi:[10.52202/079017-4432](https://doi.org/10.52202/079017-4432). arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
12. <a id="ref-12"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)
13. <a id="ref-13"></a>Huang, K., Feng, T., Fu, Y., Hsu, T., Yen, P., Tseng, W., et al. “Ensemble Knowledge Distillation of Self-Supervised Speech Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096445](https://doi.org/10.1109/ICASSP49357.2023.10096445). arXiv:[2302.12757](https://arxiv.org/abs/2302.12757). Prior; audio-only student; reference 19 of the target.
14. <a id="ref-14"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md) [wiki: cvf-kim23-lowresource-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim23-lowresource-lipread/article.md) [wiki: cvf23-kim_lowres](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-kim_lowres/article.md)
15. <a id="ref-15"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
16. <a id="ref-16"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
17. <a id="ref-17"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-modal Embeddings for Audio-visual Synchronisation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/icassp.2019.8682524](https://doi.org/10.1109/icassp.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
18. <a id="ref-18"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
19. <a id="ref-19"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-Visual Representations for Audio-Visual Speech Recognition.” *arXiv*, 2022. arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)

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
- [`components/M02/frozen-speech-model-teachers-for-lip-reading-pretraining.csv`](../../components/M02/frozen-speech-model-teachers-for-lip-reading-pretraining.csv): M02 topic "frozen-speech-model-teachers-for-lip-reading-pretraining", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/audio-visual-self-supervised-pretraining-for-lip-reading.csv`](../../components/M03/audio-visual-self-supervised-pretraining-for-lip-reading.csv): M03 topic "audio-visual-self-supervised-pretraining-for-lip-reading", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 15, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.
- [Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions](../evaluation-of-end-to-end-continuous-spanish-lipreading-in-different-data-conditions/) (2025). Slightly behind the authors' own earlier Spanish lip-reading results (VLRF 24.8% vs 21.8% WER); the state-of-the-art claim omits them, and the training is a standard fine-tune.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
