# Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments

Hengshun Zhou, Jun Du, Hang Chen, Zijun Jing, Shifu Xiong, Chin-Hui Lee. Interspeech, 2021. [doi:10.21437/Interspeech.2021-592](https://doi.org/10.21437/Interspeech.2021-592)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in TV, phone and car recordings | Voiced speech |  | ● Standard (–) |
| M02 Teacher signal | CE (weight 0.7) plus KL (weight 0.3) to a frozen 60,000 h audio-only teacher | Frame labels only; no teacher in 13 of 13 | 13 of 13 | ● Standard (Same loss form as cross-modal distillation in lip reading.) |
| M03 Train / calibrate | 520 h in-house audio-visual data; audio-stream structure copied from the teacher | Supervised training on labelled frames |  | ● Standard (Weight 0.7 and K chosen on the car validation set.) |
| M04 Use-time act | Voiced speech in realistic noise | Voiced speech with noise |  | ● Standard (–) |
| M05 Sensing | One microphone plus 64x64 grayscale lip crop | Microphone plus face or lip camera |  | ● Standard (–) |
| M06 Decoding | Factorized bilinear pooling of audio and lip encodings | Concatenation (both deep detectors; 5 of 13) | 5 of 13 | ● Standard (Bilinear pooling in 0 of 13 examined; +0.55 accuracy points over concatenation, one test set.) |
| M07 Runtime aids | None for detection; 3-gram LM in the downstream recogniser | None |  | ● Standard (–) |
| M08 Output | Frame speech/non-speech posteriors; segments for a Mandarin recogniser | Frame decisions |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | In-house 6 h car test set; label provenance and speaker split not stated | Public or in-house corpus with stated labels |  | ✕ Not reported (Reference-label source and speaker split not stated.) |
| M12 Evaluation | One value per system and metric | One value per system |  | ● Standard (No significance test; Tao and Busso z-test theirs.) |
| M13 Hardware & limits | Lightness claimed, no compute figure | Not measured |  | ✕ Not reported (No parameter count or latency.) |

</details>

## Verdict

The headline, 95.73% frame accuracy and 99.16% AUC on an in-house 6-hour car test set against 94.74% and 98.85% for the authors' own audio-only detector [[1]](#ref-1), has no shared measure with the field at publication or today: no other system reports on this set, and earlier audio-visual detectors use public corpora such as CRSS-4ENGLISH-14 [[2]](#ref-2). Both changed components, fusion (M06) and training-only supervision (M02), are standard. Factorized bilinear pooling is new among the 13 earlier audio-visual detectors examined (Appendix), but it was borrowed from visual question answering [[3]](#ref-3) and lifts accuracy over concatenation by 0.55 points on one test set with no run spread<!--calc-->. The teacher-student loss, cross entropy plus KL divergence to an audio-only teacher, has the same form as Afouras et al.'s lip-reading loss [[4]](#ref-4); it adds 0.19 and 0.07 accuracy points (Table 2)<!--calc-->. The 24.15% CER reduction, measured against the audio-only detector, comes almost entirely from fewer insertions that plain concatenation already removes; the proposed components' own 8.66% comes through fewer deletions<!--calc-->.

## Against the field, component by component

### M06 Fusion: factorized bilinear pooling of audio and lip encodings

**Usual approach:** At the target's time the deep audio-visual detectors concatenate modality features or states: both deep detectors among the 13 earlier ones examined, the bimodal RNNs of Tao and Busso [[2]](#ref-2), and the AVA Active Speaker baseline [[5]](#ref-5); 5 of the 13 concatenate, while decision-level rules (9 of 13) are 2007-2016 practice (Appendix). The nearest multiplicative design is a product of per-modality kernels [[6]](#ref-6). The paper replaces concatenation with factorized bilinear pooling.

**State of the art:** No detector reports on the in-house car set; the closest public result (2018) is 87.2% F-score on noisy CRSS-4ENGLISH-14 tablet data [[2]](#ref-2), another corpus.

None of the 13 earlier detectors examined uses bilinear pooling (Appendix); the [concurrent] fusion of Hou et al. uses attention [[7]](#ref-7). FBP over concatenation gains 0.55 accuracy points (95.54% vs 94.99%), about 11% fewer frame errors<!--calc-->. It repeats with teacher-student training (95.73% vs 95.06%), on one in-house test set with no significance test, which Tao and Busso apply to gaps of this size [[2]](#ref-2). Verdict: standard; new to the task, shown once.

### M02 Training-only supervision: KL distillation from a 60,000-hour audio teacher

**Usual approach:** None of the 13 earlier audio-visual detectors trains against a teacher; all use frame labels only (Appendix). Outside detection, audio-teacher distillation into visual or audio-visual students was established: Li et al. for audio-visual recognition [[8]](#ref-8) and Afouras et al., whose loss has the same form as Eq. 6, a supervised term plus a weighted KL term to teacher posteriors (CTC plus frame-wise distillation) [[4]](#ref-4).

**State of the art:** In 2021 and today no detector reports a distilled result on a shared set.

Sec. 2.2 says "the structure of audio stream initially copies from the teacher model"; if the copy includes the weights, the non-distilled Concat and FBP students already inherit the teacher, and the KL term adds only 0.07 and 0.19 accuracy points<!--calc-->. The paper does not say which. The authors attribute the weak result of Li et al.'s method to its KL-only loss (Sec. 3.2); their re-implementation reaches 88.03% accuracy and 92.48% AUC, below the video-only detector (88.59%) and 6.71 points below the audio-only detector<!--calc-->, whereas Afouras et al. report that in Li et al.'s setting the audio-visual student surpasses its teacher [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TV, phone and car recordings | Voiced speech | – | standard |
| M02 Training-only supervision | CE (weight 0.7) plus KL (weight 0.3) to a frozen 60,000 h audio-only teacher | Frame labels only; no teacher in 13 of 13 (13) | – | standard |
| M03 Training and adaptation | 520 h in-house audio-visual data; audio-stream structure copied from the teacher | Supervised training on labelled frames | – | standard |
| M04 Use-time action | Voiced speech in realistic noise | Voiced speech with noise | – | standard |
| M05 Sensors | One microphone plus 64x64 grayscale lip crop | Microphone plus face or lip camera | – | standard |
| M06 Processing and decoding | Factorized bilinear pooling of audio and lip encodings | Concatenation (both deep detectors; 5 of 13) (5) | – | standard |
| M07 Lexicon and LM | None for detection; 3-gram LM in the downstream recogniser | None | – | standard |
| M08 Output | Frame speech/non-speech posteriors; segments for a Mandarin recogniser | Frame decisions | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | In-house 6 h car test set; label provenance and speaker split not stated | Public or in-house corpus with stated labels | – | not reported |
| M12 Evaluation | One value per system and metric | One value per system | – | standard |
| M13 Device and cost | Lightness claimed, no compute figure | Not measured | – | not reported |

## Where the claims outrun the evidence

- "Consistent and significant improvements over other state-of-the-art techniques" (Abstract): no earlier audio-visual detector [[2]](#ref-2), [[6]](#ref-6) is run and no significance test is given (Secs. 3.2-3.3).
- The 24.15% CER reduction (Table 3) credits the proposed components with a gain any audio-visual fusion gives: 5.36 of the 5.44 points are fewer insertions (6.90% to 1.54%), and plain concatenation already has 1.52%; FBP and teacher-student training add the 8.66% over concatenation almost all through fewer deletions (8.83% to 7.30%)<!--calc-->. The KL-only baseline gives 22.49% CER, level with the audio-only detector's 22.53% despite 6.71 points lower frame accuracy<!--calc-->.
- The target-lip robustness argument (Sec. 3.3) rests on one utterance (Fig. 4); non-speech lip motion [[2]](#ref-2) is not tested.

## What the field needs next

- M06: bilinear pooling against concatenation and attention fusion on a public audio-visual detection corpus, with repeated runs and a significance test.
- M02: the KL term against a teacher-initialised student without it and a student trained from scratch.
- M11: a test set with stated label provenance and speaker split, beyond the car domain.

## Questions for the authors

- How were the frame-level speech/non-speech reference labels for training and testing produced?
- Does the student's audio stream copy the teacher's weights or only its structure?
- Is the Li et al. baseline the lambda = 0 setting of Eq. 6, and why does it fall below the video-only detector?
- How many speakers are in the car test set, are any in training, and which decision threshold is used?

## Appendix: literature search

- M06, audio-visual-speech-activity-fusion. Inclusion rule: audio-visual speech-activity detectors, systems that output speech/non-speech or active-speaker decisions from a microphone signal and face or lip video together; visual-only, audio-only and non-camera detectors, recognisers, enhancement and separation systems, datasets, toolkits, challenge descriptions, perception studies and surveys removed; versions merged by title; target excluded; audio-visual detectors the target cites added. Dated against 2021-08: prior before 2021-02, [concurrent] 2021-02 to 2022-02, [later] after. Counts: 7,345 unique studies slot-filled for M06; 72 unique studies pattern match on speech-activity wording with camera input, plus 2 keyword matches from the whole collection; after the filter 17 detectors: prior 13, [concurrent] 2 [[7]](#ref-7), [later] 2. Prior fusion designs (13, 0 unclassified): decision-level combination 9, feature or hidden-state concatenation 5 (2 also decision-level), kernel product 1 [[6]](#ref-6), bilinear pooling 0; the two deep-network detectors (2017, 2018) both concatenate. Audio-visual detectors outside the collection and not cited by the target are not counted, among them the AVA active-speaker systems of 2019-2020 and the deep auto-encoder fusion of Ariav et al. 2018 (named in [[2]](#ref-2), Sec. 2). Three more audio-visual detectors cited by the target lie outside the collection: diffusion-map kernels (Dov et al. 2015), SNR-dependent weights (Buchbinder et al. 2017) and concatenation [[5]](#ref-5). Main-text bilinear keyword matches: 3 among the candidates (target versions and an emotion recogniser), 2 in the whole-collection recall sample (an emotion recogniser and a keyword spotter); none is an audio-visual detector. Read: [[2]](#ref-2) (reference result and prior), [[6]](#ref-6) (prior). Known-item recall 1.0 (8 audio-visual detectors).
- M02, audio-teacher-distillation-for-speech-activity-detection. Inclusion rule: the same 17-detector population (13 prior), labelled for training against a separately trained audio-only teacher (teacher-student training, knowledge distillation, KL divergence to teacher posteriors); initialisation from a pre-trained audio network without a teacher loss does not count. Counts: 31 unique studies slot-filled for M02; 72 unique studies pattern match (same population pattern); teacher or distillation keyword matches 6 among the candidates (target versions and excluded non-detectors), and 16 in the whole-collection recall sample, none a detector trained against a teacher. Prior designs: teacher-student 0 of 13, frame labels only 13 of 13, 0 unclassified. Nearest design within speaker-activity detection, outside the collection: cross-modal supervision of a video active-speaker detector (Chakravarty and Tuytelaars 2016, arXiv:1603.08907), with no KL term. Nearest distillation designs outside the population: audio-teacher distillation for audio-visual recognition [[8]](#ref-8) and for lip reading [[4]](#ref-4). Read: [[4]](#ref-4), [[2]](#ref-2) (prior). Known-item recall 1.0 (8 audio-visual detectors).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhou, H., Du, J., Chen, H., Jing, Z., Xiong, S., Lee, C. “Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-592](https://doi.org/10.21437/Interspeech.2021-592). Target. Interspeech 2021, pp. 341-345. [wiki: isca-zhou21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhou21_interspeech/article.md) [wiki: isca-zhou21-cmts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zhou21-cmts/article.md)
2. <a id="ref-2"></a>Tao, F., Busso, C. “Audiovisual Speech Activity Detection with Advanced Long Short-Term Memory.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-2490](https://doi.org/10.21437/Interspeech.2018-2490). Prior; bimodal RNN with concatenated modality states; z-tested differences. [wiki: isca-tao18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18_interspeech/article.md) [wiki: isca-tao18-advlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18-advlstm/article.md) [wiki: isca-tao18_avsad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao18_avsad/article.md)
3. <a id="ref-3"></a>Yu, Z., Yu, J., Fan, J., Tao, D. “Multi-modal Factorized Bilinear Pooling with Co-attention Learning for Visual Question Answering.” *IEEE International Conference on Computer Vision (ICCV)*, 2017. doi:[10.1109/ICCV.2017.202](https://doi.org/10.1109/ICCV.2017.202). Prior; source of the factorized bilinear pooling layer (target reference [33]).
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; supervised loss plus KL to an audio-only ASR teacher. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
5. <a id="ref-5"></a>Roth, J., Chaudhuri, S., Klejch, O., Marvin, R., Gallagher, A., Kaver, L., et al. “AVA Active Speaker: An Audio-Visual Dataset for Active Speaker Detection.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. doi:[10.1109/ICASSP40776.2020.9053900](https://doi.org/10.1109/ICASSP40776.2020.9053900). Prior; the target's reference [30], source of its concatenation baseline.
6. <a id="ref-6"></a>Dov, D., Talmon, R., Cohen, I. “Kernel-Based Sensor Fusion With Application to Audio-Visual Voice Activity Detection.” *IEEE Transactions on Signal Processing*, 2016. doi:[10.1109/TSP.2016.2605068](https://doi.org/10.1109/TSP.2016.2605068). arXiv:[1604.02946](https://arxiv.org/abs/1604.02946). Prior; product of per-modality kernels. [wiki: arxiv-1604.02946](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1604.02946/article.md)
7. <a id="ref-7"></a>Hou, Y., Yu, Z., Liang, X., Du, X., Zhu, B., Ma, Z., et al. “Attention-based cross-modal fusion for audio-visual voice activity detection in musical video streams.” *Interspeech*, 2021. doi:[10.21437/Interspeech.2021-37](https://doi.org/10.21437/Interspeech.2021-37). [concurrent]; attention-based audio-visual fusion for voice activity detection. [concurrent] [wiki: isca-hou21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hou21_interspeech/article.md) [wiki: isca-hou21-avvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hou21-avvad/article.md)
8. <a id="ref-8"></a>Li, W., Wang, S., Lei, M., Siniscalchi, S. M., Lee, C. “Improving Audio-visual Speech Recognition Performance with Cross-modal Student-teacher Training.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019. doi:[10.1109/ICASSP.2019.8682868](https://doi.org/10.1109/ICASSP.2019.8682868). Prior; the target's reference [28], re-implemented as its TS baseline.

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
- [`components/M02/audio-teacher-distillation-for-speech-activity-detection.csv`](../../components/M02/audio-teacher-distillation-for-speech-activity-detection.csv): M02 topic "audio-teacher-distillation-for-speech-activity-detection", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/audio-visual-speech-activity-fusion.csv`](../../components/M06/audio-visual-speech-activity-fusion.csv): M06 topic "audio-visual-speech-activity-fusion", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.
- [Correlating Subword Articulation with Lip Shapes for Embedding Aware Audio-Visual Speech Enhancement](../correlating-subword-articulation-with-lip-shapes-for-embedding-aware-audio-visual-speech-enhancement/) (2021). No shared test exists; over its own word-level lip-reading baseline the audio-visual embedding adds 0.13 PESQ at -5 dB. Its place labels and fusion had precursors; the early-fusion test is confounded.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
