# SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks
Naoki Kimura, Michinari Kono, Jun Rekimoto. CHI 2019, 2019. [doi:10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376) · [arXiv:2303.01758](https://arxiv.org/abs/2303.01758)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | ~500 voiced commands per speaker | Paired voiced recordings |  | ● Standard (Unchanged.) |
| M02 Teacher signal | 64-band mel from paired audio | Paired-audio targets |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-speaker training | Speaker-dependent, validation split |  | ✕ Not reported (No validation set or seeds.) |
| M04 Use-time act | Voiced-trained, used silently; qualitative | Silent drop reported as a number | 6 of 6 | ▼ Behind (Drop already measured (2016).) |
| M05 Sensing | Ultrasound only | Ultrasound plus lip video | 7 of 10 | ● Standard (3 priors ultrasound-only.) |
| M06 Decoding | 2D CNN to mel + 1D refinement | MLP or fully connected DNN | 5 of 10 | ● Standard (Video-to-speech precedent; no DNN baseline.) |
| M07 Runtime aids | None | None (direct synthesis) |  | ● Standard (Unchanged.) |
| M08 Output | Griffin-Lim waveform | Vocoder or inversion |  | ● Standard (Unchanged.) |
| M09 Confirmation | Audio played into unmodified smart speaker | No decoded audio into a device | 43 of 43 | ▲ Ahead (Route new (0 of 43); voiced input only.) |
| M10 Correction | Informal practice after listening | No correction step |  | ✕ Not reported (No measure.) |
| M11 Eval reference | Mel round trip as ceiling | Resynthesized reference |  | ● Standard (Ceiling 90.0%.) |
| M12 Evaluation | Device success, ASR WER; no held-out split reported | Held-out test sentences | 8 of 10 | ▼ Behind (No held-out split reported.) |
| M13 Hardware & limits | Wired scanner; 2.61 s per command | Lab prototype |  | ● Standard (Emission safety open (authors).) |

</details>

## Verdict
SottoVoce [[1]](#ref-1) changes four components. Playing synthesized audio into an unmodified Amazon Echo (M09) is ahead: no prior decoder in the Appendix population routes speech into a voice assistant, and it works for both speakers (65.0% success against a 90.0% ceiling). The CNN mapping with a second network (M06) and ultrasound-only input (M05) are standard: video-to-speech already put a second network after a CNN [[2]](#ref-2), and 3 of 10 prior ultrasound mapping studies used no lip camera [[3]](#ref-3). Silent use (M04) is behind: every score is from voiced articulation, though Hueber and Bailly [[4]](#ref-4) had measured the silent drop. The evaluation (M12) is behind: 8 of 10 prior mapping studies scored held-out sentences, and no held-out split is reported.

## Against the field, component by component

### M09 Operation request: decoded speech played into a voice assistant
**Usual approach:** none of 43 prior decoder studies routes decoded audio into a device; they send output to an application, play it to a listener [[5]](#ref-5), or score offline. SottoVoce plays the waveform from a loudspeaker to an Amazon Echo or Echo Show (Sec. 3.4, Sec. 4).
**State of the art:** through 2026, no study in the Appendix population reports device success through this route; the target's 65.0% (Table 1, 2 speakers, 4 commands, 5 repetitions, open-vocabulary assistant, chance near zero (inference)) is the only figure.

Full-text search agrees with Sec. 2.1 (Appendix). Mel encoding, Griffin-Lim inversion and playback together lose 10 points (inference): the mel round trip of the original voice reaches 90.0% success and 20.61% Google WER (Table 1, Sec. 4). Ahead, on 2 speakers with 20 utterances each, voiced input only, devices not reported separately.

### M06 Processing: CNN image-to-mel mapping with a refinement network
**Usual approach:** of 10 prior ultrasound-to-acoustic mapping studies (Appendix), 5 use an MLP or fully connected DNN [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9) and 3 a GMM or HMM [[10]](#ref-10), [[4]](#ref-4); none uses a CNN or a second network.
**State of the art:** [later] Tongue2Speech (2026) [[11]](#ref-11) reaches 15.93% Whisper WER on held-out TaL1 utterances (single speaker), 31.64% multi-speaker; SottoVoce's 33.56% is not comparable (no held-out split).

Departs from the DNN default; standard because Tatulli and Hueber ran a CNN on ultrasound images for recognition [[12]](#ref-12), and Ephrat et al. [[2]](#ref-2), cited by the target, predicted mel spectrograms with a CNN and passed them through a jointly trained network to a linear spectrogram. Network 2, a separately trained mel-to-mel refiner (Sec. 3.3), raises success from 42.5% to 65.0% and lowers WER from 41.03% to 33.56%. No DNN baseline runs on the same data.

### M05 Sensors: ultrasound without lip video
**Usual approach:** 7 of 10 prior mapping studies add a lip camera [[10]](#ref-10); SottoVoce drops it for a wearable form (Sec. 1).
**State of the art:** [later] Tongue2Speech (2026) is tongue-only at 15.93% WER (TaL1) [[11]](#ref-11).

Standard: 3 prior studies, all cited by the target, used ultrasound alone [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9).

### M04 Use-time action: voiced training, silent use
**Usual approach:** 6 prior studies (any signal, 2 on ultrasound [[13]](#ref-13), [[4]](#ref-4)) apply voiced-trained decoders to silent articulation and report the drop as a number. Hueber and Bailly trained on 388 modal sentences: on silent input phone accuracy fell by 15 points and listener word accuracy from about 60% to 29.5-31%.
**State of the art:** [later] Zheng et al. (2023) [[14]](#ref-14) reach 43.114% ASR WER from silent ultrasound and lips, speaker-independent, against 59.960% for a vocalized-only model and 17.309% vocalized.

The authors concede silent output "was not as good as that generated by the image-with-voice" (Sec. 5). Their claim that DNN ultrasound work lacked silent validation holds for the two works named, but a study they cite decoded data "recorded silently" [[15]](#ref-15). Behind the best comparable work, Hueber and Bailly (read); the 6 priors span signals because the transfer protocol, not the sensor, is compared.

### M12 Evaluation: held-out test content
**Usual approach:** 8 of 10 prior mapping studies score held-out sentences or sentence lists, e.g. 150 test sentences in [[10]](#ref-10). SottoVoce's four test commands come from the command set "used for training and testing" (Sec. 4); overlap with training text is inference.
**State of the art:** [later] Tongue2Speech (2026): 15.93% Whisper WER on held-out TaL1 utterances [[11]](#ref-11).

Behind the usual design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ~500 voiced commands per speaker | Paired voiced recordings | – | standard |
| M02 Training-only supervision | 64-band mel from paired audio | Paired-audio targets | – | standard |
| M03 Training and adaptation | Per-speaker training | Speaker-dependent, validation split | – | not reported |
| M04 Use-time action | Voiced-trained, used silently; qualitative | Silent drop reported as a number (pattern match 6) | [[14]](#ref-14) (2023): WER 43.114% silent | behind |
| M05 Sensors | Ultrasound only | Ultrasound plus lip video (pattern match 7) | [[11]](#ref-11) (2026): WER 15.93% | standard |
| M06 Processing and decoding | 2D CNN to mel + 1D refinement | MLP or fully connected DNN (pattern match 5) | [[11]](#ref-11) (2026): WER 15.93% | standard |
| M07 Lexicon and LM | None | None (direct synthesis) | – | standard |
| M08 Output | Griffin-Lim waveform | Vocoder or inversion | – | standard |
| M09 Confirmation | Audio played into unmodified smart speaker | No decoded audio into a device (pattern match 43) | – | ahead |
| M10 Correction | Informal practice after listening | No correction step | – | not reported |
| M11 Reference construction | Mel round trip as ceiling | Resynthesized reference | – | standard |
| M12 Evaluation | Device success, ASR WER; no held-out split reported | Held-out test sentences (pattern match 8) | [[11]](#ref-11) (2026): WER 15.93% | behind |
| M13 Device and cost | Wired scanner; 2.61 s per command | Lab prototype | – | standard |

## Where the claims outrun the evidence
- Sec. 1 promises validation "via actual silent speech, interacting with an unchanged smart speaker"; Table 1 and WER come from Sec. 4, where "the participants spoke"; Sec. 5 gives no silent score.
- Network 2 "test sets" equal the trained videos (Sec. 3.5); no validation set is reported.
- User adaptation (Abstract, Sec. 5) has no user count, trial count or measure; Hueber and Bailly had proposed this feedback loop [[4]](#ref-4).
- 37.14 dB(A) is called "lower than that of soft whispering" with no whisper measured (Sec. 5).

## What the field needs next
- M04: silent and voiced success and WER on the same commands and speakers.
- M12: commands and sessions held out from training.
- M09: success per device, room and playback level.

## Questions for the authors
- Were the Table 1 utterances in the training set?
- What counted as success, and what were playback level, distance and room noise?

## Appendix: literature search
### M04 overt-to-silent-transfer (published table, appended)
- Inclusion rule: decoders trained only on overt speech and applied to silent, mouthed or covert speech without retraining, results reported; any signal; reviews and alignment-only uses excluded; versions count once.
- Ledger counts: slot-filled 5,595 unique studies (M04); pattern match 33 unique studies, 62 full-text-only folders.
- Design at the target time (first public before 2018-11): 6 prior unique studies, each reporting the overt-to-silent result as a number: Florescu 2010 and Hueber and Bailly 2016 (ultrasound with lip video), two EMG studies (2010, 2011), one ECoG study (2014), one video study (2018). Janke 2017 is not counted (its silent condition is only in the thesis version). [concurrent]: none.
- Read in full: Hueber and Bailly 2016 [[4]](#ref-4), Florescu 2010 [[13]](#ref-13), Zheng 2023 [[14]](#ref-14) (state of the art). Known-item recall 1.0 (6 seeds).

### M05 ultrasound-to-speech-input-streams
- Inclusion rule: ultrasound-to-acoustic mapping studies (a trained model from ultrasound tongue images, with or without lip video, to acoustic features or a waveform); compared design: ultrasound only versus ultrasound plus lip video. Recognition-only, contour tracking, inverse mapping and reviews excluded; versions count once.
- Ledger counts: slot-filled 7,329 unique studies (M05); pattern match 51 unique studies (70 folders).
- Design at the target time: 10 prior unique mapping studies, input read in each source: ultrasound plus lip video 7, ultrasound only 3 (Csapó 2017, Grósz 2018, Tóth 2018). All years: lip-video wording in 41 of 51 (pattern match, upper bound).
- Read in full: Csapó 2017 [[3]](#ref-3), Hueber and Bailly 2016, Tongue2Speech [[11]](#ref-11). Known-item recall 1.0 (10 seeds).

### M06 ultrasound-to-speech-network-architecture (published table, appended)
- Inclusion rule: studies mapping ultrasound tongue images (with or without lip video) to acoustic features or a waveform with a trained model, naming the architecture; recognition without synthesis, contour tracking, inverse mapping and reviews excluded; versions count once.
- Ledger counts: slot-filled 7,345 unique studies (M06); pattern match 51 unique studies.
- Design at the target time: 10 prior unique studies, architecture read in each: MLP or fully connected DNN 5, GMM or HMM mapping 3, recognition then synthesis 2; CNN 0; a second network refining the predicted spectral sequence 0. [concurrent] 2: Gosztolya 2019 (fully connected DNN on autoencoder features), Csapó 2019 (CNN) [[16]](#ref-16). Cross-signal prior: Ephrat 2017 [[2]](#ref-2) (CNN to mel, then a jointly trained network to a linear spectrogram). Same-signal CNN prior outside the population (recognition): Tatulli and Hueber 2017 [[12]](#ref-12). Same-group priors: none; the group's later papers are [later]. Target reference list: Denby and Stone 2004 (ICASSP) is outside the ledger and the target does not state its mapping method; every other ultrasound mapping study it cites is among the 10.
- Read in full: Hueber 2007 [[6]](#ref-6), Jaumard-Hakoun 2016 [[7]](#ref-7), Csapó 2017, Hueber and Bailly 2016, Ephrat 2017, Tatulli 2017, Tongue2Speech. Known-item recall 1.0 (3 seeds).

### M09 decoded-speech-route-to-voice-controlled-device
- Inclusion rule: silent-speech, lip-reading and other non-acoustic speech decoders (any signal) whose ledger names commands, interaction or an interface, plus any study whose full text names a smart speaker or voice assistant; compared design: how decoded output reaches a device or person at use time. Acoustic-input systems (whisper, NAM) are excluded because they do not decode a non-acoustic signal; assistant mentions used only as motivation do not count; reviews excluded; versions count once.
- Ledger counts: slot-filled 82 unique studies (M09); pattern match 183 unique studies, 149 full-text-only folders.
- Design at the target time: 43 prior unique decoder or interface studies (after removing neuroimaging, perception, signal-characterization, acoustic-input and review items and merging versions); no decoded audio into a device 43 of 43. Whole-wiki full-text pattern for the route: 5 hits, only the target describes it. Recall sample of 30 full-text-only snippets read: none has the route. Target reference list (described through the target's citations): AlterEgo (2018) and EMG browser control (2005) send recognized words to an application; SilentVoice (2018) uses a microphone. Same-group priors: none.
- Read in full: Wang 2014 [[5]](#ref-5). Known-item recall 1.0 (4 seeds).

### M12 ultrasound-to-speech-test-partition
- Inclusion rule: the M05 population; compared design: results reported on utterances held out from training, stated in the study's own experiments; related-work mentions do not count; versions count once.
- Ledger counts: slot-filled 6,960 unique studies (M12); pattern match 51 unique studies.
- Design at the target time: partition read in each of the 10 prior mapping studies; 8 score held-out sentences or sentence lists (Hueber 2011, Hueber and Bailly 2016, Csapó 2017, Tóth 2018, Grósz 2018 and Hueber 2012 by split or K-fold, Ouisper 2007 and Hueber 2008 by jackknife); Jaumard-Hakoun 2016 (5000 images) and Hueber 2007 (971 frames) hold out frames. All years: held-out wording in 42 of 51 (pattern match, upper bound).
- Read in full: Hueber 2011 [[10]](#ref-10), Tóth 2018 [[9]](#ref-9), Csapó 2017, Hueber and Bailly 2016, Tongue2Speech; partition sections of the other 6. Known-item recall 1.0 (10 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems (CHI 2019)*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). arXiv:[2303.01758](https://arxiv.org/abs/2303.01758). Target. CHI 2019 version of record; arXiv v1 (2023-03) is the authors' re-typeset CHI 2019 paper (same title, authors, sections and Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md)
2. <a id="ref-2"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). Prior; cited by the target as [12]; cross-signal prior for CNN mel prediction with a post-processing network. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
3. <a id="ref-3"></a>Csapó, T. G., Grósz, T., Gosztolya, G., Tóth, L., Markó, A. “DNN-Based Ultrasound-to-Speech Conversion for a Silent Speech Interface.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-939](https://doi.org/10.21437/Interspeech.2017-939). Prior; cited by the target as [7]. [wiki: isca-csapo17-us2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17-us2speech/article.md) [wiki: isca-csapo17_ussynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ussynth/article.md) [wiki: isca-csapo17_ustospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_ustospeech/article.md) [wiki: isca-csapo17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo17_interspeech/article.md)
4. <a id="ref-4"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Prior; not cited by the target. [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
5. <a id="ref-5"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proceedings of the 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Prior; cited by the target as [53]. [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
6. <a id="ref-6"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Prior; cited by the target as [25]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
7. <a id="ref-7"></a>Jaumard-Hakoun, A., Xu, K., Leboullenger, C., Roussel-Ragot, P., Denby, B. “An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging.” *Proc. Interspeech 2016*, 2016. doi:[10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385). Prior; cited by the target as [30]. [wiki: isca-jaumardhakoun16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jaumardhakoun16_interspeech/article.md)
8. <a id="ref-8"></a>Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. “F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732). Prior; cited by the target as [21]. [wiki: doi-10-1109-icassp-2018-8461732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1109-icassp-2018-8461732/article.md)
9. <a id="ref-9"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). Prior; cited by the target as [51]. [wiki: isca-toth18-multitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18-multitask/article.md) [wiki: isca-toth18_mtlussi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_mtlussi/article.md) [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md)
10. <a id="ref-10"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; cited by the target as [27]. [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
11. <a id="ref-11"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). [later]; state of the art for M05, M06 and M12. [later] [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
12. <a id="ref-12"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Prior; same-signal CNN on ultrasound images (recognition). [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
13. <a id="ref-13"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; not cited by the target. [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md)
14. <a id="ref-14"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation by Pseudo Target Generation and Domain Adversarial Training.” *Proc. IEEE ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096920](https://doi.org/10.1109/ICASSP49357.2023.10096920). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). [later]; state of the art for M04. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
15. <a id="ref-15"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge Benchmark with Deep Learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). Prior; cited by the target as [31]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md)
16. <a id="ref-16"></a>Csapó, T. G., Al-Radhi, M. S., Németh, G., Gosztolya, G., Grósz, T., Tóth, L., et al. “Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder.” *Proc. Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-2046](https://doi.org/10.21437/Interspeech.2019-2046). arXiv:[1906.09885](https://arxiv.org/abs/1906.09885). [concurrent]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder) [wiki: isca-csapo19-usvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19-usvocoder/article.md) [wiki: arxiv-1906.09885](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.09885/article.md) [wiki: doi-10.21437-interspeech.2019-2046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2019-2046/article.md) [wiki: isca-csapo19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo19_interspeech/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M05/ultrasound-to-speech-input-streams.csv`](../../components/M05/ultrasound-to-speech-input-streams.csv): M05 topic "ultrasound-to-speech-input-streams", every candidate paper with its decision (7329 slot-filled, 51 pattern match, usual design in 7, 4 read in full)
- [`components/M06/ultrasound-to-speech-network-architecture.csv`](../../components/M06/ultrasound-to-speech-network-architecture.csv): M06 topic "ultrasound-to-speech-network-architecture", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 37, 4 read in full)
- [`components/M09/decoded-speech-route-to-voice-controlled-device.csv`](../../components/M09/decoded-speech-route-to-voice-controlled-device.csv): M09 topic "decoded-speech-route-to-voice-controlled-device", every candidate paper with its decision (82 slot-filled, 183 pattern match, usual design in 43, 2 read in full)
- [`components/M12/ultrasound-to-speech-test-partition.csv`](../../components/M12/ultrasound-to-speech-test-partition.csv): M12 topic "ultrasound-to-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 10, 6 read in full)


## More reviews in Ultrasound & tongue imaging

- [Autoencoder-Based Articulatory-to-Acoustic Mapping for Ultrasound Silent Speech Interfaces](../autoencoder-based-articulatory-to-acoustic-mapping-for-ultrasound-silent-speech-interfaces/) (2019). Standard on the encoder: autoencoder features predate it and it is never compared with PCA or DCT; behind on F0, which is copied from the recording, so the listening test is not of a silent system.
- [Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction](../denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction/) (2019). Convolutional denoising AE features (M06) are standard: denoising and CNN features predate it; DCT margin 0.21-0.41 points (2-4 of 1023 words), one speaker, runs unstated.
- [Ultrasound-based Silent Speech Interface Built on a Continuous Vocoder](../ultrasound-based-silent-speech-interface-built-on-a-continuous-vocoder/) (2019). Continuous F0 targets from articulation were prior work; MVF carrying voicing instead of a flag is new but unproven: the F0 RMSE gain uses different reference contours and naturalness is not better.
- [3D Convolutional Neural Networks for Ultrasound-Based Silent Speech Interfaces](../3d-convolutional-neural-networks-for-ultrasound-based-silent-speech-interfaces/) (2020). (2+1)D front end (M06) is standard: established in lip reading, ported to ultrasound; a 6.3% MSE edge over CNN+LSTM, one speaker, no spread; MSE-only evaluation (M12 behind).
- [Ultra2Speech - A Deep Learning Framework for Formant Frequency Estimation and Tracking from Ultrasound Tongue Images](../ultra2speech-a-deep-learning-framework-for-formant-frequency-estimation-and-tracking-from-ultrasound-tongue-images/) (2020). Formant target and hybrid front end (M06) are standard; evaluation (M12) is behind: random one-second clip split of one speaker, where earlier ultrasound work held out whole utterances.
- [Updating the Silent Speech Challenge benchmark with deep learning](../updating-the-silent-speech-challenge-benchmark-with-deep-learning/) (2018). Kaldi DNN-HMM cuts SSC WER from 17.4% to 6.45% (M06, M12: standard), but with the same bigram its own GMM gives 12.71%, so the DNN halves WER; one speaker, no spread.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
