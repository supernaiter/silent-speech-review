# Speaker dependent articulatory-to-acoustic mapping using real-time MRI of the vocal tract

Tamás Gábor Csapó. Proc. Interspeech 2020, pp. 2722-2726. [doi:10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15) · [arXiv:2008.00889](https://arxiv.org/abs/2008.00889)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 460 read sentences per speaker, supine | Prompted read sentences |  | ● Standard (Corpus recordings.) |
| M02 Teacher signal | Parallel scanner audio, MGC-LSP targets | Paired audio as regression target |  | ● Standard (MGLSA vocoder (Sec. 2.2).) |
| M03 Train / calibrate | Per-speaker models, 430/20/10 split | Speaker-dependent training |  | ● Standard (No hyperparameter search.) |
| M04 Use-time act | Audible read speech | Audible speech recorded with the sensor |  | ● Standard (Not silent articulation.) |
| M05 Sensing | Midsagittal rtMRI, 68×68 px, 23.18 fps | Midsagittal rtMRI | 1 of 1 | ● Standard (USC-TIMIT [@narayanan2014real]; the one earlier MRI system used the same imaging.) |
| M06 Decoding | Raw frames to MGC-LSP; FC-DNN, CNN, CNN-LSTM (10 frames) | Tracked contours to a physical simulator | 1 of 1 | ▲ Ahead (Trained MRI mapping shown on four speakers.) |
| M07 Runtime aids | None | – |  | – Not applicable (Not a word task.) |
| M08 Output | MGC-LSP envelope with the recorded LP residual | Spectral features, excitation from outside the images |  | ● Standard (Pitch and voicing from the recording.) |
| M09 Confirmation | None | – |  | – Not applicable (Offline.) |
| M10 Correction | None | – |  | – Not applicable (Offline.) |
| M11 Eval reference | Noise-cancelled scanner audio; MCD without c0 | Recorded audio as reference |  | ● Standard (m1 out of sync in 68 of 92 recordings.) |
| M12 Evaluation | 10 test sentences per speaker; MUSHRA, 10 listeners; one run each | Per-speaker held-out sentences |  | ● Standard (m1 kept in averages; NMSE significance untested (Sec. 3.1).) |
| M13 Hardware & limits | Offline; scanner not portable | – |  | – Not applicable (Conceded (Sec. 5).) |

</details>

## Verdict

As the author claims (Sec. 1) and the Appendix confirms, this is the earliest trained mapping from vocal-tract MRI to speech, and its 4.02 dB mean MCD on four USC-TIMIT speakers [[1]](#ref-1) had no earlier score to beat, since the one earlier MRI-driven synthesizer reported no number [[2]](#ref-2); today no later work reports its metric under its condition: the later system on this route scores 5.84 and 5.40 dB on speakers F2 and M2 against 4.40 and 4.51 dB here, on other test sentences and while predicting the excitation this paper copies [[3]](#ref-3). The changed component, a trained network from raw MRI frames to vocoder spectra (M06), is ahead as a first demonstration over four speakers; its stacked-frame input comes from the author's ultrasound work [[4]](#ref-4). The strongest confound: every sentence is driven by the speaker's recorded LP residual (Sec. 2.2), so MCD and listening scores rate an envelope placed on true pitch, voicing and timing. Two conclusions outrun the evidence (Sec. 4): that MRI's spatial coverage beats ultrasound's frame rate, which rests on a cross-study MCD comparison, and that recurrent networks suit MRI better (Secs. 4-5), which is confounded with the ten-frame input that Sec. 3.2 itself credits. Speaker m1, 74% out of sync by the author's own check (Sec. 4), stays in every average.

## Against the field, component by component

### M06 Processing: trained mapping from MRI frames to speech parameters

**Usual approach:** At first public, the one earlier system that turned recorded vocal-tract MRI into speech segmented air-tissue contours and drove Maeda's time-domain acoustic simulation, with F0 set to a line from 250 to 160 Hz and no trained mapping [[2]](#ref-2); that is 1 of 1 earlier MRI-to-speech systems (Appendix). The paper departs by regressing 24-order MGC-LSP from raw 68×68 frames with a fully connected network, a CNN and a CNN-LSTM over 10 frames, network types its author's group used for ultrasound (Sec. 2.3), with stacked frames as in [[4]](#ref-4).

**State of the art:** On the paper's own route, the later per-speaker system (2021) reaches 5.51 dB mean MCD with the full spectrum predicted from the images, over speakers F2, F3, M2 and M3 with 2 test sentences each [[3]](#ref-3). Intelligibility is reported only on other routes: 15.18% WER for one USC-TIMIT speaker resynthesized in an LJSpeech voice through predicted text, 65.65% in the speaker's own voice [[5]](#ref-5), and 4.5-11.1% dWER on read speech from held-out speakers of another corpus [[6]](#ref-6). The 4.02 dB here is not comparable with 5.51 dB: one side keeps the recorded residual, the other predicts the full spectrum, as the later authors note (Sec. IV) [[3]](#ref-3).

None of the earlier MRI-to-speech systems learned the mapping (0 of 1, Appendix); the other MRI studies it cites are inversion, recognition, or gesture- and video-driven synthesis (Sec. 1). Within two years four image-frame systems took the same route, among them [[3]](#ref-3) and [[7]](#ref-7). The verdict is ahead under first demonstration: speech parameters predicted by a trained model from rtMRI on held-out sentences of four speakers, against a closest prior built on contour tracking, a rule-set glottis and an artificial pitch line [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 460 read sentences per speaker, supine | Prompted read sentences | – | standard |
| M02 Training-only supervision | Parallel scanner audio, MGC-LSP targets | Paired audio as regression target | – | standard |
| M03 Training and adaptation | Per-speaker models, 430/20/10 split | Speaker-dependent training | – | standard |
| M04 Use-time action | Audible read speech | Audible speech recorded with the sensor | – | standard |
| M05 Sensors | Midsagittal rtMRI, 68×68 px, 23.18 fps | Midsagittal rtMRI (1) | – | standard |
| M06 Processing and decoding | Raw frames to MGC-LSP; FC-DNN, CNN, CNN-LSTM (10 frames) | Tracked contours to a physical simulator (1) | – | ahead |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | MGC-LSP envelope with the recorded LP residual | Spectral features, excitation from outside the images | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Noise-cancelled scanner audio; MCD without c0 | Recorded audio as reference | – | standard |
| M12 Evaluation | 10 test sentences per speaker; MUSHRA, 10 listeners; one run each | Per-speaker held-out sentences | – | standard |
| M13 Device and cost | Offline; scanner not portable | – | – | not applicable |

## Where the claims outrun the evidence

- **Recorded excitation.** The paper states it (Sec. 2.2): the predicted MGC-LSP filter the original residual, so the CNN-LSTM's mean of 66 against 85 for vocoded speech (Fig. 3) should be read as an upper bound on what the images deliver. The author's group had predicted F0 from ultrasound images in 2019 [[8]](#ref-8); the later MRI system predicts the full spectrum [[3]](#ref-3).
- **Spatial coverage against frame rate.** Sec. 4 rests this on 2.8-4.5 dB here against "around 5 dB" for ultrasound in an earlier study, with other data and targets, c0 excluded here (Sec. 3.1) and the recorded excitation kept; speakers f2 and m2, at 4.40 and 4.51 dB, sit within 0.6 dB of the ultrasound figure<!--calc-->.
- **Recurrence or context.** The CNN-LSTM sees 10 frames, the FC-DNN and CNN one (Sec. 2.3). The 0.65 dB average MCD gain (4.67 to 4.02 dB, 13.9% relative) and the listening preference cannot be assigned to the recurrent layers<!--calc-->. When the later study gave every network a frame sequence, its three variants landed within 0.07 dB (5.56, 5.58, 5.51 dB) [[3]](#ref-3)<!--calc-->.
- **Speaker m1.** The author traces m1's weak scores to 68 of 92 recordings out of sync (Sec. 4) and finds no significant network difference for m1 in listening (Sec. 3.2); m1 still enters every average, and its CNN-LSTM MCD of 4.34 dB is no better than the FC-DNN's 4.32 dB (Table 2).

## What the field needs next

1. M08: predict the excitation from the images and report it beside the recorded-excitation result on the same sentences.
2. M06: give the FC-DNN and CNN the same 10-frame window before crediting recurrence.
3. M05 and M12: compare MRI with ultrasound or EMA under one recipe; the corpus itself pairs rtMRI with EMA [[9]](#ref-9).
4. M11: check audio-image synchrony before training.

## Questions for the authors

- Which coefficients, frame alignment and scaling enter the MCD, and was the ultrasound figure of around 5 dB computed the same way?
- Were m1's test sentences out of sync, and what do the averages become without m1?
- How were the test and listening sentences chosen?

## Appendix: literature search

**M06 rtmri-to-speech-input-representation.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI, classified by input representation and synthesis path (trained mapping or physical simulation); MRI recognition and classification, inversion, segmentation, analysis, acquisition, synthesizers not driven by a recorded MRI sequence, articulatory video synthesis and non-MRI decoders are excluded; every MRI work the target cites receives a decision; versions count once; prior = first public before 2020-02, [concurrent] = 2020-02 to 2021-02. Counts: 7,345 slot-filled unique studies; 88 unique studies by keyword matches (main text). The 102 decided records of this topic table plus three works the target cites that have no record received a decision: 20 records (19 systems) included. Included: 1 earlier system, classified: tracked contours to a physical simulator 1 [[2]](#ref-2), trained mapping 0; the target (2 records); 0 [concurrent]; 17 [later], 4 of them image frames to a trained spectral mapping within two years, including [[3]](#ref-3) and [[7]](#ref-7). The target's other MRI references (recognition, inversion, gestural synthesis, video synthesis) are excluded. Usual design at the target's time: contours to a physical simulator, 1 of 1 (confirmed). Papers read: [[2]](#ref-2) (deciding prior), [[3]](#ref-3), [[6]](#ref-6) (state of the art), [[5]](#ref-5) (Table IV); earlier entries of this topic table: [[7]](#ref-7), and [[10]](#ref-10) as an EMA waveform-output comparison, outside this population. Known-item recall 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Target. arXiv v1 3 August 2020. [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md) [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md)
2. <a id="ref-2"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; cited by the target; tracked contours drive a physical acoustic simulation with rule-set glottis and F0. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
3. <a id="ref-3"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Later; same USC-TIMIT route with the full spectrum predicted from the images. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders) [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
4. <a id="ref-4"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017, 3672-3676. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Prior; same author; the ultrasound pipeline the target carries over (target ref. [9]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md) [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md)
5. <a id="ref-5"></a>Shah, N., Kashyap, A., Karande, S., Gandhi, V. “MRI2Speech: Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. IEEE ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10889895](https://doi.org/10.1109/ICASSP49660.2025.10889895). arXiv:[2412.18836](https://arxiv.org/abs/2412.18836). Later; text predicted from the MRI drives a text-to-speech voice; USC-TIMIT. [later]
6. <a id="ref-6"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Later; held-out speakers of the USC 75-Speaker corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data) [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
7. <a id="ref-7"></a>Liu, X., Xing, F., Stone, M., Prince, J. L., Kim, J., El Fakhri, G., et al. “CMRI2SPEC: Cine MRI Sequence to Spectrogram Synthesis via a Pairwise Heterogeneous Translator.” *Proc. IEEE ICASSP 2022*, 2022, 1481-1485. doi:[10.1109/ICASSP43922.2022.9746381](https://doi.org/10.1109/ICASSP43922.2022.9746381). Later; cine MRI sequences to spectrograms. [later] [wiki: pmc-9544268-cmri2spec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9544268-cmri2spec/article.md)
8. <a id="ref-8"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-Based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019, 894-898. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). Prior; same author; F0 predicted from ultrasound images (target ref. [13]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md)
9. <a id="ref-9"></a>Narayanan, S., Toutios, A., Ramanarayanan, V., Lammert, A., Kim, J., Lee, S., et al. “Real-Time Magnetic Resonance Imaging and Electromagnetic Articulography Database for Speech Production Research (TC).” *The Journal of the Acoustical Society of America*, 2014, 136(3), 1307-1311. doi:[10.1121/1.4890284](https://doi.org/10.1121/1.4890284). Prior; the USC-TIMIT corpus used by the target (target ref. [20]).
10. <a id="ref-10"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). Later; EMA features fed directly to an autoregressive HiFi-GAN. [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)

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
- [`components/M06/rtmri-to-speech-input-representation.csv`](../../components/M06/rtmri-to-speech-input-representation.csv): M06 topic "rtmri-to-speech-input-representation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
