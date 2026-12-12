# Audio-Visual Speech Recognition in the Presence of a Competing Speaker

Xu Shao, Jon Barker. INTERSPEECH 2006 - ICSLP, Pittsburgh, 2006, pp. 1292-1295. [doi:10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID command sentences, voiced | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels; oracle frame SNRs as perceptron targets | Word or unit labels |  | ● Standard (Oracle SNR targets need the unmixed signals (Sec. 2).) |
| M03 Train / calibrate | Perceptron maps clustered state log-likelihoods (audio, or audio plus video) to SNR; one weight per utterance from a searched SNR-to-weight map | Weights set automatically or trained | 19 of 31 | ● Standard (19 of 31 earlier rules automatic; both-stream confidences used before (Potamianos and Neti 2000); the new cross-stream cue adds at most 0.48 points and none once the SNR sign is given (Tables 3-4).) |
| M04 Use-time act | Voiced speech with one simultaneous female talker | Voiced speech |  | ● Standard (–) |
| M05 Sensing | One-channel audio mixture (MFCC) and frontal colour video of the target (2-D DCT of the mouth box) | Microphone plus mouth-region video |  | ● Standard (Lip location uses hand-segmented frames (Sec. 3.1).) |
| M06 Decoding | Two-stream word HMMs (41 words) with exponent-weighted stream likelihoods | HMM recognizers with stream integration |  | ● Standard (–) |
| M07 Runtime aids | 41-word vocabulary; grammar not stated | Closed vocabulary |  | ● Standard (Grammar not stated.) |
| M08 Output | Word sequence of a six-word command sentence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline study) | None |  | – Not applicable (–) |
| M10 Correction | None (offline study) | None |  | – Not applicable (–) |
| M11 Eval reference | GRID sentence transcripts; scored words not stated | Corpus transcripts |  | ● Standard (Scored words not stated.) |
| M12 Evaluation | Word accuracy per global SNR (clean, 20 to -10 dB), one split, no spread | Accuracy per noise level, no run spread |  | ● Standard (Male targets against female maskers only; earlier speaker-pair test on CUAVE (Patterson and Gowdy 2003).) |
| M13 Hardware & limits | Offline; per-speaker colour models for lip location | Offline |  | ● Standard (–) |

</details>

## Verdict

