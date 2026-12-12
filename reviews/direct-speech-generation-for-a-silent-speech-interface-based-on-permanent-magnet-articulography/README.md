# Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography

Jose A. Gonzalez, Lam A. Cheah, James M. Gilbert, Jie Bai, Stephen R. Ell, Phil D. Green, Roger K. Moore. Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Vol. 4: BIOSIGNALS, 96-105, 2016. [doi:10.5220/0005754100960105](https://doi.org/10.5220/0005754100960105)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read speech, parallel audio | Overt speech with parallel audio |  | ● Standard (Normal speakers, digits and Arctic (§5.1).) |
| M02 Teacher signal | Paired-audio regression | Paired-audio regression |  | ● Standard (Parallel MFCC targets.) |
| M03 Train / calibrate | Linear or MLP cross-session input map | No calibration step | 10 of 11 | ● Standard (New for this sensor; shown once, one speaker (§5.6).) |
| M04 Use-time act | Overt articulation only | Overt articulation |  | ● Standard (Normal speakers only (§5).) |
| M05 Sensing | PMA headset, 6 magnets, 9 channels | EMA coils |  | ● Standard (Fitted to M1 (§5.4); no velum (§5.5).) |
| M06 Decoding | MFA joint density, MMSE | Statistical mapping from parallel data | 7 of 11 | ● Standard (Ties GMM above 15 dimensions (§5.4).) |
| M07 Runtime aids | None | None |  | ● Standard (None.) |
| M08 Output | Whispered speech, F0 discarded | F0 copied from the recording | 5 of 11 | ● Standard (Same-group parameters only [@hofe2011speech].) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Parallel audio | Parallel audio as reference |  | ● Standard (Original MFCCs.) |
| M12 Evaluation | MCD only, 10-fold cross-validation | Listener test or MCD |  | ● Standard (Listening deferred (§5.3).) |
| M13 Hardware & limits | Offline, glued magnets | Laboratory articulography |  | ● Standard (No runtime (§5).) |

</details>

## Verdict

No earlier permanent magnet articulography (PMA) system had a waveform scored, and EMA synthesisers report mel-cepstral distortion on other sensors, so the paper's [[1]](#ref-1) 6.07 dB on one speaker's Arctic sentences (Table 1) had no matched prior value; inside the paper it ties a reimplemented GMM (Fig. 4). Today the group's follow-up on the same sensor only plots Arctic distortion, with other features, and reaches 92.00% words correct with listeners for speaker M4 [[2]](#ref-2) [later], a measure this paper never took. The new component is cross-session compensation (M03), absent from all 11 earlier articulography synthesisers (Appendix) but concurrent with an equivalent EMA calibration [[3]](#ref-3); it turned a "catastrophic" session change into a result only slightly worse than a matched model (§5.6), but is standard: shown once, for one speaker and one session pair. The mixture-of-factor-analysers (MFA) mapping (M06), known from voice conversion [[4]](#ref-4), and whispered output (M08) are standard. Sufficient quality "for some vocabularies" (§6) rests on distortion and informal listening (§5.4).

## Against the field, component by component

### M03 Training and adaptation: cross-session compensation

**Usual approach:** Before 2015-08, 10 of 11 earlier synthesisers driven by point-tracking articulography (EMA or PMA) train one speaker-dependent mapping with no calibration step; the other calibrates a speaker-independent transform per speaker [[5]](#ref-5) (Appendix). The paper adds a linear or MLP input map from new-session to training-session frames, fitted on re-mouthed utterances aligned by dynamic time warping (§4).

**State of the art:** In ultrasound-to-speech, adapting only the lower network layers to a new session was "sufficient" [[6]](#ref-6) [later]; within-session probe misalignment was open in 2020 [[7]](#ref-7) [later].

Session compensation came from EMG recognition, where session pooling with variance normalisation lifted accuracy from 76.2% after electrode repositioning to 87.1%, with feature-space adaptation among the methods [[8]](#ref-8); EMG-to-speech conversion was reported nearly session-insensitive [[6]](#ref-6). The nearest articulography designs are [concurrent]: a supervised network mapping a new session's EMA sensor setup onto the reference session, same speaker [[3]](#ref-3), and a cross-speaker Procrustes transform [[9]](#ref-9). Magnet sensing fails without compensation and recovers with a linear map "very similar" to a 25-unit MLP (§5.6, Fig. 7), needing no new audio (§4). Verdict: standard. The design is new among the 11 earlier synthesisers (Appendix), but it is shown once: speaker M1 only, for whom the headset was designed (§5.4); one second session of 308 sentences with glued magnets (§5.1); values only plotted (Fig. 7).

### M06 Processing: MFA joint-density mapping

**Usual approach:** Of the 11 earlier synthesisers, 7 learn a statistical mapping from parallel recordings and 4 drive a model-based synthesiser; 3 use a GMM joint density (Appendix), "the conventional approach" for the strongest prior [[10]](#ref-10). The paper factor-analyses each component's covariance (§3).

**State of the art:** Same sensor and corpus, 2017: neural mappings "consistently outperform the GMM-based mapping" in plotted distortion, computed every 5 ms rather than 10 ms, and reach 74.81% words correct on average over 6 speakers [[2]](#ref-2) [later].

"Both methods perform almost equally" except at 5 or 10 latent dimensions (§5.4, Fig. 4); the claimed efficiency has no runtime. The [concurrent] journal paper reuses the model and, apparently, the same digit recordings of M2 and F1 [[11]](#ref-11), so the GMM comparisons are not independent. The gain the paper shows comes from context, 10.49% to 17.49% relative for a 260-ms over a 20-ms window (§5.4, Fig. 3), which belongs to the input, not the mixture<!--calc-->. No neural baseline is run, although an EMA DNN had been set against GMMs earlier [[10]](#ref-10). Verdict: standard.

### M08 Output: whispered direct synthesis

**Usual approach:** Of the 11 earlier synthesisers, 5 copy F0 from the parallel recording and 2 use a constant or rule-based source; none of the 8 classified predicts F0, and the group's 2011 PMA study stopped at synthesis parameters [[12]](#ref-12) (Appendix). The paper outputs whispered speech (§5.2).

**State of the art:** Same sensor, 2017: 74.81% words correct with whispered excitation against 67.69% with predicted F0 and voicing, 6 speakers [[2]](#ref-2) [later].

The motive, removing recognise-then-synthesise delay (§1), is unmeasured: no latency is reported (§5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Linear or MLP cross-session input map | No calibration step (10) | – | standard |
| M04 Use-time action | Overt articulation only | Overt articulation | – | standard |
| M05 Sensors | PMA headset, 6 magnets, 9 channels | EMA coils | – | standard |
| M06 Processing and decoding | MFA joint density, MMSE | Statistical mapping from parallel data (7) | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Whispered speech, F0 discarded | F0 copied from the recording (5) | 74.81% whispered vs 67.69% predicted F0 [[2]](#ref-2) | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Parallel audio | Parallel audio as reference | – | standard |
| M12 Evaluation | MCD only, 10-fold cross-validation | Listener test or MCD | 92.00% words correct, speaker M4, listeners [[2]](#ref-2) | standard |
| M13 Device and cost | Offline, glued magnets | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- "Sufficient quality for some vocabularies" (§6) and a "clearly identifiable" voice (§5.4) rest on distortion and informal listening; the authors defer listening tests (§5.3).
- Mixture count, latent dimension and window are chosen on the reported folds (§5.3-5.4, Fig. 2); the 2017 follow-up holds out 10% for validation [[2]](#ref-2).
- The implant case that motivates compensation (§4) is untested, and the adaptation set is unstated (§5.6).

## What the field needs next

1. M03: cross-session synthesis over several speakers and sessions, sweeping the adaptation set and keeping it out of scoring.
2. M06: a neural mapping on the same folds with a validation split.
3. M12: listener transcription of the digit and Arctic output, the yardstick the 2017 follow-up set for this sensor [[2]](#ref-2).

## Questions for the authors

- How many second-session utterances fitted the compensation, and were scored utterances excluded?
- What are the values behind Fig. 7, and over what units are its 95% intervals computed?

## Appendix: literature search

Setting for all three topics: decoders that synthesise speech audio, or acoustic synthesis parameters, from measured point-tracking articulography (EMA or PMA); reviews, inversion, talking heads, recognisers and model-only articulatory synthesisers excluded; versions merged by title. Prior = first public before 2015-08 (target first public 2016-02, BIOSTEC 2016); [concurrent] 2015-08 to 2016-08; [later] after. Dated population: 11 prior unique studies from the topic table's 168 title-merged keys; [concurrent]: Tobing et al. 2015, [[9]](#ref-9), [[3]](#ref-3), [[11]](#ref-11). The target's own baseline, Toda, Black and Tokuda 2008 (EMA, GMM), is a further prior in the setting, cited in the reference list (§5.4) and listed beside the counts; the target's other cited decoders use acoustic, imaging, radar or EMG input, or recognise rather than synthesise.

- **M03 / articulatory-speech-model-speaker-session-adaptation.** Inclusion rule: topic table rule (non-acoustic speech models adapted to a new speaker or session with target data, with an unadapted or retrained comparison), applied at target time to the 11-study setting. Counts: 1,526 unique studies slot-filled; 93 unique studies pattern match; usual design all years: linear transforms or weight updates, 17 of 93 (pattern match). At target time, each of the 11 checked in its main text: no calibration step 10 of 11, cross-speaker calibration 1 of 11 [[5]](#ref-5), cross-session compensation 0 of 11. Outside the setting: EMG recognition with session adaptation [[8]](#ref-8); EMG-to-speech across sessions without adaptation (Janke et al. 2012, as summarised in [[6]](#ref-6)). Read: [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), [[6]](#ref-6), [[7]](#ref-7), [[13]](#ref-13) (lip-reading speaker adaptation, [later]). Known-item recall: 1.0 for the topic's seeds; 1 of 3 (0.33) for this review's calibration seeds, the other two entering through the setting population.
- **M06 / articulography-to-speech-synthesis.** Inclusion rule: topic table rule (speech synthesised from measured EMA, PMA or magnetic tracking; inversion, talking heads and model-only synthesisers excluded). Counts: 69 unique studies pattern match, all years; usual design all years: parametric vocoder features, 40 of 69 (pattern match). At target time: statistical mapping 7 of 11, model-based synthesiser 4 of 11; GMM joint density 3 of 11 and neural networks 3 of 11 (classified in context); MFA 0 of 11; voice-conversion MFA [[4]](#ref-4). Read: [[10]](#ref-10), [[12]](#ref-12), [[2]](#ref-2). Known-item recall: 1.0 for the topic's seeds; 9 of 11 (0.82) for this review's prior population.
- **M08 / articulatory-f0-prediction.** Inclusion rule: topic table rule (speech generated from a non-acoustic signal with F0 or voicing predicted or evaluated). Counts: 138 unique studies pattern match; usual design all years: voiced/unvoiced decision plus F0 regression, 31 of 138 (pattern match). At target time: F0 copied 5 of 11, constant or rule-based 2 of 11, predicted 0 of 8 classified, no waveform 1 of 11, unclassified 3 of 11; F0 predicted from EMA appears [later] (Liu et al. 2016). Read: [[12]](#ref-12), [[2]](#ref-2). Known-item recall 1.0 (11 of 11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSTEC 2016), Vol. 4: BIOSIGNALS*, 2016, 96-105. doi:[10.5220/0005754100960105](https://doi.org/10.5220/0005754100960105). Target. Published version, SCITEPRESS. [wiki: doi-10.5220-0005754100960105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005754100960105/article.md)
2. <a id="ref-2"></a>Gonzalez, J. A., Cheah, L. A., Gomez, A. M., Green, P. D., Gilbert, J. M., Ell, S. R., et al. “Direct Speech Reconstruction From Articulatory Sensor Data by Machine Learning.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2362-2374. doi:[10.1109/TASLP.2017.2757263](https://doi.org/10.1109/TASLP.2017.2757263). [later] [wiki: doi-10.1109-taslp-2017-2757263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2757263/article.md)
3. <a id="ref-3"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). [concurrent] [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md)
4. <a id="ref-4"></a>Uto, Y., Nankaku, Y., Toda, T., Lee, A., Tokuda, K. “Voice conversion based on mixtures of factor analyzers.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-585](https://doi.org/10.21437/Interspeech.2006-585).
5. <a id="ref-5"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and Kinematic Characteristics of Vowel Production through a Virtual Vocal Tract in Dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
6. <a id="ref-6"></a>Gosztolya, G., Grósz, T., Tóth, L., Markó, A., Csapó, T. G. “Applying DNN Adaptation to Reduce the Session Dependency of Ultrasound Tongue Imaging-based Silent Speech Interfaces.” *Acta Polytechnica Hungarica*, 2020, 17(7), 109-124. doi:[10.12700/aph.17.7.2020.7.6](https://doi.org/10.12700/aph.17.7.2020.7.6). [later] [wiki: doi-10.12700-aph.17.7.2020.7.6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12700-aph.17.7.2020.7.6/article.md)
7. <a id="ref-7"></a>Csapó, T. G., Xu, K. “Quantification of Transducer Misalignment in Ultrasound Tongue Imaging.” *Proc. Interspeech 2020*, 2020, 3735-3739. doi:[10.21437/Interspeech.2020-1672](https://doi.org/10.21437/Interspeech.2020-1672). [later] [wiki: isca-csapo20d-usmisalign](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20d-usmisalign/article.md)
8. <a id="ref-8"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
9. <a id="ref-9"></a>Aryal, S., Gutierrez-Osuna, R. “Articulatory-based conversion of foreign accents with deep neural networks.” *Proc. Interspeech 2015*, 2015, 3385-3389. doi:[10.21437/Interspeech.2015-145](https://doi.org/10.21437/Interspeech.2015-145). [concurrent] [wiki: isca-aryal15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aryal15_interspeech/article.md)
10. <a id="ref-10"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260-273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)
11. <a id="ref-11"></a>Gonzalez, J. A., Cheah, L. A., Gilbert, J. M., Bai, J., Ell, S. R., Green, P. D., et al. “A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis.” *Computer Speech & Language*, 2016, 39, 67-87. doi:[10.1016/j.csl.2016.02.002](https://doi.org/10.1016/j.csl.2016.02.002). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis) [wiki: doi-10.1016-j.csl.2016.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2016.02.002/article.md)
12. <a id="ref-12"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA.” *Proc. Interspeech 2011*, 2011, 3009-3012. doi:[10.21437/Interspeech.2011-753](https://doi.org/10.21437/Interspeech.2011-753). [wiki: isca-hofe11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11_interspeech/article.md) [wiki: isca-hofe11-mvoca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe11-mvoca/article.md)
13. <a id="ref-13"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision - ECCV 2022*, 2022. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/articulatory-speech-model-speaker-session-adaptation.csv`](../../components/M03/articulatory-speech-model-speaker-session-adaptation.csv): M03 topic "articulatory-speech-model-speaker-session-adaptation", every candidate paper with its decision (1526 slot-filled, 93 pattern match, usual design in 17, 5 read in full)
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- [`components/M08/articulatory-f0-prediction.csv`](../../components/M08/articulatory-f0-prediction.csv): M08 topic "articulatory-f0-prediction", every candidate paper with its decision (3268 slot-filled, 138 pattern match, usual design in 31, 5 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/) (2016). An oracle bound, not a recogniser: 96.06% average GRID accuracy with transcript-chosen weights, 1.83 points over an oracle-weighted coupled-HMM decoder; no blind estimator shown to approach it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
