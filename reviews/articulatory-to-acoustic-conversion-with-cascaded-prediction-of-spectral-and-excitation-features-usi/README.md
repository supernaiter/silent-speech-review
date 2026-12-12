# Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks

Zheng-Chen Liu, Zhen-Hua Ling, Li-Rong Dai. Proc. Interspeech 2016, 2016, pp. 1502-1506. [doi:10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One male speaker reading aloud (MNGU0) | Read speech with audio |  | ● Standard (Normal reading.) |
| M02 Teacher signal | Parallel STRAIGHT features as targets | Paired audio |  | ● Standard (Usual.) |
| M03 Train / calibrate | Speaker-dependent; 100 training utterances | Speaker-dependent |  | ● Standard (Subset of 1263.) |
| M04 Use-time act | Voiced reading only | Audible or silent |  | ● Standard (Silent use untested.) |
| M05 Sensing | EMA, 6 sensors, 200 Hz | Point tracking |  | ● Standard (MNGU0 sensor set.) |
| M06 Decoding | Two-layer LSTM | No learned recurrent network; frame-wise or windowed most common, of 34 prior | 22 of 34 | ▲ Ahead (Ordering repeats across outputs, one speaker.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | F0, voicing, power from EMA plus predicted spectra | No F0 predicted from the signal, of 34 prior | 32 of 34 | ● Standard (F0 from EMG predates it; cascade gain confounded.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Own recording via STRAIGHT | Recorded speech |  | ● Standard (Usual.) |
| M12 Evaluation | MCD, RMSE; ABX preference tests | Distances plus listener tests |  | ● Standard (No spread.) |
| M13 Hardware & limits | Laboratory EMA, offline | Laboratory |  | ● Standard (Offline.) |

</details>

## Verdict

No earlier study reported errors on this paper's 100-utterance MNGU0 subset, so its 3.09 dB mel-cepstral distortion and 22.76 Hz F0 error [[1]](#ref-1) share no measure with prior work; today a non-causal bidirectional LSTM with WORLD reaches 10.49 Hz F0 error and 10.32% voicing error (this paper: 22.76 Hz, 20.29%) on the standard split, with 1208 training and 65 test sentences instead of 100 and 20 [[2]](#ref-2). One component is ahead by design: none of 34 earlier decoders that synthesize speech from a measured non-acoustic signal uses a learned recurrent network (M06, Appendix). The excitation component is standard: F0 had already been predicted from EMG [[3]](#ref-3), and the cascade, as the authors note (Sec. 4.3), helps the frame-wise network more than the LSTM (Table 5). The strongest overreach is the claim that predicted excitation is as natural as the recorded one, which rests on a non-significant preference test (p = 0.0735, Table 6), and all EMA comes from normal reading, so silent use (Sec. 1) is untested.

## Against the field, component by component

### M06 Processing: learned recurrent articulatory-to-acoustic mapping

**Usual approach:** none of 34 earlier decoders that synthesize speech from a measured non-acoustic signal uses a learned recurrent network (Appendix); 22 map frame by frame or over a fixed window, by GMM regression [[4]](#ref-4) or feed-forward networks [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), and 11 decode sequences with HMMs, trajectory generation, Viterbi search or a Kalman filter [[8]](#ref-8), [[9]](#ref-9). The paper uses a two-layer LSTM (Sec. 4.2).

**State of the art:** no later result shares this paper's metric and split. On MNGU0, Whisper transcribes EMA-driven speech at 6.67% word error with F0 and loudness from the recording (2024) [later] [[10]](#ref-10), listeners at 18.5% (2022) [later] [[11]](#ref-11); [[2]](#ref-2) omits this paper's distortion as computed differently (non-silent frames only, Sec. 4.2).

The LSTM lowers distortion from 3.43 dB (DNN) and 3.61 dB (GMM) to 3.09 dB (Table 1), about 10% relative below the DNN<!--calc-->, and wins every preference pair at p < 0.001 (Table 2). The ordering repeats across outputs, not speakers: spectrum, both listener tests, and non-cascaded power, voicing and F0 (Tables 1-5). Recurrent networks were already used for inversion [[12]](#ref-12), after deep feed-forward inversion [[13]](#ref-13); a [concurrent] dissertation has an LSTM EMG-to-speech mapping [[14]](#ref-14). Verdict: ahead by design.

### M08 Output: excitation predicted from articulation, cascaded

**Usual approach:** 32 of the same 34 earlier decoders predict no F0 from the signal; most often (10) they copy it from the recording [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), others excite with noise [[7]](#ref-7) or build none [[15]](#ref-15). The other 2 predict excitation directly from signal features: F0 and voicing from EMG [[3]](#ref-3), voicing with constant pitch from ultrasound and lips [[9]](#ref-9) (Appendix). Here F0, voicing and power come from EMA plus the predicted spectrum (Sec. 3).

**State of the art:** 10.49 Hz and 10.32% on the standard split (2018) [later] [[2]](#ref-2), under the conditions in the Verdict; its authors concede the gain may come from their larger training set. A lower 10.3 Hz uses a random 80/20 frame split, so it is not comparable (2020) [later] [[16]](#ref-16). F0 prediction from EMG (2011) [[3]](#ref-3) moved to neural mappings [[17]](#ref-17), PMA ([concurrent] [[18]](#ref-18); [[19]](#ref-19), [[20]](#ref-20)) and ultrasound [[21]](#ref-21); lip-video systems leave F0 implicit [[22]](#ref-22), [[23]](#ref-23).

The cascade lowers LSTM power error from 0.612 to 0.560 (8.5%<!--calc-->) and the windowed DNN's voicing error from 23.84% to 20.29% and F0 error from 24.49 to 22.76 Hz (15% and 7%<!--calc-->), but the LSTM's F0 error only from 23.18 to 23.02 Hz (under 1%<!--calc-->) (Tables 3-5). The cascaded spectra come from the LSTM (Sec. 4.3), so the frame-wise network also gains its context, not shown to be spectral detail (Sec. 3). F0 from EMA is new (0 of 34, Appendix), F0 from articulation is not [[3]](#ref-3), and the cascade is shown once. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One male speaker reading aloud (MNGU0) | Read speech with audio | – | standard |
| M02 Training-only supervision | Parallel STRAIGHT features as targets | Paired audio | – | standard |
| M03 Training and adaptation | Speaker-dependent; 100 training utterances | Speaker-dependent | – | standard |
| M04 Use-time action | Voiced reading only | Audible or silent | – | standard |
| M05 Sensors | EMA, 6 sensors, 200 Hz | Point tracking | – | standard |
| M06 Processing and decoding | Two-layer LSTM | No learned recurrent network; frame-wise or windowed most common, of 34 prior (22) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | F0, voicing, power from EMA plus predicted spectra | No F0 predicted from the signal, of 34 prior (32) | 10.49 Hz, 10.32%, MNGU0 standard split, BLSTM, WORLD, 1208/65 sentences [[2]](#ref-2) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Own recording via STRAIGHT | Recorded speech | – | standard |
| M12 Evaluation | MCD, RMSE; ABX preference tests | Distances plus listener tests | – | standard |
| M13 Device and cost | Laboratory EMA, offline | Laboratory | – | standard |

## Where the claims outrun the evidence

- **Natural-equivalent excitation.** Sec. 4.3 reads Table 6 as "no significant difference"; the preferences are 34.12% against 40.22% for the recording, p = 0.0735, 30 listeners. That is a failure to reject, not equivalence.
- **Beating parametric synthesis.** The win over HMM synthesis on the same 100 utterances (77.27% against 13.79%) came after silent-frame power was set to zero (Sec. 4.3), using a silence mask of unstated source; the authors concede these power errors (Sec. 4.3).
- **"Significantly better" power.** Sec. 5 claims significance for power; Table 3 has RMSE only, no test.
- **One small split.** Every objective figure comes from 20 test utterances and 100 of 1263 utterances (Sec. 4.1), which the authors justify by EMA scarcity; gaps such as 23.02 against 22.76 Hz (Table 5) carry no spread.
- **Silent speech.** Sec. 1 invokes silent speech interfaces, yet no silent articulation is tested, as it was for a feed-forward EMA synthesizer [[7]](#ref-7).

## What the field needs next

- M08: train on the standard 1208-sentence MNGU0 split to compare with [[2]](#ref-2) at matched data.
- M06 and M08: cascade frame-wise spectra too, to separate spectral detail from context.
- M04: apply the EMA-only pipeline to silent articulation, where no recorded F0 exists to copy.
- M12: score listener transcription and test equivalence of predicted against recorded excitation.

## Questions for the authors

- How were silent frames identified for the distortion and for zeroing power, and from which signal?
- How were the 100 training utterances chosen, and how do results vary over other draws or seeds?
- Was silent-frame power also zeroed in the comparison of predicted with recorded excitation?

## Appendix: literature search

- **M06 / articulatory-to-acoustic-mapping-family.** Inclusion rule: decoders that synthesize speech audio or vocoder parameters from a measured non-acoustic speech signal (EMA, PMA, ultrasound with or without lips, lip video, facial EMG, neural recordings); inversion, text-to-speech, talking heads, model-only synthesizers, recognizers, corpora and reviews excluded; versions merged; every decoder the target cites decided. Window: prior before 2016-03, [concurrent] 2016-03 to 2017-03. Topic counts: 7345 unique studies with the slot filled, 140 keyword matches. Prior population 34 unique studies (13 without source text, assigned from their citing works): learned recurrent network 0; sequence decoding by HMM, trajectory generation, Viterbi search or Kalman filter 11; frame-wise or fixed-window mapping 22; unclassified 1. [Concurrent] 6, one recurrent (EMG dissertation). Main-text keyword scan for LSTM or recurrent terms over records up to 2016: the target plus two excluded recognizers. Deciding priors: [[7]](#ref-7), [[9]](#ref-9); state of the art: [[10]](#ref-10), [[11]](#ref-11), [[2]](#ref-2). Known-item recall 1.0 (2 of 2 cited decoders with a record).
- **M08 / articulatory-f0-prediction.** Inclusion rule: the same population, classified by the source of F0, voicing and power and by whether predicted spectra feed the excitation predictor. Topic counts: 3268 unique studies with the slot filled, 138 keyword matches. Prior 34: F0 copied 10, F0 and voicing predicted 1, voicing with constant pitch 1, constant or template pitch 4, not stated or spectrum only 8, noise excitation 3, unit selection 3, no excitation 2, excitation not classified 2; no F0 predicted from the signal 32; cascade 0; F0 from EMA 0. [Concurrent] 6, one predicting F0 (PMA). Deciding priors: [[9]](#ref-9), [[7]](#ref-7), [[3]](#ref-3); state of the art: [[2]](#ref-2), [[16]](#ref-16). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Proc. Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)
2. <a id="ref-2"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-speech Conversion Using Bi-directional Long Short-term Memory.” *Proc. Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory) [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
3. <a id="ref-3"></a>Nakamura, K., Janke, M., Wand, M., Schultz, T. “Estimation of fundamental frequency from surface electromyographic data: EMG-to-F0.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2011, 573-576. doi:[10.1109/ICASSP.2011.5946468](https://doi.org/10.1109/ICASSP.2011.5946468).
4. <a id="ref-4"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652–655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-electromyography-using-voice-transformation-techniques) [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
5. <a id="ref-5"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005, 1909–1912. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
6. <a id="ref-6"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260–273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
7. <a id="ref-7"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
8. <a id="ref-8"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215–227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
9. <a id="ref-9"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md)
10. <a id="ref-10"></a>Liu, Y., Yu, B., Lin, D., Wu, P., Cho, C. J., Anumanchipalli, G. K. “Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP.” *arXiv preprint*, 2024. arXiv:[2409.02451](https://arxiv.org/abs/2409.02451). [later] [wiki: arxiv-2409.02451](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.02451/article.md)
11. <a id="ref-11"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
12. <a id="ref-12"></a>Zhu, P., Xie, L., Chen, Y. “Articulatory movement prediction using deep bidirectional long short-term memory based recurrent neural networks and word/phone embeddings.” *Proc. Interspeech 2015*, 2015, 2192-2196. doi:[10.21437/Interspeech.2015-493](https://doi.org/10.21437/Interspeech.2015-493).
13. <a id="ref-13"></a>Uria, B., Murray, I., Renals, S., Richmond, K. “Deep Architectures for Articulatory Inversion.” *Proc. Interspeech 2012*, 2012, 867-870. doi:[10.21437/Interspeech.2012-263](https://doi.org/10.21437/Interspeech.2012-263). [wiki: isca-uria12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uria12_interspeech/article.md)
14. <a id="ref-14"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Karlsruhe Institute of Technology (dissertation)*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> [concurrent]
15. <a id="ref-15"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md) [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md)
16. <a id="ref-16"></a>Stone, S., Schmidt, P., Birkholz, P. “Prediction of Voicing and the F0 Contour from Electromagnetic Articulography Data for Articulation-to-Speech Synthesis.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 7329-7333. doi:[10.1109/ICASSP40776.2020.9053231](https://doi.org/10.1109/ICASSP40776.2020.9053231). [later]
17. <a id="ref-17"></a>Janke, M., Diener, L. “EMG-to-Speech: Direct Generation of Speech From Facial Electromyographic Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2375-2385. doi:[10.1109/TASLP.2017.2738568](https://doi.org/10.1109/TASLP.2017.2738568). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals) [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
18. <a id="ref-18"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). [concurrent] [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
19. <a id="ref-19"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [later] [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md)
20. <a id="ref-20"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
21. <a id="ref-21"></a>Grósz, T., Gosztolya, G., Tóth, L., Csapó, T. G., Markó, A. “F0 Estimation for DNN-Based Ultrasound Silent Speech Interfaces.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 291-295. doi:[10.1109/ICASSP.2018.8461732](https://doi.org/10.1109/ICASSP.2018.8461732). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/f0-estimation-for-dnn-based-ultrasound-silent-speech-interfaces) [wiki: doi-10-1109-icassp-2018-8461732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10-1109-icassp-2018-8461732/article.md)
22. <a id="ref-22"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *Proc. IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017, 455-462. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
23. <a id="ref-23"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)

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
- [`components/M06/articulatory-to-acoustic-mapping-family.csv`](../../components/M06/articulatory-to-acoustic-mapping-family.csv): M06 topic "articulatory-to-acoustic-mapping-family", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M08/articulatory-f0-prediction.csv`](../../components/M08/articulatory-f0-prediction.csv): M08 topic "articulatory-f0-prediction", every candidate paper with its decision (3268 slot-filled, 138 pattern match, usual design in 31, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/) (2016). Subvocal action and SVM decoder are standard; evaluation is behind: no chance level or per-subject result, and 80–92% is one-vs-rest accuracy (implied 5-class 0.44).
- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). Decoding standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others'.
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators: standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding and phoneme LM on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set; LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis and linear speaker calibration extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice.
- [Silent-Speech Command Word Recognition using Electro-Optical Stomatography](../silent-speech-command-word-recognition-using-electro-optical-stomatography/) (2016). EOS palate sensing is standard and its 52% on 30 words uses the optical sensors alone; one speaker, one split, unstated speaking mode (use-time action, evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
