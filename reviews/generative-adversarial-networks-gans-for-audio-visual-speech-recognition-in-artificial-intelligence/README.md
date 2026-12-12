# Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT

Yibo He, Kah Phooi Seng, Li Minn Ang. Information 14(10):575, 2023. [doi:10.3390/info14100575](https://doi.org/10.3390/info14100575)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2, LRS3 overt speech; LRW subset | Recorded speech video corpora |  | ● Standard (Public broadcast and TED corpora.) |
| M02 Teacher signal | Character transcripts (CTC) | Transcript supervision |  | ● Standard (As in the TM-CTC source.) |
| M03 Train / calibrate | Curriculum, 5 dB noise mix, MV-LRS front end | Curriculum and noise mixing |  | ● Standard (Restates the public TM-CTC reproduction; runs not stated.) |
| M04 Use-time act | Overt speech | Overt speech |  | ● Standard (Audio-visual recognition of voiced speech.) |
| M05 Sensing | Camera video and microphone | Camera and microphone |  | ● Standard (Corpus recordings.) |
| M06 Decoding | GFP-GAN restoration of mouth crops; Wav2Lip variant | No generative step on the video | 383 of 389 | ● Standard (Generated or frontalised input video predates it (6 earlier studies); GFP-GAN restoration is a new generator in that design, its gain not shown beyond baseline drift.) |
| M07 Runtime aids | Beam search with external LM | Beam search with LM |  | ● Standard (As in the TM-CTC source.) |
| M08 Output | Text | Text |  | ● Standard (Transcripts.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus test sets; LRW random subset | Official test splits |  | ✕ Not reported (LRW subset size and selection not stated.) |
| M12 Evaluation | WER, one value per system | Test-set WER |  | ✕ Not reported (No repeated runs; baseline source not stated; test noise level not given.) |
| M13 Hardware & limits | Training hours as energy proxy | Device measurements |  | ✕ Not reported (No energy or on-device latency measured; storage figure contradicts itself.) |

</details>

## Verdict

At publication the best system here, TM-CTC on GFP-GAN restored mouth crops, reached 6.8% WER on LRS2 and 8.0% on LRS3 (clean audio-visual, beam search with a language model) [[1]](#ref-1), behind 3.7% and 2.3% trained on LRW and LRS data [[2]](#ref-2) (1.5% and 0.9% with added automatically labelled data [[3]](#ref-3)) and, on LRS3, behind the 7.2% of the 2018 TM-seq2seq model trained on the same MV-LRS and LRS data [[4]](#ref-4); the best today are 1.4% on LRS2 [later] [[5]](#ref-5) and 0.68% on LRS3 [later] [[6]](#ref-6). The one changed component, a generative step on the video before the recogniser (M06), is standard: six earlier recognisers already synthesise or regenerate their input or training video, including GAN frontalizers before an LRW lip reader [[7]](#ref-7), synthetic lip video for training [[8]](#ref-8) and the authors' own uncited Wav2Lip pipeline [[9]](#ref-9), and GFP-GAN face restoration is a new generator in that design. Its gain is not established: on LRS2 it is 0.2 to 0.4 WER points clean and 0.4 to 0.9 with noise, the same order as the shift of the group's own TM-CTC baseline between its two 2023 papers (0.1 to 0.2 clean, 0.9 to 1.9 with noise)<!--calc-->, and on LRS3 it is measured against a baseline weaker than the TM-CTC result of the recogniser's source [[4]](#ref-4). The energy-efficiency claim rests on training hours and on a storage figure that contradicts itself (§4.5).

## Against the field, component by component

### M06 Processing: generative restoration of the lip video before recognition

**Usual approach:** the recogniser takes the cropped mouth or face region of the corpus video with no generative model on the frames: 383 of 389 earlier recognisers (Appendix), including the TM-CTC source [[4]](#ref-4). The paper passes the 112 × 112 mouth crops through GFP-GAN at scaling factor 1 (§4.2) and, as a variant, trains on Wav2Lip-regenerated video (§3.3).

**State of the art:** the best clean audio-visual results, none with restored frames, are 0.68% WER on LRS3 with 1,759 h of LRS3 and VoxCeleb2 (2026, [later]) [[6]](#ref-6) and 1.4% on LRS2 (2024, [later]) [[5]](#ref-5), against the paper's 8.0% and 6.8% (Tables 2–3).

Six earlier studies generate the video the recogniser sees: virtual frontal views [[10]](#ref-10), GAN-generated lip videos for unseen classes [[11]](#ref-11), 3DMM-rendered training poses [[12]](#ref-12), frontalizers, two GAN-based, before an LRW lip reader [[7]](#ref-7), the authors' Wav2Lip pipeline [[9]](#ref-9) and speech-driven synthetic lip video [[8]](#ref-8) (Appendix). None uses face restoration or super-resolution, so GFP-GAN is a new generator in an existing design: standard. The Wav2Lip variant repeats earlier work: its rows in Tables 2 and 3 equal the Sensors rows to the decimal [[9]](#ref-9), and it is worse than the baseline in all 12 cells of Tables 2, 3 and 6, against the conclusion that the GAN architecture "improved on the performance of the AVSR framework" (§6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3 overt speech; LRW subset | Recorded speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts (CTC) | Transcript supervision | – | standard |
| M03 Training and adaptation | Curriculum, 5 dB noise mix, MV-LRS front end | Curriculum and noise mixing | – | standard |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | Camera video and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | GFP-GAN restoration of mouth crops; Wav2Lip variant | No generative step on the video (383) | [[6]](#ref-6) (2026): LRS3 clean AV WER 0.68% | standard |
| M07 Lexicon and LM | Beam search with external LM | Beam search with LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus test sets; LRW random subset | Official test splits | – | not reported |
| M12 Evaluation | WER, one value per system | Test-set WER | – | not reported |
| M13 Device and cost | Training hours as energy proxy | Device measurements | – | not reported |

## Where the claims outrun the evidence

- **The face-restoration gain is the size of the baseline's own drift.** On LRS2 the paper's TM-CTC baseline reads 10.6% and 7.0% clean, 30.3% and 22.8% with noise (Table 2); the same authors reported 10.8% and 7.1% clean, 32.2% and 23.7% with noise eight months earlier [[9]](#ref-9). Cell by cell the baseline moved 0.2 and 0.1 points clean and 1.9 and 0.9 with noise, against GFP-GAN gains of 0.4 and 0.2 clean and 0.9 and 0.4 with noise<!--calc-->; the Wav2Lip rows did not move. The public TM-CTC reproduction whose curriculum and batch-halving rule §4.2 restates releases an audio-visual model at 10.3% and 6.8% on clean LRS2, the GFP-GAN beam-search value, and 29.1% and 22.1% at 0 dB noise, below the GFP-GAN noisy rows of unstated SNR [[13]](#ref-13). No repeated runs are reported, and the baseline's source is not stated.
- **The LRS3 gain is against a weak baseline.** The LRS3 baseline gives 10.8% with the language model (Table 3), while the TM-CTC audio-visual model of the recogniser's source reached 7.5% on the same test set [[4]](#ref-4); the GFP-GAN system at 8.0% does not reach it, while on LRS2 the same baseline (7.0%) beats the source's 8.2% [[4]](#ref-4).
- **Train or test.** The abstract, repeating the Sensors abstract [[9]](#ref-9), says "testing was performed using the original data", while §4.2 feeds every cropped sequence through GFP-GAN.
- **Noise conditions.** Training adds 5 dB noise (§4.2) and the test level is not given (§4.4), so the noisy rows do not compare with 0 dB results [[4]](#ref-4).
- **Energy and storage.** Energy efficiency is measured as training time (§4.5), and the pipelines with an added GAN stage train faster than the baseline (72 h against 96 h, clean LRS2, Table 4), unexplained. A 400 KB sequence against 160 KB collected is called a 37% storage reduction (§4.5), though 400 KB is 2.5 times 160 KB and the formula given, ((512 × 8)/1024) × 10, yields 40<!--calc-->. Federated learning (§5.1) is not tested.
- **LRW.** WER on randomly selected LRW samples (Table 6) comes without the sample size; the authors concede that robustness and transfer to other devices remain open (§6).

## What the field needs next

- M06: test face restoration on degraded video (low resolution, compression, blur) against repeated runs on untouched crops, restoring training and test video in separate arms.
- M13: measure energy and latency of inference on an embedded device, not training hours on a server GPU.

## Questions for the authors

- Were the TM-CTC baseline rows of Tables 2 and 3 retrained, and why do they differ from the Sensors values while the Wav2Lip rows are identical?
- Was GFP-GAN applied to the test videos, the training videos, or both?
- What noise type and SNR were used for the "added noise" test condition?

## Appendix: literature search

M06, lip-video-generative-restoration-before-recognition (generative restoration of the lip video before recognition). Inclusion rule: lip-reading and audio-visual speech recognisers with an error-rate or accuracy result, among studies whose record names lip reading, visual speech recognition or AVSR, merged by title and dated against 2023-10 (prior before 2023-04; [concurrent] 2023-04 to 2024-04). Design compared: a generative model applied to the video before the recogniser (face restoration, super-resolution, deblurring, frontalization or view synthesis, or synthetic or regenerated lip video). Excluded: talking-face generators without a recogniser, audio-visual enhancement without transcription, ordinary cropping and augmentation, and records matched only by a main-text keyword.

- Counts: 7,345 unique studies with the processing slot filled; 1,049 unique studies match the recogniser terms; 970 further records match only the main-text keywords.
- Population: 389 prior recognisers (unique by title), 43 with unresolved month, 55 [concurrent], 31 from 2024 without a month, 201 [later].
- Usual design: no generative step on the video, 383 of 389 prior recognisers, tier pattern match (main-text keyword matches, upper bound for presence). Keywords: super-resolution, face restoration, GFP-GAN, deblurring, Wav2Lip, frontalization, 3DMM, view or pose synthesis, synthetic lip or talking-face video, lip or facial animation; 58 prior or unresolved recognisers match, read at the matching passage.
- Designs found (6): [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[7]](#ref-7), [[9]](#ref-9), [[8]](#ref-8). Face restoration or super-resolution of the input frames: 0.
- Recall samples: 30 keyword-only records outside the population (seed 1) with the first keyword set, and 30 of 51 records outside the population matching the frontalization and synthetic-video terms (seed 1), read at the matching passage; the second sample held another version of [[12]](#ref-12) and one [later] generator, no further earlier design.
- Known-item recall: 1.0 (2 of 2 seeds: [[4]](#ref-4), [[3]](#ref-3)).
- Read in full or at the reporting passage: [[9]](#ref-9), [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[12]](#ref-12), [[11]](#ref-11), [[10]](#ref-10) (prior); [[3]](#ref-3) (prior, standing); [[5]](#ref-5), [[6]](#ref-6) (state of the art); [[13]](#ref-13) (results and training notes).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>He, Y., Seng, K. P., Ang, L. M. “Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT.” *Information*, 2023, 14(10), 575. doi:[10.3390/info14100575](https://doi.org/10.3390/info14100575). Target. [wiki: doi-10.3390-info14100575](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-info14100575/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; best earlier LRS2/LRS3 audio-visual result with public LRW and LRS training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best earlier LRS2/LRS3 audio-visual result with added automatically labelled data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; source of the TM-CTC recogniser; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md)
5. <a id="ref-5"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later; best LRS2 clean audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
6. <a id="ref-6"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Later; best LRS3 clean audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms) [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
7. <a id="ref-7"></a>Kang, Z., Horaud, R., Sadeghi, M. “Robust Face Frontalization For Visual Speech Recognition.” *2021 IEEE/CVF International Conference on Computer Vision Workshops (ICCVW)*, 2021, 2485-2495. doi:[10.1109/ICCVW54120.2021.00281](https://doi.org/10.1109/ICCVW54120.2021.00281). Prior; deciding prior for M06 (frontalizers, two GAN-based, applied to the frames before an LRW lip reader). [wiki: hal-3326002-frontal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-3326002-frontal/article.md)
8. <a id="ref-8"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Prior; deciding prior for M06 (speech-driven synthetic lip video as VSR training data). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
9. <a id="ref-9"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; same authors; deciding prior for M06 (Wav2Lip-regenerated training video with TM-CTC). [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
10. <a id="ref-10"></a>Estellers, V., Thiran, J. “Multipose Audio-Visual Speech Recognition.” *Zenodo*, 2012. doi:[10.5281/zenodo.42298](https://doi.org/10.5281/zenodo.42298). Prior; deciding prior for M06 (virtual frontal views generated before recognition). [wiki: doi-10.5281-zenodo.42298](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.42298/article.md)
11. <a id="ref-11"></a>Kumar, Y., Sahrawat, D., Maheshwari, S., Mahata, D., Stent, A., Yin, Y., et al. “Harnessing GANs for Zero-Shot Learning of New Classes in Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(03), 2645-2652. doi:[10.1609/aaai.v34i03.5649](https://doi.org/10.1609/aaai.v34i03.5649). arXiv:[1901.10139](https://arxiv.org/abs/1901.10139). Prior; deciding prior for M06 (GAN-generated lip videos as VSR training data). [wiki: arxiv-1901.10139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1901.10139/article.md)
12. <a id="ref-12"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *ICASSP 2020 - 2020 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). Prior; deciding prior for M06 (3DMM-synthesised training faces for LRW). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
13. <a id="ref-13"></a>smeetrs “deep_avsr: A PyTorch reproduction of the TM-CTC model of Deep Audio-Visual Speech Recognition.” *GitHub repository smeetrs/deep_avsr*, 2020. <https://github.com/smeetrs/deep_avsr> Prior; public TM-CTC reproduction on LRS2 with released weights and test WERs.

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
- [`components/M06/lip-video-generative-restoration-before-recognition.csv`](../../components/M06/lip-video-generative-restoration-before-recognition.csv): M06 topic "lip-video-generative-restoration-before-recognition", every candidate paper with its decision (7345 slot-filled, 1049 pattern match, usual design in 385, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-CPL: Continuous Pseudo-Labeling for Audio-Visual Speech Recognition](../av-cpl-continuous-pseudo-labeling-for-audio-visual-speech-recognition/) (2023). Well below the best LRS3 lip-reading result of its time (45.3% vs 23.1% WER); new in relabelling unlabelled video during training, but with no shown accuracy gain over offline labelling.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AV-TranSpeech: Audio-Visual Robust Speech-to-Speech Translation](../av-transpeech-audio-visual-robust-speech-to-speech-translation/) (2023). First direct speech-to-speech translation from lip and audio-visual input (45.2 / 33.6 BLEU), since passed by AV2AV (50.9 / 41.4); low-resource gains rest on extra audio data and pre-training.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
