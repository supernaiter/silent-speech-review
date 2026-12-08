# SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision

Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., Doulaty, M., Moritz, N., Kolář, J., Petridis, S., Pantic, M., Fuegen, C. · CVPR 2023 · 2023 · [doi:10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803) · [arXiv:2303.17200](https://arxiv.org/abs/2303.17200)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video and audio corpora | Voiced speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Corpus transcripts; ASR pseudo-labels (2,630 h) | Transcripts or ASR pseudo-labels |  | ● Standard (Pseudo-labels follow [@ma2023autoavsr].) |
| M03 Train / calibrate | 3,652 h lip video generated from speech | Recorded video only, among 350 prior | 345 of 350 | ● Standard (Not new: lip readers on generated video [@chen2020duallip; @sen2021personalized].) |
| M04 Use-time act | Voiced speech, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 grayscale mouth crops | Mouth-region video |  | ● Standard (Unchanged.) |
| M06 Decoding | 3D conv + ResNet-18, Conformer, CTC + attention | Hybrid CTC/attention |  | ● Standard (Ma et al. lineage.) |
| M07 Runtime aids | Pretrained Transformer LM for marked rows | Beam search, optional LM |  | ● Standard (LM, weight and beam not given.) |
| M08 Output | 5,000 SentencePiece subword units | Subword text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS3 test, 0.9 h of TED talks | LRS3 test |  | ● Standard (Overlap with TED-LIUM 3 talks not addressed.) |
| M12 Evaluation | 16.9% with LM, 18.2% without | No run spread, among 33 prior | 29 of 33 | ● Standard (Only 1 of 33 reports training-run spread; LM mixed in SOTA claim.) |
| M13 Hardware & limits | 64 A100 GPUs for VSR training | Training hardware |  | ● Standard (Authors concede high training compute.) |

</details>

## Verdict

SynthVSR [[1]](#ref-1) adds lip video generated from transcribed audio-only corpora to the training data (M03) and claims the LRS3 state of the art (M12). The design is rare, 5 of 350 prior VSR/AVSR decoders (pattern match, Appendix), but not new: DualLip [[2]](#ref-2) and Sen et al. [[3]](#ref-3) trained lip readers on video generated from text or speech, uncited where the paper says the idea "has never been studied in the literature" (§1). It adds scale: 3,652 synthetic hours lower LRS3 WER from 36.7% to 28.4% at 438 labelled hours, both without an LM (Table 2). The 30-hour claim overreaches: the generator learned from LRS3 training video and 933 h of AVSpeech (Sec. 4.1), and AV-HuBERT-LARGE reaches 32.5% at 30 labelled hours [[4]](#ref-4) against 44.7% here, both without an external LM. The 16.9% headline needs an LM and 2,630 pseudo-labelled hours [[5]](#ref-5) [concurrent]; without an LM it is 18.2%, behind USR 2.0 Huge at 17.6% [[6]](#ref-6) [later].

## Against the field, component by component

### M03 Training data: lip video generated from transcribed speech

**Usual approach:** Recorded video only, in 345 of 350 prior VSR/AVSR decoders (pattern match, Appendix), e.g. AV-HuBERT [[4]](#ref-4). Of the other 5, two lip readers use lip video generated from text [[2]](#ref-2) or TTS speech [[3]](#ref-3), one on real LRW clips re-rendered in new poses by three of the same authors [[7]](#ref-7), and two AVSR systems on visual features generated from audio [[8]](#ref-8), [[9]](#ref-9). SynthVSR departs in scale (3,652 h) and in a VSR perceptual loss for the generator.

**State of the art:** For synthetic input, SynthVSR itself (no [later] synthetic-input study reports LRS3, Appendix). For the task, USR 2.0 [[6]](#ref-6) [later] (2026), with no synthetic video: Huge, LRS2 and LRS3 labels (656 h) plus 2,649 unlabelled hours, 17.6% without an external LM, against 18.2% for SynthVSR-LARGE without an LM. At 30 labelled hours, USR 2.0 Large pre-trained on 1,759 unlabelled hours reaches 23.7%, against 44.7% for SynthVSR-BASE with 3,652 synthetic hours.

DualLip lowers GRID WER from 24.8% to 6.25% at 10% paired data, speaker-dependent [[2]](#ref-2); SynthVSR adds sentence-level scale, with gains at 30, 438 and 3,068 labelled hours and from each speech corpus (Tables 1, 2, 5). Real video gives more per hour: 2,630 pseudo-labelled hours lower BASE WER from 36.7% to 21.2% (42% relative), 3,652 synthetic hours to 28.4% (23%), and on top of the pseudo-labels synthetic video adds 1.8 points (8.5%), all without an LM (Table 2) (inference). Verdict: standard; read priors have the design, and no cell reports spread.

### M12 Evaluation: LRS3 state-of-the-art claim

**Usual approach:** One WER per system without training-run spread: 29 of 33 prior studies whose text names LRS3 and WER (pattern match, mention count, Appendix). Only the same group's Ma et al. report training-run spread, 32.1 ± 0.3% over ten runs [[10]](#ref-10). SynthVSR lists pseudo-labelled hours as labelled (3,068 h, Table 2).

**State of the art:** Public data: USR 2.0 Huge [[6]](#ref-6) [later] (2026), 17.6% without an external LM. Non-public: LP Conformer [[11]](#ref-11) [concurrent], 12.8% on 100k hours without an external LM.

The abstract sets 16.9% with an LM against Serdyuk et al.'s 17.0% on 90,000 non-public hours without one (Table 2); with LM use matched, 18.2% is 1.2 points behind, and 0.6 behind USR 2.0 with 3,305 hours against 6,720 (inference). Verdict: standard; spread is too rare (Appendix) for behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video and audio corpora | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Corpus transcripts; ASR pseudo-labels (2,630 h) | Transcripts or ASR pseudo-labels | – | standard |
| M03 Training and adaptation | 3,652 h lip video generated from speech | Recorded video only, among 350 prior (pattern match 345) | [[6]](#ref-6) (2026): 17.6%, no LM | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | 96x96 grayscale mouth crops | Mouth-region video | – | standard |
| M06 Processing and decoding | 3D conv + ResNet-18, Conformer, CTC + attention | Hybrid CTC/attention | – | standard |
| M07 Lexicon and LM | Pretrained Transformer LM for marked rows | Beam search, optional LM | – | standard |
| M08 Output | 5,000 SentencePiece subword units | Subword text | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | LRS3 test, 0.9 h of TED talks | LRS3 test | – | standard |
| M12 Evaluation | 16.9% with LM, 18.2% without | No run spread, among 33 prior (pattern match 29) | [[6]](#ref-6) (2026): 17.6%; [[11]](#ref-11): 12.8% non-public | standard |
| M13 Device and cost | 64 A100 GPUs for VSR training | Training hardware | – | standard |

## Where the claims outrun the evidence

- "for the first time, we study the potential of leveraging synthetic visual data for VSR" (Abstract; also Sec. 1, Sec. 2) is contradicted by DualLip and Sen et al. [[2]](#ref-2), [[3]](#ref-3) (Appendix).
- The paper discloses the generator's training video (Sec. 4.1, 4.6) and calls its 438-hour margin "slight" (Sec. 4.5). The overreach is "only 30 hours of real video data" (Sec. 1, 4.4): about 1,371 h of real video trained the generator (inference), yet Table 1 leaves the unlabelled cell empty against AV-HuBERT's 1,759 h and lists only AV-HuBERT-BASE, though Sec. 4.5 compares with LARGE (32.5% at 30 hours [[4]](#ref-4)).
- At 438 hours the margin is 0.2 points without an LM (inference); self-training (26.9%) is set aside because they "do not use the pseudo-labeled 933 hours" (Sec. 4.5), which still train the generator (Sec. 4.1).
- No Conformer-LARGE row lacks synthetic data (Table 2), so the synthetic share of 16.9% is unmeasured. The abstract's "29 times more non-public machine-transcribed video data" counts only the 3,068 real hours; with synthetic hours the ratio is about 13 (inference).
- TED-LIUM 3 and the LRS3 test set are both TED talks, and Sec. 4.1 reports only length filtering; 465 TED-derived hours match 944 LibriSpeech hours (30.9% against 30.8%, Table 5), which domain match or talk overlap would both explain (inference).
- Tables 3-6 omit LM status; their 36.7% baseline is the no-LM row of Table 2 (inference). No table gives spread.

## What the field needs next

- M03: synthetic against equal hours of real unlabelled or pseudo-labelled video, counting the generator's video.
- M11: corpora de-duplicated against LRS3 test talks.
- M12: a Conformer-LARGE baseline without synthetic video and several seeds per cell [[10]](#ref-10).
- M03: synthetic video on top of current pseudo-labels [[6]](#ref-6).

## Questions for the authors

- Were TED-LIUM 3 talks that also occur in the LRS3 test set removed before synthesis?
- What WER does Conformer-LARGE reach on 3,068 h without synthetic video?
- Which LM, weight and beam produced the LM rows?
- How many seeds per cell, and which data selected checkpoints?

## Appendix: literature search

- Population: VSR/AVSR studies whose title or component record names lip reading, visual speech recognition, VSR, AVSR or audio-visual speech recognition, 1,038 unique studies without the target, dated against 2023-03: prior (before 2022-09) 460, [concurrent] 57, [later] 362, date unresolved 89, undated 70. Versions merged by record key and title. Design counts are pattern matches over each paper's text, every match decided.
- M03, topic synthetic-biosignal-training-data. Inclusion rule: VSR/AVSR decoders trained on visual input generated by a model (speech- or text-driven lip or face video, visual features inverted from audio, or real clips re-rendered in new poses); human perception or human-training studies, surveys, dataset-only papers and related-work mentions excluded. Counts across all signals and years: slot-filled 1,526 unique studies; pattern match 13. VSR/AVSR population: of 460 prior studies, 110 removed (4 perception or human training, 8 surveys, 19 dataset or observational only, 79 with no decoding task), leaving 350 decoders; 9 prior matches, 5 included: generated lip video 2 [[2]](#ref-2), [[3]](#ref-3), re-rendered clips 1 [[7]](#ref-7), generated AVSR features 2 [[8]](#ref-8), [[9]](#ref-9). [concurrent]: 0 of 2 matches. [later]: 3 included [[12]](#ref-12), none on LRS3. The boundary is visual because the claim is about VSR; the other earlier matches across signals (speech-to-EMG 2020, synthesised MRI video 2018) train no decoder. Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 1.0.
- M12, topic lrs3-visual-only-wer. Inclusion rule: LRS3 WER studies classified by training-run spread; for the state of the art, labelled, pseudo-labelled, unlabelled and synthetic hours and LM use. Counts: slot-filled 6,960 unique studies; pattern match 258. Prior studies whose text names LRS3 and WER (mention count) 35, 33 after removing 2 surveys: training-run spread 1 [[10]](#ref-10), fold spread on re-split sentences 1, test-set intervals only 2, none 29. Read: [[10]](#ref-10), [[4]](#ref-4), [[6]](#ref-6), [[11]](#ref-11). Known-item recall 1.0.
- Same-group prior designs: Cheng et al. (re-rendered training faces, 2019) [[7]](#ref-7) and Ma et al. (ten-run spread, 2022) [[10]](#ref-10). Pseudo-labelled data in the high-resource setting follow [[5]](#ref-5) [concurrent].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md)
2. <a id="ref-2"></a>Chen, W., Tan, X., Xia, Y., Qin, T., Wang, Y., Liu, T. “DualLip: A System for Joint Lip Reading and Generation.” *Proceedings of the 28th ACM International Conference on Multimedia (MM)*, 2020, 1985-1993. doi:[10.1145/3394171.3413623](https://doi.org/10.1145/3394171.3413623). arXiv:[2009.05784](https://arxiv.org/abs/2009.05784). [wiki: arxiv-2009.05784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.05784/article.md)
3. <a id="ref-3"></a>Sen, B., Agarwal, A., Mukhopadhyay, R., Namboodiri, V., Jawahar, C. V. “Personalized One-Shot Lipreading for an ALS Patient.” *arXiv preprint*, 2021. arXiv:[2111.01740](https://arxiv.org/abs/2111.01740). [wiki: arxiv-2111.01740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01740/article.md)
4. <a id="ref-4"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
5. <a id="ref-5"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
6. <a id="ref-6"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
7. <a id="ref-7"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
8. <a id="ref-8"></a>Su, R., Liu, X., Wang, L. “Semi-supervised Cross-domain Visual Feature Learning for Audio-Visual Broadcast Speech Transcription.” *Interspeech*, 2018, 3509-3513. doi:[10.21437/Interspeech.2018-1063](https://doi.org/10.21437/Interspeech.2018-1063). [wiki: isca-su18b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b_interspeech/article.md) [wiki: isca-su18b-crossdomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-su18b-crossdomain/article.md)
9. <a id="ref-9"></a>Liu, S., Xie, X., Yu, J., Hu, S., Geng, M., Su, R., et al. “Exploiting Cross-Domain Visual Feature Generation for Disordered Speech Recognition.” *Interspeech*, 2020, 711-715. doi:[10.21437/Interspeech.2020-2282](https://doi.org/10.21437/Interspeech.2020-2282). [wiki: isca-liu20d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20d_interspeech/article.md)
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
11. <a id="ref-11"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
12. <a id="ref-12"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). [later] [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)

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
- [`components/M03/synthetic-biosignal-training-data.csv`](../../components/M03/synthetic-biosignal-training-data.csv): M03 topic "synthetic-biosignal-training-data", every candidate paper with its decision (1526 slot-filled, 13 pattern match, usual design in 8, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
