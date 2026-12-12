# Deep Speech Synthesis from MRI-Based Articulatory Representations

Peter Wu, Tingle Li, Yijing Lu, Yubin Zhang, Jiachen Lian, Alan W Black, Louis Goldstein, Shinji Watanabe, Gopala K. Anumanchipalli. Interspeech 2023. [doi:10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316) · [arXiv:2307.02471](https://arxiv.org/abs/2307.02471)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read and spontaneous speech in the scanner, one speaker | Read speech in the scanner |  | ● Standard (Material includes single-word nonce items.) |
| M02 Teacher signal | Commercially enhanced audio blended 0.9/0.1 with the original | Noise-cancelled corpus audio |  | ● Standard (Earlier denoising of MRI target audio: spectral subtraction (Tanji 2021). Enhancer undisclosed.) |
| M03 Train / calibrate | One speaker; decoder initialized from a LibriTTS vocoder | Per-speaker training |  | ● Standard (–) |
| M04 Use-time act | Audible speech | Audible speech |  | ● Standard (No silent or mouthed condition.) |
| M05 Sensing | Midsagittal rtMRI, 83 fps, 84x84 | Midsagittal rtMRI corpus |  | ● Standard (Higher frame rate than USC-TIMIT.) |
| M06 Decoding | 115 tracked contour points (230 dims) fed to a HiFi-GAN-type decoder that outputs the waveform | Image frames to spectral features, then vocoder, of 6 | 5 of 6 | ▲ Ahead (Ahead by design for the contour input, one speaker and one run each; the direct waveform path was the group's EMA design (2022). No image-input control.) |
| M07 Runtime aids | No language model | None |  | ● Standard (–) |
| M08 Output | Speech waveform | Speech waveform |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned transcripts, manually corrected | Corpus transcripts |  | ● Standard (–) |
| M12 Evaluation | One speaker, random 200/11/25 utterance split; MCD, Whisper CER, 54-vote AB test | Per-speaker models, of 5 | 3 of 5 | ● Standard (Trained decoders only; no repeated runs; 13 of 25 test items are single words.) |
| M13 Hardware & limits | Offline; 0.58 s CPU per utterance, 15M parameters | Offline laboratory study |  | ● Standard (–) |

</details>

## Verdict

No earlier MRI-to-speech system reports a recognition score, so the paper's 69.2% CER on 25 utterances of one speaker [[1]](#ref-1) has no anchor; the nearest earlier result is 5.51 dB MCD and 0.43 STOI from image input on another corpus [[2]](#ref-2), against 6.64 dB here with a different reference and recipe. Today, on the same speaker and split, a later model of the group reaches 33.4% WER against 69.5% for its re-run of this decoder [[3]](#ref-3), and image input reaches 4.5-11.1% dWER on held-out speakers of the same corpus [[4]](#ref-4). The contour input (M06) is ahead by design, shown on one speaker and one run: none of the five earlier learned MRI decoders takes tracked contours, and the one earlier contour-driven system used a physical simulator [[5]](#ref-5) (Appendix). The direct waveform decoder [[6]](#ref-6) and enhanced training audio (M02) [[7]](#ref-7) are standard. The strongest confound: both baselines take the same contour vectors (Sec. 3.2), so the paper shows that contours can be decoded, not that they beat image input. The MRI-over-EMA conclusion (Sec. 6) rests on 0.35 dB MCD and 4.0 CER points between one run each<!--calc-->.

## Against the field, component by component

### M06 Processing: tracked contours in, waveform out

**Usual approach:** Five of six earlier MRI-to-speech systems feed image frames to a learned network that predicts spectral features for a vocoder (Appendix), from raw pixels [[8]](#ref-8) to image sequences [[2]](#ref-2), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10). The paper feeds 115 tracked contour points to a decoder that outputs the waveform (Sec. 2, Sec. 3.3).

**State of the art:** On the same speaker and split, multimodal pre-training with contour input reaches 33.4% WER (2024) on the 12 sentence test utterances, against 69.5% for the group's re-run of this decoder with 155 points and 16 kHz audio [[3]](#ref-3); MCD is not comparable across the two setups. Under other conditions image input is far ahead: 4.5-11.1% read-speech dWER on held-out speakers of the same corpus (2026) [[4]](#ref-4).

The closest earlier design, which the target does not cite, is Toutios et al. 2016 [[5]](#ref-5): 184 tracked contour points per frame drive Maeda's acoustic simulation with rule-set glottis and velum, with an MFCC error the authors judged below earlier reports. Ahead by design for the input: no earlier learned MRI decoder takes contour coordinates (0 of 5, Appendix); the concurrent image-input system of Otani et al. reaches 0.7% WER on a cleaner Japanese corpus but 102.6% on USC-TIMIT [[11]](#ref-11), so corpus quality may matter more than the representation.

The waveform path is standard: it is the group's 2022 EMA design [[6]](#ref-6), credited in Sec. 3.1. Its gain, 6.64 against 7.31 dB MCD and 69.2% against 84.7% CER (Tables 3, 4), is measured against a baseline rebuilt on the contour vectors (Sec. 3.2), not the image model it is named after [[2]](#ref-2), one run each, with per-utterance CER spreads of 28.1 and 36.4 points.

### M02 Training-only supervision: enhanced target audio

**Usual approach:** The earlier learned MRI decoders train on corpus audio after the noise cancellation released with it [[8]](#ref-8), [[2]](#ref-2); Tanji et al. 2021 added spectral subtraction for a Japanese corpus that had none [[7]](#ref-7). The paper trains on a 0.9/0.1 blend of commercially enhanced and original audio (Sec. 3.4).

**State of the art:** The authors state that the blend is more intelligible than enhanced audio alone (Sec. 3.4) but give no numbers, and no published MRI study does; the later same-speaker system keeps this enhancement (2024) [[3]](#ref-3).

Standard: denoising target audio predates the paper [[7]](#ref-7), and a concurrent system used a deep enhancer too [[11]](#ref-11). The authors concede the enhancer is proprietary (Sec. 3.4), which leaves the paper's largest effect unreproducible: listeners preferred the paper's model in 53 of 54 votes against the undenoised baseline and in 33 against the denoised one (Table 2)<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read and spontaneous speech in the scanner, one speaker | Read speech in the scanner | – | standard |
| M02 Training-only supervision | Commercially enhanced audio blended 0.9/0.1 with the original | Noise-cancelled corpus audio | – | standard |
| M03 Training and adaptation | One speaker; decoder initialized from a LibriTTS vocoder | Per-speaker training | – | standard |
| M04 Use-time action | Audible speech | Audible speech | – | standard |
| M05 Sensors | Midsagittal rtMRI, 83 fps, 84x84 | Midsagittal rtMRI corpus | – | standard |
| M06 Processing and decoding | 115 tracked contour points (230 dims) fed to a HiFi-GAN-type decoder that outputs the waveform | Image frames to spectral features, then vocoder, of 6 (5) | 33.4% WER, same speaker and split (2024) [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | No language model | None | – | standard |
| M08 Output | Speech waveform | Speech waveform | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Forced-aligned transcripts, manually corrected | Corpus transcripts | – | standard |
| M12 Evaluation | One speaker, random 200/11/25 utterance split; MCD, Whisper CER, 54-vote AB test | Per-speaker models, of 5 (3) | 33.4% WER on the 12 sentence test utterances (2024) [[3]](#ref-3) | standard |
| M13 Device and cost | Offline; 0.58 s CPU per utterance, 15M parameters | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- MRI over EMA (Sec. 6). The EMA set is six points taken from the same contours, 12 dimensions against 230, trained once; 6.64 against 6.986 dB MCD and 69.2% against 73.2% CER sit inside per-utterance spreads of 0.64 dB and 28.1 points, and Sec. 7 finds every EMA location important. The data support "comparable", not "more complete".
- Intelligibility (Table 4). The group's 2024 re-run of this decoder drops the single-word nonce items as unsuitable for recognition, keeping 12 of 25 test utterances, and scores 48.2% CER [[3]](#ref-3); most of the gap to 69.2% probably comes from the 13 single-word items, though the re-run also changed points and sampling rate<!--calc-->.
- Feature pruning (Sec. 2). The cut from 170 to 115 points has no stated selection data, and the Sec. 7 ranking uses test-set MCD.

## What the field needs next

- M06: one decoder trained on raw frames and on contours of the same split.
- M12: results on the sentence subset with repeated runs, and held-out speakers of the 75-speaker corpus, which the authors plan (Sec. 8).
- M02: original against open-source and commercial enhancement of the targets, scored by recognition against transcripts.

## Questions for the authors

- Which Whisper model and text normalization produced the CER, and what is the CER on sentences alone?
- Which data decided the pruning from 170 to 115 points?
- Were the CBL baselines initialized from the same LibriTTS vocoder, and how do results vary across seeds?

## Appendix: literature search

**M06 rtmri-to-speech-input-representation.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI (real-time, dynamic, cine or tagged), classified by the input representation fed to synthesis (image frames or sequences, tracked contour or landmark coordinates, tagged-MRI motion fields) and by the synthesis path; MRI recognition, inversion, segmentation, analysis, acquisition, synthesizers not driven by recorded MRI, X-ray and non-MRI decoders are excluded; versions count once; prior = first public before 2023-01, [concurrent] 2023-01 to 2024-01. Counts: 7,345 slot-filled unique studies; 88 unique studies by keyword matches (main text), 1 more by full-text keyword. All 91 keyword records plus 11 added from the topic tables and the target's reference list received a decision: 20 records included, 82 excluded. Included: 6 earlier systems (7 records), all classified: image frames to a learned network predicting spectral features 5 [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10); tracked contours to a physical simulator 1 [[5]](#ref-5); tracked contours to a learned decoder 0. Synthesis path of the 6: spectral features then vocoder or inversion 5, simulation 1, learned waveform output 0. 3 [concurrent], one with image input read [[11]](#ref-11); 9 [later], one with the same contour input [[3]](#ref-3) and one with image input on held-out speakers [[4]](#ref-4). Usual design: image frames to spectral features, 5 of 6 (confirmed). Papers read: [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6) (deciding priors), [[11]](#ref-11) [concurrent], [[3]](#ref-3), [[4]](#ref-4) (state of the art). Known-item recall 1.0 (6 of 6).

**M12 rtmri-decoding-test-split.** Inclusion rule: the same population restricted to trained decoders (the physical simulation of Toutios 2016 excluded), classified by the speaker relation between training and test. Counts: 6,960 slot-filled unique studies; 88 unique studies by keyword matches (main text). Earlier trained decoders 5, all classified: per-speaker models 3 [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7); held-out speakers 2 [[9]](#ref-9), [[10]](#ref-10). Usual design: per-speaker models, 3 of 5 (confirmed). Papers read: [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0 (6 of 6, same keyword population as the M06 topic).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Target. arXiv v1 5 July 2023. [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
2. <a id="ref-2"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Prior; images to mel spectrogram, WaveGlow. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders) [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
3. <a id="ref-3"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). Later; same speaker and split, multimodal pre-training. [later] [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
4. <a id="ref-4"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Later; image input, held-out speakers of the 75-speaker corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data) [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
5. <a id="ref-5"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; tracked contours drive a physical acoustic simulation. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
6. <a id="ref-6"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). Prior; same group; EMA fed directly to an autoregressive HiFi-GAN. [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
7. <a id="ref-7"></a>Tanji, R., Ohmura, H., Katsurada, K. “Using Transposed Convolution for Articulatory-to-Acoustic Conversion from Real-Time MRI Data.” *Proc. Interspeech 2021*, 2021, 3176-3180. doi:[10.21437/Interspeech.2021-906](https://doi.org/10.21437/Interspeech.2021-906). Prior; image crops to mel-cepstrum; spectral subtraction on the Japanese corpus audio.
8. <a id="ref-8"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Prior; raw pixels to spectral parameters, recorded excitation. [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md) [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md)
9. <a id="ref-9"></a>Liu, X., Xing, F., Stone, M., Prince, J. L., Kim, J., El Fakhri, G., et al. “CMRI2SPEC: Cine MRI Sequence to Spectrogram Synthesis via a Pairwise Heterogeneous Translator.” *Proc. IEEE ICASSP 2022*, 2022, 1481-1485. doi:[10.1109/ICASSP43922.2022.9746381](https://doi.org/10.1109/ICASSP43922.2022.9746381). Prior; cine MRI sequences to spectrograms. [wiki: pmc-9544268-cmri2spec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9544268-cmri2spec/article.md)
10. <a id="ref-10"></a>Liu, X., Xing, F., Prince, J. L., Zhuo, J., Stone, M., El Fakhri, G., et al. “Tagged-MRI Sequence to Audio Synthesis via Self Residual Attention Guided Heterogeneous Translator.” *Proc. MICCAI 2022, Lecture Notes in Computer Science*, 2022, 376-386. doi:[10.1007/978-3-031-16446-0_36](https://doi.org/10.1007/978-3-031-16446-0_36). arXiv:[2206.02284](https://arxiv.org/abs/2206.02284). Prior; tagged-MRI sequences to mel spectrograms.
11. <a id="ref-11"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. Interspeech 2023*, 2023, 127-131. doi:[10.21437/Interspeech.2023-286](https://doi.org/10.21437/Interspeech.2023-286). Concurrent; image input, mel spectrogram and HiFi-GAN; deep-enhanced USC-TIMIT audio. [concurrent] [wiki: isca-otani23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani23_interspeech/article.md)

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
- [`components/M12/rtmri-decoding-test-split.csv`](../../components/M12/rtmri-decoding-test-split.csv): M12 topic "rtmri-decoding-test-split", every candidate paper with its decision (6960 slot-filled, 88 pattern match, usual design in 11, 5 read in full)


## More reviews in Other sensors

- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.
- [MindSpeech: Continuous imagined speech decoding using high-density fNIRS and prompt tuning for advanced human-AI interaction](../mindspeech-continuous-imagined-speech-decoding-using-high-density-fnirs-and-prompt-tuning-for-advanc/) (2024). First fNIRS decoder to generate free text (sentence continuations); its gain over shuffled brain input is small and, corrected over seven metrics, holds for two of four participants.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.
- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../exploring-language-dependency-in-ultrasound-to-speech-synthesis/) (2025). The only second-language test of an ultrasound-to-speech system: English mel error was 5-43% higher, but English was the speakers' non-native language and no listening test was run.
- [Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification](../feature-generation-with-genetic-algorithms-for-imagined-speech-eeg-signal-classification/) (2025). 96% on two imagined Spanish words shares no measure with earlier yes/no results (85.2% pooled; 69.3% online); overlapping windows of one trial can fall on both sides of the split.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
