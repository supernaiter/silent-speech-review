# Towards Accurate Lip-to-Speech Synthesis in-the-Wild

Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. · ACM Multimedia (MM '23) · 2023 · [doi:10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787) · [arXiv:2403.01087](https://arxiv.org/abs/2403.01087)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRS2, LRS3, TIMIT video | Recorded speech video |  | ● Standard (English only (Sec. 6).) |
| M02 Teacher signal | Mel targets from paired audio, L1 loss | Paired-audio targets |  | ● Standard (Text via the lip reader.) |
| M03 Train / calibrate | Frozen VTP lip reader; seeds not stated | Task-specific training |  | ● Standard (VTP trained with text.) |
| M04 Use-time act | Overt speech, audio removed | Silent or overt |  | ● Standard (ALS demo: text WER only.) |
| M05 Sensing | Face video plus 1-s voice clip | Camera video |  | ● Standard (Clip source not stated.) |
| M06 Decoding | Video queries over phonemes, fixed upsampling | Neural Dubber aligner | 1 of 1 | ● Standard (Table 4 duplicates a Table 3 row.) |
| M07 Runtime aids | VTP lip-reader text at inference | Video only | 105 of 109 | ● Standard (Route run earlier by Hueber et al. and as a 2022 baseline.) |
| M08 Output | BigVGAN waveform | Neural vocoder |  | ● Standard (Pretrained vocoder.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline.) |
| M11 Eval reference | Corpus transcripts and official splits | Corpus references |  | ● Standard (Official splits.) |
| M12 Evaluation | PESQ, STOI, ESTOI, LSE, MOS; no WER | Recognizer content measure | 3 of 4 | ▼ Behind (Cascade rated more intelligible (Table 2).) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (No latency.) |

</details>

## Verdict

At publication in October 2023 this system [[1]](#ref-1) was the best video-to-speech system on in-the-wild sentences by the intrusive measures: LRS3 STOI 0.58 and ESTOI 0.37 against 0.507 and 0.271 for SVTS trained on LRS3 alone (0.530 and 0.313 with VoxCeleb2 added) [[2]](#ref-2), LRS2 0.65 and 0.47 against 0.526 and 0.341 for Multi-task L2S [[3]](#ref-3); today it trails the best system in the one table that re-runs it, 23.1% LRS3 word error against 21.2% for LipAdapter [[4]](#ref-4) ([later]). Both changed components are standard in design: synthesis driven by lip-reader text (M07) was run in the wild as a baseline by the same group in 2022 with the same lip reader [[5]](#ref-5) and in the lab by Hueber et al. [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), and the visual text-to-speech aligner (M06) is the Neural Dubber aligner [[9]](#ref-9). The gain needs both parts: with Deep Lip Reading text the pipeline falls to LRS2 ESTOI 0.22 (Table 3), and with VTP text but no video conditioning to 0.02 (Table 1). Evaluation (M12) is behind: the claim to the "most accurate" speech rests on time-aligned STOI and ESTOI, on which the unsynchronized text-to-speech cascade scores near zero although listeners rate it more intelligible (Table 2); ReVISE [[10]](#ref-10) is not compared.

## Against the field, component by component

### M07 Lexicon and LM: lip-reader text at use time

**Usual approach:** 105 of 109 earlier video-to-speech studies synthesize from the video alone (Appendix). Three studies by Hueber et al. [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) decode phones from tongue ultrasound and lip video of one or two speakers and synthesize from them, with durations from the recognizer; Hegde et al. 2022 [[5]](#ref-5) fed text from the same VTP lip reader to a multi-speaker TTS as a baseline, LRS2 STOI 0.11 (Table 3). This paper adds video conditioning to that route.

**State of the art:** LipAdapter (2026, [later]) reaches 21.2% LRS3 word error in a table that re-runs this paper at 23.1% [[4]](#ref-4); SLD-L2S (2026, [later]) re-scores LipVoicer [[11]](#ref-11) ([concurrent]) at 20.62% [[12]](#ref-12).

The premise that "the current lip-to-speech works directly generate speech from the lips" (Sec. 3.1.1) overlooks the group's own 2022 baseline and Hueber et al., who stalled at 60% phone accuracy [[6]](#ref-6). Table 3 shows the output tracking the lip reader on LRS2: ESTOI 0.22 with Deep Lip Reading text (51.3% WER), 0.40 with AV-HuBERT (46.1%), 0.47 with VTP, 0.50 with ground truth. The comparison is not label-matched: VTP was trained with text on LRS2 and LRS3 together (Sec. 3.3.3; conceded in Sec. 6), Multi-task L2S with text only as a loss on one corpus [[3]](#ref-3). Verdict: standard, because the route has earlier designs (Appendix); the advance comes from pairing it with the video-conditioned aligner.

### M06 Processing and decoding: visual text-to-speech aligner

**Usual approach:** Neural Dubber [[9]](#ref-9), cited by the paper, already lets video states query phoneme encodings by scaled dot-product attention, upsamples by the fixed video-to-mel ratio and drops the duration predictor (Appendix).

**State of the art:** LipAdapter (2026, [later]) aligns predicted text to video into a frozen text-to-speech model, 21.2% against 23.1% LRS3 word error [[4]](#ref-4).

The paper calls this alignment "the most important step" (Sec. 3.2.2). The ablation meant to support the VTP features does not, because its face-crop row is identical to the Deep Lip Reading row of Table 3 (Table 4). Verdict: standard.

### M12 Evaluation: no content measure on the synthesized speech

**Usual approach:** 3 of 4 earlier studies that synthesize from silent LRS2 or LRS3 video score content with a recognizer: word error in ReVISE [[10]](#ref-10) and Multi-task L2S [[3]](#ref-3), DeepSpeech distances in Hegde et al. 2022 [[5]](#ref-5) (Appendix). This paper reports PESQ, STOI, ESTOI and SyncNet scores only.

**State of the art:** SLD-L2S (2026, [later]) scores every system with one recognizer (AUTO-AVSR), LipVoicer lowest at 20.62% [[12]](#ref-12); the earliest prior to report LRS3 word error was ReVISE (2022), 33.9% with a recognizer at 5.6% on real audio [[10]](#ref-10).

This undoes the Table 1 caption's "most accurate (STOI, ESTOI)": the cascade scores LRS3 ESTOI 0.01, yet listeners rate it more intelligible (3.61 against 3.49, Table 2), as the authors concede (Sec. 4.2), though lower on content clarity (2.87 against 3.52). The undone conclusion is "most accurate" against the cascade and ReVISE, not the advance over Multi-task L2S, which a later word-error re-run confirms [[4]](#ref-4). In 2022 the same group called PESQ and STOI "not ideal" and found the cascade best on content distances [[5]](#ref-5); the 2023 paper drops them. Verdict: behind (best comparable work: ReVISE and Multi-task L2S).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRS2, LRS3, TIMIT video | Recorded speech video | – | standard |
| M02 Training-only supervision | Mel targets from paired audio, L1 loss | Paired-audio targets | – | standard |
| M03 Training and adaptation | Frozen VTP lip reader; seeds not stated | Task-specific training | – | standard |
| M04 Use-time action | Overt speech, audio removed | Silent or overt | – | standard |
| M05 Sensors | Face video plus 1-s voice clip | Camera video | – | standard |
| M06 Processing and decoding | Video queries over phonemes, fixed upsampling | Neural Dubber aligner (1) | [[4]](#ref-4): LRS3 WER 21.2% | standard |
| M07 Lexicon and LM | VTP lip-reader text at inference | Video only (105) | [[4]](#ref-4): LRS3 WER 21.2% (target 23.1%) | standard |
| M08 Output | BigVGAN waveform | Neural vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and official splits | Corpus references | – | standard |
| M12 Evaluation | PESQ, STOI, ESTOI, LSE, MOS; no WER | Recognizer content measure (3) | [[12]](#ref-12): one recognizer for all rows, LRS3 WER 20.62% | behind |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Outperforms the existing multi-speaker lip-to-speech models by a significant margin" (Sec. 1) leaves out ReVISE, earlier on the same LRS3 test set [[10]](#ref-10).
- Inconsistencies: Table 4 repeats a Table 3 row; the AV-HuBERT WER is 46.6 in Sec. 5 and 46.1 in Table 3; Table 1 gives Multi-task L2S LRS3 STOI 0.48 where [[3]](#ref-3) reports 0.497 (its Table 3).
- The ALS demonstration (Sec. 4.3) gives only a lip-to-text WER of about 37%, no speech measure.

## What the field needs next

- M12: word error under one public recognizer for this system, the cascade and ReVISE on LRS3.
- M07: the Table 3 sweep with the visual TTS also trained on lip-reader text.
- M06: Table 4 rerun with real face-crop features.

## Questions for the authors

- Is the visual TTS trained on ground-truth transcripts or on lip-reader output?
- Is the one-second reference audio (Sec. 3.2.2) cut from the test utterance itself?
- Which Table 4 values belong to the face-crop model?

## Appendix: literature search

**M07 lip-reader-text-guidance-for-video-to-speech.** Inclusion rule: the video-to-speech population of this topic table (165 unique studies by pattern match, 119 slot-filled), classified by whether text or phones recognized from the input are used at inference to drive synthesis; text used only as a training loss or as an evaluation reference does not count. Merged by title into 163 studies and dated against the target (first public 2023-10; prior before 2023-04): 109 prior, 20 [concurrent], 33 later; empty index years resolved from the first page. Keyword matches over the main text (a sentence naming lip reading, visual or phone recognition, phonetic decoding or transcription together with synthesis, TTS, unit selection or a vocoder): 41 prior studies, each given an include or exclude decision. Included: Hueber et al. 2008, 2012 and 2016 (tongue ultrasound and lip video, one or two speakers) and Hegde et al. 2022 (VTP text into a multi-speaker TTS, run as a baseline). Usual design: synthesis from the video alone, 105 of 109 prior studies (pattern match). Known-item recall of the keyword rule: 1.0 (4 of 4). Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10), [[5]](#ref-5), [[4]](#ref-4); LipVoicer [[11]](#ref-11) is [concurrent].

**M06 text-and-video-to-speech-decoder.** Inclusion rule: studies that synthesize speech from talking-face or lip video together with text, a given script or lip-reader text; plain video-to-speech, talking-head generation and recognition are excluded. Counts: 9 unique studies by pattern match, 7 included plus AlignDiT; dated against 2023-10: none prior with source text in the collection, LipVoicer [concurrent], the rest later. Prior dubbing systems known by name: Neural Dubber, More than Words, HPMDubbing, VisualTTS; Neural Dubber read from its arXiv version [[9]](#ref-9). Usual design: video-frame queries over phonemes with fixed upsampling, 1 of 1 prior system read. Known-item recall (LipVoicer, LipAdapter, Watch Your Speech, the target): 1.0 (4 of 4).

**M12 video-to-speech-output-evaluation.** Inclusion rule: the same video-to-speech population (165 unique studies by pattern match), classified by how synthesized speech is evaluated. Dated against 2023-10: of the 109 prior studies, 4 synthesize from silent LRS2 or LRS3 sentence video (SVTS, Hegde et al. 2022, ReVISE, Multi-task L2S); 3 of the 4 report a recognizer-based content measure (confirmed): word error in ReVISE and Multi-task L2S, and distances in the feature space of the DeepSpeech recognizer (FDSD, KDSD) in Hegde et al. 2022. Known-item recall (SVTS, ReVISE, Multi-task L2S, Hegde et al. 2022): 1.0 (4 of 4). Read: [[10]](#ref-10), [[3]](#ref-3), [[5]](#ref-5), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hegde, S., Mukhopadhyay, R., Jawahar, C. V., Namboodiri, V. “Towards Accurate Lip-to-Speech Synthesis in-the-Wild.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 5523-5531. doi:[10.1145/3581783.3611787](https://doi.org/10.1145/3581783.3611787). arXiv:[2403.01087](https://arxiv.org/abs/2403.01087). Target. ACM version online 26 Oct 2023; arXiv v1 2 Mar 2024. [wiki: arxiv-2403.01087](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01087/article.md)
2. <a id="ref-2"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
3. <a id="ref-3"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
4. <a id="ref-4"></a>Ghosh, S., Jawahar, C. V., Namboodiri, V. “LipAdapter: Text-to-Video Alignment is All You Need for Lip-to-Speech.” *Proc. Interspeech 2026*, 2026, 3548-3552. doi:[10.21437/Interspeech.2026-518](https://doi.org/10.21437/Interspeech.2026-518). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipadapter-text-to-video-alignment-is-all-you-need-for-lip-to-speech) [wiki: isca-ghosh26b-lipadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b-lipadapt/article.md) [wiki: isca-ghosh26b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ghosh26b_interspeech/article.md)
5. <a id="ref-5"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 6250-6258. doi:[10.1145/3503161.3548081](https://doi.org/10.1145/3503161.3548081). arXiv:[2209.00642](https://arxiv.org/abs/2209.00642). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild) [wiki: arxiv-2209.00642](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.00642/article.md)
6. <a id="ref-6"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a segmental vocoder driven by ultrasound and optical images of the tongue and lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/Interspeech.2008-527](https://doi.org/10.21437/Interspeech.2008-527). [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md) [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md)
7. <a id="ref-7"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int) [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md)
8. <a id="ref-8"></a>Hueber, T., Bailly, G. “Statistical conversion of silent articulation into audible speech using full-covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
9. <a id="ref-9"></a>Hu, C., Tian, Q., Li, T., Wang, Y., Wang, Y., Zhao, H. “Neural Dubber: Dubbing for Videos According to Scripts.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2110.08243](https://arxiv.org/abs/2110.08243).
10. <a id="ref-10"></a>Hsu, W., Remez, T., Shi, B., Donley, J., Adi, Y. “ReVISE: Self-Supervised Speech Resynthesis with Visual Input for Universal and Generalized Speech Regeneration.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18796-18806. doi:[10.1109/CVPR52729.2023.01802](https://doi.org/10.1109/CVPR52729.2023.01802). arXiv:[2212.11377](https://arxiv.org/abs/2212.11377). [wiki: arxiv-2212.11377](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.11377/article.md)
11. <a id="ref-11"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
12. <a id="ref-12"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)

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
- [`components/M06/text-and-video-to-speech-decoder.csv`](../../components/M06/text-and-video-to-speech-decoder.csv): M06 topic "text-and-video-to-speech-decoder", every candidate paper with its decision (7345 slot-filled, 9 pattern match, usual design in 5, 4 read in full)
- [`components/M07/lip-reader-text-guidance-for-video-to-speech.csv`](../../components/M07/lip-reader-text-guidance-for-video-to-speech.csv): M07 topic "lip-reader-text-guidance-for-video-to-speech", every candidate paper with its decision (119 slot-filled, 165 pattern match, usual design in 150, 7 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
