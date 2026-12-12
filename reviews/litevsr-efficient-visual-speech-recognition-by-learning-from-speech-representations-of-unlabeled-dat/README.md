# LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data

Hendrik Laux, Emil Mededovic, Ahmed Hallawa, Lukas Martin, Arne Peine, Anke Schmeink. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428) · [arXiv:2312.09727](https://arxiv.org/abs/2312.09727)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Corpus video, no user training | Not applicable for corpus lip reading |  | – Not applicable (Offline study.) |
| M02 Teacher signal | Frozen ASR encoder (8 of 17 layers) as regression target on 639 h unlabelled video; ASR head kept as decoder | Self-supervised encoder fine-tuned on transcribed video (12 of 16 earlier studies) | 12 of 16 | ▲ Ahead (LRS2 47.4 vs 54.2 (Afouras et al.); LRS3 54.7 vs 39.4 (u-HuBERT).) |
| M03 Train / calibrate | 639 h unlabelled pre-training, then 59 h labelled CTC fine-tuning | Self-supervised pre-training then fine-tuning on LRS3 30 h or 433 h |  | ● Standard (59 h, not the 30 h split.) |
| M04 Use-time act | Ordinary voiced speech video (BBC, TED), audio removed at test | Voiced-speech video corpora |  | ● Standard (No silent articulation.) |
| M05 Sensing | Grayscale 64 x 64 mouth crop from dlib landmarks, 25 fps | Mouth region-of-interest crop |  | ● Standard (Swept in Fig. 3.) |
| M06 Decoding | 3D convolutions, ResNet-18, 12 Conformer layers, then the ASR's 9 Conformer layers and CTC output | Conformer or Transformer with CTC or attention |  | ● Standard (Head reuse credited under M02.) |
| M07 Runtime aids | CTC decoding; beam width and language model not stated | Beam search, often with an external language model |  | ✕ Not reported (Afouras et al. use a 6-gram LM.) |
| M08 Output | Text (1,025 byte-pair units) | Text |  | ● Standard (As in the teacher ASR.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 and LRS3 test sets, corpus transcripts | LRS2 / LRS3 test sets |  | ● Standard (Official test splits.) |
| M12 Evaluation | One WER per configuration on LRS2 and LRS3 test; no repeated runs | One WER per system on the test set |  | ● Standard (Selection split for Fig. 3 not stated.) |
| M13 Hardware & limits | One RTX 3090; 250 ms per second of video on a laptop CPU | Multi-GPU training |  | ● Standard (Label-free headline needs over 16 days (Sec. 4.1).) |

</details>

## Verdict

Trained without a single transcribed video, LiteVSR reached 47.4% WER on LRS2 [[1]](#ref-1), the best label-free LRS2 result at publication against 54.2% for Afouras et al. [[2]](#ref-2), but its 54.7% on LRS3 was below u-HuBERT's 39.4% with a head fine-tuned only on out-of-domain audio [[3]](#ref-3); the [concurrent] Lip2Vec, public four months earlier, had reached 26.0% on LRS3 without labelled video [[4]](#ref-4), and the group's own [later] LiteVSR2 reaches 40.6% on LRS2 [[5]](#ref-5). The changed component, the training-only supervision (regressing an intermediate layer of a frozen external speech recognizer and decoding with its unchanged upper layers), is narrowly ahead by design: u-HuBERT, the closest of 16 earlier studies (Appendix), decodes video through its own audio-fine-tuned head on a shared encoder. The "first attempt" claim (Sec. 1.2) is wrong: Afouras et al. in 2019 and u-HuBERT in 2022 already produced text from video without transcribed video [[2]](#ref-2), [[3]](#ref-3). The authors' own Sec. 4.1 puts label-free training below 50% on LRS2 at 16 days, so the "few days" of the abstract applies only to the fine-tuned model<!--calc-->. With 59 h of labels, 45.7% on LRS3 is level with earlier self-supervised lip readers, not ahead.

## Against the field, component by component

### M02 Training-only supervision: frozen ASR encoder as target, ASR head as decoder

**Usual approach:** 12 of 16 earlier lip readers that learn from the audio of unlabelled video still need transcribed video before they output text (Appendix): a self-supervised encoder (AV-HuBERT [[6]](#ref-6), momentum teachers [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9)) or a frozen-teacher regression (LiRA [[10]](#ref-10)) is fine-tuned on labelled clips. LiteVSR splits a 13M-parameter Conformer-CTC recognizer after layer 8 of 17, regresses the frozen lower half from video and decodes with the frozen upper half (Sec. 3).

**State of the art:** without transcribed video the best LRS3 result is 26.0% WER, Lip2Vec (2023) [[4]](#ref-4) [concurrent], 28.7 points ahead of LiteVSR<!--calc-->; on LRS2 it is 40.6%, LiteVSR2 (2024) [[5]](#ref-5) [later].

The four earlier label-free routes in the Appendix differ from LiteVSR's: Afouras et al. distil teacher transcripts and posteriors into a student with its own head [[2]](#ref-2); LipSound2 [[11]](#ref-11) and the authors' ICU system [[12]](#ref-12) cascade predicted acoustic features into a recognizer trained on transcripts; u-HuBERT fine-tunes a head on audio alone and applies it to video through one shared self-supervised encoder [[3]](#ref-3). Splitting a frozen external ASR at an intermediate layer and keeping its head unchanged has no earlier instance; Lip2Vec has that structure and OpenSR decodes video with a decoder trained on transcribed LRS2 audio [[13]](#ref-13), both [concurrent].

The design does not carry a result lead on LRS3: u-HuBERT's 39.4% is 15.3 points better<!--calc-->, with 1,759 h of unlabelled video against 639 h and LibriSpeech transcripts against a 16,000-h teacher corpus (Sec. 3.1). On LRS2, which u-HuBERT does not test (Tables 2-3 of [[3]](#ref-3)), LiteVSR beats Afouras et al. by 6.8 points (12.5% relative)<!--calc-->, far above a five-run standard deviation of 0.12 to 0.29 points for LRS3 visual-only WER [[3]](#ref-3); Afouras et al. add VoxCeleb2, a 6-gram language model and a word-level pre-trained front end [[2]](#ref-2). The authors concede that audio encodings are a limited target because some acoustic cues are invisible (Sec. 3). LiteVSR's advantage is cost: a third of u-HuBERT's unlabelled video, one GPU<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Corpus video, no user training | Not applicable for corpus lip reading | – | not applicable |
| M02 Training-only supervision | Frozen ASR encoder (8 of 17 layers) as regression target on 639 h unlabelled video; ASR head kept as decoder | Self-supervised encoder fine-tuned on transcribed video (12 of 16 earlier studies) (12) | LRS3 26.0% WER without labelled video, Lip2Vec 2023 [concurrent] [[4]](#ref-4) | ahead |
| M03 Training and adaptation | 639 h unlabelled pre-training, then 59 h labelled CTC fine-tuning | Self-supervised pre-training then fine-tuning on LRS3 30 h or 433 h | – | standard |
| M04 Use-time action | Ordinary voiced speech video (BBC, TED), audio removed at test | Voiced-speech video corpora | – | standard |
| M05 Sensors | Grayscale 64 x 64 mouth crop from dlib landmarks, 25 fps | Mouth region-of-interest crop | – | standard |
| M06 Processing and decoding | 3D convolutions, ResNet-18, 12 Conformer layers, then the ASR's 9 Conformer layers and CTC output | Conformer or Transformer with CTC or attention | – | standard |
| M07 Lexicon and LM | CTC decoding; beam width and language model not stated | Beam search, often with an external language model | – | not reported |
| M08 Output | Text (1,025 byte-pair units) | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 test sets, corpus transcripts | LRS2 / LRS3 test sets | – | standard |
| M12 Evaluation | One WER per configuration on LRS2 and LRS3 test; no repeated runs | One WER per system on the test set | – | standard |
| M13 Device and cost | One RTX 3090; 250 ms per second of video on a laptop CPU | Multi-GPU training | – | standard |

## Where the claims outrun the evidence

- The "first attempt" claim (Sec. 1.2) is contradicted by Afouras et al., whose abstract states that ground-truth transcriptions are not necessary [[2]](#ref-2) and whom the authors' own 2023 paper credits with a route to lip readers without annotated video [[12]](#ref-12), and by u-HuBERT's zero-shot lip reading [[3]](#ref-3).
- Sec. 4.3 sets the label-free 47.4% and 54.7% against 51.3% and 59.8% from Afouras et al., but those are fully supervised rows; the label-free rows are 54.2% and 61.7% (Table 3 of [[2]](#ref-2)). The lead is larger than stated, but the label-free baseline is hidden.
- At the stated 10k iterations per hour, the 10 million iterations of Fig. 2 take about 42 days<!--calc-->; the count behind 47.4% and 54.7% is not given.
- The 45.7% LRS3 result uses 59 h of labels; AV-HuBERT Large with 30 h reaches 48.4% with CTC and 44.8% with an attention decoder (Table 2 of [[4]](#ref-4)): parity at about twice the labels<!--calc-->.

## What the field needs next

- M02: sweep the split layer (0, 4, 8, 12 of 17) with the visual encoder fixed, against input-level cascades [[11]](#ref-11) and latent mapping [[4]](#ref-4).
- M02: LiteVSR's teacher and u-HuBERT's audio-only head on the same 639 h, to separate split-layer regression from shared-encoder transfer [[3]](#ref-3).
- M07: label-free results with and without a language model, matching Afouras et al. [[2]](#ref-2).

## Questions for the authors

- At how many pre-training iterations, and after how many days, were 47.4% and 54.7% reached?
- Which split chose the crop size and slice length in Fig. 3?
- Does the teacher's training corpus include LRS2, LRS3 or TED audio?
- Is decoding greedy, or does it use a beam or a language model?
- How much do repeated pre-training runs vary?

## Appendix: literature search

- Slot and topic: M02, frozen-speech-model-teachers-for-lip-reading-pretraining (topic table appended with keys for this review).
- Inclusion rule: lip-reading systems that use the audio track of unlabelled or untranscribed audio-visual video as a training target (self-supervised and frozen-teacher encoders, plus systems that reach text without transcribed video through ASR-teacher transcripts, an audio-only decoder or a cascade through predicted acoustic features); label-supervised distillation, AVSR-only evaluation and word-level supervised distillation excluded; versions merged by title; every decoder the target cites decided. Dated by month: prior before 2023-06, [concurrent] 2023-06 to 2024-06, [later] after.
- Counts: slot-filled 31 unique studies; keyword matches 123 unique studies (main text, shared population), every candidate decided; 16 prior unique studies (14 from the topic table re-dated, plus [[2]](#ref-2) and [[12]](#ref-12)); 3 [concurrent] ([[4]](#ref-4), [[13]](#ref-13), [[14]](#ref-14)).
- Design counts among the 16 prior studies (confirmed): text output requires transcribed video 12; cascade through predicted acoustic features 2; ASR-teacher transcripts and posteriors 1; head fine-tuned on audio only, zero-shot to video 1; frozen external ASR split at an intermediate layer with its unchanged head 0. Usual design: text output requires transcribed video, 12 of 16.
- Whole-collection keyword recall over 1,881 lip-reading main texts (a frozen or pre-trained recognizer near head or decoder; visual features mapped into a speech model's latent space; zero-shot lip reading or modality transfer; training without transcribed video or on audio only): 16 records, each decided; no prior hit has the design, and the closest prior hit is u-HuBERT [[3]](#ref-3).
- Read for this review: [[2]](#ref-2), [[13]](#ref-13), [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4) and [[5]](#ref-5) (state of the art), [[3]](#ref-3) (closest prior, run spread). Read for the topic table and cited here: [[10]](#ref-10), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[14]](#ref-14), [[15]](#ref-15) (AVSR only, [concurrent]).
- Known-item recall: 4 of 4 decoders cited by the target that belong to the topic population (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). Target. arXiv v1 15 December 2023; to appear in Proc. ICASSP 2024 as printed on the first page. [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; target reference 19. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
3. <a id="ref-3"></a>Hsu, W., Shi, B. “A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer.” *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*, 2022. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior; zero-shot visual-only recognition from an audio-only fine-tuned head; not cited by the target. [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
4. <a id="ref-4"></a>Djilali, Y. A. D., Narayan, S., Boussaid, H., Almazrouei, E., Debbah, M. “Lip2Vec: Efficient and Robust Visual Speech Recognition via Latent-to-Latent Visual to Audio Representation Mapping.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 13744-13755. doi:[10.1109/ICCV51070.2023.01268](https://doi.org/10.1109/ICCV51070.2023.01268). arXiv:[2308.06112](https://arxiv.org/abs/2308.06112). Concurrent; not cited by the target. [concurrent] [wiki: arxiv-2308.06112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.06112/article.md) [wiki: cvf23-djilali_lip2vec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-djilali_lip2vec/article.md)
5. <a id="ref-5"></a>Laux, H., Schmeink, A. “Enhancing CTC-Based Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2409.07210](https://arxiv.org/abs/2409.07210). Later; same group (LiteVSR2). [later] [wiki: arxiv-2409.07210](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.07210/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; target reference 7. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). Prior; momentum-teacher encoder fine-tuned on transcribed video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/self-supervised-audio-visual-speech-representations-learning-by-multimodal-self-distillation) [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
8. <a id="ref-8"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; momentum-teacher encoder fine-tuned on transcribed video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
9. <a id="ref-9"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). Prior; momentum-teacher encoder fine-tuned on transcribed video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ) [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
10. <a id="ref-10"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio Through Self-Supervision.” *Proc. Interspeech 2021*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). Prior; target reference 20. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: isca-ma21c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c_interspeech/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md)
11. <a id="ref-11"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35, 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
12. <a id="ref-12"></a>Laux, H., Hallawa, A., Assis, J. C. S., Schmeink, A., Martin, L., Peine, A. “Two-stage visual speech recognition for intensive care patients.” *Scientific Reports*, 2023, 13, 928. doi:[10.1038/s41598-022-26155-5](https://doi.org/10.1038/s41598-022-26155-5). Prior; same group; target reference 1. [wiki: pmc-9844948-icuvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-icuvsr/article.md) [wiki: doi-10.1038-s41598-022-26155-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-26155-5/article.md) [wiki: pmc-9844948-vsricu](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9844948-vsricu/article.md)
13. <a id="ref-13"></a>Cheng, X., Jin, T., Li, L., Lin, W., Duan, X., Zhao, Z. “OpenSR: Open-Modality Speech Recognition via Maintaining Multi-Modality Alignment.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 6592-6607. doi:[10.18653/v1/2023.acl-long.363](https://doi.org/10.18653/v1/2023.acl-long.363). arXiv:[2306.06410](https://arxiv.org/abs/2306.06410). Concurrent by month (arXiv v1 10 June 2023); not cited by the target. [concurrent] [wiki: arxiv-2306.06410](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.06410/article.md)
14. <a id="ref-14"></a>Kim, M., Yeo, J. H., Choi, J., Ro, Y. M. “Lip Reading for Low-resource Languages by Learning and Combining General Speech Knowledge and Language-specific Knowledge.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023. doi:[10.1109/ICCV51070.2023.01409](https://doi.org/10.1109/ICCV51070.2023.01409). arXiv:[2308.09311](https://arxiv.org/abs/2308.09311). Concurrent; two teachers distilled in a supervised baseline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-for-low-resource-languages-by-learning-and-combining-general-speech-knowledge-and-langua) [wiki: arxiv-2308.09311](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.09311/article.md) [wiki: doi-10.1109-iccv51070.2023.01409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-iccv51070.2023.01409/article.md)
15. <a id="ref-15"></a>Simic, C., Bocklet, T. “Self-Supervised Adaptive AV Fusion Module for Pre-Trained ASR Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 12787-12791. doi:[10.1109/ICASSP48485.2024.10448047](https://doi.org/10.1109/ICASSP48485.2024.10448047). arXiv:[2312.13873](https://arxiv.org/abs/2312.13873). Concurrent; AVSR only, frozen Whisper targets. [concurrent] [wiki: arxiv-2312.13873](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13873/article.md)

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


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
