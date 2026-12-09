# F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces

Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. · ICASSP 2018 · 2018 · [doi:10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732)

## Verdict

At publication, the 0.742 F0 correlation and 87.2% voicing accuracy from one speaker's tongue ultrasound [[1]](#ref-1) were level with the best earlier results from signals that do not measure the larynx, 0.68 mean correlation (0.727 best session) from facial EMG [[2]](#ref-2) and 13.23% voicing error from magnet articulography [[3]](#ref-3); today one Mandarin speaker's tongue ultrasound reaches 0.77 after time alignment [[4]](#ref-4) [later]. The changed component, predicted voicing and F0 in place of F0 copied from the recording (M08), is standard: 5 of 40 earlier synthesizers driven by articulatory, video or neural signals already predicted F0, and what is new is the signal, since none of the 10 earlier ultrasound synthesizers predicted an F0 contour (Appendix). The framing against a "common belief" overreaches, because the paper's own reference 9 predicted F0 and voicing eight months earlier [[3]](#ref-3). The claim that predicted and original F0 sound the same rests on stimuli whose predicted spectra pull every variant to 20-36 of 100; with natural spectra, EMG-predicted F0 scored 28 against 41 for the original [[2]](#ref-2). Transfer to silent articulation is untested, as the authors state (Sec. 4).

## Against the field, component by component

### M08 Output: excitation, voicing and F0

**Usual approach:** before 2017-10, F0 copied from the parallel recording (audio or EGG), in 12 of 40 decoders that synthesize speech from a measured non-acoustic signal (Appendix), including the group's own 2017 ultrasound system [[5]](#ref-5). The paper replaces it with a voicing classifier plus an F0 regressor trained on voiced frames (Sec. 2.2), the split Nakamura et al. had used on EMG (Sec. 1).

**State of the art:** in 2025 one Mandarin speaker's tongue ultrasound mapped to waveform reached 0.77 F0 correlation and 0.82 voicing agreement after DTW alignment [[4]](#ref-4) [later]; the paper is 0.03 lower on correlation and higher on voicing<!--calc-->, with tone language and alignment differing.

Five earlier decoders predicted F0 (Appendix). A DNN on facial EMG reached 0.68 mean correlation and 80.96% voicing accuracy over six speaker-sessions [[2]](#ref-2); LSTMs on magnet articulography gave about 0.66 log-F0 correlation for one woman and about 0.4 for three men (Fig. 3b) [[6]](#ref-6); an RNN over six speakers had 13.23% voicing error and 23.77 Hz F0 RMSE [[3]](#ref-3); on EMA, 20.29% and 22.76 Hz [[7]](#ref-7). On ultrasound, Hueber et al. predicted voicing at 0.82 accuracy and kept a constant pitch [[8]](#ref-8). The target's numbers are the highest, but its margin over the best EMG session is smaller than the woman-to-men gap inside one magnet study, about 0.26<!--calc-->, and its single speaker is a woman; the authors expect that speaker to have helped (Sec. 4). Verdict: standard. What holds is the first F0 contour from tongue ultrasound among the 10 earlier ultrasound synthesizers (Appendix), at the level of EMG and magnet articulography.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 438 read sentences, one speaker | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Vocoder parameters and voicing from parallel audio | Acoustic features of parallel audio | – | standard |
| M03 Training and adaptation | Speaker-dependent, one female speaker | Per-speaker training | – | standard |
| M04 Use-time action | Audible reading | Vocalized articulation | – | standard |
| M05 Sensors | Midsagittal tongue ultrasound, 82 fps | Tongue ultrasound, often with lip video | – | standard |
| M06 Processing and decoding | Fully connected DNNs, 1-17 frames | DNN regression to vocoder features | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Voicing DNN plus F0 DNN on voiced frames | F0 copied from the recording, of 40 prior (12) | r 0.77, V/U 0.82, one Mandarin speaker, 2025 [[4]](#ref-4) | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | F0 and spectra of the original recording | Parallel recorded speech | – | standard |
| M12 Evaluation | V/U accuracy, NMSE, r; MUSHRA, 24 listeners | Objective F0 metrics plus listening test | – | standard |
| M13 Device and cost | Laboratory recording, offline | Laboratory setup | – | standard |

## Where the claims outrun the evidence

- "Contrary to the common belief that F0 is unpredictable" (Abstract) and "most authors studying SSI systems take the unpredictability of F0 for granted" (Sec. 1) ignore 5 of 40 earlier decoders that predicted F0 (Appendix). Reference 9, listed in Sec. 1 with spectral-only systems, predicted log F0 and voicing [[3]](#ref-3); the EMG-to-F0 work with a listening test [[2]](#ref-2) is not cited.
- Sec. 1 faults Zhao et al. for having no listening test, but Liu et al., cited in the same paragraph, had one: predicted against natural excitation under the same predicted spectra, 34.12% against 40.22% preference, p = 0.0735 [[7]](#ref-7). The paper's subjective result repeats that null.
- "Could not distinguish" (Sec. 3.2.1) is a non-significant MUSHRA difference over 10 sentences and 24 listeners with DNN spectra in both conditions, which sit at 20-36 against about 60 for vocoded speech (Sec. 3.2.1).
- The speech was read aloud (Sec. 2) and the image includes the hyoid bone (Sec. 2.2), which moves with the larynx; the F0 cue may be absent in silent articulation, which the authors leave for future work (Sec. 4).

## What the field needs next

- M04: train on audible and test on silent articulation of the same speakers, scoring F0 after alignment, with and without the hyoid region in the image.
- M08: report log-F0 correlation on frames voiced in both contours, RMSE in Hz, and voicing error, for several speakers of both sexes, so that ultrasound, EMG, EMA and magnet results become comparable.
- M12: a listening test with natural spectra and predicted against original F0, plus a prosody task such as question-statement identification.

## Questions for the authors

- Over which frames (voiced in the reference, in the prediction, or both) and on which F0 scale are NMSE and correlation computed (Sec. 3.1), and is the correlation per sentence or pooled?
- What is the voiced share of test frames, and what accuracy does a majority-class guess give?
- Did the F0-orig stimuli use original or predicted voicing decisions?
- How much accuracy is lost when the hyoid region is removed from the input?
- Why is reference 9 grouped with spectral-only systems, and how many training runs underlie Table 1?

## Appendix: literature search

- M08 articulatory-f0-prediction (topic table, appended). Inclusion rule: decoders that synthesize speech audio or vocoder parameters from a measured non-acoustic speech signal (ultrasound with or without lip video, lip video, EMA, magnet articulography, surface EMG, rtMRI, neural recordings), classified by where the output's F0 and voicing come from; acoustic-input conversion, talking heads, inversion, text-to-speech, recognizers, perception studies and reviews excluded; versions merged by title; every decoder the target cites decided. Topic table counts: slot-filled 3,268 unique studies; keyword matches 138 unique studies (all years). Dated population for this paper (first public 2018-04; prior before 2017-10): 206 candidates decided, 40 prior studies (10 ultrasound), 10 [concurrent], 91 [later], 47 excluded, from the topic table plus a keyword scan of the main text of 642 records with a non-acoustic signal and a synthesis output, first public up to 2018 or undated. Designs among the 40 prior (confirmed from each study's text; two decoders known only from the target's reference list): F0 copied from the recording 12; constant, template or artificial pitch 6; noise excitation 5; F0 predicted from the signal 5 (EMG 2, EMA 1, magnet articulography 2); not stated 5; unit selection 3; no excitation modelled 2; voicing predicted with constant pitch 1; implicit in a spectrogram 1. Among the 10 prior ultrasound studies none predicts an F0 contour. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4) [later], target; [[5]](#ref-5) read for its excitation. Known-item recall 1.0 (4 of 4 cited decoders with a record).

## References

Numbered by first citation. BibTeX in the same order and keys: [f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces.bib](f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces.bib).

1. <a id="ref-1"></a>Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. “F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 291-295. doi:[10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732). Target. [wiki: doi-10-1109-icassp-2018-8461732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1109-icassp-2018-8461732/article.md)
2. <a id="ref-2"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Dissertation, Karlsruhe Institute of Technology*, 2016. doi:[10.5445/IR/1000054490](https://doi.org/10.5445/IR/1000054490). Prior; dissertation version of the work published by Janke and Diener in IEEE/ACM TASLP 25(12), 2017, doi:10.1109/TASLP.2017.2738568. [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
3. <a id="ref-3"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). Prior; target ref. [9]. [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md)
4. <a id="ref-4"></a>Li, F., Shen, F., Ma, D., Zhou, J., Zhang, S., Wang, L., et al. “End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 140-149. doi:[10.1109/TNSRE.2024.3520498](https://doi.org/10.1109/TNSRE.2024.3520498). Later; published online 2024-12-20. [later] [wiki: doi-10.1109-tnsre.2024.3520498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2024.3520498/article.md)
5. <a id="ref-5"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017, 3672-3676. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Prior, same group; target ref. [6]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dnn-based-ultrasound-to-speech-conversion-for-a-silent-speech-interface) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md) [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md)
6. <a id="ref-6"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). Prior. [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
7. <a id="ref-7"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Proc. Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). Prior; target ref. [15]. [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)
8. <a id="ref-8"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping Between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; target ref. [3]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md)
