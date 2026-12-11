# GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition

Tianyue Wang, Shuang Yang, Shiguang Shan, Xilin Chen. arXiv preprint, 2025. [doi:10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031) · [arXiv:2509.16031](https://arxiv.org/abs/2509.16031)

## Verdict

GLip's 30.1% LRS3 word error rate from LRS3 alone was level with the best earlier result in that setting, 1.1 points below SyncVSR's 31.2% [[1]](#ref-1), [[2]](#ref-2), a lead inside twice the 0.56-point five-seed spread of a comparable LRS3 model [[3]](#ref-3)<!--calc-->; on LRS2 with LRS3 video added, its 27.4% is 0.7 points behind ES3 Large's 26.7% from the same group [[4]](#ref-4)<!--calc-->, and the [concurrent] USR 2.0 reaches 17.6% on LRS3 and 12.6% on LRS2 with about 3,300 h [[5]](#ref-5). Both changed components are standard: the first stage uses SyncVSR's loss of four vq-wav2vec units per frame [[2]](#ref-2), and pooling several learned attention maps per frame was done before [[6]](#ref-6). The region branch adds 0.35 points on LRS2 (Table 2), below the 0.5-point ten-run spread for LRS2 [[7]](#ref-7), so "local information provides complementary cues" is not shown<!--calc-->. The robustness claim overreaches: on LRS3 the gain over Auto-AVSR shrinks as blur grows (Table 3), and only GLip trains with random image degradation. Table 1's ES3 values, 28.7% and 37.9%, match no configuration in the ES3 paper [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: global pooling plus learned region queries

**Usual approach:** a ResNet-18 trunk with global average pooling. Learned spatial pooling appears in 7 of 700 earlier lip-reading decoders (Appendix); one weights frame features with three learned maps "to focus on multiple regions of the frame" [[6]](#ref-6). GLip adds five learned region queries beside the pooled vector, fused by cross-attention (Secs. 3.1-3.2).

**State of the art:** 17.6% LRS3 WER with 3,305 h of public video, no language model (2026) [[5]](#ref-5); in the LRS3-only setting, SyncVSR at 31.2% with a language model and 33.3% without, three-seed means (2024) [[2]](#ref-2).

In Table 2 the region branch moves WER from 28.45% (global only, two stages) to 28.10%, 0.35 points<!--calc-->. Averaging regions into the global vector gives 28.94%, worse than no regions, so the branch pays only through the fusion module. The same group showed that extraoral regions, "even the upper face", help [[8]](#ref-8); GLip keeps a 96×96 lip crop (Sec. 4.2) and does not cite that study. Verdict: standard.

### M02 Training-only supervision: audio units in a separate first stage

**Usual approach:** 9 of 24 audio-to-video transfer designs classified before 2023-12 predict discrete audio units (Appendix). SyncVSR then put cross-entropy on four vq-wav2vec tokens per frame into recognition [[2]](#ref-2), and AlignVSR aligned video to a 200-unit HuBERT bank with "a frame-level local alignment loss" [[9]](#ref-9). GLip uses SyncVSR's target and rate (Sec. 3.1) as a first stage, per region.

**State of the art:** in the LRS2-only setting, SyncVSR 28.9% with a language model (2024) [[2]](#ref-2) and AlignVSR 30.2% (2024) [[9]](#ref-9); with more data, 12.6% (2026) [[5]](#ref-5).

Stage 1 is the largest step in Table 2, 30.01% to 28.45%, but against a baseline with no audio target. Against SyncVSR's joint training of the same target, 28.9%, the margin is 0.45 points, with GLip's language-model condition unstated<!--calc-->. In the LRS3 rows the "unlabeled" hours are the 433 labelled hours themselves (Table 1), so the stage adds no data. Given these two priors, the claim of being the earliest to use audio in training for robust VSR (Sec. 2.2) rests on the evaluation only. Verdict: standard.

### M12 Evaluation: run spread and condition splits

**Usual approach:** 65 of 72 earlier LRS2 lip-reading studies report one WER per system without training-run spread (Appendix); Ma et al. give 33.6% ±0.5 over ten runs of an LRS2-only model [[7]](#ref-7). GLip reports one value per cell.

**State of the art:** 12.6% on LRS2 and 17.6% on LRS3, no spread given (2026) [[5]](#ref-5).

The missing spread undoes two named conclusions (Sec. 4.4.1): "local information provides complementary cues" rests on 28.45% against 28.24%, and "relying solely on local features may lack sufficient contextual understanding" on 28.30% against 28.24%; both gaps are below 0.5. Only fusion against averaging, 0.84 points, exceeds one standard deviation<!--calc-->. How clips were assigned to condition categories, and how many each holds, is not stated. Verdict: not reported.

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
| M12 Evaluation | One run per cell; condition-split test sets | One WER, no run spread, among 72 (65) | [[5]](#ref-5) LRS2 12.6%, LRS3 17.6%, no LM (2026) | not reported |
| M13 Device and cost | Code announced; parameters not stated | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "Best performance on both datasets" (Sec. 4.3) fails for LRS2 with LRS3 video: ES3 reports 30.7% (Base) and 26.7% (Large), and 40.3% and 37.1% on LRS3 [[4]](#ref-4). GLip gives no parameter count.
- On LRS3 the relative gain over Auto-AVSR is 18.4% on clear and 6.6% on blurry clips, 14.4% on occluded and 10.3% on non-occluded clips (Table 3)<!--calc-->. On LRS2 against SyncVSR the occlusion gain is condition-specific, 4.8% against 1.7%<!--calc-->. The LRS3 comparators are released checkpoints without GLip's image degradation (Sec. 4.2), and no GLip ablation is split by condition.
- On CAS-VSR-MOV20 the best CER is 84.72% (Table 4); gains of 5.01 and 3.95 points at that level, over an unnamed baseline, fall short of "effectiveness and generalizability" (Sec. 4.6).

## What the field needs next

- M06: the Table 2 ablation per visual condition, with seeds.
- M02: joint against staged unit loss on one backbone, language model stated.
- M12: condition labels released with their assignment procedure, and run spread for headline rows.

## Questions for the authors

- Do Tables 1 and 3 use an external language model or beam search?
- How were clips assigned to condition categories, and how many does each hold?
- Where do Table 1's ES3 values come from?
- What is GLip's parameter count, and were the Auto-AVSR and RAVEn checkpoints trained with image degradation?
- Why do Auto-AVSR and SyncVSR both give 38.68% on LRS2 occluded clips?

## Appendix: literature search

Target first public 2025-09-19 (arXiv v1). Bins: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after; month from the arXiv id of any version, else the year (2025 without a month: date unresolved). Versions merged by record key and real title.

- M06, topic visual-frontend-spatial-pooling (topic table, appended). Inclusion rule: lip-reading, VSR and AVSR decoders classified by how the per-frame spatial map is reduced (global average pooling; one learned spatial attention or attention pooling; several learned maps or region queries; hand-crafted global-plus-local features); temporal local/global modelling, fusion attention, generation, perception and citation-only matches excluded. Counts: slot-filled 7,345 unique studies; keyword matches 1116 unique studies (the table's usual design, global average pooling, 254 keyword matches), 848 prior records, 700 prior decoders after removing non-decoders. Main-text keyword matches among prior decoders: 48 multi-region or global-local, 29 spatial attention, all read at the matching passage and decided. Designs: one learned spatial attention or attention pooling 6, several learned maps per frame 1 [[6]](#ref-6), hand-crafted global-plus-local features 2. Known-item recall 1.0. Read: [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5).
- M02, topic audio-knowledge-transfer-to-video (topic table, appended). Inclusion rule: models with video-only input at test trained on targets computed from the paired audio by a quantiser or self-supervised encoder. Counts: slot-filled 31, keyword matches 54 unique studies. Classified before 2023-12: 24 designs, discrete audio-unit prediction 9 (per-frame cross-entropy 3, all video-to-speech). Keyword scan of prior lip-reading decoders from 2023-12 to 2025-03: 16 matches, 2 included [[2]](#ref-2) [[9]](#ref-9), 14 excluded. Known-item recall 1.0. Read: [[2]](#ref-2), [[9]](#ref-9), [[4]](#ref-4).
- M12, topic lrs2-visual-only-sentence-evaluation (topic table, appended). Inclusion rule: decoders reporting visual-only LRS2 error rates, classified by training-run spread, test-set intervals only, or one value per system. Counts: slot-filled 6,960, keyword matches 127 unique studies; 72 prior decoders. Spread-term keyword matches 16, each read: training-run spread 4 (among them [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3)), test-set intervals only 3, one value per system 65. Known-item recall 1.0. Read: [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition.bib](glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Wang, T., Yang, S., Shan, S., Chen, X. “GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031). arXiv:[2509.16031](https://arxiv.org/abs/2509.16031). Target. [wiki: arxiv-2509-16031-glip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16031-glip/article.md) [wiki: arxiv-2509.16031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16031/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best earlier LRS3-only and LRS2-only results; four vq-wav2vec tokens per frame. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
3. <a id="ref-3"></a>Haliassos, A., Mira, R., Chen, H., Landgraf, Z., Petridis, S., Pantic, M. “Unified Speech Recognition: A Single Model for Auditory, Visual, and Audiovisual Inputs.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2411.02256](https://arxiv.org/abs/2411.02256). Prior; five-seed run spread on LRS3. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unified-speech-recognition-a-single-model-for-auditory-visual-and-audiovisual-inputs) [wiki: arxiv-2411.02256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.02256/article.md)
4. <a id="ref-4"></a>Zhang, Y., Yang, S., Shan, S., Chen, X. “ES3: Evolving Self-Supervised Learning of Robust Audio-Visual Speech Representations.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024. doi:[10.1109/CVPR52733.2024.02585](https://doi.org/10.1109/CVPR52733.2024.02585). Prior; same group; LRS2 with LRS3 unlabelled data. [wiki: cvf24-zhang_es3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-zhang_es3/article.md) [wiki: cvf-zhang24-es3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang24-es3/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. doi:[10.48550/arXiv.2602.19316](https://doi.org/10.48550/arXiv.2602.19316). arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Later; best public-data LRS3 and LRS2 results. [concurrent] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Elashmawy, S., Ramsis, M., Eraqi, H. M., Eldeshnawy, F., Mabrouk, H., Abugabal, O., et al. “Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading.” *arXiv preprint*, 2021. arXiv:[2108.03543](https://arxiv.org/abs/2108.03543). Prior; several learned spatial attention maps per frame. [wiki: arxiv-2108.03543](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.03543/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; ten-run LRS2 spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
8. <a id="ref-8"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2020. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; same group; extraoral regions. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
9. <a id="ref-9"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). Prior; quantised audio-unit alignment for VSR. [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md)