The paper's 76.44% word accuracy at 0 dB, against 49.63% audio-only and 73.09% video-only [[1]](#ref-1), has no shared measure: it is the first audio-visual test on GRID mixtures at controlled global SNR with estimated stream weights, but one of the 46 earlier recognizers classified for masker had already recognized CUAVE speaker pairs with one simultaneous talker [[2]](#ref-2) (Appendix), and later two-talker work uses other protocols, the same group's fragment decoder [later] cutting errors by about 22% relative to an oracle-weighted multistream system at -9 dB [[3]](#ref-3). The one changed component, the stream weight set from an SNR that a perceptron estimates from HMM state likelihoods (M03), is standard: 19 of the 31 earlier weight rules are automatic (Appendix), both streams' likelihood confidences had driven the exponent before [[4]](#ref-4), and the one new cue, audio-visual state agreement as a sign of who dominates, moves accuracy by -0.04 to +0.48 points (Table 3) and by nothing once the SNR sign is given (Table 4)<!--calc-->. The practical claim holds: the audio-visual estimator's weights stay within 1.17 points of the oracle global-SNR weight at every SNR (the audio-only estimator's within 1.30) and within 0.38 points at 0 and -10 dB (Tables 2-3)<!--calc-->. The abstract's claim that the audio-visual estimator outperforms the audio-only one rests on those sub-point differences, with no significance test (Table 3). Male targets meet only female maskers (Sec. 3.1), so the result does not cover same-gender or same-talker masking, which later work on the corpus reports separately [[3]](#ref-3).

## Against the field, component by component

### M03 Calibration: stream weight from an estimated SNR

**Usual approach:** Of 54 earlier audio-visual recognizers, 31 state a weight rule: 19 automatic or trained, 7 manually per noise condition, 5 fixed (Appendix). Automatic rules map a reliability measure to the weight: output entropy [[5]](#ref-5), sigmoid fits from posterior entropy, dispersion or a voicing index [[6]](#ref-6), or n-best confidences of both streams [[4]](#ref-4). The paper adds an intermediate step: a perceptron maps 54 audio (or 72 audio plus video) clustered log-likelihoods to frame SNR, pooled into one weight per utterance (Sec. 2).

**State of the art:** The group's [later] fragment decoder (2007) drops the SNR-dependent weight, using video as a segregation cue, and cuts errors by about 22% relative at -9 dB against a multistream system hand-tuned on the test set [[3]](#ref-3); a [later] network on concatenated audio and mouth pixels (2016) reaches 4.4% WER on two-talker mixtures of the same corpus [[7]](#ref-7), and [later] self-supervised models (2022) treat one overlapping talker as one noise category among several [[8]](#ref-8). None shares the paper's protocol, so the gap has no number.

The test condition was rare, not new: of the 46 earlier recognizers classified for masker, 12 test babble or crowd noise, four with automatic weights [[6]](#ref-6), [[9]](#ref-9), and one a single simultaneous talker on CUAVE speaker pairs [[2]](#ref-2) (Appendix); cocktail-party noise [[10]](#ref-10) and speech babble [[11]](#ref-11) were near. The failure the paper predicts for voicing-based reliability (Sec. 2) had been measured on babble, traced to its harmonic components [[6]](#ref-6), which the paper does not cite. Verdict: standard. The design maps likelihood-derived reliability to a weight as earlier systems did; its one new cue carries at most 0.48 points (Table 3), reverses at -10 dB and vanishes once the SNR sign is given (Table 4: 76.67% against 76.65% at 0 dB), although the authors name the sign as the largest problem (Sec. 3.5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences, voiced | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels; oracle frame SNRs as perceptron targets | Word or unit labels | – | standard |
| M03 Training and adaptation | Perceptron maps clustered state log-likelihoods (audio, or audio plus video) to SNR; one weight per utterance from a searched SNR-to-weight map | Weights set automatically or trained (19) | – | standard |
| M04 Use-time action | Voiced speech with one simultaneous female talker | Voiced speech | – | standard |
| M05 Sensors | One-channel audio mixture (MFCC) and frontal colour video of the target (2-D DCT of the mouth box) | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Two-stream word HMMs (41 words) with exponent-weighted stream likelihoods | HMM recognizers with stream integration | – | standard |
| M07 Lexicon and LM | 41-word vocabulary; grammar not stated | Closed vocabulary | – | standard |
| M08 Output | Word sequence of a six-word command sentence | Word sequence | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | GRID sentence transcripts; scored words not stated | Corpus transcripts | – | standard |
| M12 Evaluation | Word accuracy per global SNR (clean, 20 to -10 dB), one split, no spread | Accuracy per noise level, no run spread | – | standard |
| M13 Device and cost | Offline; per-speaker colour models for lip location | Offline | – | standard |

## Where the claims outrun the evidence

- "The audio-visual SNR estimator outperforms the audio-only SNR estimator" (Abstract) rests on 0.03 to 0.48 points, reversed at -10 dB<!--calc--> (Table 3), from one split of 2000 test mixtures whose count per SNR is not given (Sec. 3.1). The authors themselves call the gain small (Sec. 3.3, Sec. 3.5).
- Targets come from the ten male training speakers (Sec. 3.1), so the test is speaker-closed as well as cross-gender.
- The abstract optimises the SNR-to-weight map on development data, but Sec. 3.1 names only test, perceptron-training and validation sets, and Fig. 2 is a search over recognition accuracy (Sec. 3.2). If the test mixtures were used, Tables 2 and 3 share a test-tuned map.
- Lip location uses 10 hand-segmented frames per speaker (Sec. 3.1), so 73.09% video-only is likely optimistic for fully automatic tracking; at -10 dB the fused system is 0.49 points above it (Table 3)<!--calc-->.

## What the field needs next

- M12: same-talker, same-gender and different-gender maskers reported separately, with test counts per SNR and confidence intervals.
- M03: the estimated weight against one weight fixed across SNRs and against feature concatenation [[7]](#ref-7).
- M06: target dominance decided from audio-visual agreement over voiced segments (Sec. 3.5), as the group's fragment decoder later did [[3]](#ref-3).

## Questions for the authors

- On which data was the SNR-to-weight map of Fig. 2 searched, and is it disjoint from the 2000 test mixtures?
- How many test mixtures fall at each SNR, and which words are scored?
- Does decoding use the GRID grammar or a free loop over the 41 words?
- Why are all maskers female, and was -10 dB inside the perceptrons' training range?

## Appendix: literature search

- Slot and topic: M03, avsr-stream-weight-setting (topic table; this review's labels appended under its own keys).
- Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and visual-only studies excluded; versions merged by title; the topic table's earlier dated populations, every recognizer the target cites and the audio-visual recognizers first public in 2005-2006 found by a sweep of main texts; target excluded), dated against 2006-09: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Each is labelled for how the stream weights are set and for the masker in its noisy tests; babble made of many talkers counts as babble, related-work mentions do not count.
- Topic-table counts over the collection: slot-filled 7345 unique studies; pattern match 1011 unique studies.
- Dated population: 54 prior recognizers, 0 [concurrent].
- Weight rule (confirmed, per-study labels): automatically or trained 19, manually per condition 7, none or fixed 5, not stated 19, unclassified 4; 19 of the 31 that state a rule set weights automatically.
- Test masker (confirmed, per-study labels): 46 classified: babble or crowd noise 12 (automatic weights among them 4: isca-heckmann01_eurospeech, isca-heckmann01-annhmm, isca-heckmann03_avsp, oa-W3099202502), single competing talker 1 (Patterson and Gowdy 2003, CUAVE speaker pairs, added from its abstract), other noise, clean only or not stated 33; 8 unclassified (no source text or description; 4 of them the target's references 2, 3, 4 and 7, labelled for weights from the target's description).
- Main-text step: a pattern for babble, cocktail-party, competing, interfering, simultaneous, two-talker and multi-talker speech over the main text of every member with a source text and the article pages of the rest; all 12 hits read at the matching passage; none mixes one competing talker with the target. Boundary case excluded: Nakadai et al. 2003 (avsp-nakadai03-humanoidavsr) recognizes three simultaneous talkers with audio-visual integration, but its visual input is face identity and location, not the mouth. A second sweep over 2005-2006 papers naming audio-visual recognition added 1 recognizer (white noise).
- Read in full or at the deciding passage: [[6]](#ref-6), [[4]](#ref-4), [[11]](#ref-11), [[10]](#ref-10), [[9]](#ref-9), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8).
- Known-item recall: 8 of 8 (1.0); seeds are the audio-visual recognizers first public before 2006-03 that the separate noise-protocol topic table lists.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *INTERSPEECH 2006 - ICSLP, Pittsburgh, Pennsylvania*, 2006, 1292–1295. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Target. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
2. <a id="ref-2"></a>Patterson, E. K., Gowdy, J. N. “An Audio-Visual Approach to Simultaneous-Speaker Speech Recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2003)*, 2003, 5, 780–783. doi:[10.1109/ICASSP.2003.1200087](https://doi.org/10.1109/ICASSP.2003.1200087). Prior; CUAVE speaker pairs, one simultaneous talker.
3. <a id="ref-3"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP) 2007*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Later; same group; GRID two-talker mixtures, letter and digit scoring. [later] [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; exponents as functions of audio and visual stream confidences. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; dynamic weights from estimated reliability. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior; babble among five test noises. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec) [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
7. <a id="ref-7"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120–2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Later; GRID two-talker mixtures on one channel, WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments) [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
8. <a id="ref-8"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022. arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). Later; one overlapping LRS3 talker among the noise categories. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md)
9. <a id="ref-9"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior; babble in the audio-visual tests, automatic fusion parameter. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
10. <a id="ref-10"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio Visual Speech Recognition and Segmental Master Slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; cocktail-party noise at 10 dB, one speaker. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
11. <a id="ref-11"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; speech-babble noise. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)


## More reviews in Lip & face video

- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).
- [Lip Localization and Viseme Classification for Visual Speech Recognition](../lip-localization-and-viseme-classification-for-visual-speech-recognition-alife/) (2007). No shared measure: 72.73% on three French lip-read syllables from 33 test tokens. The dark-mouth feature credited for the result had a 2001 precedent and is never tested by removal.
- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [A System for Audio-Visual Speech Recognition](../a-system-for-audio-visual-speech-recognition/) (2005). No shared benchmark at publication: 41% visual-only word accuracy on its own 100-word German corpus. Its lip feature had close 1996-97 precursors; no mouth-box DCT baseline, no audio-visual numbers.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
