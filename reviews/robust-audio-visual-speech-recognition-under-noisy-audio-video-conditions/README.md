# Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions

Darryl Stewart, Rowan Seymour, Adrian Pass, Ji Ming. IEEE Transactions on Cybernetics 44(2):175-184, 2014 (online April 2013). [doi:10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced digits, XM2VTS, 200 training speakers | Voiced speech of a public audio-visual corpus |  | ● Standard |
| M02 Teacher signal | Sentence transcripts; word boundaries by forced alignment | Transcripts or word labels |  | ● Standard |
| M03 Train / calibrate | Speaker-independent HMMs trained on clean data | HMMs trained on clean data |  | ● Standard |
| M04 Use-time act | Voiced digits, offline; noise added to the test data only | Voiced speech, offline |  | ● Standard |
| M05 Sensing | Microphone; mouth region from supplied lip tracking; DCT | Microphone and mouth region of interest |  | ● Standard (The authors do not present the DCT features as optimal (Sec. III-C).) |
| M06 Decoding | Per-frame maximum state posterior over six weightings (MWSP) | No test-time adaptation of the stream balance, among 79 prior | 59 of 79 | ● Standard (Same design as the authors' 2007 conference paper (eight weightings there); at least 18 earlier decoders adapt weights from a reliability estimate.) |
| M07 Runtime aids | Ten-digit isolated-word vocabulary | Closed small vocabulary |  | ● Standard |
| M08 Output | Digit label | Word label |  | ● Standard |
| M09 Confirmation | None (offline) | – |  | – Not applicable |
| M10 Correction | None (offline) | – |  | – Not applicable |
| M11 Eval reference | Corpus transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | 95 held-out speakers; WER in figures only, partly matching the 2007 system | Held-out speakers at stated SNRs |  | ● Standard (Number of weightings and Oracle weight chosen on the test speakers; no significance test; Figs. 9-10 match the 2007 configuration.) |
| M13 Hardware & limits | MWSP about 50% more processing time than the product model | – |  | ● Standard |

</details>

## Verdict

No other group reports this protocol, isolated XM2VTS digits cut at forced-aligned boundaries, so the headline has no shared measure: at 30 dB SNR the best fixed weight gives 1.27% WER against 1.89% for audio alone and MWSP appears only in figures [[1]](#ref-1); the authors' 2007 version had 14.82% video-only WER, which the journal's matched 15.01% (§III-C) does not improve [[2]](#ref-2), and the only other-group result on the same speakers is continuous digits [[3]](#ref-3); the best later result with both streams corrupted, LRS2 with lip occlusion and noise at -5 dB, is 9.1% WER (2026) [[4]](#ref-4). The one changed component, stream weighting by the maximum state posterior (M06), is standard in 2013: it is the 2007 method with six instead of eight weightings, and its hard-selection case dates from 2005 [[5]](#ref-5). The journal adds evidence, not mechanism: an Oracle of fixed weights that MWSP beats "on average" (§III-G), only below about 15 dB as read from Fig. 9, and MPEG-4 video, where MSP edges out MWSP (§III-H). The conclusion of "significantly improved performance compared to another well-known dynamic weighting approach" (§IV) overreaches: that approach is the group's own posterior union model, no significance test is reported, and none of at least 18 earlier reliability-driven schemes (Appendix) is run.

## Against the field, component by component

### M06 Fusion: stream weights chosen by the maximum state posterior

**Usual approach:** 59 of 79 earlier AVSR decoders (before 2012-10) keep the audio-visual balance fixed at test time, 27 with static weights [[3]](#ref-3) and 32 with none described; 18 adapt it from an estimated reliability, usually via a mapping fitted on development noise: stream confidences [[6]](#ref-6), an SNR estimate [[7]](#ref-7) or the entropy of the audio posteriors [[8]](#ref-8) (Appendix). The paper takes, per frame and state, the largest posterior over six audio-video weightings, with no noise-fitted mapping (§II).

**State of the art:** reliability is now learned inside end-to-end recognisers; with lip occlusion and audio noise at -5 dB on LRS2, DPC-Net (2026) reaches 9.1% WER against 11.3% for AV-RelScore [[4]](#ref-4); on LRS3 with occlusion plus visual noise AV-RelScore reaches 9.41% [[9]](#ref-9). Task and data differ, so there is no matched gap.

Within the 79-study population both earlier posterior-maximising designs are by this group, MSP in 2005 [[5]](#ref-5) and MWSP itself in 2007 [[2]](#ref-2) (Appendix), which the journal calls "a preliminary study" (§I); the rule of taking a maximum over stream combinations descends from the group's audio-only posterior union model (target reference 24). The 2007 paper had the same split, noise range, jitter, both-stream corruption and comparator, with eight weightings instead of six (§III-F); the design was distinct then, not in 2013. Verdict: standard.

The new evidence is the Oracle, the best of six fixed weights per noise level on the test speakers (§III-G). The authors read MWSP's win as frame-wise reliability varying even in clean speech, which the spread of chosen weights supports (Fig. 11); but read from the log-scale plot, the win lies between about -5 and 10 dB, and from 15 dB up the Oracle is level or better (Fig. 9). With clean audio and corrupted video, soft weighting gains nothing over MSP (§III-H), as in 2007 [[2]](#ref-2), yet costs about 50% more processing than the product model against 18% for MSP.

Corrupted video is earlier practice too: 8 of 79 earlier decoders degrade it, with JPEG compression and mouth-localisation errors [[8]](#ref-8), real office and car video [[10]](#ref-10) or MPEG-4 compression [[5]](#ref-5) (Appendix); the [later] remark that corruption of both streams "is not well addressed" [[9]](#ref-9) understates this work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced digits, XM2VTS, 200 training speakers | Voiced speech of a public audio-visual corpus | – | standard |
| M02 Training-only supervision | Sentence transcripts; word boundaries by forced alignment | Transcripts or word labels | – | standard |
| M03 Training and adaptation | Speaker-independent HMMs trained on clean data | HMMs trained on clean data | – | standard |
| M04 Use-time action | Voiced digits, offline; noise added to the test data only | Voiced speech, offline | – | standard |
| M05 Sensors | Microphone; mouth region from supplied lip tracking; DCT | Microphone and mouth region of interest | – | standard |
| M06 Processing and decoding | Per-frame maximum state posterior over six weightings (MWSP) | No test-time adaptation of the stream balance, among 79 prior (59) | – | standard |
| M07 Lexicon and LM | Ten-digit isolated-word vocabulary | Closed small vocabulary | – | standard |
| M08 Output | Digit label | Word label | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | 95 held-out speakers; WER in figures only, partly matching the 2007 system | Held-out speakers at stated SNRs | – | standard |
| M13 Device and cost | MWSP about 50% more processing time than the product model | – | – | standard |

## Where the claims outrun the evidence

- **"Significantly improved" (§IV).** Besides MSP, the dynamic method run is the group's own posterior union model, chosen because it shares MWSP's assumptions (§II-A) [[2]](#ref-2); Figs. 9-14 carry no significance test, and the reliability-driven methods cited in §I are not run.
- **Selection on the test speakers.** The number of weightings was chosen from WER on the 95 test speakers (§III-F, Fig. 8), and so was the Oracle weight (§III-G); Dean et al. tune on a separate session of the same speakers [[3]](#ref-3).
- **Word boundaries.** Digits are cut by forced alignment before noise is added (§III-A, §III-B), so "no prior knowledge" holds for the weights only.
- **Figures of the 2007 system.** Fig. 10 matches Fig. 3 of the eight-weighting 2007 paper point for point, including a -30 dB point outside the tested range (§III-B) [[2]](#ref-2), and in Fig. 9 the video-only line sits near 15%, not 12.11% (§III-C); read from the figures, the results may predate the six-weighting system (§III-F).

## What the field needs next

- M06: run MWSP beside an entropy- or SNR-driven mapping [[8]](#ref-8), [[7]](#ref-7) on noise types unseen when the mapping was fitted.
- M12: report the Oracle, MSP and MWSP margins as numbers with a significance test, with the number of weightings fixed on a development split.

## Questions for the authors

- What are the WERs behind Figs. 9 and 12-14 for MWSP, MSP and the Oracle, and how many of the 15,200 test tokens separate them<!--calc-->?
- Was the forced alignment run on clean audio, and how does MWSP behave with word boundaries detected in noise?
- Which configuration (number of weightings, visual normalisation) produced Figs. 9-14?

## Appendix: literature search

- Dating: target first public 2013-04 (online 8 April 2013; print February 2014); prior before 2012-10, [concurrent] 2012-10 to 2013-10.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: AVSR decoders of the filtered lip-reading decoder population of the turbo-decoding review, re-dated against 2013-04, widened by a title scan of the whole collection for pre-2013 audio-visual recognition papers (10 decoders added; corpora, perception studies, voice activity detectors and visual-only recognisers excluded), versions merged by title, target excluded; each prior decoder labelled on reading the passages that name stream weights, exponents, reliability, confidence or fusion as (a) test-time weights from an estimated reliability measure, uncertainty or mask, (b) test-time weights by maximising the state posterior, (c) static weights (global, per condition, per class or trained, fixed at test time), or (d) no stream weighting described in the main text; separately labelled for whether experiments degrade the video stream (synthetic distortions or real tracking failures). Related-work mentions do not count; weights looked up from a known SNR count as (a). Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies by keyword matches; population 81 unique AVSR decoders (79 prior, 2 [concurrent], not classified). Design labels, 79 prior: (a) 18, among them [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); (b) 2, both by the target group, [[5]](#ref-5) and [[2]](#ref-2); (c) 27, among them [[3]](#ref-3) and [[10]](#ref-10); (d) 32. Usual design, no test-time adaptation: 59 of 79. Video degraded in experiments: 8 of 79; [[3]](#ref-3) tried JPEG degradation without reporting it and is not counted. Known-item recall: 5 of 5 AVSR decoders cited by the target and present in the collection are in the population (1.0). Cited by the target without source text in the collection, not counted: Adjoudani and Benoit 1996 (target reference 2), Potamianos et al. 2001 (4), Luettin et al. 2001 (6), Huang and Visweswariah 2009 (8), Rajavel and Sathidevi 2010 (9), Estellers et al. 2012 (10), Dupont and Luettin 2000 (12), Nefian et al. 2002 (13), Heckmann et al. 2002 (14), Heckmann et al. 2001 (15), Terry et al. 2008 (16, video-reliability weights), Zhang et al. 2002 (17), Gravier et al. 2002 (19), Garg et al. 2003 (20). Read at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[10]](#ref-10), [[9]](#ref-9), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Stewart, D., Seymour, R., Pass, A., Ming, J. “Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions.” *IEEE Transactions on Cybernetics*, 2014, 44(2), 175-184. doi:[10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954). Target; published online 8 April 2013, print issue February 2014. [wiki: doi-10.1109-tcyb.2013.2250954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcyb.2013.2250954/article.md)
2. <a id="ref-2"></a>Seymour, R., Stewart, D., Ming, J. “Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Prior; same group; cited by the target as [21] (preliminary study). [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md) [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md)
3. <a id="ref-3"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.html> Prior; XM2VTS digits, speaker-independent. [wiki: isca-dean07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07_avsp/article.md)
4. <a id="ref-4"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Later; DPC-Net, LRS2 joint corruption in Table VI. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md)
5. <a id="ref-5"></a>Seymour, R., Ming, J., Stewart, D. “A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition.” *Interspeech*, 2005, 1229-1232. doi:[10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375). Prior; same group; cited by the target as [23]. [wiki: isca-seymour05_postfusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour05_postfusion/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
7. <a id="ref-7"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
8. <a id="ref-8"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
9. <a id="ref-9"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Later; LRS2 and LRS3 results in Table 1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md)
10. <a id="ref-10"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; real office and automobile video. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.
- [Resolution limits on visual speech recognition](../resolution-limits-on-visual-speech-recognition/) (2014). Resolution sweep is standard: block sizes compared before, resilience replicated, but tracking stays at full resolution and Table 4 barely backs the 4-pixel threshold for T2.
- [Which Phoneme-to-Viseme Maps Best Improve Visual-Only Computer Lip-Reading?](../which-phoneme-to-viseme-maps-best-improve-visual-only-computer-lip-reading/) (2014). Below whole-word lip-reading on the same alphabet data (about 42% vs 83-92%); its per-talker visemes help only 2 of 4 talkers, and its 'Lee is best' ranking conflicts with its own table.
- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
