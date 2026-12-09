# AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations

Jiachen Lian, Alexei Baevski, Wei-Ning Hsu, Michael Auli. IEEE ASRU 2023. [doi:10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). [arXiv:2302.06419](https://arxiv.org/abs/2302.06419)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS3 / VoxCeleb2 video | Voiced speech |  | ● Standard (Unchanged LRS3 / VoxCeleb2 pipeline.) |
| M02 Teacher signal | Audio-only teacher latents | Audio-model distillation (6 of 13 prior) |  | ● Standard (Teacher modality comparison only in supplemental material; audio-only control trained for 600K against 1000k or 2000k updates without modality dropout.) |
| M03 Train / calibrate | Top-K-averaged EMA-teacher targets, shared encoder | Contrastive (4 of 9 prior); masked clusters 3 |  | ● Standard (New against prior audio-visual studies; the objective is the same group's data2vec; [concurrent] AV2vec has a momentum teacher with layer-averaged targets, 45.1% against 45.2% VSR at Base, 30 h.) |
| M04 Use-time act | Voiced speech video | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Mouth ROI; filterbanks | Mouth ROI plus microphone |  | ● Standard (Unchanged AV-HuBERT preprocessing.) |
| M06 Decoding | ResNet-18, Transformer, S2S | CNN + Transformer |  | ● Standard (Unchanged AV-HuBERT backbone.) |
| M07 Runtime aids | No LM; best of five beams | LM or none |  | ● Standard (Best of five beam widths reported.) |
| M08 Output | Subword text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test split | Public split |  | ● Standard (Speaker overlap with VoxCeleb2 not stated.) |
| M12 Evaluation | LRS3 WER, no spread | No run spread (15 of 21 prior) |  | ● Standard (Beam and configurations reported by best value; one Table 4 row probably mislabelled; Table 4 and Table 2 disagree on one AVSR value (1.2 against 1.3).) |
| M13 Hardware & limits | 64 V100 GPUs | Offline GPUs |  | ● Standard (No inference cost reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the pre-training objective (M03): it moves the same group's data2vec (prior, 2022-02, Sec. 1), masked regression of averaged top blocks of a momentum (EMA) teacher, into one shared audio-visual encoder. None of the 9 prior audio-visual studies uses a momentum teacher (Appendix), but the [concurrent] AV2vec [[2]](#ref-2) paired one with layer-averaged targets on LRS3 and reached 45.1% VSR WER at Base with 30 h labelled, against 45.2% here; M03 is standard. The targets are not joint: the teacher receives audio only in every reported run (Sec. 4.2), the audio-teacher route of RAVEn [[3]](#ref-3) [concurrent] (M02, standard). The abstract's claim of superiority "under all settings with the same amount of data and model size" fails on Table 2: at Large with 1,759 h unlabelled and 433 h labelled, ASR ties AV-HuBERT at the same size (1.3%). No spread is reported, as in 15 of 21 prior LRS3 systems (M12, standard). With the same 1,759 h unlabelled and 433 h labelled, BRAVEn (separate per-modality models) now reaches 26.6% against 28.5% at Large [[4]](#ref-4) [later].

## Against the field, component by component

### M03 Training: momentum-teacher targets in one shared encoder

**Usual approach:** Of 9 in-scope prior audio-visual studies (term search, screened, Appendix), 4 are contrastive, 3 predict masked cluster labels in one shared encoder, all by the same group (AV-HuBERT [[5]](#ref-5), its robust variant, u-HuBERT [[6]](#ref-6)), and 2 regress audio targets; none uses a momentum teacher.

**State of the art:** Without pseudo-labels, BRAVEn (2024, separate per-modality models, as listed in [[4]](#ref-4) [later]) equals this paper at Large with 30 h labelled (30.8% VSR WER) and leads with 433 h (26.6% against 28.5%); with EMA-teacher pseudo-labels USR 2.0 (2026) reaches 21.5% with an encoder of the same depth and width.

Against AV-HuBERT at equal hours and size the relative gain grows with unlabelled data at Base (51.8% to 45.2% at 433 h, 46.1% to 37.8% at 1,759 h; 13% and 18%, 30 h labelled) but shrinks at Large (32.5% to 30.8%, 5%; 28.6% to 28.5% with 433 h labelled) (Tables 1, 2; relative values inference). 3 of 5 [concurrent] in-scope studies use a momentum teacher (Appendix). AV2vec reports 45.1% and 39.9% lip VSR WER (30 h, 433 h labelled) against 45.2% and 39.0% here [[2]](#ref-2), but with noise-augmented pre-training and its own AV-HuBERT baseline at 47.1% against 51.8% here; its ablation (audio-visual teacher) favours 8 of 12 blocks (5.6% against 7.7% clean AVSR, 30 h), while this paper averages all blocks.

### M02 Training-only supervision: audio-only teacher

**Usual approach:** Of 13 prior studies that move audio knowledge into a video-only model (term search, screened, Appendix), 6 distil from an audio or speech model, as in [[7]](#ref-7); 3 pre-train a shared audio-visual encoder on audio-derived targets, 2 recall an audio memory, 2 regress audio targets.

**State of the art:** EMA-teacher pseudo-labels in one shared model, USR 2.0 (2026): 23.7% VSR WER at Large, 30 h labelled [[4]](#ref-4) [later].

The authors say audio-only targets "perform best" (Sec. 3.3), but the comparison sits in supplemental material outside the paper; every reported run uses an audio-only teacher (Sec. 4.2). AV2vec's teacher is audio-visual [[2]](#ref-2). The audio-only control runs 600K updates against 1000k or 2000k for AV-data2vec and drops modality dropout (Sec. 4.2, 5.4), so Fig. 3's "joint beats audio-only" mixes modality with training length. Standard.

### M12 Evaluation: LRS3 WER without spread

**Usual approach:** 15 of 21 prior LRS3 lip-reading systems report one WER without run spread (term search, screened, Appendix); u-HuBERT, by the same group, reports mean and standard deviation over five fine-tuning runs [[6]](#ref-6), Ma et al. ten runs [[8]](#ref-8). This paper reports none.

**State of the art:** USR 2.0 (2026): 17.6% VSR WER (Huge, LRS2 and LRS3 labelled), training seed fixed, three seeds only for Base ablations [[4]](#ref-4) [later].

The beam width is tuned over five values and "the best number" reported (Sec. 4.2), and Table 4 names no split while its rows repeat Table 1 and 2 test values, so configurations appear chosen on test numbers (inference). Table 4 lists "433h 1280s 5e-4 BASE" twice; Sec. 5.6 implies a Large 5e-4 run that no row shows, so the second row is probably mislabelled (inference). Standard: typical of the field, below u-HuBERT's practice.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS3 / VoxCeleb2 video | Voiced speech | – | standard |
| M02 Training-only supervision | Audio-only teacher latents | Audio-model distillation (6 of 13 prior) | [[4]](#ref-4) 23.7% (Large, 30 h) | standard |
| M03 Training and adaptation | Top-K-averaged EMA-teacher targets, shared encoder | Contrastive (4 of 9 prior); masked clusters 3 | BRAVEn 26.6% (Large, 433 h, separate models) [[4]](#ref-4) | standard |
| M04 Use-time action | Voiced speech video | Voiced speech | – | standard |
| M05 Sensors | Mouth ROI; filterbanks | Mouth ROI plus microphone | – | standard |
| M06 Processing and decoding | ResNet-18, Transformer, S2S | CNN + Transformer | – | standard |
| M07 Lexicon and LM | No LM; best of five beams | LM or none | – | standard |
| M08 Output | Subword text | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 test split | Public split | – | standard |
| M12 Evaluation | LRS3 WER, no spread | No run spread (15 of 21 prior) | [[4]](#ref-4) 17.6% (Huge, LRS2+LRS3 labelled), seed fixed | standard |
| M13 Device and cost | 64 V100 GPUs | Offline GPUs | – | standard |

## Where the claims outrun the evidence

- The Table 2 caption says "most settings", the abstract "all settings". The text concedes the AVSR exceptions (VATLM [concurrent] and u-HuBERT: extra data) and RAVEn's 2.6% ASR at Large, 30 h (model size) (Sec. 5.1, 5.2), not the ASR tie with AV-HuBERT.
- Baseline rows mix sources: AV-HuBERT AVSR rows are the authors' reproduction (Table 2, footnote 2); RAVEn Large at 30 h appears as 33.1% and 2.6% (Table 1), while RAVEn's own table gives 32.5% and 2.7% [[3]](#ref-3), which makes that ASR result a tie.
- The authors themselves report unstable training and hyperparameter sensitivity (Sec. 6).

## What the field needs next

- M02: compare audio-only and audio-visual teachers, and K, in print at Base and Large; neither paper does.
- M03: rerun AV-data2vec, AV2vec, RAVEn and BRAVEn with one decoder, matched updates and seeds.
- M12: select beams and configurations on a held-out validation split.

## Questions for the authors

- Where is the teacher-modality comparison cited in Sec. 3.3?
- Which data chose the beam width and Table 4 configurations?
- Is the second "433h 1280s 5e-4 BASE" row a Large 5e-4 run?
- Is the Large, 1,759 h, 433 h AVSR result 1.2% (Table 4) or 1.3%?
- Do VoxCeleb2 speakers appear in LRS3 test?

## Appendix: literature search

- M03, self-supervised-pretraining. Inclusion rule: self-supervised or teacher-generated pre-training on unlabelled non-audio-only input before supervised fine-tuning for speech or text decoding; audio-only self-supervised ASR and checkpoint reuse without a new objective excluded. Counts: 1,526 unique studies slot-filled for M03; 123 unique studies by term search (all years). Prior means first public before 2022-08, [concurrent] 2022-08 to 2023-08. After screening: 9 prior studies (contrastive 4, among them [[9]](#ref-9); audio-target regression 2; masked cluster prediction in a shared encoder 3, all by the target group; momentum teacher 0); 5 [concurrent] (momentum teacher 3, layer-averaged targets 1); 17 in-window studies excluded as brain-recording, separation, enhancement, synthesis, translation or analysis work; unclassified 1. Same-group prior outside the boundary: data2vec (2022-02; momentum teacher, top-K targets; reference 7 of the target). Read in full: [[5]](#ref-5) (prior), [[6]](#ref-6) (prior), [[9]](#ref-9) (prior), [[2]](#ref-2) ([concurrent]), [[4]](#ref-4) (state of the art). Known-item recall 1.0.
- M02, audio-knowledge-transfer-to-video. Inclusion rule: video-only input at test, with paired audio or a speech model used in training to enrich the visual model (distillation, audio memory, audio-target regression, audio-teacher latents, shared-encoder pre-training on audio-derived targets); audio-visual models needing audio at test excluded. Counts: 31 unique studies slot-filled for M02; 54 unique studies by term search (all years). After screening: 13 prior studies (distillation from an audio or speech model 6, shared-encoder audio-visual pre-training 3, audio memory 2, audio-target regression 2); 5 [concurrent] (audio-teacher latents 1, audio-visual teacher 1); 6 excluded; unclassified 1. Read in full: [[7]](#ref-7) (prior), [[3]](#ref-3) ([concurrent]), [[2]](#ref-2) ([concurrent]), [[4]](#ref-4) (state of the art). Known-item recall 1.0.
- M12, lrs3-visual-only-wer. Inclusion rule: visual-only WER on the LRS3 test set, any training regime; audio-only and audio-visual rows, surveys and the corpus paper excluded. Counts: 6,960 unique studies slot-filled for M12; 258 unique studies by term search (all years). Prior systems: 21; run-spread hits 6, among them [[6]](#ref-6) (five fine-tuning runs) and [[8]](#ref-8) (ten runs); same-group priors [[5]](#ref-5) and its robust variant report none. Read in full: [[6]](#ref-6) (prior), [[8]](#ref-8) (prior), [[4]](#ref-4) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lian, J., Baevski, A., Hsu, W., Auli, M. “AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2023, 1-8. doi:[10.1109/ASRU57964.2023.10389642](https://doi.org/10.1109/ASRU57964.2023.10389642). arXiv:[2302.06419](https://arxiv.org/abs/2302.06419). [wiki: arxiv-2302.06419](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06419/article.md)
2. <a id="ref-2"></a>Zhang, J., Wan, G., Ling, Z., Pan, J., Gao, J., Liu, C. “Self-Supervised Audio-Visual Speech Representations Learning by Multimodal Self-Distillation.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095029](https://doi.org/10.1109/ICASSP49357.2023.10095029). arXiv:[2212.02782](https://arxiv.org/abs/2212.02782). [concurrent] [wiki: arxiv-2212.02782](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.02782/article.md)
3. <a id="ref-3"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
4. <a id="ref-4"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
5. <a id="ref-5"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
6. <a id="ref-6"></a>Hsu, W., Shi, B. “u-HuBERT: Unified Mixed-Modal Speech Pretraining and Zero-Shot Transfer to Unlabeled Modality.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022, 35, 21157-21170. doi:[10.52202/068431-1538](https://doi.org/10.52202/068431-1538). arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
9. <a id="ref-9"></a>Zhang, Z., Zhang, J., Zhang, J., Wu, M., Fang, X., Dai, L. “Learning Contextually Fused Audio-Visual Representations for Audio-Visual Speech Recognition.” *arXiv*, 2022. arXiv:[2202.07428](https://arxiv.org/abs/2202.07428). [wiki: arxiv-2202.07428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.07428/article.md)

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
- [`components/M03/self-supervised-pretraining.csv`](../../components/M03/self-supervised-pretraining.csv): M03 topic "self-supervised-pretraining", every candidate paper with its decision (1526 slot-filled, 123 pattern match, usual design in 31, 3 read in full)
- [`components/M12/lrs3-visual-only-wer.csv`](../../components/M12/lrs3-visual-only-wer.csv): M12 topic "lrs3-visual-only-wer", every candidate paper with its decision (6960 slot-filled, 258 pattern match, usual design in 18, 1 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck (M06) and AV contrastive alignment (M02) are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
