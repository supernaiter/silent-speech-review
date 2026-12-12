# Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition

Fan Yu, Haoxu Wang, Ziyang Ma, Shiliang Zhang. ICASSP 2024 (arXiv December 2023). [doi:10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487) [arXiv:2312.08850](https://arxiv.org/abs/2312.08850)

## Verdict

On the diarized MISP2022 evaluation set Hourglass-AVSR [[1]](#ref-1) scores 32.0% cpCER, 2.4 points behind the best earlier entry at 29.6% [[2]](#ref-2) (3,498 h of training audio against 318 h, Table 3), and the best result today is 28.55% for a single system [[3]](#ref-3) [concurrent]; it leads only the one listed entry trained on the same 318 h (26.1% against 39.3% on MISP2021)<!--calc-->. The changed component is the visual branch (M06): running it at a quarter of the frame rate and restoring the rate cuts the model from 177.1 to 81.1 GFlops for 0.4 to 0.9 cpCER points, but decimating the expensive visual network and correcting its upsampled output with a cheap full-rate path was published for lip reading in 2020 [[4]](#ref-4), uncited, so the design is standard<!--calc-->. Cross-layer attention fusion is also standard, as in-encoder cross-attention predates it [[5]](#ref-5), yet it carries the largest measured effect (1.5 points on each set, Table 1). The main overreach: the comparison with challenge systems (Table 3) uses the full-rate 177.1-GFlops model, so the efficient configuration is never placed against other work.

## Against the field, component by component

### M06 Visual branch: down-up sampling for computation

**Usual approach:** Recognisers keep the visual stream at the camera frame rate and align streams by subsampling audio to 25 frames per second [[6]](#ref-6) or repeating visual frames [[5]](#ref-5): 48 of 49 earlier recognisers whose text mentions down-, sub- or upsampling near the visual stream (Appendix). The paper lowers the video rate 2 to 4 times before the front-end and restores it after the visual encoder.

**State of the art:** In 2024 the best MISP2022 single system keeps the full visual rate and reaches 28.55% cpCER on the diarized evaluation set [[3]](#ref-3) [concurrent]; the paper gives no eval22sd result for its 4x model (Table 2).

The closest prior, the 1 of 49 with the design (Appendix), is the MultiRate Ensemble [[4]](#ref-4): its expensive CNN runs at a decimated frame rate, is upsampled back, and a cheap full-rate CNN corrects the upsampled predictions (its Sec. 3.1), on TCD-TIMIT lip reading. The residual path of Hourglass, full-rate frame differences added to the low-rate features (Sec. 2.2), plays that correcting role; new are the AVSR setting and audio-attended restoration. It is not cited; the paper credits video-understanding work (its references 23-27). Restoration recovers 1.1 of the 1.6 points lost at 4x on dev21 for 3.5 GFlops, and the visual branch falls from 144.2 to 48.2 GFlops, yet the model still costs 2.5 times the audio-only one<!--calc-->. Standard: a published design carried into AVSR, with no matched result to beat.

### M06 Fusion: cross-layer attention

**Usual approach:** Fusion after the encoders: concatenation is named in 62 of 91 earlier AVSR texts and cross-attention in 9 (mention counts, Appendix), as in [[6]](#ref-6) and the MISP2022 rank-2 system [[7]](#ref-7); in-encoder cross-attention appears in 1 earlier design (Appendix).

**State of the art:** The 28.55% system of 2024 uses cross-attention fusion layers after the CMFE recipe [[3]](#ref-3) [concurrent], against 32.0% for Hourglass (Table 3).

Query Vision put cross-attention to visual features inside every encoder layer with audio as the query [[5]](#ref-5); the paper files it under fusion of encoder outputs (Sec. 1, its reference 18). Hourglass reverses the direction, visual states querying the audio-encoder output (Sec. 2.4); [concurrent] designs fuse at several depths audio-first [[8]](#ref-8) or both ways [[9]](#ref-9). Removing the block costs 1.5 points on each set (Table 1), 38% of the visual gain on dev21<!--calc-->. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MISP2021/2022 home-TV conversations | Voiced speech | – | standard |
| M02 Training-only supervision | CE + CTC; local attention-window loss | No extra training-only labels | – | standard |
| M03 Training and adaptation | ASR-initialised; 318 h, no augmentation | Supervised AV training from an ASR model | – | standard |
| M04 Use-time action | Voiced far- and middle-field speech, offline | Voiced speech, offline | – | standard |
| M05 Sensors | Enhanced 1-channel audio; lip tracks | Audio + lip crops | – | standard |
| M06 Processing and decoding | 4x down-up visual sampling; cross-layer attention | Full visual frame rate; fusion after the encoders (48) | [[3]](#ref-3) 28.55% Eval_sd cpCER (2024) | standard |
| M07 Lexicon and LM | CTC/attention; no LM or ROVER stated | No external LM | – | standard |
| M08 Output | Mandarin characters | Characters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | MISP transcripts; oracle and diarized segments | Corpus transcripts | – | standard |
| M12 Evaluation | cpCER per test set, one run each | One score per system | – | standard |
| M13 Device and cost | GFlops per second of input | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Highest improvement in cpCER for the visual module" (Abstract) compares relative gains over audio-only baselines from 30.0% to 41.9%, and the MISP2021 rows are ablations with pre-computed lip-reading features, as the Table 1 footnote states; against the one comparable baseline, ML-AVSR (32.7% against 32.3% on dev22sd), the margin is 12.7% against 10.1% relative<!--calc-->.
- The no-upsampling rows of Table 2 also drop the visual-to-audio cross-attention branch (Sec. 3.3), so the contextual module's gain mixes restoration with a returned fusion path; frame repetition [[5]](#ref-5) is not tested.
- The boundary loss "further improves the prediction accuracy" (Sec. 1), but moves cpCER by 0.0 to 0.1 points at 2x and 0.2 to 0.3 at 4x, one run per row (Table 2)<!--calc-->.
- Efficiency is measured only against the paper's own full-rate model, in GFlops (Table 2 caption), with no run time and no lighter visual front-end.
- Sec. 1 credits two action-recognition papers (its references 25 and 26) with mixed 2D-3D convolution "in A VSR models".
- Sec. 3.1 names the test sets eval21, eval21-mid, eval22 and dev22; Tables 1-3 report dev21, dev21-mid, dev22, dev22sd and eval22sd.

## What the field needs next

- M06: compare down-up sampling with the MultiRate Ensemble [[4]](#ref-4) and with frame repetition at matched GFlops, both fusion branches kept.
- M06: report the 4x model on the diarized MISP2022 evaluation set beside [[3]](#ref-3).
- M13: measure run time on a named device.

## Questions for the authors

- Are dev21 and dev21-mid in Tables 1-3 the sets named eval21 and eval21-mid in Sec. 3.1?
- What cpCER does the 4x model reach on eval22sd?
- How far do repeated runs spread, given differences of 0.1 to 0.3 points in Table 2?

## Appendix: literature search

**M06 llm-avsr-token-rate-elasticity (visual frame-rate down-up sampling).** Inclusion rule: the VSR/AVSR population of the topic table (740 unique studies by keyword match, 739 without the target), classified by whether the recogniser lowers the visual frame rate inside the network to save computation and restores it, lowers it without restoring it, or only matches stream rates; every main-text keyword match (down-, sub- or upsampling, decimation, lower or reduced frame rate, frame skipping near a video, visual, lip, mouth or frame term) of prior, [concurrent] and date-unresolved records read at the matching passage; rate matching, image resizing and data frame-rate normalisation are not the design; non-recognisers excluded; duplicate records merged. Dated against 2023-12 (prior before 2023-06): prior 398 records (258 with source text), [concurrent] 52, date unresolved 70, [later] 219. Prior keyword matches 59 records, 49 recognisers after merging 3 duplicates and excluding 7 non-recognisers; usual design, full visual rate: 48 of 49 (pattern match); down-up for computation: 1 [[4]](#ref-4). [Concurrent]: 11 matches, 0 down-up designs, 1 lowers both stream rates without restoring them. Date unresolved: 5 matches, 0 designs. Read: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3) (state of the art). Known-item recall 1.0 (1 of 1).

**M06 avsr-stream-fusion-and-weighting (cross-layer attention).** Inclusion rule: AVSR decoders of the same population (topic table: 349 unique studies by keyword match), here the AVSR subset of 264 unique records (perception, enhancement, separation, synthesis, keyword-spotting and survey titles removed), classified by concatenation, cross-attention and fusion inside encoder layers; in-encoder matches count as designs after reading; target-cited AVSR works read. Prior 125 (91 with source text), [concurrent] 24, date unresolved 21, [later] 94. Concatenation named in 62 of 91, cross-attention in 9 (pattern match, mention counts). In-encoder cross-attention: prior 1 design [[5]](#ref-5); [concurrent] 2 [[8]](#ref-8) [[9]](#ref-9). Read: [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [hourglass-avsr-down-up-sampling-based-computational-efficiency-model-for-audio-visual-speech-recogni.bib](hourglass-avsr-down-up-sampling-based-computational-efficiency-model-for-audio-visual-speech-recogni.bib).

1. <a id="ref-1"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Target. [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
2. <a id="ref-2"></a>Xu, G., Wang, X., Wang, S., Yuan, J., Guo, W., Li, W., et al. “The NIO System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095577](https://doi.org/10.1109/ICASSP49357.2023.10095577). Prior, cited by the target (ref. 14); MISP2022 rank 1, value as tabulated by the target and by Dai et al. 2024.
3. <a id="ref-3"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27435-27445. doi:[10.1109/CVPR52733.2024.02591](https://doi.org/10.1109/CVPR52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Concurrent; best reported MISP2022 session-level cpCER (single system and ROVER). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee) [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
4. <a id="ref-4"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. d. S. “Resource-Adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior, not cited by the target; MultiRate Ensemble: decimated full CNN upsampled and corrected by a full-rate lean CNN. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md)
5. <a id="ref-5"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior, cited by the target (ref. 18); Query Vision cross-attention inside each encoder layer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior, cited by the target (ref. 13); full-rate visual stream, audio subsampled to 25 fps, fusion after the encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
7. <a id="ref-7"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, cited by the target (ref. 35); cross-attention on encoder outputs, MISP2022 rank 2. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
8. <a id="ref-8"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Concurrent; audio-dominated cross-attention at several layers (MISP2021). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-audio-visual-speech-recognition-by-lip-subword-correlation-based-visual-pre-training-and-c) [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)
9. <a id="ref-9"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Concurrent; cross-attention in both encoders at several depths (MISP2022). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
