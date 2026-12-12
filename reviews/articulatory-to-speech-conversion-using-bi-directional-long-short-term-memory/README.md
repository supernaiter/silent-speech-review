# Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory

Fumiaki Taguchi, Tokihiko Kaburagi. Interspeech 2018, 2018. [doi:10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud sentences, voiced (mngu0) | Reading tasks |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Regression of WORLD parameters from paired speech | Direct regression from paired audio |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | One speaker, 1,208 training utterances; MGE training | Per-corpus, single-speaker training |  | ● Standard (About 12 times the comparator's training utterances.) |
| M04 Use-time act | Voiced speech with EMA | Voiced articulation |  | ● Standard (Unchanged.) |
| M05 Sensing | Six EMA coils, midsagittal, 200 Hz | EMA coils on lips, jaw and tongue |  | ● Standard (Unchanged.) |
| M06 Decoding | One BLSTM predicts spectrum, aperiodicity, F0 and voicing; MLPG; WORLD | F0 copied from speech or fixed | 14 of 19 | ● Standard (Predicted F0 and voicing, and bidirectional networks, already used [@gonzalez2017evaluation] [@gilbert2017restoring].) |
| M07 Runtime aids | None | No language model |  | ● Standard (Unchanged.) |
| M08 Output | Waveform with predicted F0 and voicing | Synthesized audio |  | ● Standard (Prosody predicted, not copied.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Distributed mngu0 split 1,208/63/65 | Within-corpus splits |  | ● Standard (Comparators used other splits.) |
| M12 Evaluation | Parameter errors; listener WER with analysis-synthesis ceiling | Objective scores, preference tests or listener transcription |  | ● Standard (Listener transcription used before [@kello2004neural] [@gonzalez2017direct]; cross-corpus comparisons carry the superiority claims.) |
| M13 Hardware & limits | Laboratory EMA, offline | Laboratory recording |  | – Not applicable (Offline study.) |

</details>

## Verdict

On the distributed mngu0 split this system [[1]](#ref-1) predicted F0 with 10.49 Hz RMSE and voicing with 10.32% error from EMA alone and reached 30.1% listener WER (14.3% for analysis-synthesis; Table 1, Sec. 4.2.3), with no matched prior: the nearest, cascaded networks trained on 100 mngu0 utterances, gave 22.76 Hz and 20.29% [[2]](#ref-2), and the best listener figure today, 18.5% WER on another mngu0 split [[3]](#ref-3), uses F0 from the recorded speech. The one changed component, joint spectrum and excitation prediction with a bidirectional LSTM, is standard: 3 of 19 earlier EMA or PMA synthesizers already predicted F0 and voicing (Appendix), among them one PMA experiment with bidirectional recurrent networks, reported twice [[4]](#ref-4) [[5]](#ref-5), and one single LSTM for spectrum and log F0 [[6]](#ref-6), all uncited. The halved F0 and voicing errors come with about 12 times the comparator's training utterances and another test subset, a confound the authors name (Sec. 4.1)<!--calc-->. The intelligibility claim rests on a 35% to 40% WER from another speaker, corpus and listener panel [[7]](#ref-7) and is unsupported. Listener transcription itself was not new [[7]](#ref-7) [[5]](#ref-5); what later work reused is the 30.1% figure with its analysis-synthesis ceiling on mngu0 [[3]](#ref-3).

## Against the field, component by component

### M06 Processing: excitation predicted from EMA by one bidirectional network

**Usual approach:** 14 of 19 earlier EMA or PMA speech synthesizers did not predict the excitation: 8 took F0 from the recorded speech and 6 used a fixed or whispered source (Appendix). The 3 that did used cascaded networks on EMA [[2]](#ref-2) or recurrent networks on PMA [[6]](#ref-6) [[4]](#ref-4) [[5]](#ref-5). This paper predicts mel-cepstrum, power, aperiodicity, log F0 and voicing in one bidirectional LSTM, with MLPG, minimum generation error training and WORLD (Sec. 2.2, 3.1.2).

**State of the art:** A [later] 2022 HiFi-GAN-based model reaches 18.5% listener WER on mngu0 [[3]](#ref-3), 11.6 points below this paper's 30.1%<!--calc-->, but it appends F0 estimated from the recorded speech to EMA and uses a 1,129/60 split (Sec. 4.1 of [[3]](#ref-3)), so it does not test excitation prediction; a [later] 2024 DDSP vocoder reports 6.67% Whisper-scored WER on mngu0 with F0 and loudness also taken from the recorded speech [[8]](#ref-8).

The design predates the paper. In 2017 a bidirectional recurrent network predicted log F0 and voicing from magnet positions at 24.87 Hz F0 RMSE and 13.12% voicing error, six speakers with 20 to 35 minutes each (Tables 1-2 of [[4]](#ref-4)), and a single LSTM predicted spectrum, aperiodicity and log F0 together [[6]](#ref-6). Adding voicing to that network is what remains new (Sec. 2.2), and no joint-versus-separate comparison is run, so "can greatly reduce the labor" of tuning (Sec. 2.2) is a convenience argument, not a measured gain.

On the same corpus, F0 RMSE falls from 22.76 to 10.49 Hz (54% relative) and voicing error from 20.29% to 10.32% (49%) against [[2]](#ref-2)<!--calc-->. The sides are not data-matched: 100 training and 20 test utterances there (Sec. 4.1 of [[2]](#ref-2)), 1,208 and 65 here (Sec. 3.1.1); the F0 references also differ, STRAIGHT with exponential-decay interpolation there and WORLD continuous log F0 here, and the frames scored are not stated (Sec. 3.1.1, 4.1). The paper's "approximately 30 minutes" for that subset is too high: 720873 frames at 200 Hz are about 60 minutes for 1,208 utterances, so 100 utterances are about 5 minutes<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud sentences, voiced (mngu0) | Reading tasks | – | standard |
| M02 Training-only supervision | Regression of WORLD parameters from paired speech | Direct regression from paired audio | – | standard |
| M03 Training and adaptation | One speaker, 1,208 training utterances; MGE training | Per-corpus, single-speaker training | – | standard |
| M04 Use-time action | Voiced speech with EMA | Voiced articulation | – | standard |
| M05 Sensors | Six EMA coils, midsagittal, 200 Hz | EMA coils on lips, jaw and tongue | – | standard |
| M06 Processing and decoding | One BLSTM predicts spectrum, aperiodicity, F0 and voicing; MLPG; WORLD | F0 copied from speech or fixed (14) | – | standard |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | Waveform with predicted F0 and voicing | Synthesized audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Distributed mngu0 split 1,208/63/65 | Within-corpus splits | – | standard |
| M12 Evaluation | Parameter errors; listener WER with analysis-synthesis ceiling | Objective scores, preference tests or listener transcription | – | standard |
| M13 Device and cost | Laboratory EMA, offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- "The estimation error of every speech parameter was smaller in our method than in previous methods" (Sec. 4.1): the 5.59 dB GMM figure in Table 1 is from a MOCHA speaker [[9]](#ref-9), the cascaded-network figures from a 100-utterance subset [[2]](#ref-2); no two rows share data, as the authors concede (Sec. 4.1). The cascaded row takes power from one system of [[2]](#ref-2) (casRNN, Table 3 there) and voicing and F0 from another (casDNN11, Tables 4-5), and omits its 3.09 dB spectral distortion, set aside as computed differently (Sec. 4.1).
- Intelligibility "was also better than that of pre-existing methods" (Sec. 5) sets 30.1% WER against roughly 35% to 40% for a female MOCHA speaker [[7]](#ref-7), with other sentences and listeners (Sec. 4.2.3); no earlier system was rerun on mngu0.
- The test has 10 crowd-sourced listeners, five transcriptions per sample and no statistical test (Sec. 4.2.1-4.2.2, Fig. 4); the authors note wide spread across listeners (Sec. 4.2.3).
- Three earlier PMA reports (two experiments) predicting F0 and voicing with recurrent networks go uncited [[4]](#ref-4) [[5]](#ref-5) [[6]](#ref-6); the introduction credits source estimation to its references 3 and 6 alone (Sec. 1).

## What the field needs next

- M06: joint, per-feature and cascaded excitation prediction on the full mngu0 split, several training runs each.
- M03: a training-size curve on mngu0 (100 to 1,208 utterances) with the architecture fixed, to settle the data-versus-method question the authors raise (Sec. 4.1).
- M12: the same listener protocol with predicted F0 and with F0 from the recorded speech, to place the 18.5% of [[3]](#ref-3) against EMA alone.

## Questions for the authors

- Do any of the 65 test sentences occur in the 20-utterance test set of Liu et al.?
- How many training runs underlie Table 1, and is F0 RMSE scored over voiced frames only?
- How much do MLPG and minimum generation error training each change the F0 and voicing errors?
- What WER results with recorded-speech F0 and voicing but the predicted spectrum?

## Appendix: literature search

- M06 articulography-to-speech-synthesis. Inclusion rule: studies that synthesize speech audio from measured articulatory kinematics (EMA, PMA or other magnetic tracking) and report how acoustic features are turned into a waveform; acoustic-to-articulatory inversion, talking-head animation and articulatory synthesizers driven by model parameters rather than measurements excluded; versions counted once. Slot-filled 7,345 unique studies; pattern match 69 unique studies (all years; keyword matches, main text: parametric vocoder 40, excitation predicted 14, bidirectional recurrent network 17). Setting used for M06, M08 and M12 at the target's time: EMA or PMA speech synthesizers first public before 2018-03 ([concurrent] 2018-03 to 2019-03): 21 studies after merging the two reports of one PMA experiment ([[4]](#ref-4) and [[5]](#ref-5), same six speakers and mapping comparison), 19 with source text available and 2 without, [[9]](#ref-9) and [[7]](#ref-7), the latter cited by the target as estimating the source. Of the 19 (confirmed, method sections): excitation predicted from the articulatory signal 3, taken from the recorded speech 8, fixed, constant or whispered 6, unclassified 2; bidirectional recurrent mapping 1; of the 3 with predicted excitation, 1 predicts spectrum and log F0 in one network [[6]](#ref-6), from the same group. Target reference list: 6 of its 24 entries fall in the setting<!--calc--> (4 in the collection, 2 outside it); the other 18 are methods, corpora, a measurement principle and an overview, excluded. Same-group prior: Kaburagi and Honda 1998 (codebook search, excitation from the original speech). [concurrent]: [[10]](#ref-10) (2018-03). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[3]](#ref-3), [[8]](#ref-8), target. Known-item recall in this review's run 0.9 (9 of 10; missed [[5]](#ref-5)); the topic table's own seeds 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
2. <a id="ref-2"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks.” *Interspeech 2016*, 2016, 1502-1506. doi:[10.21437/Interspeech.2016-715](https://doi.org/10.21437/Interspeech.2016-715). [wiki: isca-liu16g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu16g_interspeech/article.md)
3. <a id="ref-3"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
6. <a id="ref-6"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A., Ell, S. R., Green, P., Moore, R. K., et al. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *The Journal of the Acoustical Society of America*, 2017, 141(3), EL307-EL313. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
7. <a id="ref-7"></a>Kello, C. T., Plaut, D. C. “A neural network model of the articulatory-acoustic forward mapping trained on recordings of articulatory parameters.” *The Journal of the Acoustical Society of America*, 2004, 116(4), 2354-2364. doi:[10.1121/1.1715112](https://doi.org/10.1121/1.1715112).
8. <a id="ref-8"></a>Liu, Y., Yu, B., Lin, D., Wu, P., Cho, C. J., Anumanchipalli, G. K. “Fast, High-Quality and Parameter-Efficient Articulatory Synthesis using Differentiable DSP.” *arXiv preprint*, 2024. arXiv:[2409.02451](https://arxiv.org/abs/2409.02451). [later] [wiki: arxiv-2409.02451](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.02451/article.md)
9. <a id="ref-9"></a>Toda, T., Black, A. W., Tokuda, K. “Statistical mapping between articulatory movements and acoustic spectrum using a Gaussian mixture model.” *Speech Communication*, 2008, 50(3), 215-227. doi:[10.1016/j.specom.2007.09.001](https://doi.org/10.1016/j.specom.2007.09.001).
10. <a id="ref-10"></a>Liu, Z., Ling, Z., Dai, L. “Articulatory-to-acoustic conversion using BLSTM-RNNs with augmented input representation.” *Speech Communication*, 2018, 99, 161-172. doi:[10.1016/j.specom.2018.02.008](https://doi.org/10.1016/j.specom.2018.02.008). [concurrent]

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
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)


## More reviews in Other sensors

- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Silent Speech Decoding Using Spectrogram Features Based on Neuromuscular Activities](../silent-speech-decoding-using-spectrogram-features-based-on-neuromuscular-activities/) (2020). Below the 97.3% on ten silent digits of 2005 at publication (90%, ten classes); first image-pretrained features for speech EMG, but never tested against training from scratch.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study](../real-time-control-of-a-dnn-based-articulatory-synthesizer-for-silent-speech-conversion-a-pilot-study/) (2015). First real-time frame-by-frame conversion of silent articulator motion into audible speech (one speaker, 56.8% of phones vs 78.8% offline); the claimed benefit of feedback is never tested.
- [Rethinking the Methods and Algorithms for Inner Speech Decoding and Making Them Reproducible](../rethinking-the-methods-and-algorithms-for-inner-speech-decoding-and-making-them-reproducible/) (2022). Below the best earlier result: 29.21% on six imagined words against 45.00% on the same recordings in 2021; the claimed state of the art does not hold, and the tuning gains rest on pooled-trial tests.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
