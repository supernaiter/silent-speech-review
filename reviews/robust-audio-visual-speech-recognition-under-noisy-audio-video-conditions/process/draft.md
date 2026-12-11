# Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions

Darryl Stewart, Rowan Seymour, Adrian Pass, Ji Ming. IEEE Transactions on Cybernetics 44(2):175-184, 2014 (online April 2013). [doi:10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954)

## Verdict

No other group reports this protocol, speaker-independent isolated XM2VTS digits cut at forced-aligned boundaries, so the headline has no shared measure: at 30 dB SNR the best fixed weight gives 1.27% WER against 1.89% for audio alone, MWSP appears only in figures, and the one earlier result on the same split is the authors' 2007 conference version, with 14.82% video-only WER where the journal has 12.11% [[1]](#ref-1), [[2]](#ref-2); no later work reports the protocol, and the nearest later test with both streams corrupted, LRS3 with lip occlusion and noise at -5 dB, stands at 9.41% WER [[3]](#ref-3). The one changed component, stream weighting by the maximum state posterior (M06), is standard in 2013: it is the 2007 method with six instead of eight weightings, and its hard-selection case dates from 2005 [[4]](#ref-4). The journal adds evidence, not mechanism: an Oracle of fixed weights that MWSP beats "on average" under audio noise (§III-G), and MPEG-4 video, where MSP edges out MWSP at the highest compression (§III-H). The conclusion of "significantly improved performance compared to another well-known dynamic weighting approach" (§IV) overreaches: that approach is the group's own posterior union model, no significance test is reported, and none of the 15 earlier reliability-driven schemes (Appendix) is run.

## Against the field, component by component

### M06 Fusion: stream weights chosen by the maximum state posterior

