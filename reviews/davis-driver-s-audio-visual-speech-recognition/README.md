# DAVIS: Driver's Audio-Visual Speech Recognition

Denis Ivanko, Dmitry Ryumin, Alexey Kashevnik, Alexandr Axyonov, Andrey Kitenko, Igor Lashkov, Alexey Karpov. Proc. Interspeech 2022, pp. 1141-1142, 2022. [ISCA archive](https://www.isca-archive.org/interspeech_2022/ivanko22_interspeech.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | RUSAVIC: 20 drivers speaking scripted commands in real driving | Recordings made for the study; in-car corpora also simulate noise [@dai2022ciavsr] |  | ● Standard (Own corpus from the group's earlier papers.) |
| M02 Teacher signal | Separate audio and video models, each trained on command labels | Command labels per modality |  | ● Standard (No cross-modal training signal.) |
| M03 Train / calibrate | Not stated | Training split and selection data stated |  | ✕ Not reported (No split, epochs or selection data.) |
| M04 Use-time act | Driver speaks a command; Vosk voice detection cuts the utterance | Voice-activity or push-to-talk segmentation |  | ● Standard (Segmentation from audio only.) |
| M05 Sensing | Camera at 30 fps, 1280x720, plus 16 kHz microphone | One camera and one microphone |  | ● Standard (Training corpus recorded at 60 fps, 1920x1080.) |
| M06 Decoding | 3DResNet-18 + BiLSTM lip reader, separate ASR, utterance-level weighting by driving context | No use-time reliability estimate in the fusion, of 135 earlier recognisers | 120 of 135 | ● Standard (Context inputs given without mapping or result.) |
| M07 Runtime aids | Closed set of 62 commands | Closed command set for in-car tasks [@dai2022ciavsr] |  | ● Standard (Fixed dictionary, selectable in settings.) |
| M08 Output | One of 62 commands, shown as text | Command label |  | ● Standard (Overlay of the last recognised phrase.) |
| M09 Confirmation | Recognised phrase shown on screen; no confirmation described | Display of the result |  | ● Standard (No commit step described.) |
| M10 Correction | Not described | Rejection or undo for misrecognised commands |  | ✕ Not reported (Commands act on car systems.) |
| M11 Eval reference | Scripted command text | Prompted text as reference |  | ● Standard (Scripted corpus prompts.) |
| M12 Evaluation | No accuracy, split or condition reported | Accuracy or error rate on held-out speakers [@dai2022ciavsr; @axyonov2023neural] |  | ✕ Not reported (Abstract's performance claim has no number.) |
| M13 Hardware & limits | In-car app with GUI; hardware and latency not stated | Hardware and latency stated |  | ✕ Not reported (Real-time factor 0.183 reported later for lip reading alone [@axyonov2023neural].) |

</details>

## Verdict

DAVIS [[1]](#ref-1) reports no accuracy, error rate or test split, so on its task, 62 driver commands in a moving car, it has no standing at publication or today: the group's [concurrent] corpus paper gives 64.09% for lip reading and 87.26% for audio on these commands with an 80/20 split [[2]](#ref-2), and the group's [later] fusion system reaches 98.65% audio-visual against 95.61% audio and 83.46% video [[3]](#ref-3). The one changed component, fusion weighted by driving context, is standard: reliability-guided stream weighting appears in 10 of 135 earlier audio-visual recognisers from 2000 to 2021 (Appendix) [[4]](#ref-4), [[5]](#ref-5), and the new inputs, vehicle speed and music, come with no mapping or result. The abstract's "rather high performance" and its video-only feasibility claim rest on no number in this paper.

## Against the field, component by component

### M06 Processing and decoding: context-weighted decision fusion

**Usual approach:** by keyword-based labels, 120 of 135 earlier audio-visual recognisers fuse with no use-time reliability estimate; 10 of 135 weight streams by reliability, from stream confidence measures [[4]](#ref-4) to a fusion network driven by SNR, face-detector confidence and other reliability measures [[5]](#ref-5) (Appendix). DAVIS weights utterance-level hypotheses of a separate lip reader and recogniser, toward audio when "the angle of the face in relation to the camera is large or the video is dark / overexposed" and toward video as noise rises (Sec. 2), and adds vehicle speed and presence of music to the inputs.

**State of the art:** on the 62 commands the same group's cross-modal-attention fusion (2024) reaches 98.65%, concatenation 98.63%, audio 95.61% and video 83.46% [[3]](#ref-3) [later]; its video rows equal those of [[6]](#ref-6) [later], whose test set is three drivers unseen in training. AVCRFormer reports 98.87% without a stated split [[7]](#ref-7) [later]. Fusion over audio alone is thus worth about 3 points on this task<!--calc-->, the comparison DAVIS omits; CI-AVSR, recorded outside a car with car noise added, points the same way, 12.75% to 7.19% character error [[8]](#ref-8).

The rationale is the prior one: lighting favours video and SNR favours audio [[5]](#ref-5). Yu et al.'s weights change per frame and are learnt; DAVIS's change per utterance, come from the group's earlier algorithm (ref. 12), and are not stated to be fitted or hand-set. Vehicle speed and music presence are not among the inputs of the two read priors, and the group's corpus already stores vehicle speed, noise level and driver state with every recording [[9]](#ref-9), so the test was available but is not reported. Verdict: standard: the design predates DAVIS, including the group's own 2018 algorithm, and the new inputs carry no measured effect.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | RUSAVIC: 20 drivers speaking scripted commands in real driving | Recordings made for the study; in-car corpora also simulate noise [[8]](#ref-8) | – | standard |
| M02 Training-only supervision | Separate audio and video models, each trained on command labels | Command labels per modality | – | standard |
| M03 Training and adaptation | Not stated | Training split and selection data stated | – | not reported |
| M04 Use-time action | Driver speaks a command; Vosk voice detection cuts the utterance | Voice-activity or push-to-talk segmentation | – | standard |
| M05 Sensors | Camera at 30 fps, 1280x720, plus 16 kHz microphone | One camera and one microphone | – | standard |
| M06 Processing and decoding | 3DResNet-18 + BiLSTM lip reader, separate ASR, utterance-level weighting by driving context | No use-time reliability estimate in the fusion, of 135 earlier recognisers (120) | 62 RUSAVIC commands, audio-visual: 98.65% [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Closed set of 62 commands | Closed command set for in-car tasks [[8]](#ref-8) | – | standard |
| M08 Output | One of 62 commands, shown as text | Command label | – | standard |
| M09 Confirmation | Recognised phrase shown on screen; no confirmation described | Display of the result | – | standard |
| M10 Correction | Not described | Rejection or undo for misrecognised commands | – | not reported |
| M11 Reference construction | Scripted command text | Prompted text as reference | – | standard |
| M12 Evaluation | No accuracy, split or condition reported | Accuracy or error rate on held-out speakers [[8]](#ref-8), [[6]](#ref-6) | 62 RUSAVIC commands, audio-visual: 98.65% [[3]](#ref-3) | not reported |
| M13 Device and cost | In-car app with GUI; hardware and latency not stated | Hardware and latency stated | – | not reported |

## Where the claims outrun the evidence

- "The obtained results demonstrate rather high performance" (Abstract) cites no result: the paper has no table, accuracy or test condition, Sec. 1 says only that DAVIS "has been experimented and evaluated in some real-world scenarios", and Sec. 3 reduces this to testing "for its functionalities and user interface".
- The video-only feasibility claim (Abstract) borrows its support from the concurrent corpus paper, whose authors call their 64.09% a result with "still a lot of place for improvement" and name adding audio as the next step [[2]](#ref-2); that paper's split is 80/20 and not stated as speaker-disjoint, unlike the later 83.46% [[6]](#ref-6).
- The app records 30 fps at 1280×720 (Sec. 2), while the corpus the models are trained on was recorded at 60 fps and 1920×1080 [[2]](#ref-2); the paper does not say how the mismatch is handled.
- Citations do not support the method (Sec. 2 and References): 3DResNet-18 is credited to a memory-augmented lip-reading paper (ref. 9) rather than its origin, BiLSTM to MobileNetV3 (ref. 10), and the recogniser is "similar to" a driver-behaviour monitoring paper (ref. 11).
- Sec. 1 promises open access to code, data and models; Sec. 3 offers them "by request".

## What the field needs next

- M06: audio-only, video-only, fixed-weight and context-weighted fusion on RUSAVIC's held-out drivers, with and without vehicle speed and music as inputs.
- M12: a speaker-disjoint RUSAVIC protocol used by every system on this task, with accuracy reported per driving condition (parked, moving, windows open).
- M13: latency and real-time factor of the full in-car pipeline, voice detection included, against the 0.183 already reported for lip reading alone [[6]](#ref-6).

## Questions for the authors

- What accuracy does DAVIS reach in audio, video and audio-visual mode, on which drivers and under which driving conditions?
- How are vehicle speed, head angle, SNR and music presence turned into stream weights, and were the weights fitted on data separate from the test drivers?
- How are 30 fps app recordings matched to models trained on 60 fps corpus video?
- What happens when a command is misrecognised: is there confirmation or rejection before it is executed?

## Appendix: literature search

**M06, topic avsr-time-resolved-modality-reliability.** Inclusion rule: the topic table's audio-visual recogniser population with its include decisions, versions merged by title, dated against 2022-09 (prior before 2022-03, [concurrent] to 2023-03); two prior corpus papers without a recogniser excluded (the RUSAVIC corpus design [[9]](#ref-9) and AV@CAR), the target excluded; each prior study keeps the table's label: use-time reliability estimate guides fusion, reliability named only in related work or as fixed weights, or none named; context-driven weights (noise level, lighting, head angle, vehicle speed) count as reliability-guided. Counts (tier: pattern match, unique studies): 349 keyword matches in the topic table, 7,345 slot-filled; dated population 135 prior, 29 [concurrent], 157 [later]. Prior designs: no reliability estimate 120, reliability-guided weighting 10, reliability only in related work or fixed weights 5; [concurrent]: reliability-guided 2 of 29. The topic table labels the target as naming no reliability estimate, since its wording ("weighting algorithm", "rely more on") falls outside the table's keywords; this review labels it reliability-guided. Known-item recall: 1.0 (5 of 5: the two reliability-weighting priors read, CI-AVSR, and two audio-visual recognisers the target cites). Read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6). Read at their results tables: [[3]](#ref-3), [[7]](#ref-7). Same-group work outside the comparison set: Ivanko et al. 2018 (J. Multimodal User Interfaces 12(4)), the weighting algorithm DAVIS uses, prior; Ivanko et al. 2021 (SPECOM, LNCS, speaker-dependent visual command recognition in a vehicle cabin), prior; Ivanko et al. 2022 (EUSIPCO, visual speech recognition in a driver assistance system), the target's ref. 13, [concurrent].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ivanko, D., Ryumin, D., Kashevnik, A., Axyonov, A., Kitenko, A., Lashkov, I., et al. “DAVIS: Driver's Audio-Visual Speech Recognition.” *Proc. Interspeech 2022*, 2022, 1141-1142. <https://www.isca-archive.org/interspeech_2022/ivanko22_interspeech.html> Target. [wiki: isca-ivanko22-davis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ivanko22-davis/article.md) [wiki: isca-ivanko22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ivanko22_interspeech/article.md)
2. <a id="ref-2"></a>Ivanko, D., Axyonov, A., Ryumin, D., Kashevnik, A., Karpov, A. “Multi-Speaker Audio-Visual Corpus RUSAVIC: Russian Audio-Visual Speech in Cars.” *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 2022, 1555-1559. doi:[10.63317/46wjh8y2d29k](https://doi.org/10.63317/46wjh8y2d29k). Concurrent, same group; 64.09% lip reading and 87.26% audio on the 62 RUSAVIC commands, 80/20 split. [concurrent] [wiki: lrec22-rusavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-rusavic/article.md) [wiki: doi-10.63317-46wjh8y2d29k](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.63317-46wjh8y2d29k/article.md)
3. <a id="ref-3"></a>Axyonov, A., Ryumin, D., Ivanko, D., Kashevnik, A., Karpov, A. “Audio-Visual Speech Recognition In-The-Wild: Multi-Angle Vehicle Cabin Corpus and Attention-Based Method.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8195-8199. doi:[10.1109/ICASSP48485.2024.10448048](https://doi.org/10.1109/ICASSP48485.2024.10448048). Later, same group; 62 RUSAVIC commands: cross-modal-attention fusion 98.65%, audio 95.61%, video 83.46% (test). [later]
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; stream confidence measures set adaptive stream weights. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021, 1-6. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Prior; fusion network guided by model- and signal-based reliability measures incl. SNR and face-detector confidence. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-in-noisy-environments) [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
6. <a id="ref-6"></a>Axyonov, A. A., Ryumina, E. V., Ryumin, D. A., Ivanko, D. V., Karpov, A. A. “Neural network-based method for visual recognition of driver's voice commands using attention mechanism.” *Scientific and Technical Journal of Information Technologies, Mechanics and Optics*, 2023, 23(4), 767-775. doi:[10.17586/2226-1494-2023-23-4-767-775](https://doi.org/10.17586/2226-1494-2023-23-4-767-775). Later, same group; 83.46% RUSAVIC lip reading on three held-out speakers. [later] [wiki: w4386214025-ifmo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4386214025-ifmo/article.md)
7. <a id="ref-7"></a>Ryumin, D., Axyonov, A., Ryumina, E., Ivanko, D., Kashevnik, A., Karpov, A. “Audio-visual speech recognition based on regulated transformer and spatio-temporal fusion strategy for driver assistive systems.” *Expert Systems with Applications*, 2024, 252, 124159. doi:[10.1016/j.eswa.2024.124159](https://doi.org/10.1016/j.eswa.2024.124159). Later, same group; AVCRFormer, 98.87% on RUSAVIC. [later]
8. <a id="ref-8"></a>Dai, W., Cahyawijaya, S., Yu, T., Barezi, E. J., Xu, P., Yiu, C. T. S., et al. “CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition.” *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 2022, 6786-6793. doi:[10.63317/23hae8o2v53q](https://doi.org/10.63317/23hae8o2v53q). arXiv:[2201.03804](https://arxiv.org/abs/2201.03804). Prior; 200 in-car commands, 30 speakers, speaker-disjoint test; audio-visual CER 7.19% with added in-car noise. [wiki: lrec22-ciavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ciavsr/article.md) [wiki: arxiv-2201.03804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.03804/article.md)
9. <a id="ref-9"></a>Kashevnik, A., Lashkov, I., Axyonov, A., Ivanko, D., Ryumin, D., Kolchin, A., et al. “Multimodal Corpus Design for Audio-Visual Speech Recognition in Vehicle Cabin.” *IEEE Access*, 2021, 9, 34986-35003. doi:[10.1109/ACCESS.2021.3062752](https://doi.org/10.1109/ACCESS.2021.3062752). Prior, same group; RUSAVIC design; stores vehicle speed, noise level and driver state per recording. [wiki: ieee-9364986-rusavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9364986-rusavic/article.md) [wiki: doi-10.1109-access.2021.3062752](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3062752/article.md)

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
- [`components/M06/avsr-time-resolved-modality-reliability.csv`](../../components/M06/avsr-time-resolved-modality-reliability.csv): M06 topic "avsr-time-resolved-modality-reliability", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 217, 3 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
