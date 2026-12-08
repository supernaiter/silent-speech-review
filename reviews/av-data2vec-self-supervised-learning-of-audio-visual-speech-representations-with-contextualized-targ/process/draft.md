# AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations

Jiachen Lian, Alexei Baevski, Wei-Ning Hsu, Michael Auli. IEEE ASRU 2023. [doi:10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). [arXiv:2302.06419](https://arxiv.org/abs/2302.06419)

## Verdict

The paper [[1]](#ref-1) changes the pre-training objective (M03): a masked student in one shared encoder regresses averaged top blocks of a momentum (EMA) teacher. None of the 8 prior studies on the topic uses a momentum teacher (Appendix), but the [concurrent] AV2vec [[2]](#ref-2) paired one with layer-averaged targets on LRS3 and reached 45.1% VSR WER at Base with 30 h labelled, against 45.2% here; M03 is standard. The targets are not joint: the teacher receives audio only in every reported run (Sec. 4.2), the audio-teacher route of RAVEn [[3]](#ref-3) [concurrent] (M02, standard). The abstract's "consistently outperforms ... under all settings" fails on the paper's own tables: ASR ties AV-HuBERT at Large with 433 h labelled (1.3%, Table 2), and two Table 4 rows with one configuration differ by 1.2 VSR points, far more than the Base margin over RAVEn (M12, standard: no spread, as in 15 of 21 prior LRS3 systems). At matched data BRAVEn now leads, 26.6% against 28.5% (Large, 433 h labelled) [[4]](#ref-4) [later].

## Against the field, component by component

### M03 Training: momentum-teacher targets in one shared encoder

**Usual approach:** Of 8 in-scope prior studies (term search, screened, Appendix), 3 predict masked cluster labels in one shared audio-visual encoder, as AV-HuBERT [[5]](#ref-5) and u-HuBERT [[6]](#ref-6) do, 3 are contrastive and 2 regress audio targets; none uses a momentum teacher.

**State of the art:** Without pseudo-labels or LM, BRAVEn (2024, as listed in [[4]](#ref-4) [later]) equals this paper at Large with 30 h labelled (30.8% VSR WER) and leads with 433 h (26.6% against 28.5%); with EMA-teacher pseudo-labels USR 2.0 (2026) reaches 21.5% at 503M parameters against 325M here.

Against AV-HuBERT at equal hours and size the gain shrinks with data: 51.8% to 45.2% VSR at Base, 433 h unlabelled, 30 h labelled (13% relative), 32.5% to 30.8% at Large, 1,759 h (5%), 28.6% to 28.5% at Large with 433 h labelled (Tables 1, 2; relative values inference); the authors say gains "begin to diminish" (Sec. 5.1). 3 of 5 [concurrent] in-scope studies use a momentum teacher (Appendix). AV2vec, also averaging the last teacher blocks, reports 45.1% and 39.9% lip VSR WER (30 h, 433 h labelled) against 45.2% and 39.0% here [[2]](#ref-2); its ablation finds 8 of 12 blocks best (5.6% clean AVSR WER, 7.7% with all 12), whereas this paper uses all blocks on the strength of Fig. 2, whose values the text does not give. Standard: new against prior studies, matched by concurrent work, unrepeated.

### M02 Training-only supervision: audio-only teacher

**Usual approach:** Of 10 prior studies that move audio knowledge into a video-only model (term search, screened, Appendix), 6 distil from an audio or speech model, as in [[7]](#ref-7); 2 recall an audio memory, 2 regress audio targets.

**State of the art:** EMA-teacher pseudo-labels in one shared model, USR 2.0 (2026): 23.7% VSR WER at Large, 30 h labelled, no LM [[4]](#ref-4) [later].

No run varies the teacher modality (Sec. 4.2, 5.5). AV2vec's teacher takes audio-visual input without modality dropout and is best of the three teacher settings it tests [[2]](#ref-2), so the choice here has no experiment behind it. The audio-only control runs 600K updates against 1000k or 2000k for AV-data2vec Base (Sec. 4.2, 5.4), so Fig. 3's "joint beats audio-only" mixes modality with training length. Standard.

### M12 Evaluation: LRS3 WER without spread

**Usual approach:** 15 of 21 prior LRS3 lip-reading systems report one WER without run spread (term search, screened, Appendix); the same group's prior u-HuBERT reports mean and standard deviation over five fine-tuning runs [[6]](#ref-6), Ma et al. ten runs [[8]](#ref-8). This paper reports none.

**State of the art:** USR 2.0 (2026): 17.6% VSR WER on public data (Huge, no LM), three seeds for its 50-epoch runs [[4]](#ref-4) [later].

The beam width is tuned over five values and "the best number" reported (Sec. 4.2), and Table 4 names no split while its rows repeat Table 1 and 2 test values, so configurations appear chosen on test numbers (inference). Table 4 lists "433h 1280s 5e-4 BASE" twice, at 39.0% and 40.2% VSR with 433 h labelled; if these are two runs, the spread is twelve times the margin over RAVEn's 39.1% (inference). Table 4 gives 1.2% AVSR at Large, 1,759 h, 433 h; Table 2 gives 1.3%. Standard: typical of the field, below the same group's prior practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 / VoxCeleb2 video | Voiced speech | – | standard |
| M02 Training-only supervision | Audio-only teacher latents | Audio-model distillation (6 of 10 prior) | [[4]](#ref-4) 23.7% (Large, 30 h) | standard |
| M03 Training and adaptation | Top-K-averaged EMA-teacher targets, shared encoder | Masked clusters, shared encoder (3 of 8 prior) | BRAVEn 26.6% (Large, 433 h) [[4]](#ref-4) | standard |
| M04 Use-time action | Voiced speech video | Voiced speech | – | standard |
| M05 Sensors | Mouth ROI; filterbanks | Mouth ROI plus microphone | – | standard |
| M06 Processing and decoding | ResNet-18, Transformer, S2S | CNN + Transformer | – | standard |
| M07 Lexicon and LM | No LM; best of five beams | LM or none | – | standard |
| M08 Output | Subword text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test split | Public split | – | standard |
| M12 Evaluation | LRS3 WER, no spread | No run spread (15 of 21 prior) | [[4]](#ref-4) 17.6%, three seeds | standard |
| M13 Device and cost | 64 V100 GPUs | Offline GPUs | – | standard |

## Where the claims outrun the evidence

- The abstract claims superiority "under all settings with the same amount of data and model size"; the Table 2 caption says "most settings". The text concedes the AVSR exceptions (VATLM, u-HuBERT: extra data) and RAVEn's 2.6% ASR at Large, 30 h (model size) (Sec. 5.1, 5.2), but not the ASR tie with AV-HuBERT at equal size.
- Baseline rows mix sources: AV-HuBERT AVSR rows are the authors' reproduction (Table 2, footnote 2); RAVEn Large at 30 h appears as 33.1% and 2.6% (Table 1), while RAVEn's own table gives 32.5% and 2.7% [[3]](#ref-3).
- The authors themselves report unstable training and hyperparameter sensitivity (Sec. 6).

## What the field needs next

- M02: ablate teacher input (audio, video, audio-visual) and K at Base and Large; the two papers disagree on both.
- M03: rerun AV-data2vec, AV2vec, RAVEn and BRAVEn with one decoder, no LM, matched updates, three or more seeds.
- M12: select beams and configurations on a held-out validation split.

## Questions for the authors

- Which data chose the beam width and the Table 4 configurations: the 1 h validation subset or the test set?
- Are the two "433h 1280s 5e-4 BASE" rows two runs?
- Is the Large, 1,759 h, 433 h AVSR result 1.2% or 1.3%?
- Do VoxCeleb2 speakers appear in LRS3 test?

## Appendix: literature search

- M03, self-supervised-pretraining. Inclusion rule: self-supervised or teacher-generated pre-training on unlabelled non-audio-only input before supervised fine-tuning for speech or text decoding; audio-only self-supervised ASR and checkpoint reuse without a new objective excluded. Counts: 1,526 unique studies slot-filled for M03; 123 unique studies by term search (all years). Prior means first public before 2022-08, [concurrent] 2022-08 to 2023-08. After screening: 8 prior studies (contrastive 3, audio-target regression 2, masked cluster prediction in a shared encoder 3, momentum teacher 0); 5 [concurrent] (momentum teacher 3, layer-averaged targets 1); 17 in-window studies excluded as brain-recording, separation, enhancement, synthesis, translation or analysis work; unclassified 1. Prior credited by the target: data2vec (Sec. 1). Read in full: [[5]](#ref-5) (prior), [[6]](#ref-6) (prior), [[2]](#ref-2) ([concurrent]), [[4]](#ref-4) (state of the art). Known-item recall 1.0.
- M02, audio-knowledge-transfer-to-video. Inclusion rule: video-only input at test, with paired audio or a speech model used in training to enrich the visual model (distillation, audio memory, audio-target regression, audio-teacher latents); audio-visual models needing audio at test excluded. Counts: 31 unique studies slot-filled for M02; 54 unique studies by term search (all years). After screening: 10 prior studies (distillation from an audio or speech model 6, audio memory 2, audio-target regression 2, 2 by title); 5 [concurrent] (audio-teacher latents 1, audio-visual teacher 1); 6 excluded; unclassified 1. Read in full: [[7]](#ref-7) (prior), [[3]](#ref-3) ([concurrent]), [[2]](#ref-2) ([concurrent]), [[4]](#ref-4) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: visual-only WER on the LRS3 test set, any training regime; audio-only and audio-visual rows, surveys and the corpus paper excluded. Counts: 6,960 unique studies slot-filled for M12; 258 unique studies by term search (all years). Prior systems: 21; run-spread hits 6, among them [[6]](#ref-6) (five fine-tuning runs) and [[8]](#ref-8) (ten runs); same-group prior [[5]](#ref-5) reports none. Read in full: [[6]](#ref-6) (prior), [[8]](#ref-8) (prior), [[4]](#ref-4) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ.bib](av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ.bib).

1. <a id="ref-1"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
2. <a id="ref-2"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). [concurrent] [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
