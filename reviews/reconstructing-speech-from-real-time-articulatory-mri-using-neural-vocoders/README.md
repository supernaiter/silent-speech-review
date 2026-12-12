# Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders

Yide Yu, Amin Honarmandi Shandiz, László Tóth. EUSIPCO 2021. [doi:10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153) · [arXiv:2104.11598](https://arxiv.org/abs/2104.11598)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read MOCHA-TIMIT sentences in the scanner, 4 of 10 USC-TIMIT speakers | Read speech in the scanner |  | ● Standard (Speaker M1 left out for misalignment.) |
| M02 Teacher signal | Parallel noise-cancelled scanner audio as mel targets | Parallel audio |  | ● Standard (No further enhancement of the noisy references.) |
| M03 Train / calibrate | One model per speaker, trained from scratch | Per-speaker models |  | ● Standard (Vocoder borrowed pre-trained; its adaptation is not stated.) |
| M04 Use-time act | Audible speech | Audible speech |  | ● Standard (No silent articulation tested.) |
| M05 Sensing | Midsagittal rtMRI, 23 fps, 64x64 | Midsagittal rtMRI corpus |  | ● Standard (Csapo reports 68x68 for the same corpus.) |
| M06 Decoding | 2D-CNN+BiLSTM, 3D-CNN, 3D-CNN+BiLSTM on 13-frame windows, MAE loss | CNN with LSTM over consecutive frames |  | ● Standard (Three variants within 0.07 dB MCD.) |
| M07 Runtime aids | None | None |  | ● Standard (Acoustic output, no lexicon or language model.) |
| M08 Output | 80-band mel spectrum rendered by pre-trained WaveGlow; excitation from the MRI | Excitation taken from outside the images, of 2 | 2 of 2 | ● Standard (First MRI decoder with pitch from the images, but the route is the group's ultrasound design and pitch is not measured.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Noise-cancelled scanner recording | Recorded speech |  | ● Standard (References themselves noisy (Sec. IV).) |
| M12 Evaluation | 2 test items of 92 per speaker; MAE, MCD, STOI, PESQ, SDR; no listening test, no F0 measure | Per-speaker split with objective scores |  | ● Standard (No resynthesis anchor for the vocoder.) |
| M13 Hardware & limits | Offline | Offline laboratory study |  | ● Standard (Scanner-bound by design (Sec. I).) |

</details>

## Verdict

At first public the paper trailed the best prior on its own headline measure: on the two USC-TIMIT speakers it shares with the only earlier learned MRI mapping, its best network scores 5.84 and 5.40 dB MCD (F2, M2) against 4.40 and 4.51 dB [[1]](#ref-1), [[2]](#ref-2), though MCD recipes differ and the earlier system kept the recorded excitation; it was the first MRI decoder whose excitation came from the images (Appendix). Today USC-TIMIT speech reaches 15.18% WER through predicted text and a text-to-speech voice [[3]](#ref-3), while the paper's own route, with a fine-tuned vocoder, gives PESQ 2.07 on speaker M3 at 102.6% WER [[4]](#ref-4). Both changed components are standard: the output route (M08) is the group's ultrasound system moved to MRI [[5]](#ref-5), and the three networks (M06) differ by 0.07 dB MCD<!--calc-->, a difference the authors themselves call minimal (Sec. IV). The strongest confound is the missing resynthesis of the true mel spectrum through the same vocoder, so the STOI of 0.43 and PESQ of 1.75 (Table IV) cannot be split between the MRI mapping, the vocoder and the noisy scanner references. The pitch claim rests on one spectrogram (Fig. 3) and is never measured (Tables II-IV).

## Against the field, component by component

### M08 Output: where the excitation comes from

**Usual approach:** Both earlier MRI-to-speech systems take the excitation from outside the images (Appendix): Toutios et al. drive an acoustic simulator with a glottis set by rule and F0 fixed to a ramp from 250 to 160 Hz [[6]](#ref-6), and Csapó predicts only the spectral envelope and filters the recorded residual [[2]](#ref-2). The paper predicts the 80-band mel spectrum and lets a pre-trained WaveGlow generate filter and source together (Sec. II-B).

**State of the art:** The same route with HiFi-GAN fine-tuned on enhanced scanner audio gives narrowband PESQ 2.07 and F0 RMSE 27.6 Hz on USC-TIMIT speaker M3 (2023) [[4]](#ref-4), against 1.81 for the target (Table IV; PESQ variant unstated), at 102.6% WER. On USC-TIMIT the best intelligibility, 15.18-15.25% WER with all speakers pooled in training (2024), bypasses the acoustic route: text predicted by a pre-trained lip-reading model drives a text-to-speech voice [[3]](#ref-3). On another corpus, 4.5-11.1% dWER on read speech of held-out speakers (2026) again vocodes a predicted mel spectrum [[7]](#ref-7).

Neither earlier system takes pitch from the images (Appendix); the [concurrent] Tanji et al. system [[8]](#ref-8) takes F0 and aperiodicity from the recording, per Otani et al. [[4]](#ref-4). Of 15 later systems, 5 are classified: four generate the excitation from the MRI [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), one routes through text [[3]](#ref-3) (Appendix); Otani et al. credit the target with showing that F0 can be estimated from 13 MRI frames [[4]](#ref-4). Standard: the route already worked on ultrasound, where F0 rides inside the mel spectrum [[5]](#ref-5), and on MRI the paper shows it with one spectrogram, no pitch measure, and spectral error above the earlier envelope-only system on both shared speakers (Table III).

### M06 Decoding network

**Usual approach:** A CNN feeding an LSTM over consecutive frames, as in the only earlier learned MRI mapping, which used 10-frame sequences [[2]](#ref-2). The paper compares 2D-CNN+BiLSTM, 3D-CNN and 3D-CNN+BiLSTM on 13-frame windows with an MAE loss, the 3D variants carried over from the group's ultrasound study (Sec. III).

**State of the art:** – ; no later MRI system repeats this comparison; later mel-route systems (2023, 2026) use an EfficientNetV2 encoder [[4]](#ref-4), [[7]](#ref-7).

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
| M08 Output | 80-band mel spectrum rendered by pre-trained WaveGlow; excitation from the MRI | Excitation taken from outside the images, of 2 (2) | Narrowband PESQ 2.07 on speaker M3, same route with a fine-tuned vocoder (2023) [[4]](#ref-4) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Noise-cancelled scanner recording | Recorded speech | – | standard |
| M12 Evaluation | 2 test items of 92 per speaker; MAE, MCD, STOI, PESQ, SDR; no listening test, no F0 measure | Per-speaker split with objective scores | – | standard |
| M13 Device and cost | Offline | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- Pitch (Sec. V). The lowest pitch harmonics are shown on one spectrogram of one M3 sentence (Fig. 3); no F0 or voicing error is reported, though later work measured both on this corpus: voicing error 17.2% predicted against 12.0% resynthesized [[4]](#ref-4).
- Quality attribution (Sec. IV). The authors blame noisy originals and the mel scale of WaveGlow; neither is tested, the vocoder's training data and adaptation are not stated (Sec. II-B), and there is no resynthesis anchor; a later one on USC-TIMIT gives PESQ 3.15 [[4]](#ref-4).
- Comparison with Csapó (Sec. IV). The authors credit the excitation difference fairly, but with their MCD recipe undescribed and Csapó's excluding the 0th coefficient [[2]](#ref-2), the 1.44 and 0.89 dB gaps are not a measured cost of pitch<!--calc-->.
- Later evidence. Adapted to contour input on one speaker, the paper's network scores MCD 7.31 dB and CER 84.7% against 6.64 dB and 69.2% for direct waveform generation [[10]](#ref-10).

## What the field needs next

- M08 and M12: report the vocoder on the true mel spectrum next to the MRI output, plus F0 and voicing errors, so mapping error and vocoder error separate.
- M12: an intelligibility score (recognizer or listeners) with more than two test items per speaker.

## Questions for the authors

- Sec. II-A gives 460 read sentences, Sec. III 92 per subject with 2 for testing: what is the unit of the 92?
- Which WaveGlow checkpoint was used, and was it adapted to the scanner audio?
- How is MCD computed (cepstral order, 0th coefficient, alignment)?
- How are the 23 fps predictions interpolated to the vocoder's 86 fps?

## Appendix: literature search

**M08 rtmri-decoder-output.** Inclusion rule: systems that produce speech audio or vocoder-ready acoustic features from recorded vocal-tract MRI (real-time, dynamic, cine or tagged), classified by where the output's excitation comes from (physical simulation with rule-set glottis and F0; spectral envelope from the MRI with the recorded excitation; full spectrum from the MRI rendered by a vocoder; explicit F0 from the MRI; direct waveform); MRI recognition and classification, inversion, segmentation, analysis, acquisition, synthesizers not driven by a recorded MRI sequence and non-MRI decoders are excluded; versions count once; prior = first public before 2021-04, [concurrent] = 2020-10 to 2021-10. Counts: 3,268 slot-filled unique studies; 88 unique studies by keyword matches (main text). The candidate records of the MRI test-split topic table plus 5 records from a main-text keyword scan for MRI and synthesis terms (46 hits, 26 outside that table, no new MRI-to-speech system) received a decision: 108 records, 21 included, 87 excluded. Included: 2 earlier systems, both classified: physical simulation 1 [[6]](#ref-6), spectral envelope with recorded excitation 1 [[2]](#ref-2), excitation from the images 0; the target; 1 [concurrent] with recorded F0 and aperiodicity [[8]](#ref-8); 15 [later], 5 classified (mel route 2 [[4]](#ref-4), [[9]](#ref-9), mel route with F0 head 1 [[7]](#ref-7), direct waveform 1 [[10]](#ref-10), predicted text and a text-to-speech voice 1 [[3]](#ref-3)), 10 unclassified. Usual design at the target's time: excitation from outside the images, 2 of 2 (confirmed). Papers read: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5) (deciding priors), [[4]](#ref-4), [[10]](#ref-10), [[3]](#ref-3) (later comparisons; [[9]](#ref-9) at its abstract); earlier entries of this topic table: MRI recognition studies [[11]](#ref-11), [[12]](#ref-12), excluded here, and [[7]](#ref-7). Known-item recall 1.0 (4 of 4); 0.83 for the table's earlier seed set.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, Y., Shandiz, A. H., Tóth, L. “Reconstructing Speech from Real-Time Articulatory MRI Using Neural Vocoders.” *Proc. 29th European Signal Processing Conference (EUSIPCO)*, 2021, 945-949. doi:[10.23919/EUSIPCO54536.2021.9616153](https://doi.org/10.23919/EUSIPCO54536.2021.9616153). arXiv:[2104.11598](https://arxiv.org/abs/2104.11598). Target. arXiv v1 23 April 2021. [wiki: arxiv-2104.11598](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.11598/article.md)
2. <a id="ref-2"></a>Csapó, T. G. “Speaker Dependent Articulatory-to-Acoustic Mapping Using Real-Time MRI of the Vocal Tract.” *Proc. Interspeech 2020*, 2020, 2722-2726. doi:[10.21437/Interspeech.2020-15](https://doi.org/10.21437/Interspeech.2020-15). arXiv:[2008.00889](https://arxiv.org/abs/2008.00889). Prior; spectral envelope from the MRI with the recorded excitation. [wiki: isca-csapo20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20_interspeech/article.md) [wiki: arxiv-2008.00889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.00889/article.md)
3. <a id="ref-3"></a>Shah, N., Kashyap, A., Karande, S., Gandhi, V. “MRI2Speech: Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889895](https://doi.org/10.1109/ICASSP49660.2025.10889895). arXiv:[2412.18836](https://arxiv.org/abs/2412.18836). Text predicted from the MRI drives a text-to-speech voice; USC-TIMIT. [later]
4. <a id="ref-4"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech Synthesis from Articulatory Movements Recorded by Real-time MRI.” *Proc. Interspeech 2023*, 2023, 127-131. doi:[10.21437/Interspeech.2023-286](https://doi.org/10.21437/Interspeech.2023-286). Mel spectrum and fine-tuned HiFi-GAN on USC-TIMIT speaker M3. [later] [wiki: isca-otani23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani23_interspeech/article.md)
5. <a id="ref-5"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Prior; same group; the mel-spectrogram and WaveGlow route for ultrasound. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: isca-csapo20b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b_interspeech/article.md) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md)
6. <a id="ref-6"></a>Toutios, A., Sorensen, T., Somandepalli, K., Alexander, R., Narayanan, S. S. “Articulatory Synthesis Based on Real-Time Magnetic Resonance Imaging Data.” *Proc. Interspeech 2016*, 2016, 1492-1496. doi:[10.21437/Interspeech.2016-596](https://doi.org/10.21437/Interspeech.2016-596). Prior; physical simulation with rule-set glottis and F0. [wiki: isca-toutios16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toutios16_interspeech/article.md)
7. <a id="ref-7"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data.” *Proc. Interspeech 2026*, 2026, 5429-5434. doi:[10.21437/Interspeech.2026-3379](https://doi.org/10.21437/Interspeech.2026-3379). Held-out speakers of the USC 75-Speaker corpus. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data) [wiki: isca-otani26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-otani26_interspeech/article.md)
8. <a id="ref-8"></a>Tanji, R., Ohmura, H., Katsurada, K. “Using Transposed Convolution for Articulatory-to-Acoustic Conversion from Real-Time MRI Data.” *Proc. Interspeech 2021*, 2021, 3176-3180. doi:[10.21437/Interspeech.2021-906](https://doi.org/10.21437/Interspeech.2021-906). Spectral envelope from the MRI with recorded F0 and aperiodicity. [concurrent]
9. <a id="ref-9"></a>Otani, Y., Sawada, S., Ohmura, H., Katsurada, K. “Speech synthesis from real-time MRI articulatory data with precise F0 reproduction.” *Acoustical Science and Technology*, 2026, 47(4), 314-323. doi:[10.1250/ast.e25.75](https://doi.org/10.1250/ast.e25.75). Mel spectrum and HiFi-GAN from four MRI frames; ATR 503 sentences corpus. [later]
10. <a id="ref-10"></a>Wu, P., Li, T., Lu, Y., Zhang, Y., Lian, J., Black, A. W., et al. “Deep Speech Synthesis from MRI-Based Articulatory Representations.” *Proc. Interspeech 2023*, 2023, 5132-5136. doi:[10.21437/Interspeech.2023-2316](https://doi.org/10.21437/Interspeech.2023-2316). arXiv:[2307.02471](https://arxiv.org/abs/2307.02471). Reimplements the target's network as a baseline on one speaker. [later] [wiki: isca-wu23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu23k_interspeech/article.md) [wiki: arxiv-2307.02471](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.02471/article.md)
11. <a id="ref-11"></a>Katsamanis, A., Bresch, E., Ramanarayanan, V., Narayanan, S. “Validating rt-MRI Based Articulatory Representations via Articulatory Recognition.” *Proc. Interspeech 2011*, 2011, 2841-2844. doi:[10.21437/Interspeech.2011-711](https://doi.org/10.21437/Interspeech.2011-711). Prior; MRI recognition, excluded from the speech-output population. [wiki: isca-katsamanis11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-katsamanis11_interspeech/article.md)
12. <a id="ref-12"></a>Saha, P., Srungarapu, P., Fels, S. “Towards Automatic Speech Identification from Vocal Tract Shape Dynamics in Real-time MRI.” *Proc. Interspeech 2018*, 2018, 1249-1253. doi:[10.21437/Interspeech.2018-2537](https://doi.org/10.21437/Interspeech.2018-2537). Prior; MRI recognition, excluded from the speech-output population. [wiki: isca-saha18_rtmrivcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha18_rtmrivcv/article.md)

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
- [`components/M08/rtmri-decoder-output.csv`](../../components/M08/rtmri-decoder-output.csv): M08 topic "rtmri-decoder-output", every candidate paper with its decision (3268 slot-filled, 88 pattern match, usual design in 16, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
