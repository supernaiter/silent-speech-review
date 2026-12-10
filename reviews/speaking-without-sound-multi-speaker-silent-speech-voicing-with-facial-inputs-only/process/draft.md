# Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only

Lee J, Oh Y, Lee K. ICASSP 2025. [doi:10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579) · [arXiv:2602.01879](https://arxiv.org/abs/2602.01879)

## Verdict

At publication the paper [[1]](#ref-1) was the first system to voice silent EMG in a voice chosen without any audio of the speaker (Appendix), at 38.91% WER on the silent Gaddy test set (Whisper medium.en), against 30.0% for the published Gaddy and Klein encoder in the recorded speaker's own voice [[2]](#ref-2); it is still the only such EMG system (Appendix), while own-voice WER on the split has fallen to 11.89% [[3]](#ref-3). Face-image voice control (M08) is ahead as a first demonstration for EMG, though the design dates to 2020 in text-to-speech (§II-B) and 2023 in lip-to-speech [[4]](#ref-4), [[5]](#ref-5). The pitch-flattened target (M02) is standard: against the label-matched Base row, silent WER falls from 40.12% to 38.91% while voiced CER rises from 9.96% to 13.28% (Table I). With no own-voice or external baseline (M12), the cost of face-chosen voices is not separated from vocoder error (§V). Audio-free voicing holds and the face predicts global pitch beyond gender (Table III); timbre beyond gender and pitch disentanglement remain unsupported.

## Against the field, component by component

### M08 Output: voice set from a face image

**Usual approach:** Of 93 studies that synthesize speech from non-acoustic signals with a controllable voice (Appendix), 48 condition on a speaker label, 23 on reference audio and 23 on face-image cues; every other face-image study takes video as content input. In EMG, the [concurrent] multi-voice system takes reference audio [[6]](#ref-6), as does the 2023 system the paper cites (§II-A).

**State of the art:** A 2023 video-to-speech model with a speaker embedding from video alone reached 3.91 voice-matching MOS on unseen LRS3 speakers and similarity of 0.625 against 0.770 with the audio embedding [[5]](#ref-5), on another scale. In EMG, a [later] dissertation from the multi-voice line says its approaches "rely on acoustic reference audio to specify the synthesis voice" [[7]](#ref-7).

Earlier EMG systems on this corpus reproduce the recorded speaker [[8]](#ref-8), [[2]](#ref-2); target audio is what a speaker who lost the voice lacks, so the transfer matters more than its design step. The deciding prior [[4]](#ref-4) prices the choice: EER of 36.72% from the face against 26.57% from reference audio. The target gives no audio upper bound, only silent Flatten similarity of 0.5657 against 0.5521 for a random same-gender speaker (Table II). The "first" claim (§I) holds only for EMG; neither lip-to-speech precedent is cited. Verdict: ahead (first demonstration).

### M02 Training-only supervision: pitch-flattened content target

**Usual approach:** Gaddy-benchmark encoders learn spectral targets from the DTW-aligned voiced recording [[8]](#ref-8); of 54 synthesis studies mentioning self-supervised speech representations (Appendix), 36 also use mel targets and 4 remove or perturb pitch.

**State of the art:** The best controlled comparison of target types, a [later] 2026 study with 10 seeds in the recorded speaker's voice, gives 25.14% WER with mel and 26.55% with unit targets [[9]](#ref-9).

Base and Flatten share data and phoneme labels (Table I). Silent WER improves 3.0% relative while voiced CER worsens 33% and voiced WER rises from 16.98% to 17.48%<!--calc-->. Seed variation on the 98-utterance split is about 1% WER [[9]](#ref-9), the size of the 1.21-point gain<!--calc-->, no repeated training runs are reported (§IV-A3), and no probe shows pitch removed from the embedding, so the Abstract's "effectiveness of the proposed pitch-disentanglement" is unsupported; the authors concede little pitch variation in one-speaker EMG (§V). Verdict: standard; the gain is too small to call.

### M12 Evaluation: no own-voice or external baseline

**Usual approach:** Of 16 Gaddy silent-voicing studies (Appendix), 9 score with Whisper and 7 with DeepSpeech; earlier ones report a published model on the split, 42.2% against 68.0% WER [[8]](#ref-8).

**State of the art:** Under the same Whisper medium.en and split, the Gaddy and Klein encoder gives 30.0% WER in the recorded voice [[2]](#ref-2), 30% better relative than the target's face-voiced 38.91%<!--calc-->; a [later] 2026 model reaches 11.89% [[3]](#ref-3).

The paper states neither n_test, training seeds, nor any WER in the recorded voice, so what audio-free voicing costs stays open: the 9-point gap mixes voice change, an in-the-wild vocoder (§V) and the content target<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced and silent reading, one speaker | Reading tasks | – | standard |
| M02 Training-only supervision | ContentVec of pitch-flattened speech | Mel targets (36) | – | standard |
| M03 Training and adaptation | Per-speaker EMG encoder | Per-speaker training | – | standard |
| M04 Use-time action | Silent articulation, DTW targets | Silent with voiced targets | – | standard |
| M05 Sensors | Surface EMG plus face image | Surface EMG | – | standard |
| M06 Processing and decoding | EMG to ContentVec, decoder | Encoder plus vocoder | – | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Voice and pitch from a face image | Speaker label (48) | – | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Gaddy split | Within-corpus splits | – | standard |
| M12 Evaluation | Base vs Flatten only, Whisper | Whisper WER (9) | – | not reported |
| M13 Device and cost | Laboratory, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Facial cues beyond gender" (§IV-C2) holds for pitch, not timbre: silent Flatten Global F0 errors (24.80, 30.83) are 15% and 18% below a random same-gender voice (29.18 Hz, 37.50 Hz), Base errors only 1% and 3% (<!--calc-->Table III); timbre rests on a 0.0136 similarity margin<!--calc-->, with no random-face control in the listening test (§IV-B2).
- The test set is "40 times" n_test (§IV-A3): trials resample faces, not EMG utterances or models, and the paired t-tests (§IV-C) name no pairing unit<!--calc-->.
- Local F0 deviation uses only the EMG speaker's own face and scores silent output against the voiced repetition stretched by nearest interpolation (§IV-B3), so its silent gain (18.74 to 17.93)<!--calc--> rests on prosody the silent utterance never had.

## What the field needs next

- M08: an audio-reference upper bound and a same-voice control from one EMG content estimate [[4]](#ref-4).
- M02: several training seeds per variant [[9]](#ref-9).
- M12: WER in the recorded speaker's own voice under the shared Whisper medium.en protocol, beside a published model [[2]](#ref-2).

## Questions for the authors

- What is n_test; is it the 98-utterance split?
- Were target speakers disjoint from LRS3 training speakers?
- How many training runs and seeds, and which checkpoint?

## Appendix: literature search

- M08 biosignal-to-speech-voice-control. Inclusion rule: studies that synthesize speech audio from a non-acoustic speech signal (surface EMG, mouth or face video, ultrasound, articulography, neural recordings) and set the output voice through a speaker representation, whether from reference audio, a speaker label or a face image; single-voice systems, text-to-speech after text decoding and acoustic-input conversion excluded; versions counted once. Slot-filled 3,268 unique studies; pattern match 93 unique studies. Design counts (keyword matches, main text): speaker label 48, reference audio 23, face image 23. Face-image matches by content input: lip or face video for every study except the target and one [later] EMG dissertation that cites it and selects voices from reference audio [[7]](#ref-7); no earlier EMG study matches. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), target [[1]](#ref-1); EMG priors [[8]](#ref-8), [[2]](#ref-2) under M12. Known-item recall 1.0.
- M02 ssl-speech-unit-target. Inclusion rule: studies that synthesize speech from a non-acoustic speech signal and train the encoder to predict self-supervised speech representations (HuBERT units, soft units, ContentVec, wav2vec) derived from paired or aligned audio; recognition-only studies, self-generated targets and acoustic-input conversion excluded; versions counted once. Slot-filled 31 unique studies; pattern match 54 unique studies. Usual supervision: aligned audio of the same utterance, 11 of 22 classified studies (slot-filled). Design counts (keyword matches, main text): self-supervised units 53, mel targets 36, pitch removed or perturbed 4. Read in full: [[9]](#ref-9), target. Known-item recall 1.0.
- M12 silent-emg-voicing-benchmark. Inclusion rule: studies that synthesize audible speech from silently articulated surface EMG on the Gaddy open-vocabulary corpus and score it by ASR or listener transcription; recognition-only studies, other corpora and voiced-only results excluded; versions counted once. Slot-filled 6,960 unique studies; pattern match 16 unique studies. Design counts (keyword matches, main text): Whisper 9, DeepSpeech 7, listener transcription 3. Earlier studies reporting a published model on the same split: [[8]](#ref-8), [[2]](#ref-2). Read in full: [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only.bib](speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only.bib).

1. <a id="ref-1"></a>Lee, J., Oh, Y., Lee, K. “Speaking Without Sound: Multi-speaker Silent Speech Voicing with Facial Inputs Only.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025. doi:[10.1109/ICASSP49660.2025.10890579](https://doi.org/10.1109/ICASSP49660.2025.10890579). arXiv:[2602.01879](https://arxiv.org/abs/2602.01879). Target. arXiv v1 (2026-02-02) is the ICASSP 2025 paper. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaking-without-sound-multi-speaker-silent-speech-voicing-with-facial-inputs-only) [wiki: arxiv-2602.01879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.01879/article.md)
2. <a id="ref-2"></a>Ren, Z., Scheck, K., Hou, Q., van Gogh, S., Wand, M., Schultz, T. “Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion.” *Proc. 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2024)*, 2024. doi:[10.1109/EMBC53108.2024.10781553](https://doi.org/10.1109/EMBC53108.2024.10781553). arXiv:[2405.08021](https://arxiv.org/abs/2405.08021). [wiki: arxiv-2405.08021](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.08021/article.md)
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Sheng, Z., Ai, Y., Ling, Z. “Zero-Shot Personalized Lip-to-Speech Synthesis with Face Image Based Voice Control.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023. doi:[10.1109/ICASSP49357.2023.10096464](https://doi.org/10.1109/ICASSP49357.2023.10096464). arXiv:[2305.14359](https://arxiv.org/abs/2305.14359). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/zero-shot-personalized-lip-to-speech-synthesis-with-face-image-based-voice-control) [wiki: arxiv-2305.14359](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.14359/article.md)
5. <a id="ref-5"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV 2023)*, 2023. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
6. <a id="ref-6"></a>Scheck, K., Dombeck, T., Ren, Z., Wu, P., Wand, M., Schultz, T. “DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets.” *Proc. Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1914](https://doi.org/10.21437/Interspeech.2025-1914). [concurrent] [wiki: isca-scheck25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scheck25_interspeech/article.md)
7. <a id="ref-7"></a>Scheck, K. “Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control.” *Dissertation, University of Bremen*, 2026. doi:[10.26092/elib/5498](https://doi.org/10.26092/elib/5498). [later] [wiki: doi-10.26092-elib.5498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.26092-elib.5498/article.md)
8. <a id="ref-8"></a>Gaddy, D., Klein, D. “An Improved Model for Voicing Silent Speech.” *Proc. ACL-IJCNLP 2021 (Short Papers)*, 2021. doi:[10.18653/v1/2021.acl-short.23](https://doi.org/10.18653/v1/2021.acl-short.23). arXiv:[2106.01933](https://arxiv.org/abs/2106.01933). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-improved-model-for-voicing-silent-speech) [wiki: arxiv-2106.01933](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.01933/article.md) [wiki: doi-10.18653-v1-2021.acl-short.23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2021.acl-short.23/article.md)
9. <a id="ref-9"></a>Lee, J., Hwang, I., Lee, J., Kim, E., Han, D., Lee, K. “Enhancing EMG-to-Speech via Silent-Voiced Representation Alignment.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2931](https://doi.org/10.21437/Interspeech.2026-2931). [later] [wiki: isca-lee26v_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26v_interspeech/article.md)
