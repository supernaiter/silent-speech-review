# Deep Speech Synthesis from MRI-Based Articulatory Representations

Peter Wu, Tingle Li, Yijing Lu, Yubin Zhang, Jiachen Lian, Alan W Black, Louis Goldstein, Shinji Watanabe, Gopala K. Anumanchipalli. Interspeech 2023. [doi:10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316) · [arXiv:2307.02471](https://arxiv.org/abs/2307.02471)

## Verdict

No earlier result shares the paper's measure: its 6.64 dB MCD and 69.2% CER on 25 utterances of one speaker [[1]](#ref-1) have no counterpart, the closest earlier MRI system scoring 4.02 dB MCD on another corpus with the recorded excitation kept [[2]](#ref-2); today, on the same speaker and split, a later model of the group reaches 33.4% WER against 69.5% for this one [[3]](#ref-3). The input representation (M06) is ahead by design: none of the five earlier learned MRI-to-speech decoders takes tracked vocal-tract contours, and the one earlier contour-driven system used a physical simulator, not a learned mapping [[4]](#ref-4) (Appendix). The direct waveform decoder is the group's EMA design moved to MRI [[5]](#ref-5), and enhanced training audio (M02) follows earlier denoising of scanner audio [[6]](#ref-6), so both are standard. The strongest confound: both baselines take the same contour vectors (Sec. 3.2), so the paper shows that contours can be decoded, not that they beat image input. The conclusion that MRI features are more complete than EMA (Sec. 6) rests on 0.35 dB MCD and 4.0 CER points between one run each, against an EMA set with 12 of the 230 input dimensions<!--calc-->.

## Against the field, component by component

### M06 Processing: tracked contours in, waveform out

**Usual approach:** Five of six earlier MRI-to-speech systems feed image frames to a learned network that predicts spectral features for a vocoder (Appendix), from raw pixels [[2]](#ref-2) to image sequences [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9). The paper feeds 115 tracked contour points, a 230-dimensional vector, to a HiFi-GAN-type decoder that outputs the waveform (Sec. 2, Sec. 3.3).

**State of the art:** On the same speaker and 200/11/25 split, multimodal pre-training with contour input reaches 33.4% WER (2024) on the 12 sentence test utterances, against 69.5% for this model [[3]](#ref-3), half the error<!--calc-->.

The closest earlier design, which the target does not cite, is Toutios et al. 2016 [[4]](#ref-4): 184 tracked contour points per frame drive Maeda's acoustic simulation with rule-set glottis and velum, judged only informally. The claim that direct waveform synthesis from MRI "has not yielded successful results previously" (Sec. 3.3) holds for learned models only. Ahead by design for the input: no earlier learned MRI decoder takes contour coordinates (0 of 5, Appendix).

The waveform path is standard: feeding articulatory coordinates directly into an autoregressive HiFi-GAN was the group's 2022 EMA design [[5]](#ref-5), credited in Sec. 3.1. Its gain is measured against a baseline rebuilt on the contour vectors with 1D convolutions (Sec. 3.2), not the image model it is named after [[7]](#ref-7): 6.64 against 7.31 dB MCD and 69.2% against 84.7% CER (Tables 3, 4), one run each, with per-utterance spreads of 28.1 and 36.4 CER points. Both sides train on enhanced targets, so the difference belongs to the decoder, with no run spread to judge it by.

### M02 Training-only supervision: enhanced target audio

**Usual approach:** The earlier learned MRI decoders train on corpus audio after the noise cancellation released with it [[2]](#ref-2), [[7]](#ref-7); Tanji et al. 2021 added spectral subtraction for a Japanese corpus that had none [[6]](#ref-6). The paper runs the audio through a commercial enhancer and trains on a 0.9/0.1 blend of enhanced and original waveforms (Sec. 3.4).

**State of the art:** No MRI study compares enhanced and original targets by intelligibility; the later same-speaker system keeps this enhancement (2024) [[3]](#ref-3).

Standard: denoising target audio predates the paper [[6]](#ref-6). The authors concede the enhancer is proprietary (Sec. 3.4), which leaves the paper's largest effect unreproducible: listeners preferred the paper's model in 53 of 54 votes against the undenoised baseline and in 33 against the denoised one (Table 2)<!--calc-->. MCD is scored against the denoised ground truth (Table 3), so it also rewards matching the enhancer.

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
- Intelligibility (Table 4). A later re-scoring by the same group drops the single-word nonce items as unsuitable for recognition and keeps 12 of the 25 test utterances [[3]](#ref-3); on those, this model scores 48.2% CER, so the 13 single-word items raise the reported 69.2%<!--calc-->.
- Feature pruning (Sec. 2). The cut from 170 to 115 points has no stated selection data, and the Sec. 7 ranking uses test-set MCD.

## What the field needs next

- M06: the same decoder trained on raw frames and on contours of the same speaker and split, to show whether tracking helps.
- M12: results on the sentence subset with repeated runs, and held-out speakers of the 75-speaker corpus, which the authors plan (Sec. 8).
- M02: original against open-source and commercial enhancement of the targets, scored by recognition against transcripts.

## Questions for the authors

- Which Whisper model and text normalization produced the CER, and what is the CER on sentences alone?
- Which data decided the pruning from 170 to 115 points?
- Were the CBL baselines initialized from the same LibriTTS vocoder, and how do results vary across seeds?

## Appendix: literature search

**M06 rtmri-to-speech-input-representation.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI (real-time, dynamic, cine or tagged), classified by the input representation fed to synthesis (image frames or sequences, tracked contour or landmark coordinates, tagged-MRI motion fields) and by the synthesis path; MRI recognition, inversion, segmentation, analysis, acquisition, synthesizers not driven by recorded MRI, X-ray and non-MRI decoders are excluded; versions count once; prior = first public before 2023-01, [concurrent] 2023-01 to 2024-01. Counts: 7,345 slot-filled unique studies; 88 unique studies by keyword matches (main text), 1 more by full-text keyword. All 91 keyword records plus 11 added from the topic tables and the target's reference list received a decision: 20 records included, 82 excluded. Included: 6 earlier systems (7 records), all classified: image frames to a learned network predicting spectral features 5 [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9); tracked contours to a physical simulator 1 [[4]](#ref-4); tracked contours to a learned decoder 0. Synthesis path of the 6: spectral features then vocoder or inversion 5, simulation 1, learned waveform output 0. 3 [concurrent], 9 [later], one of them with the same contour input [[3]](#ref-3). Usual design: image frames to spectral features, 5 of 6 (confirmed). Papers read: [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5) (deciding priors), [[3]](#ref-3) (state of the art). Known-item recall 1.0 (6 of 6).

**M12 rtmri-decoding-test-split.** Inclusion rule: the same population, classified by the speaker relation between training and test. Counts: 6,960 slot-filled unique studies; 88 unique studies by keyword matches (main text). Earlier systems 6, classified 5: per-speaker models 3 [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7); held-out speakers 2 [[8]](#ref-8), [[9]](#ref-9); unclassified 1 [[6]](#ref-6). Usual design: per-speaker models, 3 of 5 (confirmed). Paper read: [[3]](#ref-3). Known-item recall 1.0 (6 of 6, same keyword population as the M06 topic).

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-speech-synthesis-from-mri-based-articulatory-representations.bib](deep-speech-synthesis-from-mri-based-articulatory-representations.bib).

1. <a id="ref-1"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Target. arXiv v1 5 July 2023. [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
2. <a id="ref-2"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Prior; raw pixels to spectral parameters, recorded excitation. [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md) [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md)
3. <a id="ref-3"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). Later; same speaker and split, multimodal pre-training. [later] [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)
4. <a id="ref-4"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; tracked contours drive a physical acoustic simulation. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
5. <a id="ref-5"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). Prior; same group; EMA fed directly to an autoregressive HiFi-GAN. [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
6. <a id="ref-6"></a>Tanji, R., Ohmura, H., Katsurada, K. “Using Transposed Convolution for Articulatory-to-Acoustic Conversion from Real-Time MRI Data.” *Proc. Interspeech 2021*, 2021, 3176-3180. doi:[10.21437/Interspeech.2021-906](https://doi.org/10.21437/Interspeech.2021-906). Prior; image crops to mel-cepstrum; spectral subtraction on the Japanese corpus audio.
7. <a id="ref-7"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Prior; images to mel spectrogram, WaveGlow. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders) [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
8. <a id="ref-8"></a>Liu, X., Xing, F., Stone, M., Prince, J. L., Kim, J., El Fakhri, G., et al. “CMRI2SPEC: Cine MRI Sequence to Spectrogram Synthesis via a Pairwise Heterogeneous Translator.” *Proc. IEEE ICASSP 2022*, 2022, 1481-1485. doi:[10.1109/ICASSP43922.2022.9746381](https://doi.org/10.1109/ICASSP43922.2022.9746381). Prior; cine MRI sequences to spectrograms. [wiki: pmc-9544268-cmri2spec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9544268-cmri2spec/article.md)
9. <a id="ref-9"></a>Liu, X., Xing, F., Prince, J. L., Zhuo, J., Stone, M., El Fakhri, G., et al. “Tagged-MRI Sequence to Audio Synthesis via Self Residual Attention Guided Heterogeneous Translator.” *Proc. MICCAI 2022, Lecture Notes in Computer Science*, 2022, 376-386. doi:[10.1007/978-3-031-16446-0_36](https://doi.org/10.1007/978-3-031-16446-0_36). arXiv:[2206.02284](https://arxiv.org/abs/2206.02284). Prior; tagged-MRI sequences to mel spectrograms.
