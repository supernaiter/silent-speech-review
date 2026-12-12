# Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition

Fan Yu, Haoxu Wang, Ziyang Ma, Shiliang Zhang. ICASSP 2024 (arXiv December 2023). [doi:10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487) [arXiv:2312.08850](https://arxiv.org/abs/2312.08850)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | MISP2021/2022 home-TV conversations | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | CE + CTC; local attention-window loss | No extra training-only labels |  | ● Standard (Loss adds 0.0-0.3 points (Table 2).) |
| M03 Train / calibrate | ASR-initialised; 318 h, no augmentation | Supervised AV training from an ASR model |  | ● Standard (Unchanged.) |
| M04 Use-time act | Voiced far- and middle-field speech, offline | Voiced speech, offline |  | ● Standard (Unchanged.) |
| M05 Sensing | Enhanced 1-channel audio; lip tracks | Audio + lip crops |  | ● Standard (Unchanged.) |
| M06 Decoding | 4x down-up visual sampling; cross-layer attention | Full visual frame rate (48 of 49 keyword-matched); fusion after the encoders | 48 of 49 | ● Standard (Down-up prior [@koumparoulis2020mre]; in-encoder prior [@wu2021cocktail].) |
| M07 Runtime aids | CTC/attention; no LM or ROVER stated | No external LM |  | ● Standard (Unchanged.) |
| M08 Output | Mandarin characters | Characters |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | MISP transcripts; oracle and diarized segments | Corpus transcripts |  | ● Standard (Diarization 9.4% DER on dev22.) |
| M12 Evaluation | cpCER per test set, one run each | One score per system |  | ● Standard (Set names differ, Sec. 3.1 vs tables.) |
| M13 Hardware & limits | GFlops per second of input | Rarely reported |  | ● Standard (No latency or device timing.) |

</details>

## Verdict

On the diarized MISP2022 evaluation set the single Hourglass-AVSR system [[1]](#ref-1) scores 32.0% cpCER: better than the single systems behind challenge ranks 2 and 3 (33.7% and 33.9%, Table 3), but behind their fused submissions (31.21% [[2]](#ref-2); 31.88%, as tabulated by [[3]](#ref-3)) and the rank-1 entry at 29.6% [[4]](#ref-4), which used multi-channel audio, LRW-1000 pretraining and 3,498 h against 318 h; the best result today is 28.55% for a single system [[5]](#ref-5) [concurrent]. The changed component is the visual branch (M06): running it at a quarter of the frame rate and restoring the rate cuts the model from 177.1 to 81.1 GFlops for 0.4 to 0.9 cpCER points, but the principle, running the expensive visual network at a decimated rate and restoring it with a cheap path that sees the skipped frames, was published for lip reading in 2020 [[6]](#ref-6), uncited, so the component is standard<!--calc-->. Cross-layer attention fusion is also standard, as in-encoder cross-attention predates it [[7]](#ref-7), yet it carries the largest measured effect (1.5 points on each set, Table 1). The main overreach: the comparison with challenge systems (Table 3) uses the full-rate 177.1-GFlops model and sets it against single systems where the ranked entries were fused.

## Against the field, component by component

### M06 Visual branch: down-up sampling for computation

**Usual approach:** Recognisers keep the camera frame rate and align streams by subsampling audio to 25 frames per second [[8]](#ref-8) or repeating visual frames [[7]](#ref-7): 48 of 49 keyword-matched earlier recognisers (Appendix). The paper lowers the video rate 2 to 4 times before the front-end and restores it after the visual encoder.

**State of the art:** In 2024 the best MISP2022 single system keeps the full visual rate and reaches 28.55% cpCER on the diarized evaluation set [[5]](#ref-5) [concurrent]; the [concurrent] MLCA-AVSR single system reaches 30.57% [[3]](#ref-3). The paper gives no eval22sd result for its 4x model (Table 2).

The closest prior, the 1 of 49 with the principle (Appendix), is the MultiRate Ensemble [[6]](#ref-6): only its expensive CNN runs at a decimated rate, is upsampled, and is corrected by a cheap CNN on every frame (its Sec. 3.1), on TCD-TIMIT lip reading. Hourglass runs the whole visual front-end and encoder at the low rate and restores it with differences of adjacent skipped and kept frames, computed at the low rate (Sec. 2.2, Eq. 3), plus attention to audio, and cites video-understanding work (its references 23-27) instead. Restoration recovers 1.1 of the 1.6 points lost at 4x on dev21 for 3.5 GFlops, and the cost above the audio-only model falls from 144.2 to 48.2 GFlops, yet the model still costs 2.5 times the audio-only one<!--calc-->. Standard: a published principle shown once, with no matched result to beat.

### M06 Fusion: cross-layer attention

**Usual approach:** Fusion after the encoders: concatenation is named in 62 of 91 earlier AVSR texts and cross-attention in 9 (mention counts, Appendix), [[8]](#ref-8) [[2]](#ref-2); at least 1 earlier design puts cross-attention inside encoder layers (Appendix), and the paper itself cites earlier in-layer fusion by summation (its reference 19, Sec. 1).

**State of the art:** The 28.55% system of 2024 uses cross-attention fusion layers after the CMFE recipe [[5]](#ref-5) [concurrent], against 32.0% for Hourglass (Table 3).

Query Vision put cross-attention inside every encoder layer with audio as the query [[7]](#ref-7), which the paper files under encoder-output fusion (Sec. 1, its reference 18). Hourglass reverses the direction, visual states querying the audio-encoder output (Sec. 2.4); [concurrent] designs fuse at several depths audio-first [[9]](#ref-9) or both ways [[3]](#ref-3). Removing the block costs 1.5 points on each set (Table 1), 38% of the visual gain on dev21<!--calc-->. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | MISP2021/2022 home-TV conversations | Voiced speech | – | standard |
| M02 Training-only supervision | CE + CTC; local attention-window loss | No extra training-only labels | – | standard |
| M03 Training and adaptation | ASR-initialised; 318 h, no augmentation | Supervised AV training from an ASR model | – | standard |
| M04 Use-time action | Voiced far- and middle-field speech, offline | Voiced speech, offline | – | standard |
| M05 Sensors | Enhanced 1-channel audio; lip tracks | Audio + lip crops | – | standard |
| M06 Processing and decoding | 4x down-up visual sampling; cross-layer attention | Full visual frame rate (48 of 49 keyword-matched); fusion after the encoders (48) | [[5]](#ref-5) 28.55% Eval_sd cpCER (2024) | standard |
| M07 Lexicon and LM | CTC/attention; no LM or ROVER stated | No external LM | – | standard |
| M08 Output | Mandarin characters | Characters | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | MISP transcripts; oracle and diarized segments | Corpus transcripts | – | standard |
| M12 Evaluation | cpCER per test set, one run each | One score per system | – | standard |
| M13 Device and cost | GFlops per second of input | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Even surpassing" the rank-2 systems (Sec. 3.4) compares the paper's single model with their single models; the rank-2 submission was fused and scored 31.21% [[2]](#ref-2), ahead of 32.0%.
- "Highest improvement in cpCER for the visual module" (Abstract) compares relative gains over audio-only baselines from 26.6% to 41.9%; the MISP2021 rows use pre-computed lip-reading features (Sec. 3.2) and two are marked as ablations (Table 1 footnote). Against the one comparable baseline, ML-AVSR (32.7% against 32.3% on dev22sd), the margin is 12.7% against 10.1% relative<!--calc-->.
- The lead over the other 318-h system on MISP2021 (26.1% against 39.3%, Table 3) is mostly audio: the audio-only baselines already differ by 9.8 of the 13.2 points (Table 1)<!--calc-->.
- The no-upsampling rows of Table 2 also drop the visual-to-audio cross-attention branch (Sec. 3.3), so the contextual module's gain mixes restoration with a returned fusion path; frame repetition [[7]](#ref-7) is not tested.
- The boundary loss "further improves the prediction accuracy" (Sec. 1), but moves cpCER by 0.0 to 0.1 points at 2x and 0.2 to 0.3 at 4x, one run per row (Table 2)<!--calc-->.
- Sec. 3.1 and Tables 1-3 name the test sets differently, and Sec. 1 credits two action-recognition papers (its references 25 and 26) with AVSR efficiency.

## What the field needs next

- M06: compare down-up sampling with the MultiRate Ensemble [[6]](#ref-6) and with frame repetition at matched GFlops, both fusion branches kept.
- M06: report the 4x model on the diarized MISP2022 evaluation set beside [[5]](#ref-5).

## Questions for the authors

- Are dev21 and dev21-mid in Tables 1-3 the sets named eval21 and eval21-mid in Sec. 3.1?
- What cpCER does the 4x model reach on eval22sd?

## Appendix: literature search

**M06 llm-avsr-token-rate-elasticity (visual frame-rate down-up sampling).** Inclusion rule: the VSR/AVSR population of the topic table (740 unique studies by keyword match, 739 without the target), classified by whether the recogniser lowers the visual frame rate inside the network to save computation and restores it, lowers it without restoring it, or only matches stream rates; every main-text keyword match (down-, sub- or upsampling, decimation, lower or reduced frame rate, frame skipping near a video, visual, lip, mouth or frame term) of prior, [concurrent] and date-unresolved records read at the matching passage; rate matching, image resizing and data frame-rate normalisation are not the design; non-recognisers excluded; duplicate records merged. Dated against 2023-12 (prior before 2023-06): prior 398 records (258 with source text), [concurrent] 52, date unresolved 70, [later] 219. Prior keyword matches 59 records, 49 recognisers after merging 3 duplicates and excluding 7 non-recognisers; full visual rate kept: 48 of 49 (pattern match; stream-rate matching, image resizing, data frame-rate normalisation and one face-detector mention); decimated visual network restored by a cheap path: 1 [[6]](#ref-6). [Concurrent]: 11 matches, 0 down-up designs, 1 lowers both stream rates without restoring them. Date unresolved: 5 matches, 0 designs. Read: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5) (state of the art). Known-item recall 1.0 (1 of 1).

**M06 avsr-stream-fusion-and-weighting (cross-layer attention).** Inclusion rule: AVSR decoders of the same population (topic table: 349 unique studies by keyword match), here the AVSR subset of 264 unique records (perception, enhancement, separation, synthesis, keyword-spotting and survey titles removed), classified by concatenation, cross-attention and fusion inside encoder layers; in-encoder matches count as designs after reading; target-cited AVSR works read. Prior 125 (91 with source text), [concurrent] 24, date unresolved 21, [later] 94. Concatenation named in 62 of 91, cross-attention in 9 (pattern match, mention counts). In-encoder cross-attention: prior at least 1 design [[7]](#ref-7), found from the target's citations (the in-encoder keyword run's one prior match is a speech-then-speaker cascade, so the count is a lower bound); the target's reference 19 (XMU, not in the collection) sums hidden states in each layer; [concurrent] 2 [[9]](#ref-9) [[3]](#ref-3). Read: [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3), [[5]](#ref-5). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, F., Wang, H., Ma, Z., Zhang, S. “Hourglass-AVSR: Down-Up Sampling-based Computational Efficiency Model for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 7940-7944. doi:[10.1109/ICASSP48485.2024.10447487](https://doi.org/10.1109/ICASSP48485.2024.10447487). arXiv:[2312.08850](https://arxiv.org/abs/2312.08850). Target. [wiki: arxiv-2312.08850](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.08850/article.md)
2. <a id="ref-2"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, cited by the target (ref. 35); cross-attention on encoder outputs, MISP2022 rank 2. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
3. <a id="ref-3"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion based Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Concurrent; cross-attention in both encoders at several depths (MISP2022). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
4. <a id="ref-4"></a>Xu, G., Wang, X., Wang, S., Yuan, J., Guo, W., Li, W., et al. “The NIO System for Audio-Visual Diarization and Recognition in MISP Challenge 2022.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095577](https://doi.org/10.1109/ICASSP49357.2023.10095577). Prior, cited by the target (ref. 14); MISP2022 rank 1, value as tabulated by the target and by Dai et al. 2024.
5. <a id="ref-5"></a>Dai, Y., Chen, H., Du, J., Wang, R., Chen, S., Ma, J., et al. “A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024, 27435-27445. doi:[10.1109/CVPR52733.2024.02591](https://doi.org/10.1109/CVPR52733.2024.02591). arXiv:[2403.04245](https://arxiv.org/abs/2403.04245). Concurrent; best reported MISP2022 session-level cpCER (single system and ROVER). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee) [wiki: arxiv-2403.04245](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.04245/article.md) [wiki: cvf-dai24-modalbias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalbias/article.md) [wiki: cvf-dai24-modalitybias](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-dai24-modalitybias/article.md) [wiki: cvf24-dai_modality](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf24-dai_modality/article.md)
6. <a id="ref-6"></a>Koumparoulis, A., Potamianos, G., Thomas, S., Morais, E. d. S. “Resource-Adaptive Deep Learning for Visual Speech Recognition.” *Interspeech*, 2020, 3510-3514. doi:[10.21437/Interspeech.2020-3003](https://doi.org/10.21437/Interspeech.2020-3003). Prior, not cited by the target; MultiRate Ensemble: decimated full CNN upsampled and corrected by a full-rate lean CNN. [wiki: isca-koumparoulis20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis20_interspeech/article.md)
7. <a id="ref-7"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Prior, cited by the target (ref. 18); Query Vision cross-attention inside each encoder layer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior, cited by the target (ref. 13); full-rate visual stream, audio subsampled to 25 fps, fusion after the encoders. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
9. <a id="ref-9"></a>Dai, Y., Chen, H., Du, J., Ding, X., Ding, N., Jiang, F., et al. “Improving Audio-Visual Speech Recognition by Lip-Subword Correlation Based Visual Pre-training and Cross-Modal Fusion Encoder.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2023, 2627-2632. doi:[10.1109/ICME55011.2023.00447](https://doi.org/10.1109/ICME55011.2023.00447). arXiv:[2308.08488](https://arxiv.org/abs/2308.08488). Concurrent; audio-dominated cross-attention at several layers (MISP2021). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-audio-visual-speech-recognition-by-lip-subword-correlation-based-visual-pre-training-and-c) [wiki: arxiv-2308.08488](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.08488/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
