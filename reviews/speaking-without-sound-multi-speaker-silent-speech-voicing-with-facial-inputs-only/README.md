# Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only

Lee J, Oh Y, Lee K. ICASSP 2025. [doi:10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579) · [arXiv:2602.01879](https://arxiv.org/abs/2602.01879)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced and silent reading, one speaker | Reading tasks |  | ● Standard (Unchanged.) |
| M02 Teacher signal | ContentVec of pitch-flattened speech | Mel targets | 3 of 7,388 | ● Standard (Flattening changes both networks; gain the size of seed variation.) |
| M03 Train / calibrate | Per-speaker EMG encoder | Per-speaker training |  | ● Standard (Unchanged.) |
| M04 Use-time act | Silent articulation, DTW targets | Silent with voiced targets |  | ● Standard (Unchanged.) |
| M05 Sensing | Surface EMG plus face image | Surface EMG |  | ● Standard (Face for voice only.) |
| M06 Decoding | EMG to ContentVec, decoder | Encoder plus vocoder |  | ● Standard (Unchanged.) |
| M07 Runtime aids | No language model | No language model |  | ● Standard (Unchanged.) |
| M08 Output | Voice and pitch from a face image | Voice from reference audio |  | ● Standard (Authors' 2024 face-based voice conversion moved onto EMG; face voices in lip-to-speech since 2023.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Gaddy split | Within-corpus splits |  | ● Standard (Unchanged.) |
| M12 Evaluation | Base vs Flatten only, Whisper | External model on same test | 3 of 7,388 | ▼ Behind (Three of four earlier studies report an external model; the target none, and no n_test or seeds.) |
| M13 Hardware & limits | Laboratory, offline | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication the paper [[1]](#ref-1) was the first EMG-to-speech system to predict an unseen speaker's voice from a face image, with no audio of that speaker (Appendix), but its 38.91% WER on the silent Gaddy test set trailed the closest prior multi-voice system, 27.88% with reference-audio voices on the same utterances and Whisper medium.en [[2]](#ref-2); it is still the only face-voiced EMG system (Appendix), while own-voice WER on the split has fallen from 25.74% [[2]](#ref-2) to 11.89% [[3]](#ref-3). Face-image voice control (M08) is standard: it is the authors' own 2024 face-based voice conversion [[4]](#ref-4) moved onto EMG content, and face-derived voices already drove lip-to-speech in 2023 [[5]](#ref-5), [[6]](#ref-6). The pitch-flattened content target (M02) is standard: silent WER falls from 40.12% to 38.91% while voiced CER rises from 9.96% to 13.28% (Table I), and flattening changes both networks at once (§III-A4). The evaluation (M12) is behind: three of four earlier studies on this test set report an external model, the target none, so its "comprehensible speech" (§V) is not priced against the 27.88% prior.

## Against the field, component by component

### M08 Output: voice set from a face image

**Usual approach:** Before 2025-03 the one multi-voice EMG system took the voice from reference audio [[2]](#ref-2), as does the [concurrent] DiffMV-ETS [[7]](#ref-7); face-image voices came from text-to-speech, face-based voice conversion and four video-to-speech studies (Appendix), none with EMG content. Its face-to-speaker and face-to-pitch modules follow the authors' "Hear your face" (§II-B, §III-A) [[4]](#ref-4).

**State of the art:** DiffV2S (2023) takes the speaker embedding from video alone: 3.91 voice-matching MOS on LRS3 and speaker similarity of 0.625, against 0.608 with no speaker embedding and 0.770 with the ground-truth audio embedding [[6]](#ref-6); the visual embedding adds little. In EMG, a [later] dissertation from the multi-voice line states that its approaches "rely on acoustic reference audio to specify the synthesis voice" [[8]](#ref-8).

The deciding prior [[5]](#ref-5) prices the choice: EER of 36.72% from the face against 26.57% from reference audio (GRID, 13 unseen speakers). The target gives no audio upper bound, only 0.5657 similarity against 0.5521 for a random same-gender speaker (Table II; §IV-C2), and cites neither lip-to-speech precedent. Verdict: standard; the transfer to EMG is credited in the standing.

### M02 Training-only supervision: pitch-flattened content target

**Usual approach:** Of four earlier voicing studies on this corpus (Appendix), three train mel targets [[9]](#ref-9), [[10]](#ref-10) and one soft speech units with a phoneme loss [[2]](#ref-2); the target's ContentVec target with phoneme loss follows that one.

**State of the art:** A [later] 2026 10-seed comparison in the recorded voice gives 25.14% WER with mel and 26.55% with unit targets [[11]](#ref-11).

Base lacks only the flattening module (§IV-C), which sits in both the face-based conversion and the EMG content network (§III-A4), so the gain is not specific to the EMG target. Silent WER improves 3.0% relative while voiced CER worsens 33% and voiced WER rises from 16.98% to 17.48%<!--calc-->. The authors report p < 0.05 paired t-tests for silent WER, similarity and pitch (§IV-C1-3); voiced Local F0 deviation falls from 20.52 to 17.39 and Flatten's Global F0 errors sit 15-18% below a random same-gender voice against 1-3% for Base<!--calc--> (Table III). Pitch handling improves, but no probe shows pitch removed from the embedding, and on the 98-utterance split, if used, seed variation of about 1% WER [[11]](#ref-11) matches the 1.21-point gain<!--calc-->. Verdict: standard.

### M12 Evaluation: no external or own-voice baseline

**Usual approach:** Of four earlier voicing studies on this test set (Appendix), three report an external model on the same utterances and two score with Whisper medium.en. The closest, SU-E2S, reports its own-voice baseline (25.74%) and that baseline converted to other voices (32.11%) [[2]](#ref-2), separating content error from voice change.

**State of the art:** On the same split, a [later] 2026 model reaches 11.89% WER in the recorded voice [[3]](#ref-3); no system reports face-chosen voices.

The target adopts SU-E2S's ASR (§IV-B1) but reports neither its numbers, an own-voice run, n_test nor training seeds, so the "comprehensible speech" of §V is unpriced: 38.91% is 40% higher than the prior's 27.88%, mixing face voices, an in-the-wild vocoder (§V) and the content target<!--calc-->. Yardstick: typical of the field, best prior read [[2]](#ref-2). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading, one speaker | Reading tasks | – | standard |
| M02 Training-only supervision | ContentVec of pitch-flattened speech | Mel targets (3) | – | standard |
| M03 Training and adaptation | Per-speaker EMG encoder | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation, DTW targets | Silent with voiced targets | – | standard |
| M05 Sensors | Surface EMG plus face image | Surface EMG | – | standard |
| M06 Processing and decoding | EMG to ContentVec, decoder | Encoder plus vocoder | – | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Voice and pitch from a face image | Voice from reference audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Gaddy split | Within-corpus splits | – | standard |
| M12 Evaluation | Base vs Flatten only, Whisper | External model on same test (3) | – | behind |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- Timbre "beyond simple gender information from the face" (§IV-C2) rests on a 0.0136 similarity margin<!--calc-->, with no random-face listening control (§IV-B2); the pitch counterpart (§IV-C3) holds for Flatten only.
- The test set is "40 times" n_test (§IV-A3): trials resample faces, not EMG utterances or models, and the paired t-tests (§IV-C) name no pairing unit<!--calc-->.
- Silent Local F0 deviation is scored against the voiced repetition stretched by nearest interpolation (§IV-B3), so its silent gain (18.74 to 17.93) rests on prosody the silent utterance never had<!--calc-->.

## What the field needs next

- M08: an audio-reference upper bound and a same-voice control from one EMG content estimate [[5]](#ref-5).
- M02: flattening in the EMG network alone, with several training seeds per variant [[11]](#ref-11).
- M12: own-voice and converted-voice baselines beside the face-voiced output [[2]](#ref-2).

## Questions for the authors

- What is n_test; is it the 98-utterance split?
- Were target speakers disjoint from LRS3 training speakers?
- How many training runs and seeds, and which checkpoint?

## Appendix: literature search

- M08 biosignal-to-speech-voice-control. Inclusion rule: studies that synthesize speech audio from a non-acoustic speech signal (surface EMG, mouth or face video, ultrasound, articulography, neural recordings) and set the output voice through a speaker representation, whether from reference audio, a speaker label or a face image; single-voice systems, text-to-speech after text decoding and acoustic-input conversion excluded; versions counted once. Slot-filled 3,268 unique studies; pattern match 93 unique studies (mention counts, all years). Classified before 2025-03: face-image voice selection in 4 studies (Facetron 2021, [[5]](#ref-5), a 2023 video-to-speech pre-training study, [[6]](#ref-6)) plus 4 cited by the target (Face2Speech, Lu et al., Sheng et al. and [[4]](#ref-4)), all with video, text or audio content; EMG multi-voice 1 [[2]](#ref-2), reference audio. Face-voice terms over all 8,947 source texts with EMG synthesis context: 20 matches, each checked; only the target and [[8]](#ref-8) use a face for the voice. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) (incl. [[2]](#ref-2)), target [[1]](#ref-1). Known-item recall 1.0.
- M02 ssl-speech-unit-target. Inclusion rule: studies that synthesize speech from a non-acoustic speech signal and train the encoder to predict self-supervised speech representations (HuBERT units, soft units, ContentVec, wav2vec) derived from paired or aligned audio; recognition-only studies, self-generated targets and acoustic-input conversion excluded; versions counted once. Slot-filled 31 unique studies; pattern match 54 unique studies (mention counts, all years). Pitch removal or perturbation keyword matches: the target, NaturalL2S (2025-02, separate pitch generator, no flattening), a 2024 cortical re-synthesis study (pitch-shift augmentation) and RESOUND ([later]). Usual target on this corpus before 2025-03: mel in 3 of 4 studies (M12 population). Read in full: [[11]](#ref-11), target. Known-item recall 1.0.
- M12 silent-emg-voicing-benchmark. Inclusion rule: studies that synthesize audible speech from silently articulated surface EMG on the Gaddy open-vocabulary corpus and score it by ASR or listener transcription; recognition-only studies, other corpora and voiced-only results excluded; versions counted once. Slot-filled 6,960 unique studies; pattern match 16 unique studies. Included before 2025-03: 4 (Gaddy and Klein 2020, [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10)); external model on the same test utterances 3 of 4; Whisper medium.en 2 of 4, DeepSpeech 2 of 4. Excluded: other corpora 5, not voicing 3, after 2025-03 6. Same-split Whisper-medium values for the Gaddy and Klein model: 25.74% [[2]](#ref-2), 30.0% retrained [[10]](#ref-10), 25.12% ([later]) [[12]](#ref-12), 26.75% over 10 seeds [[11]](#ref-11). Read in full: [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8), [[3]](#ref-3), target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Oh, Y., Lee, K. “Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579). arXiv:[2602.01879](https://arxiv.org/abs/2602.01879). Target. arXiv v1 (2026-02-02) is the ICASSP 2025 paper. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only) [wiki: arxiv-2602.01879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01879/article.md)
2. <a id="ref-2"></a>Scheck, K., Schultz, T. “Multi-Speaker Speech Synthesis from Electromyographic Signals by Soft Speech Unit Prediction.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023. doi:[10.1109/ICASSP49357.2023.10097120](https://doi.org/10.1109/ICASSP49357.2023.10097120). Cited by the target as [5]; text reprinted in the 2026 dissertation.
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Lee, J., Oh, Y., Hwang, I., Lee, K. “Hear Your Face: Face-based Voice Conversion with F0 Estimation.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-232](https://doi.org/10.21437/Interspeech.2024-232). arXiv:[2408.09802](https://arxiv.org/abs/2408.09802). Cited by the target as [7]; same group.
5. <a id="ref-5"></a>Sheng, Z., Ai, Y., Ling, Z. “Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023. doi:[10.1109/ICASSP49357.2023.10096464](https://doi.org/10.1109/ICASSP49357.2023.10096464). arXiv:[2305.14359](https://arxiv.org/abs/2305.14359). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control) [wiki: arxiv-2305.14359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14359/article.md)
6. <a id="ref-6"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV 2023)*, 2023. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
7. <a id="ref-7"></a>Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. “DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets.” *Proc. Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914). [concurrent] [wiki: isca-scheck25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck25_interspeech/article.md)
8. <a id="ref-8"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *University of Bremen*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). [later] [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
9. <a id="ref-9"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
10. <a id="ref-10"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2024)*, 2024. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
11. <a id="ref-11"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [later] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
12. <a id="ref-12"></a>Han, D., Hwang, I., Lee, J., Lee, J., Lee, K. “TAP-ETS: Time Aligned Phoneme Guiding for EMG-to-Speech Synthesis.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-3485](https://doi.org/10.21437/Interspeech.2026-3485). [later] [wiki: isca-han26f-tapets](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-han26f-tapets/article.md)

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
- [`components/M02/ssl-speech-unit-target.csv`](../../components/M02/ssl-speech-unit-target.csv): M02 topic "ssl-speech-unit-target", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 11, 2 read in full)
- [`components/M08/biosignal-to-speech-voice-control.csv`](../../components/M08/biosignal-to-speech-voice-control.csv): M08 topic "biosignal-to-speech-voice-control", every candidate paper with its decision (3268 slot-filled, 93 pattern match, usual design in 48, 4 read in full)
- [`components/M12/silent-emg-voicing-benchmark.csv`](../../components/M12/silent-emg-voicing-benchmark.csv): M12 topic "silent-emg-voicing-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 9, 4 read in full)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/) (2025). First multi-voice silent-EMG synthesis trained on text-to-speech targets: .842 similarity to unseen voices vs .809 for the authors' SU-E2S run; intelligibility unchanged (45.8% CER), one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
