# SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations

Zeyu Ling, Xiaodong Gu, Jiangnan Tang, Changqing Zou. arXiv preprint, 2025. [doi:10.48550/arXiv.2510.10069](https://doi.org/10.48550/arXiv.2510.10069) [arXiv:2510.10069](https://arxiv.org/abs/2510.10069)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced talking-face video, 758 h pretraining | Voiced read or broadcast speech (LRS3, LRS2, VoxCeleb2) |  | ● Standard |
| M02 Teacher signal | Whisper Turbo transcripts as VSR labels | Human transcripts; ASR labels for extra data |  | ● Standard |
| M03 Train / calibrate | Face-pixel masked reconstruction plus per-frame audio-visual InfoNCE; Sapiens initialisation | Masked prediction of audio-derived units or regression to teacher or audio features | 17 of 20 | ● Standard (Known pairing (face-video MAE, audio-visual contrast) transferred to lip reading; no lip-reading ablation.) |
| M04 Use-time act | Voiced speech | Voiced speech |  | ● Standard |
| M05 Sensing | Full-face RGB video, 512x512 at 25 fps | Mouth crop video |  | ● Standard |
| M06 Decoding | Auto-AVSR Conformer-Transformer head on vocal-motion tokens | Conformer or Transformer encoder with CTC/attention decoder |  | ● Standard |
| M07 Runtime aids | Not stated | Beam search, with or without an external language model |  | ✕ Not reported |
| M08 Output | English subword text | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Whisper transcripts; 100 random clips (Hallo3, HDTF), VFHQ partition | Official test split of a public benchmark with human-made transcripts | 20 of 20 | ▼ Behind (AV-HuBERT tests on LRS3 [@shi2022avhubert].) |
| M12 Evaluation | One WER per system; leads 0.13-0.76 points | One WER per system |  | ● Standard |
| M13 Hardware & limits | 128 GPUs, about 15 days of pretraining | Parameter count or GPU hours, when given |  | ● Standard |

</details>

## Verdict

SyncLipMAE's lip-reading headline [[1]](#ref-1) has no shared measure with the field: 7.37, 5.99 and 5.78% WER on the authors' own VFHQ, Hallo3 and HDTF clips against 8.13, 6.23 and 5.91% for Auto-AVSR [[2]](#ref-2) as run by the authors (Table 6), with no LRS3 result, where the best visual-only WER was 12.8% with non-public data [[3]](#ref-3) and 16.9% on public data with an external language model [[4]](#ref-4) at publication, and is 17.6% on public data without one today [[5]](#ref-5). The changed component, M03, is standard: a known pairing of face-video masked autoencoding and audio-visual contrast, new to lip-reading encoders (0 of 20 earlier, Appendix) but never tied to recognition (Table 8). The test protocol, M11, is behind: all 20 earlier studies use a public benchmark's official split with human transcripts (Appendix), this paper 100 random clips from corpora it pre-trained on, scored against Whisper transcripts (Sec. 5). With leads of 0.13 to 0.76 points, no run spread and an unstated baseline condition, the state-of-the-art claim for visual speech recognition (Abstract) does not hold as stated (Table 6). The authors aim it at dubbing and synchronisation "rather than word recognition" (Sec. 2), as the evidence supports.

## Against the field, component by component

### M03 Training: pixel masked reconstruction tied to frame-level audio-visual contrast

**Usual approach:** 17 of 20 earlier self-supervised lip-reading encoders predict audio-derived units, as AV-HuBERT does [[6]](#ref-6), or regress teacher or audio features; 3 are contrastive, among them synchronisation embeddings [[7]](#ref-7) and frame-level contrastive recovery of masked audio-visual embeddings [[8]](#ref-8); none reconstructs pixels (Appendix). SyncLipMAE reconstructs face pixels and adds a per-frame InfoNCE against frozen wav2vec 2.0 tokens (Sec. 3), paradigms the authors call "standard building blocks for multimodal pretraining" (Sec. 2), citing MARLIN for face-video masked autoencoding.

**State of the art:** USR 2.0 [[5]](#ref-5) (2026), 17.6% LRS3 visual-only WER on public data without an external language model; AV-HuBERT had 26.9% with 433 h of labels and self-training [[6]](#ref-6) (2022).

The encoder starts from Sapiens-0.3B weights and feeds Auto-AVSR's head (Sec. 4.3, Sec. 5); every ablation is scored on synchronisation alone (Table 8), so no lip-reading row separates the objective from initialisation or in-domain head training. Verdict: standard; the closest priors [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), read, already pair masking or synchronisation with audio-visual contrast.

### M11 Reference construction: Whisper transcripts and random clip splits

**Usual approach:** all 20 earlier self-supervised lip-reading encoders test on a public benchmark's official split with human transcripts, LRS3 for AV-HuBERT [[6]](#ref-6), LRW for Perfect Match [[7]](#ref-7) (Appendix). SyncLipMAE uses VFHQ's released partition and 100 random clips each of Hallo3 and HDTF, scored against Whisper Turbo transcripts (Sec. 5).

**State of the art:** LRS3 visual-only WER of 12.8% with non-public data [[3]](#ref-3) (2023 preprint) and 16.9% on public data with an external language model [[4]](#ref-4) (2023) at publication; 17.6% without one today [[5]](#ref-5) (2026).

The remaining Hallo3 and HDTF clips go to pretraining, and one head is trained on the training splits of all three sets (Sec. 5); because the test clips are random draws from the same corpora, test speakers probably also appear in pretraining and head training, which the paper does not address (Sec. 5). Verdict: behind the best comparable work: AV-HuBERT, the strongest of the 20 and read, tests on LRS3 with human transcripts (Appendix), as does Auto-AVSR, whose head is adopted [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced talking-face video, 758 h pretraining | Voiced read or broadcast speech (LRS3, LRS2, VoxCeleb2) | – | standard |
| M02 Training-only supervision | Whisper Turbo transcripts as VSR labels | Human transcripts; ASR labels for extra data | – | standard |
| M03 Training and adaptation | Face-pixel masked reconstruction plus per-frame audio-visual InfoNCE; Sapiens initialisation | Masked prediction of audio-derived units or regression to teacher or audio features (17) | 17.6% LRS3 visual-only WER, public data, no external LM [[5]](#ref-5) | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Full-face RGB video, 512x512 at 25 fps | Mouth crop video | – | standard |
| M06 Processing and decoding | Auto-AVSR Conformer-Transformer head on vocal-motion tokens | Conformer or Transformer encoder with CTC/attention decoder | – | standard |
| M07 Lexicon and LM | Not stated | Beam search, with or without an external language model | – | not reported |
| M08 Output | English subword text | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Whisper transcripts; 100 random clips (Hallo3, HDTF), VFHQ partition | Official test split of a public benchmark with human-made transcripts (20) | – | behind |
| M12 Evaluation | One WER per system; leads 0.13-0.76 points | One WER per system | – | standard |
| M13 Device and cost | 128 GPUs, about 15 days of pretraining | Parameter count or GPU hours, when given | – | standard |

## Where the claims outrun the evidence

- The leads over Auto-AVSR are 0.76, 0.24 and 0.13 points (Sec. 5), 9.3%, 3.9% and 2.2% relative<!--calc-->, with no run spread or word counts. Neither version says whether Auto-AVSR was retrained on the Whisper-labelled splits or used as released (Sec. 5).
- AV-HuBERT is the LRS3-fine-tuned checkpoint (Sec. 5) facing a head trained on the test corpora; its 6.9 to 10.6 point deficit (Table 6)<!--calc--> most likely reflects domain shift rather than representation quality.
- Appendix C states "For VSR, neither our model nor the baselines are trained on CelebV-HQ or CelebV-Text", yet both, and RAVDESS, are in the 758-hour pretraining corpus (Table 7); even if the 50 clips are held out, the overlap is at corpus and speaker level; the leads there are 0.34, 0.61 and 0.03 points (Table 15)<!--calc-->.
- The version 1 PDF header reads "Published as a conference paper at ICLR 2026" [[1]](#ref-1), a status version 2 no longer claims.

## What the field needs next

- M11: LRS3 results with the Auto-AVSR head trained on LRS3's 433 labelled hours.
- M03: a lip-reading ablation: Sapiens alone, reconstruction alone, contrast alone, both.
- M12: speaker-disjoint splits, human transcripts, word counts, repeated runs.

## Questions for the authors

- Was Auto-AVSR fine-tuned on the Whisper-labelled VFHQ, Hallo3 and HDTF training splits, or evaluated from a released LRS3 checkpoint?
- How many words and speakers does each test set hold?
- With CelebV-HQ, CelebV-Text and RAVDESS in pretraining, in what sense is Table 15 zero-shot?

## Appendix: literature search

- Dating against 2025-10 (arXiv v1, 11 Oct 2025): prior before 2025-04, [concurrent] 2025-04 to 2026-04. Versions merge by title (LiRA, LipSound2, ES3, Pan et al. 2022 and Lip2Vec each have two records). Reviews, label-supervised contrastive training, released image checkpoints fine-tuned with labels, auxiliary losses during supervised training, reuse of released checkpoints and audio-visual-only evaluation are excluded.
- M03, audio-visual-self-supervised-pretraining-for-lip-reading. Inclusion rule: lip-reading systems whose visual encoder is pre-trained with a self-supervised objective on unlabelled video or audio-visual data and then evaluated on visual-only recognition, classified by objective. Counts: 1,526 unique studies slot-filled for M03; 123 unique keyword matches, 4 more from a text-wide recall sample, 7 added from citations and known items; 149 candidate records (132 unique), 27 records (23 unique) included: 20 prior studies, 1 [concurrent] study and the target's two records. Design labels among the 20 prior: masked prediction of audio-derived units 8, regression to teacher or audio features 9, contrastive 3, pixel masked reconstruction 0; usual approach 17 of 20 (confirmed). Recall sample: 4 studies outside the keyword matches name a masked autoencoder near lip reading; none pre-trains a lip-reading encoder by pixel reconstruction (a review, a VideoMAE baseline in a [concurrent] study, an AVSR adapter loss). Known-item recall of the keywords 0.8 (4 of 5; RAVEn added from citations). Read: [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[8]](#ref-8) (prior), [[5]](#ref-5) (state of the art).
- M11, self-supervised-lip-reading-test-protocol. Inclusion rule: the same 20 prior studies, classified by test protocol: official test split of a public lip-reading benchmark with human-made transcripts (LRS3, LRS2, LRW, GRID, CMLR, CAS-VSR) versus self-made random splits scored against machine transcripts. Counts: public-benchmark split 20 of 20, self-made splits only 0 of 20 (confirmed). Read: [[6]](#ref-6), [[2]](#ref-2) (prior), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ling, Z., Gu, X., Tang, J., Zou, C. “SyncLipMAE: Contrastive Masked Pretraining for Audio-Visual Talking-Face Representations.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2510.10069](https://doi.org/10.48550/arXiv.2510.10069). arXiv:[2510.10069](https://arxiv.org/abs/2510.10069). Text read: v2 (6 Jan 2026), compared with v1 (11 Oct 2025). [wiki: arxiv-2510.10069](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.10069/article.md) [wiki: arxiv-2510.10069-synclipmae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.10069-synclipmae/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/icassp49357.2023.10096889](https://doi.org/10.1109/icassp49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; the VSR head and the stronger baseline used by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024. doi:[10.1109/icassp48485.2024.10446532](https://doi.org/10.1109/icassp48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior; best LRS3 visual-only WER at the target's time (non-public data). arXiv title: Conformers are All You Need for Visual Speech Recognition. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
4. <a id="ref-4"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/cvpr52729.2023.01803](https://doi.org/10.1109/cvpr52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; best public-data LRS3 visual-only WER at the target's time. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Best public-data LRS3 visual-only WER without an external language model. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. doi:[10.48550/arXiv.2201.02184](https://doi.org/10.48550/arXiv.2201.02184). arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior; typical design of the usual approach. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
7. <a id="ref-7"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-modal Embeddings for Audio-visual Synchronisation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/icassp.2019.8682524](https://doi.org/10.1109/icassp.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). Prior; contrastive synchronisation embeddings transferred to lip reading. [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
8. <a id="ref-8"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-visual Representations for Audio-visual Speech Recognition.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2202.07428](https://doi.org/10.48550/arXiv.2202.07428). arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). Prior; frame-level contrastive recovery of masked audio-visual embeddings. [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)
9. <a id="ref-9"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. doi:[10.48550/arXiv.2104.05418](https://doi.org/10.48550/arXiv.2104.05418). arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; audio-visual contrastive pretraining transferred to LRW and LRS2 lip reading. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)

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
- [`components/M03/audio-visual-self-supervised-pretraining-for-lip-reading.csv`](../../components/M03/audio-visual-self-supervised-pretraining-for-lip-reading.csv): M03 topic "audio-visual-self-supervised-pretraining-for-lip-reading", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 15, 5 read in full)
- [`components/M11/self-supervised-lip-reading-test-protocol.csv`](../../components/M11/self-supervised-lip-reading-test-protocol.csv): M11 topic "self-supervised-lip-reading-test-protocol", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 19, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
