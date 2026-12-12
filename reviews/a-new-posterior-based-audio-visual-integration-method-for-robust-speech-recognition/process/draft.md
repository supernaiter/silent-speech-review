# A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition

Rowan Seymour, Ji Ming, Darryl Stewart. Interspeech 2005, Lisbon, pp. 1229-1232. [doi:10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375)

## Verdict

The headline has no shared measure, because this ten-speaker, speaker-dependent isolated-digit corpus is used only here: read from Fig. 3, at 0 dB white noise the maximum stream posterior (MSP) reaches about 68% accuracy against about 39% for both fixed-weight baselines, but stays below the 83.4% of clean video alone [[1]](#ref-1); the best later result with both streams corrupted, LRS2 with lip occlusion and audio noise at -5 dB, is 9.1% WER (2026) [[2]](#ref-2). The one changed component, taking per frame the largest state posterior among the audio, video and joint streams (M06), is standard: none of 39 earlier audio-visual decoders selects streams this way (Appendix), but an utterance-level max rule had been tried and dismissed [[3]](#ref-3), and MSP is never run against the reliability-driven weighting that 9 of those 39 decoders used [[4]](#ref-4), [[5]](#ref-5). The claim to "outperform other standard methods" (§5) holds only against feature concatenation and a product with exponents fixed at 0.7 and 0.3 for every noise level. The video-corruption tests keep the audio clean, where audio alone scores 100%, so they show that MSP falls back to audio, not that integration helps. What stands is a rule with no noise-fitted mapping that, in the authors' [later] tests, beat a per-noise-level fixed weight on average [[6]](#ref-6).

## Against the field, component by component

### M06 Fusion: stream selection by the maximum state posterior

**Usual approach:** 30 of 39 earlier AVSR decoders (before 2005-03) keep the audio-visual balance fixed at test time, 11 with static weights and 19 with none described; 9 adapt it from an estimated reliability through a mapping tuned on held-out noise, from local stream confidences [[4]](#ref-4) or the entropy of the audio posteriors [[5]](#ref-5) (Appendix). The paper takes, per frame and state, the largest of the audio, video and joint posteriors, with no fitted mapping (§3.3, Eq. 9).

**State of the art:** reliability is now learned inside end-to-end recognisers; with lip occlusion and audio noise at -5 dB on LRS2, DPC-Net reaches 9.1% WER (2026) [[2]](#ref-2). On this line itself, the authors' [later] soft generalisation beat binary MSP at every quantisation from 4 to 10 weight levels [[7]](#ref-7). No matched gap exists.

None of the 39 earlier decoders selects streams by the maximum state posterior (Appendix), but the parts existed. Lucey et al. kept whichever word classifier, audio or video, was more confident per utterance; the max rule "gave no results of interest" [[3]](#ref-3). Heckmann et al. used a geometric weighting whose one parameter spans video-only, joint and audio-only recognition [[8]](#ref-8), set per frame from the smoothed audio-posterior entropy via a mapping fitted on five noise types at 12 SNR levels [[5]](#ref-5). MSP is the hard, unsupervised corner of that family, moved to the state level. Verdict: standard, because the paper never shows that this corner beats the reliability-driven members it sets out to replace (§3).

From Fig. 3, MSP sits at about 68%, 70% and 78% at 0, 5 and 10 dB, below the 83.4% of video alone, missing the paper's own criterion to "perform similarly to the remaining clean stream" (§3.3); the authors concede it does worse with corrupted audio (§4). A likely cause is that noisy audio frames give confident wrong posteriors, which a max rule trusts<!--calc-->. The [later] speaker-independent replication repeats the pattern: MSP beats either stream "at all but the 2 lowest SNR levels" [[7]](#ref-7). At 20 dB, concatenation reads about 96% against about 93% for MSP (Fig. 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced isolated digits, in-house corpus, 10 speakers | Voiced speech of an audio-visual corpus | – | standard |
| M02 Training-only supervision | Digit labels | Word or digit labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMMs, 16 states, 1 mixture, trained on clean data; features standardised on training data | HMMs trained on clean data | – | standard |
| M04 Use-time action | Voiced digits, offline; white noise added to test audio; MPEG-4 compression or blurring of test video, one stream at a time | Voiced speech, offline; audio noise only | – | standard |
| M05 Sensors | Microphone and DV camera; tracked mouth region; 7 lip-contour measurements plus derivatives | Microphone and mouth region of interest | – | standard |
| M06 Processing and decoding | Per-frame, per-state maximum of audio, video and joint posteriors (maximum stream posterior) | No test-time adaptation of the stream balance, among 39 prior (30) | – | standard |
| M07 Lexicon and LM | Eleven-digit isolated-word vocabulary | Closed small vocabulary | – | standard |
| M08 Output | Digit label | Word label | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus prompts of an in-house corpus | Corpus transcripts | – | standard |
| M12 Evaluation | Speaker-dependent, 6 of 10 repetitions for training; accuracy averaged over 10 speakers, in figures only | Held-out data at stated SNRs | – | standard |
| M13 Device and cost | Not stated | – | – | not applicable |

## Where the claims outrun the evidence

- **"Outperform other standard methods" (§5).** The product exponents 0.7 and 0.3 come from other systems and stay fixed at every SNR (§3.2); the fair static comparator is a weight tuned to each noise condition, as Heckmann et al. also ran [[5]](#ref-5). Against such an Oracle, MSP later won only on average [[6]](#ref-6). The reliability-driven schemes it cites (§1, references 3, 4, 7-9) are not run.
- **Video corruption with clean audio (Figs. 5, 6).** Audio alone scores 100% throughout; at 4 kbps MSP is about 100% against about 43% for concatenation and 34% for the fixed product (Fig. 5). This shows the fixed baselines over-trust broken video, not that MSP integrates. Both streams corrupted at once, as in [[5]](#ref-5), appears only in 2007 [[7]](#ref-7).
- **Evidence base.** 440 test tokens in all, results only as curves, no significance test (§4)<!--calc-->. The authors flag the small speaker-dependent set (§6) and a lip-model failure on one dark-skinned speaker, video-only 50% (§4).
- **Credit.** That most earlier systems corrupt only the audio (§1) is accurate: 2 of 39 earlier decoders degrade video (Appendix).

## What the field needs next

- M06: run MSP beside an entropy-driven mapping [[5]](#ref-5) and a per-SNR weight on non-stationary noise, the case the frame-level argument (§1) is made for.
- M04 and M12: corrupt both streams at once and report numbers with test-token counts and a significance test.

## Questions for the authors

- What are the accuracies behind Figs. 3, 5 and 6, per speaker, and how often does MSP select each posterior at each SNR?
- Why were the product exponents not set per noise level?
- How does MSP score at 0 dB for the speaker whose lip model failed?

## Appendix: literature search

- Dating: target first public 2005-09 (Interspeech 2005, Lisbon); prior before 2005-03, [concurrent] 2005-03 to 2006-03. ISCA papers dated September of their year.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: the AVSR decoders of the population built for the 2013 journal version of this method [[6]](#ref-6) (versions merged by title, widened by a title scan of the whole collection for audio-visual recognition papers; corpora, perception studies, voice activity detectors and visual-only recognisers excluded), re-dated against 2005-09, target excluded; each decoder labelled on reading as (a) test-time weights from an estimated reliability measure, (b) test-time selection or weighting by maximising the state posterior, (c) static weights fixed at test time, or (d) no stream weighting described in the main text, and separately for whether its experiments degrade the video stream. Related-work mentions do not count. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies by keyword matches; population 44 unique decoders (39 prior, 5 [concurrent]). Design labels, 39 prior: (a) 9, among them [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5); (b) 0; (c) 11, among them [[3]](#ref-3) and [[9]](#ref-9); (d) 19. Usual design, no test-time adaptation: 30 of 39. Video degraded in experiments: 2 of 39, [[9]](#ref-9) and [[5]](#ref-5). [concurrent]: 5, none with posterior maximisation or video degradation. Absence check: keyword matches for max rules, maximum posteriors, stream selection and switching over the main text of the 44 decoders; the only stream-integration hit is the utterance-level max rule of [[3]](#ref-3). Cited by the target without source text in the collection, excluded from the count: its references 2-9 (Potamianos et al. 2001, Meier et al. 1996, Heckmann et al. 2002, Zhang et al. 2002, Luettin et al. 2001, Gravier et al. 2002, Garg et al. 2003, Heckmann et al. 2001). Known-item recall: 2 of 2 decoders before 2005-03 cited by the 2013 journal version and present in the collection are in the population (1.0). Read at the matching passage: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition.bib](a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition.bib).

1. <a id="ref-1"></a>Seymour, R., Ming, J., Stewart, D. “A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition.” *Interspeech*, 2005, 1229-1232. doi:[10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375). Target; Interspeech 2005, Lisbon. [wiki: isca-seymour05_postfusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour05_postfusion/article.md)
2. <a id="ref-2"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Later; DPC-Net, LRS2 joint corruption in Table VI. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md)
3. <a id="ref-3"></a>Lucey, S., Sridharan, S., Chandran, V. “An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition.” *Eurospeech*, 2001, 1185-1188. doi:[10.21437/Eurospeech.2001-309](https://doi.org/10.21437/Eurospeech.2001-309). Prior; AVLetters, utterance-level max rule in Fig. 3. [wiki: isca-lucey01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey01_eurospeech/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
6. <a id="ref-6"></a>Stewart, D., Seymour, R., Pass, A., Ming, J. “Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions.” *IEEE Transactions on Cybernetics*, 2014, 44(2), 175-184. doi:[10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954). Later; same group; journal version of the 2007 method, MSP as comparator. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions) [wiki: doi-10.1109-tcyb.2013.2250954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcyb.2013.2250954/article.md)
7. <a id="ref-7"></a>Seymour, R., Stewart, D., Ming, J. “Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Later; same group; speaker-independent replication on XM2VTS. [later] [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md) [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md)
8. <a id="ref-8"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-Based Video Features for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; real office and automobile video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
