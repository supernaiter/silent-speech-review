# GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition

Tianyue Wang, Shuang Yang, Shiguang Shan, Xilin Chen. arXiv preprint, 2025. [doi:10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031) · [arXiv:2509.16031](https://arxiv.org/abs/2509.16031)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3; Mandarin film test set | Voiced-speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Four vq-wav2vec units per frame, per branch, first stage | Discrete audio units among 24 transfer designs | 9 of 24 | ● Standard (Same target as SyncVSR [@ahn2024syncvsr]; staged, 0.45 points ahead, within run spread.) |
| M03 Train / calibrate | Unit alignment, then CTC/attention; image degradation | Audio-target pre-training, then fine-tuning |  | ● Standard (Stage-1 data are the labelled clips themselves in the LRS3 r) |
| M04 Use-time act | Voiced speech video | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 lip crop | Mouth crop |  | ● Standard (Extraoral regions shown useful by the same group in 2020 [@z) |
| M06 Decoding | Average pool plus 5 region queries, cross-attention fusion | Average pooling; learned spatial pooling in 7 of 700 | 7 of 700 | ● Standard (Several learned maps per frame earlier [@elashmawy2021spatio]; local branch adds 0.35 points on LRS2.) |
| M07 Runtime aids | Not stated | External LM |  | ✕ Not reported (Matters for the comparison with SyncVSR (31.2% with LM, 33.3) |
| M08 Output | Transcript | Transcript |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset transcripts | Dataset transcripts |  | ● Standard (Category assignment for the condition splits not described.) |
| M12 Evaluation | One run per cell; condition-split test sets | One WER, no run spread, among 72 | 65 of 72 | ✕ Not reported (Ablation steps of 0.06-0.35 points are below the 0.5-point ten-run spread on LRS2 [@ma2022visual].) |
| M13 Hardware & limits | Code announced; parameters not stated | Offline benchmark |  | ● Standard (Parameter count missing for a size-sensitive comparison.) |

</details>

## Verdict

GLip's 30.1% LRS3 word error rate from LRS3 alone was a new best in that setting, 1.1 points below SyncVSR's 31.2%, whose stated standard deviation is below 0.5 [[1]](#ref-1), [[2]](#ref-2), and its 28.1% on LRS2 alone is 0.8 below SyncVSR's 28.9%<!--calc-->; with LRS3 video added, its LRS2 27.4% is 0.7 behind ES3 Large's 26.7% from the same group [[3]](#ref-3)<!--calc-->, and two [concurrent] systems are far lower on LRS3, VALLR at 18.7% from 30 h of labelled video with a fine-tuned language-model decoder [[4]](#ref-4) and USR 2.0 at 17.6% from about 3,300 h [[5]](#ref-5). No component can be credited with the lead: the audio-unit stage gives 1.56 of GLip's 1.91-point gain over its baseline, but staged against SyncVSR's joint use of the same target it is 0.45 points ahead (Table 2), within the spread of two runs, and input size and image degradation also differ<!--calc-->; pooling several learned attention maps per frame was done before [[6]](#ref-6). The region branch adds 0.35 points overall and 0.21 at the step the authors cite for "complementary cues" (Table 2), both below the 0.5-point ten-run spread for LRS2 [[7]](#ref-7)<!--calc-->. No robustness gain can be credited to the design: only GLip trains with random image degradation, no GLip ablation is split by condition, and the gains grow with pose and occlusion on LRS3 but shrink with blur (Table 3). Table 1's ES3 values, 28.7% and 37.9%, match no configuration in the ES3 paper [[3]](#ref-3).

## Against the field, component by component

### M06 Processing: global pooling plus learned region queries

**Usual approach:** a ResNet-18 trunk with global average pooling. Learned spatial pooling appears in 7 of 700 earlier lip-reading decoders (Appendix); one weights frame features with three learned maps "to focus on multiple regions of the frame" [[6]](#ref-6). GLip adds five learned region queries beside the pooled vector, fused by cross-attention (Secs. 3.1-3.2).

**State of the art:** 17.6% LRS3 WER with 3,305 h of public video, no language model (2026) [[5]](#ref-5); in the LRS3-only setting, SyncVSR at 31.2% with a language model and 33.3% without, three-seed means (2024) [[2]](#ref-2).

In Table 2 the region branch moves WER from 28.45% to 28.10%<!--calc-->. Averaging regions in gives 28.94%, worse than no regions. The same group showed that extraoral regions, "even the upper face", help [[8]](#ref-8); GLip keeps a 96×96 lip crop (Sec. 4.2) and does not cite that study. Verdict: standard.

### M02 Training-only supervision: audio units in a separate first stage

**Usual approach:** 9 of 24 audio-to-video transfer designs classified before 2023-12 predict discrete audio units (Appendix). SyncVSR then put cross-entropy on four vq-wav2vec tokens per frame into recognition [[2]](#ref-2), and AlignVSR aligned video to a 200-unit HuBERT bank with "a frame-level local alignment loss" [[9]](#ref-9). GLip uses SyncVSR's target and rate (Sec. 3.1) as a first stage, per region.

**State of the art:** LRS2-only, SyncVSR 28.9% with a language model (2024) [[2]](#ref-2) and AlignVSR 30.2% (2024) [[9]](#ref-9).

Stage 1 is the largest step in Table 2, 30.01% to 28.45%. Against SyncVSR's joint training of the same target, 28.9%, the margin is 0.45 points, less than the about 0.7-point spread of a difference between two runs<!--calc-->, and input size (96 against 128 pixels) and image degradation also differ. In the LRS3 rows the "unlabeled" hours are the 433 labelled hours themselves (Table 1), so the stage adds no data. Verdict: standard; the claim of being the earliest to use audio in training for robust VSR (Sec. 2.2) fails against these priors.

### M12 Evaluation: run spread and condition splits

**Usual approach:** 65 of 72 earlier LRS2 lip-reading studies report one WER per system without training-run spread (Appendix); Ma et al. give 33.6% ±0.5 over ten runs of an LRS2-only model [[7]](#ref-7).

**State of the art:** 12.6% on LRS2 and 17.6% on LRS3, no spread given (2026) [[5]](#ref-5).

The missing spread undoes two named conclusions (Sec. 4.4.1): "local information provides complementary cues" rests on 28.45% against 28.24%, and "relying solely on local features may lack sufficient contextual understanding" on 28.30% against 28.24%; both gaps are below 0.5. Only fusion against averaging, 0.84 points, exceeds the spread of a difference between two runs, and by little<!--calc-->. How clips were assigned to condition categories, and how many each holds, is not stated. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3; Mandarin film test set | Voiced-speech corpora | – | standard |
| M02 Training-only supervision | Four vq-wav2vec units per frame, per branch, first stage | Discrete audio units among 24 transfer designs (9) | – | standard |
| M03 Training and adaptation | Unit alignment, then CTC/attention; image degradation | Audio-target pre-training, then fine-tuning | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech | – | standard |
| M05 Sensors | 96x96 lip crop | Mouth crop | – | standard |
| M06 Processing and decoding | Average pool plus 5 region queries, cross-attention fusion | Average pooling; learned spatial pooling in 7 of 700 (7) | – | standard |
| M07 Lexicon and LM | Not stated | External LM | – | not reported |
| M08 Output | Transcript | Transcript | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Dataset transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | One run per cell; condition-split test sets | One WER, no run spread, among 72 (65) | – | not reported |
| M13 Device and cost | Code announced; parameters not stated | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "Best performance on both datasets" (Sec. 4.3) fails for LRS2 with LRS3 video: ES3 reports 30.7% (Base) and 26.7% (Large), and 40.3% and 37.1% on LRS3 [[3]](#ref-3).
- The LRS3 comparators are released checkpoints without GLip's image degradation (Sec. 4.2). Relative gains over Auto-AVSR fall from 18.4% on clear to 6.6% on blurry LRS3 clips but rise from 10.3% to 14.4% with occlusion (Table 3)<!--calc-->; on LRS2 the hardest bin gains most in every condition, 4.8% against 1.7% for occlusion<!--calc-->.
- On CAS-VSR-MOV20 the best CER is 84.72% (Table 4); gains of 5.01 and 3.95 points there over an unnamed baseline do not show "generalizability" (Sec. 4.6).

## What the field needs next

- M06: the Table 2 ablation per visual condition, with seeds, against degradation-trained baselines.
- M02: joint against staged unit loss on one backbone, language model stated.
- M12: condition labels released with their assignment procedure, and run spread for headline rows.

## Questions for the authors

- Do Tables 1 and 3 use an external language model or beam search?
- How were clips assigned to condition categories, and how many does each hold?
- Where do Table 1's ES3 values come from?
- What is GLip's parameter count?
- Why do Auto-AVSR and SyncVSR share 38.68% on LRS2 occluded clips?

## Appendix: literature search

Target first public 2025-09-19 (arXiv v1). Bins: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after; month from the arXiv id of any version, else the year (2025 without a month: date unresolved). Versions merged by record key and real title.

- M06, topic visual-frontend-spatial-pooling (topic table, appended). Inclusion rule: lip-reading, VSR and AVSR decoders classified by how the per-frame spatial map is reduced (global average pooling; one learned spatial attention or attention pooling; several learned maps or region queries; hand-crafted global-plus-local features); temporal local/global modelling, fusion attention, generation, perception and citation-only matches excluded. Counts: slot-filled 7,345 unique studies; keyword matches 1116 unique studies (the table's usual design, global average pooling, 254 keyword matches), 848 prior records, 700 prior decoders after removing non-decoders. Main-text keyword matches among prior decoders: 48 multi-region or global-local, 29 spatial attention, all read at the matching passage and decided. Designs: one learned spatial attention or attention pooling 6, several learned maps per frame 1 [[6]](#ref-6), hand-crafted global-plus-local features 2. Known-item recall 1.0. Read: [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5).
- M02, topic audio-knowledge-transfer-to-video (topic table, appended). Inclusion rule: models with video-only input at test trained on targets computed from the paired audio by a quantiser or self-supervised encoder. Counts: slot-filled 31, keyword matches 54 unique studies. Classified before 2023-12: 24 designs, discrete audio-unit prediction 9 (per-frame cross-entropy 3, all video-to-speech). Keyword scan of prior lip-reading decoders from 2023-12 to 2025-03: 16 matches, 2 included [[2]](#ref-2) [[9]](#ref-9), 14 excluded. Known-item recall 1.0. Read: [[2]](#ref-2), [[9]](#ref-9), [[3]](#ref-3).
- M12, topic lrs2-visual-only-sentence-evaluation (topic table, appended). Inclusion rule: decoders reporting visual-only LRS2 error rates, classified by training-run spread, test-set intervals only, or one value per system. Counts: slot-filled 6,960, keyword matches 127 unique studies; 72 prior decoders. Spread-term keyword matches 16, each read: training-run spread 4 (among them [[7]](#ref-7), [[2]](#ref-2), [[10]](#ref-10)), test-set intervals only 3, one value per system 65. Known-item recall 1.0. Read: [[7]](#ref-7), [[10]](#ref-10), [[2]](#ref-2), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, T., Yang, S., Shan, S., Chen, X. “GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031). arXiv:[2509.16031](https://arxiv.org/abs/2509.16031). Target. [wiki: arxiv-2509-16031-glip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16031-glip/article.md) [wiki: arxiv-2509.16031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16031/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best earlier LRS3-only and LRS2-only results; four vq-wav2vec tokens per frame. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
3. <a id="ref-3"></a>Zhang, Y., Yang, S., Shan, S., Chen, X. “ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024. doi:[10.1109/CVPR52733.2024.02556](https://doi.org/10.1109/CVPR52733.2024.02556). Prior; same group; LRS2 with LRS3 unlabelled data. [wiki: cvf24-zhang_es3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-zhang_es3/article.md) [wiki: cvf-zhang24-es3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang24-es3/article.md)
4. <a id="ref-4"></a>Thomas, M., Fish, E., Bowden, R. “VALLR: Visual ASR Language Model for Lip Reading.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2025. arXiv:[2503.21408](https://arxiv.org/abs/2503.21408). Concurrent; 18.7% LRS3 WER from 30 h labelled video with an LLM decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vallr-visual-asr-language-model-for-lip-reading) [wiki: arxiv-2503.21408](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.21408/article.md) [wiki: iccv25-thomas_vallr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv25-thomas_vallr/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Concurrent; best public-data LRS3 and LRS2 results. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Elashmawy, S., Ramsis, M., Eraqi, H. M., Eldeshnawy, F., Mabrouk, H., Abugabal, O., et al. “Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading.” *arXiv preprint*, 2021. arXiv:[2108.03543](https://arxiv.org/abs/2108.03543). Prior; several learned spatial attention maps per frame. [wiki: arxiv-2108.03543](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.03543/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; ten-run LRS2 spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
8. <a id="ref-8"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2020. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; same group; extraoral regions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
9. <a id="ref-9"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). Prior; quantised audio-unit alignment for VSR. [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md)
10. <a id="ref-10"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; five-seed run spread on LRS3. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)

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
- [`components/M02/audio-knowledge-transfer-to-video.csv`](../../components/M02/audio-knowledge-transfer-to-video.csv): M02 topic "audio-knowledge-transfer-to-video", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- [`components/M06/visual-frontend-spatial-pooling.csv`](../../components/M06/visual-frontend-spatial-pooling.csv): M06 topic "visual-frontend-spatial-pooling", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 254, 5 read in full)
- [`components/M12/lrs2-visual-only-sentence-evaluation.csv`](../../components/M12/lrs2-visual-only-sentence-evaluation.csv): M12 topic "lrs2-visual-only-sentence-evaluation", every candidate paper with its decision (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