**Usual approach:** 52 of 69 earlier AVSR decoders (before 2012-10) keep the audio-visual balance fixed at test time, 25 with static weights set globally, per noise condition or per class [[5]](#ref-5) and 27 with no stream weighting described; 15 adapt it from an estimated reliability, usually via a mapping fitted on development noise: stream confidences [[6]](#ref-6), an SNR estimate [[7]](#ref-7) or the entropy of the audio posteriors [[8]](#ref-8) (Appendix). The paper takes, per frame and state, the largest posterior over six audio-video weightings, with no noise-fitted mapping (§II).

**State of the art:** reliability is now learned inside end-to-end recognisers; with lip occlusion and audio noise on LRS3, AV-RelScore (2023) goes from 2.95% WER clean to 9.41% at -5 dB [[3]](#ref-3). Task, vocabulary and data differ, so there is no matched gap.

Posterior maximisation is the rarest adaptive design: both earlier instances are by this group, MSP in 2005 [[4]](#ref-4) and MWSP itself in 2007 [[2]](#ref-2) (Appendix), which the journal calls "a preliminary study" (§I). The 2007 paper had the same speaker split, noise range, jitter, both-stream corruption and comparator, with eight weightings instead of six (§III-F). It was distinct in 2007, since the reliability-driven priors need a noise mapping trained beforehand; against the 2007 paper it is unchanged. Verdict: standard.

The new evidence is the Oracle, the best of six fixed weights per noise level on the test speakers (§III-G). The authors read MWSP's win as frame-wise reliability varying even in clean speech, which the spread of chosen weights supports (Fig. 11); it is the paper's strongest result, shown only as a log-scale plot (Fig. 9). With clean audio and corrupted video, soft weighting gains nothing over MSP (§III-H), as in 2007 [[2]](#ref-2); it helps slightly only when the audio is also noisy (Fig. 14), while MWSP costs about 50% more processing than the product model against 18% for MSP.

Corrupted video is earlier practice too: 6 of 69 earlier decoders degrade it, with JPEG compression and mouth-localisation errors [[8]](#ref-8) or MPEG-4 compression [[4]](#ref-4) (Appendix); the [later] statement that corruption of both streams "is not well addressed" [[3]](#ref-3) overlooks this work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced digits, XM2VTS, 200 training speakers | Voiced speech of a public audio-visual corpus | – | standard |
| M02 Training-only supervision | Sentence transcripts; word boundaries by forced alignment | Transcripts or word labels | – | standard |
| M03 Training and adaptation | Speaker-independent HMMs trained on clean data | HMMs trained on clean data | – | standard |
| M04 Use-time action | Voiced digits, offline; noise added to the test data only | Voiced speech, offline | – | standard |
| M05 Sensors | Microphone; mouth region from supplied lip tracking; DCT | Microphone and mouth region of interest | – | standard |
| M06 Processing and decoding | Per-frame maximum state posterior over six weightings (MWSP) | No test-time adaptation of the stream balance, among 69 prior (52) | – | standard |
| M07 Lexicon and LM | Ten-digit isolated-word vocabulary | Closed small vocabulary | – | standard |
| M08 Output | Digit label | Word label | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | 95 held-out speakers; WER in figures only | Held-out speakers at stated SNRs | – | standard |
| M13 Device and cost | MWSP about 50% more processing time than the product model | – | – | standard |

## Where the claims outrun the evidence

- **"Significantly improved" (§IV).** Besides MSP, the dynamic method run is the posterior union model, chosen because it shares MWSP's assumptions (§II-A) and brought to audio-visual integration by the same group [[2]](#ref-2); Figs. 9-14 carry no significance test. The reliability-driven methods cited in §I are not run, so the contrast with them (§IV) is one of assumptions, not results.
- **Selection on the test speakers.** The number of weightings was chosen from WER on the 95 test speakers (§III-F, Fig. 8), and so was the Oracle weight (§III-G); there is no development split.
- **Word boundaries.** Digits are cut by forced alignment before noise is added (§III-A, §III-B), so the test skips endpoint detection and "no prior knowledge" holds for the weights only.
- **Fig. 10** plots average weights at -30 dB, outside the tested range of -20 to 30 dB (§III-B).

## What the field needs next

- M06: run MWSP beside an entropy- or SNR-driven mapping [[8]](#ref-8), [[7]](#ref-7) on noise types unseen when the mapping was fitted.
- M12: report the Oracle, MSP and MWSP margins as numbers with a significance test, with the number of weightings fixed on a development split.
- M06: compare posterior-maximising selection on a neural recogniser with learned reliability scores where both streams are corrupted [[3]](#ref-3).

## Questions for the authors

- What are the WERs behind Figs. 9 and 12-14 for MWSP, MSP and the Oracle, and how many of the 15,200 test tokens separate them<!--calc-->?
- Was the forced alignment run on clean audio, and how does MWSP behave with word boundaries detected in noise?
- Which condition does the -30 dB point in Fig. 10 represent?

## Appendix: literature search

- Dating: target first public 2013-04 (online 8 April 2013; print February 2014); prior before 2012-10, [concurrent] 2012-10 to 2013-10.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR decoders of the filtered lip-reading decoder population of the turbo-decoding review, re-dated against 2013-04, versions merged by title, one visual-only recogniser excluded, target excluded; each prior decoder labelled on reading the passages that name stream weights, exponents, reliability, confidence or fusion as (a) test-time weights from an estimated reliability measure, uncertainty or mask, (b) test-time weights by maximising the state posterior, (c) static weights (global, per condition, per class or trained, fixed at test time), or (d) no stream weighting described in the main text; separately labelled for whether experiments degrade the video stream. Related-work mentions do not count; weights looked up from a known SNR count as (a). Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies by pattern match; population 71 unique AVSR decoders (69 prior, 2 [concurrent], not classified). Design labels, 69 prior: (a) 15, among them [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); (b) 2, both by the target group, [[4]](#ref-4) and [[2]](#ref-2); (c) 25, among them [[5]](#ref-5); (d) 27. Usual design, no test-time adaptation: 52 of 69. Video degraded in experiments: 6 of 69. Known-item recall: 5 of 5 AVSR decoders cited by the target and present in the collection are in the population (1.0). Cited by the target without source text in the collection, not counted: Estellers et al. 2012 (target reference 10), Heckmann et al. 2002 (reference 14), Gravier et al. 2002 (reference 19), Garg et al. 2003 (reference 20). Read at the matching passage: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions.bib](robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions.bib).

1. <a id="ref-1"></a>Stewart, D., Seymour, R., Pass, A., Ming, J. “Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions.” *IEEE Transactions on Cybernetics*, 2014, 44(2), 175-184. doi:[10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954). Target; published online 8 April 2013, print issue February 2014. [wiki: doi-10.1109-tcyb.2013.2250954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcyb.2013.2250954/article.md)
2. <a id="ref-2"></a>Seymour, R., Stewart, D., Ming, J. “Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Prior; same group; cited by the target as [21] (preliminary study). [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md) [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md)
3. <a id="ref-3"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Later; LRS2 and LRS3 results in Table 1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md)
4. <a id="ref-4"></a>Seymour, R., Ming, J., Stewart, D. “A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition.” *Interspeech*, 2005, 1229-1232. doi:[10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375). Prior; same group; cited by the target as [23]. [wiki: isca-seymour05_postfusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour05_postfusion/article.md)
5. <a id="ref-5"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.html> Prior; XM2VTS digits, speaker-independent. [wiki: isca-dean07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07_avsp/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
7. <a id="ref-7"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
8. <a id="ref-8"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
