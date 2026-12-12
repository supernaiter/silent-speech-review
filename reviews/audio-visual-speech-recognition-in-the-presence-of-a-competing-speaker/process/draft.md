# Audio-Visual Speech Recognition in the Presence of a Competing Speaker

Xu Shao, Jon Barker. INTERSPEECH 2006 - ICSLP, Pittsburgh, 2006, pp. 1292-1295. [doi:10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380)

## Verdict

None of the 53 earlier audio-visual recognizers was tested against a single competing talker (12 of the 45 with a known masker used babble or crowd noise; Appendix), so the paper's 76.44% word accuracy at 0 dB, against 49.63% audio-only and 73.09% video-only, was the first result of its kind [[1]](#ref-1); later two-talker work on the corpus uses other protocols, with the same group's fragment decoder [later] cutting errors by about 22% relative to an oracle-weighted multistream system at -9 dB [[2]](#ref-2) and a feature-concatenation network [later] reporting 4.4% WER [[3]](#ref-3). The one changed component, the stream weight set from an SNR that a perceptron estimates from HMM state likelihoods (M03), is standard: 19 of the 31 earlier recognizers that state a weight rule set it automatically, and the exponent had been driven by both streams' likelihood confidences before [[4]](#ref-4) (Appendix). The practical claim holds: estimated weights stay within 1.17 points of the oracle global-SNR weight at every SNR and within 0.38 points at 0 and -10 dB (Tables 2-3)<!--calc-->. The paper's hypothesis does not: the audio-visual estimator beats the audio-only one by 0.03 to 0.48 points and loses at -10 dB (Table 3), with no significance test<!--calc-->. The main confound is that male targets meet only female maskers (Sec. 3.1), a gender cue that leaves vision little to resolve<!--calc-->.

## Against the field, component by component

### M03 Calibration: stream weight from an estimated SNR

**Usual approach:** Of 53 earlier audio-visual recognizers, 31 state a weight rule: 19 automatic or trained, 7 manually per noise condition, 5 fixed (Appendix). Automatic rules map a reliability measure to the weight: output entropy [[5]](#ref-5), sigmoid fits from posterior entropy, dispersion or a voicing index [[6]](#ref-6), or n-best confidences of both streams [[4]](#ref-4). The paper inserts an intermediate quantity: a perceptron maps 54 audio (or 72 audio plus video) cluster-averaged log-likelihoods to frame SNR, pooled into one global SNR and one weight per utterance (Sec. 2).

**State of the art:** The group's [later] fragment decoder (2007) drops the SNR-dependent weight, using video as a segregation cue, and cuts errors by about 22% relative at -9 dB against a multistream system hand-tuned on the test set [[2]](#ref-2); a [later] network on concatenated audio and mouth pixels (2016) reaches 4.4% WER against 26.3% audio-only on two-talker mixtures of the same corpus [[3]](#ref-3). Neither shares the paper's mixtures or scoring, so the gap has no number.

What earlier work lacked was the test condition, not the estimator. Twelve of the 45 earlier recognizers with a known masker test babble or crowd noise, four with automatic weights [[6]](#ref-6), [[7]](#ref-7), and none a single competing talker (Appendix); the closest conditions were cocktail-party noise [[8]](#ref-8) and speech babble [[9]](#ref-9). The failure the paper predicts for voicing-based reliability (Sec. 2) had been measured on babble, traced to its harmonic components [[6]](#ref-6), which the paper does not cite. The cross-stream input carries at most 0.48 points (Table 3) and vanishes once the SNR sign is given (Table 4: 76.67% against 76.65% at 0 dB). Verdict: standard; the novelty is the test condition, which sets the paper's standing, not its component.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences, voiced | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels; oracle frame SNRs as perceptron targets | Word or unit labels | – | standard |
| M03 Training and adaptation | Perceptron maps clustered state log-likelihoods (audio, or audio plus video) to SNR; one weight per utterance from a searched SNR-to-weight map | Weights set automatically or trained (19) | – | standard |
| M04 Use-time action | Voiced speech with one simultaneous female talker | Voiced speech | – | standard |
| M05 Sensors | One-channel audio mixture (MFCC) and frontal colour video of the target (2-D DCT of the mouth box) | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Two-stream word HMMs (41 words) with exponent-weighted stream likelihoods | HMM recognizers with stream integration | – | standard |
| M07 Lexicon and LM | 41-word vocabulary; grammar not stated | Closed vocabulary | – | not reported |
| M08 Output | Word sequence of a six-word command sentence | Word sequence | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | GRID sentence transcripts; scored words not stated | Corpus transcripts | – | not reported |
| M12 Evaluation | Word accuracy per global SNR (clean, 20 to -10 dB), one split, no spread | Accuracy per noise level, no run spread | – | standard |
| M13 Device and cost | Offline; per-speaker colour models for lip location | Offline | – | standard |

## Where the claims outrun the evidence

- "The audio-visual SNR estimator outperforms the audio-only SNR estimator" (Abstract) rests on 0.03 to 0.48 points, reversed at -10 dB (Table 3), from one split of 2000 test mixtures whose count per SNR is not given (Sec. 3.1)<!--calc-->. The authors themselves call the gain small (Sec. 3.3, Sec. 3.5).
- Targets come from the ten male training speakers, maskers from ten female speakers (Sec. 3.1). Later work on the corpus separates same-talker, same-gender and different-gender maskers [[2]](#ref-2); without them the result does not reach the case the argument rests on, a masker that fits the models as well as the target (Sec. 2).
- The abstract optimises the SNR-to-weight map on development data, but Sec. 3.1 names only test, perceptron-training and validation sets, and Fig. 2 is a search over recognition accuracy (Sec. 3.2). If the test mixtures were used, Tables 2 and 3 share a test-tuned map.
- Lip location uses 10 hand-segmented frames per speaker (Sec. 3.1), so 73.09% video-only is an upper bound for automatic tracking; at -10 dB the fused system is 0.49 points above it (Table 3)<!--calc-->.

## What the field needs next

- M12: same-talker, same-gender and different-gender maskers reported separately, with test counts per SNR and confidence intervals.
- M03: the estimated weight against one weight fixed across SNRs and against feature concatenation [[3]](#ref-3).
- M06: target dominance decided from audio-visual agreement over voiced segments, as the authors propose (Sec. 3.5), the idea the group's fragment decoder implements [[2]](#ref-2).

## Questions for the authors

- On which data was the SNR-to-weight map of Fig. 2 searched, and is it disjoint from the 2000 test mixtures?
- How many test mixtures fall at each SNR, and are all six words scored?
- Does decoding use the GRID grammar or a free loop over the 41 words?
- Why are all maskers female, and does the -10 dB condition lie inside the perceptrons' training range?

## Appendix: literature search

- Slot and topic: M03, avsr-stream-weight-setting (topic table; this review's labels appended under its own keys).
- Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and visual-only studies excluded; versions merged by title; the topic table's earlier dated populations, every recognizer the target cites and the audio-visual recognizers first public in 2005-2006 found by a sweep of main texts; target excluded), dated against 2006-09: prior before 2006-03, [concurrent] 2006-03 to 2007-03. Each is labelled for how the stream weights are set and for the masker in its noisy tests; babble made of many talkers counts as babble, related-work mentions do not count.
- Topic-table counts over the collection: slot-filled 7345 unique studies; pattern match 1011 unique studies.
- Dated population: 53 prior recognizers, 0 [concurrent].
- Weight rule (confirmed, per-study labels): automatically or trained 19, manually per condition 7, none or fixed 5, not stated 19, unclassified 3; 19 of the 31 that state a rule set weights automatically.
- Test masker (confirmed, per-study labels): 45 classified: babble or crowd noise 12 (automatic weights among them 4: isca-heckmann01_eurospeech, isca-heckmann01-annhmm, isca-heckmann03_avsp, oa-W3099202502), single competing talker 0, other noise, clean only or not stated 33; 8 unclassified (no source text or description; 4 of them the target's references 2, 3, 4 and 7, labelled for weights from the target's description).
- Main-text step: a pattern for babble, cocktail-party, competing, interfering, simultaneous, two-talker and multi-talker speech over the main text of every member with a source text and the article pages of the rest; all 12 hits read at the matching passage; none mixes one competing talker with the target. A second sweep over 2005-2006 papers naming audio-visual recognition added 1 recognizer (white noise).
- Read in full or at the deciding passage: [[6]](#ref-6), [[4]](#ref-4), [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3).
- Known-item recall: 8 of 8 (1.0); seeds are the audio-visual recognizers first public before 2006-03 that the separate noise-protocol topic table lists.

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-recognition-in-the-presence-of-a-competing-speaker.bib](audio-visual-speech-recognition-in-the-presence-of-a-competing-speaker.bib).

1. <a id="ref-1"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *INTERSPEECH 2006 - ICSLP, Pittsburgh, Pennsylvania*, 2006, 1292–1295. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Target. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
2. <a id="ref-2"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP) 2007*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Later; same group; GRID two-talker mixtures, letter and digit scoring. [later] [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
3. <a id="ref-3"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120–2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Later; GRID two-talker mixtures on one channel, WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments) [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; exponents as functions of audio and visual stream confidences. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; dynamic weights from estimated reliability. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior; babble among five test noises. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec) [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
7. <a id="ref-7"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior; babble in the audio-visual tests, automatic fusion parameter. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
8. <a id="ref-8"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio Visual Speech Recognition and Segmental Master Slave HMM.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; cocktail-party noise at 10 dB, one speaker. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; speech-babble noise. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
