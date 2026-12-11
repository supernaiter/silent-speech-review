# Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders

Yide Yu, Amin Honarmandi Shandiz, László Tóth. EUSIPCO 2021. [doi:10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153) · [arXiv:2104.11598](https://arxiv.org/abs/2104.11598)

## Verdict

At first public this was the first speech decoded from real-time MRI whose excitation, not only its spectral envelope, came from the images (Appendix), at 5.51 dB mean MCD over four USC-TIMIT speakers [[1]](#ref-1), against 4.40 and 4.51 dB on two of the same speakers for the only earlier learned mapping, which kept the recorded excitation [[2]](#ref-2); today the same route with a fine-tuned vocoder reaches PESQ 2.07 on speaker M3 (target 1.81), at 102.6% WER [[3]](#ref-3). The output route (M08) is ahead as a first demonstration for MRI, though the design, a mel target rendered by WaveGlow with pitch inside the spectrum, is the group's ultrasound system [[4]](#ref-4). The network comparison (M06) is standard: the three variants differ by 0.07 dB MCD<!--calc-->, which the authors themselves call negligible (Sec. IV). The strongest confound is the missing resynthesis of the true mel spectrum through the same vocoder, so the STOI of 0.43 and PESQ of 1.75 (Table IV) cannot be split between the MRI mapping, the vocoder and the noisy scanner references. The pitch claim rests on one spectrogram (Fig. 3) and is never measured (Tables II-IV).

## Against the field, component by component

### M08 Output: where the excitation comes from

**Usual approach:** Both earlier MRI-to-speech systems take the excitation from outside the images (Appendix): Toutios et al. drive an acoustic simulator with a glottis set by rule and F0 fixed to a ramp from 250 to 160 Hz [[5]](#ref-5), and Csapó predicts only the spectral envelope and filters the recorded residual [[2]](#ref-2). The paper predicts the 80-band mel spectrum and lets a pre-trained WaveGlow generate filter and source together (Sec. II-B).

**State of the art:** The same route with HiFi-GAN fine-tuned on enhanced scanner audio gives PESQ 2.07 and F0 RMSE 27.6 Hz on USC-TIMIT speaker M3 (2023) [[3]](#ref-3), against 1.81 for the target on M3 (Table IV), on another random split, and is still unintelligible at 102.6% WER. The best MRI intelligibility now, 4.5-11.1% dWER on read speech of held-out speakers of another corpus (2026), also vocodes a predicted mel spectrum [[6]](#ref-6).

Neither of the two earlier systems estimates pitch from the images (Appendix), and the [concurrent] system of Tanji et al. [[7]](#ref-7) still takes F0 and aperiodicity from the recording, as Otani et al. describe it [[3]](#ref-3). The three classified of 15 later systems all generate the excitation from the MRI [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8) (Appendix), and Otani et al. credit the target with showing that F0 can be estimated from 13 MRI frames [[3]](#ref-3). Ahead, as a first demonstration on this signal; the design already worked on ultrasound, where F0 rides inside the mel spectrum [[4]](#ref-4).

### M06 Decoding network

**Usual approach:** A CNN feeding an LSTM over consecutive frames, as in the only earlier learned MRI mapping, which used 10-frame sequences [[2]](#ref-2). The paper compares 2D-CNN+BiLSTM, 3D-CNN and 3D-CNN+BiLSTM on 13-frame windows with an MAE loss, the 3D variants taken from the group's [concurrent] ultrasound work [[9]](#ref-9).

**State of the art:** – ; no later MRI system repeats this comparison; later mel-route systems (2023, 2026) use an EfficientNetV2 encoder [[3]](#ref-3), [[6]](#ref-6).

Test MAE is 0.33 for all three networks (Table II) and mean MCD spans 5.51-5.58 dB (Table III). Standard: a known design moved from ultrasound, with no difference that two test items per speaker could resolve.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read MOCHA-TIMIT sentences in the scanner, 4 of 10 USC-TIMIT speakers | Read speech in the scanner | – | standard |
| M02 Training-only supervision | Parallel noise-cancelled scanner audio as mel targets | Parallel audio | – | standard |
| M03 Training and adaptation | One model per speaker, trained from scratch | Per-speaker models | – | standard |
| M04 Use-time action | Audible speech | Audible speech | – | standard |
| M05 Sensors | Midsagittal rtMRI, 23 fps, 64x64 | Midsagittal rtMRI corpus | – | standard |
| M06 Processing and decoding | 2D-CNN+BiLSTM, 3D-CNN, 3D-CNN+BiLSTM on 13-frame windows, MAE loss | CNN with LSTM over consecutive frames | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | 80-band mel spectrum rendered by pre-trained WaveGlow; excitation from the MRI | Excitation taken from outside the images, of 2 (2) | PESQ 2.07 on speaker M3, same route with a fine-tuned vocoder (2023) [[3]](#ref-3) | ahead |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Noise-cancelled scanner recording | Recorded speech | – | standard |
| M12 Evaluation | 2 test items of 92 per speaker; MAE, MCD, STOI, PESQ, SDR; no listening test, no F0 measure | Per-speaker split with objective scores | – | standard |
| M13 Device and cost | Offline | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- Pitch (Sec. V). The lowest pitch harmonics are shown on one spectrogram of one M3 sentence (Fig. 3); no F0 or voicing error is reported, though later work measured both on this corpus: voicing error 17.2% predicted against 12.0% resynthesized [[3]](#ref-3).
- Quality attribution (Sec. IV). The authors blame noisy originals and the mel scale of WaveGlow; neither is tested, the vocoder's training data and adaptation are not stated (Sec. II-B), and there is no resynthesis anchor; a later one on USC-TIMIT gives PESQ 3.15 [[3]](#ref-3).
- Comparison with Csapó (Sec. IV). The authors state the difference in excitation fairly, but their MCD computation is not described while Csapó's excludes the 0th coefficient [[2]](#ref-2), so the 1.44 and 0.89 dB gaps on F2 and M2 are not a measured cost of reconstructing pitch<!--calc-->.
- Later evidence. Adapted to contour input on one speaker with denoised targets and another vocoder, the paper's network scores MCD 7.31 dB and CER 84.7% against 6.64 dB and 69.2% for direct waveform generation [[8]](#ref-8).

## What the field needs next

- M08 and M12: report the vocoder on the true mel spectrum next to the MRI output, plus F0 and voicing errors, so mapping error and vocoder error separate.
- M12: an intelligibility score (recognizer or listeners) with more than two test items per speaker.

## Questions for the authors

- Sec. II-A gives 460 read sentences, Sec. III 92 per subject with 2 for testing: what is the unit of the 92?
- Which WaveGlow checkpoint was used, and was it adapted to the scanner audio?
- How is MCD computed (cepstral order, 0th coefficient, alignment)?
- How are the 23 fps predictions interpolated to the vocoder's 86 fps?

## Appendix: literature search

**M08 rtmri-decoder-output.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI (real-time, dynamic, cine or tagged), classified by where the output's excitation comes from (physical simulation with rule-set glottis and F0; spectral envelope from the MRI with the recorded excitation; full spectrum from the MRI rendered by a vocoder; explicit F0 from the MRI; direct waveform); MRI recognition and classification, inversion, segmentation, analysis, acquisition, synthesizers not driven by a recorded MRI sequence and non-MRI decoders are excluded; versions count once; prior = first public before 2021-04, [concurrent] = 2020-10 to 2021-10. Counts: 3,268 slot-filled unique studies; 88 unique studies by keyword matches (main text). The candidate records of the MRI test-split topic table plus 5 records from a main-text keyword scan for MRI and synthesis terms (46 hits, 26 outside that table, no new MRI-to-speech system) received a decision: 108 records, 21 included, 87 excluded. Included: 2 earlier systems, both classified: physical simulation 1 [[5]](#ref-5), spectral envelope with recorded excitation 1 [[2]](#ref-2), excitation from the images 0; the target; 1 [concurrent] with recorded F0 and aperiodicity [[7]](#ref-7); 15 [later], 3 classified (mel route 1 [[3]](#ref-3), mel route with F0 head 1 [[6]](#ref-6), direct waveform 1 [[8]](#ref-8)), 12 unclassified. Usual design at the target's time: excitation from outside the images, 2 of 2 (confirmed). Papers read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4) (deciding priors), [[3]](#ref-3), [[8]](#ref-8) (later comparisons); earlier entries of this topic table: MRI recognition studies [[10]](#ref-10), [[11]](#ref-11), excluded here, and [[6]](#ref-6). Known-item recall 1.0 (4 of 4); 0.83 for the table's earlier seed set.

## References

Numbered by first citation. BibTeX in the same order and keys: [reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders.bib](reconstructing-speech-from-real-time-articulatory-mri-using-neural-vocoders.bib).

1. <a id="ref-1"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Target. arXiv v1 23 April 2021. [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
2. <a id="ref-2"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Prior; spectral envelope from the MRI with the recorded excitation. [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md) [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md)
3. <a id="ref-3"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. Interspeech 2023*, 2023, 127-131. doi:[10.21437/Interspeech.2023-286](https://doi.org/10.21437/Interspeech.2023-286). Mel spectrum and fine-tuned HiFi-GAN on USC-TIMIT speaker M3. [later] [wiki: isca-otani23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani23_interspeech/article.md)
4. <a id="ref-4"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Prior; same group; the mel-spectrogram and WaveGlow route for ultrasound. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md)
5. <a id="ref-5"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; physical simulation with rule-set glottis and F0. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
6. <a id="ref-6"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Held-out speakers of the USC 75-Speaker corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data) [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
7. <a id="ref-7"></a>Tanji, R., Ohmura, H., Katsurada, K. “Using Transposed Convolution for Articulatory-to-Acoustic Conversion from Real-Time MRI Data.” *Proc. Interspeech 2021*, 2021, 3176-3180. doi:[10.21437/Interspeech.2021-906](https://doi.org/10.21437/Interspeech.2021-906). Spectral envelope from the MRI with recorded F0 and aperiodicity. [concurrent]
8. <a id="ref-8"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Reimplements the target's network as a baseline on one speaker. [later] [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
9. <a id="ref-9"></a>Tóth, L., Shandiz, A. H. “3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces.” *Artificial Intelligence and Soft Computing (ICAISC 2020), Lecture Notes in Computer Science 12415*, 2020, 159-169. doi:[10.1007/978-3-030-61401-0_16](https://doi.org/10.1007/978-3-030-61401-0_16). arXiv:[2104.11532](https://arxiv.org/abs/2104.11532). Same group; 3D-CNN for ultrasound. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces) [wiki: arxiv-2104.11532](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11532/article.md)
10. <a id="ref-10"></a>Katsamanis, A., Bresch, E., Ramanarayanan, V., Narayanan, S. “Validating rt-MRI Based Articulatory Representations via Articulatory Recognition.” *Proc. Interspeech 2011*, 2011, 2841-2844. doi:[10.21437/Interspeech.2011-711](https://doi.org/10.21437/Interspeech.2011-711). Prior; MRI recognition, excluded from the speech-output population. [wiki: isca-katsamanis11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-katsamanis11_interspeech/article.md)
11. <a id="ref-11"></a>Saha, P., Srungarapu, P., Fels, S. “Towards Automatic Speech Identification from Vocal Tract Shape Dynamics in Real-time MRI.” *Proc. Interspeech 2018*, 2018, 1249-1253. doi:[10.21437/Interspeech.2018-2537](https://doi.org/10.21437/Interspeech.2018-2537). Prior; MRI recognition, excluded from the speech-output population. [wiki: isca-saha18_rtmrivcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha18_rtmrivcv/article.md)
