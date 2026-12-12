# A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition

Rowan Seymour, Ji Ming, Darryl Stewart. Interspeech 2005, Lisbon, pp. 1229-1232. [doi:10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced isolated digits, in-house corpus, 10 speakers | Voiced speech of an audio-visual corpus |  | ● Standard |
| M02 Teacher signal | Digit labels | Word or digit labels |  | ● Standard |
| M03 Train / calibrate | Speaker-dependent HMMs, 16 states, 1 mixture, trained on clean data; features standardised on training data | HMMs trained on clean data |  | ● Standard |
| M04 Use-time act | Voiced digits, offline; white noise added to test audio; MPEG-4 compression or blurring of test video, one stream at a time | Voiced speech, offline; audio noise only |  | ● Standard |
| M05 Sensing | Microphone and DV camera; tracked mouth region; 7 lip-contour measurements plus derivatives | Microphone and mouth region of interest |  | ● Standard |
| M06 Decoding | Per-frame, per-state maximum of audio, video and joint posteriors (maximum stream posterior) | No test-time adaptation of the stream balance, among 39 prior | 30 of 39 | ● Standard (Per-frame minimum-entropy selection among single and combined streams was common in multi-stream audio ASR by 2003; compared only with fixed weights.) |
| M07 Runtime aids | Eleven-digit isolated-word vocabulary | Closed small vocabulary |  | ● Standard |
| M08 Output | Digit label | Word label |  | ● Standard |
| M09 Confirmation | None (offline) | – |  | – Not applicable |
| M10 Correction | None (offline) | – |  | – Not applicable |
| M11 Eval reference | Corpus prompts of an in-house corpus | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Speaker-dependent, 6 of 10 repetitions for training; accuracy averaged over 10 speakers, in figures only | Held-out data at stated SNRs |  | ● Standard (Results only as curves; video corruption tested only with clean audio.) |
| M13 Hardware & limits | Not stated | – |  | – Not applicable |

</details>

## Verdict

The headline has no shared measure, as this ten-speaker, speaker-dependent digit corpus is used only here: read from Fig. 3, at 0 dB white noise the maximum stream posterior (MSP) reaches about 68% accuracy against about 39% for feature concatenation and the fixed-weight product, but stays below the 83.4% of clean video alone [[1]](#ref-1); the nearest later results are the authors' speaker-independent XM2VTS digit tests, where MSP beats either stream except at the 2 lowest SNR levels [[2]](#ref-2), [[3]](#ref-3). The one changed component, taking per frame the largest state posterior among the audio, video and joint streams (M06), is standard by design: none of 39 earlier audio-visual decoders selects streams this way (Appendix), but per-frame selection of one expert among single streams and their combinations, by the minimum posterior entropy, was already the common rule in multi-stream audio ASR [[4]](#ref-4). Its claim to "outperform other standard methods" (§5) holds only against concatenation and a product with exponents fixed at 0.7 and 0.3. The video-corruption tests keep the audio clean, where audio alone scores 100%, so they show that MSP falls back to audio, not that integration helps. MSP is never run against the reliability-driven weighting that 9 of the 39 earlier decoders used [[5]](#ref-5), [[6]](#ref-6); what stands is a rule with no noise-fitted mapping that, in the authors' [later] tests, beat a per-noise-level fixed weight on average [[3]](#ref-3).

## Against the field, component by component

### M06 Fusion: stream selection by the maximum state posterior

**Usual approach:** 30 of 39 earlier AVSR decoders (before 2005-03) keep the audio-visual balance fixed at test time, 11 with static weights and 19 with none described; of the 20 that weight streams at all, 9 adapt it<!--calc--> from an estimated reliability from stream confidences [[5]](#ref-5) or audio-posterior entropy [[6]](#ref-6) (Appendix). The target itself cites five more adaptive schemes that are excluded from the count (§1). The paper takes, per frame and state, the largest of the audio, video and joint posteriors, with no fitted mapping (§3.3, Eq. 9).

**State of the art:** reliability is now learned inside end-to-end sentence recognisers; with audio noise at -5 dB and clean video, the [later] preprint DPC-Net reaches 9.0% WER on LRS2 and 7.8% on LRS3 (2026) [[7]](#ref-7). No matched gap exists.

Among audio-visual decoders, none of the 39 earlier ones selects streams by the maximum state posterior (Appendix), but the design existed. Misra et al. built an expert for every stream and every combination of streams and, "for every frame", decoded with the one of minimum entropy, which they call the rule "most commonly used" [[4]](#ref-4); MSP is that structure with audio, video and joint experts and a maximum state posterior in place of minimum entropy. In audio-visual work, an utterance-level max rule "gave no results of interest" [[8]](#ref-8), and a geometric weighting spanning video-only, joint and audio-only recognition [[9]](#ref-9) was set per frame from audio-posterior entropy [[6]](#ref-6). Co-author Ming's union model already combined streams without knowing which was corrupted [[10]](#ref-10), [[2]](#ref-2). Verdict: standard, because per-frame confidence-based selection among single and joint streams predates the paper; the missing adaptive comparator is a separate weakness (below).

From Fig. 3, MSP sits at about 68%, 70% and 78% at 0, 5 and 10 dB, below the 83.4% of video alone, missing the paper's own criterion to "perform similarly to the remaining clean stream" (§3.3); the authors suggest a difference between audio and video features or a ceiling set by the clean stream (§4). The second does not fit, since MSP stays below that stream; our inference is that noisy audio frames give confident wrong posteriors, which a max rule trusts.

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

- **"Outperform other standard methods" (§5).** The product exponents 0.7 and 0.3 come from other systems and stay fixed at every SNR (§3.2); the fair static comparator is a weight tuned to each noise condition, as Heckmann et al. also ran [[6]](#ref-6). Against such an Oracle, MSP later won only on average [[3]](#ref-3). The reliability-driven schemes it cites (§1, references 3, 4, 7-9) are not run.
- **Video corruption with clean audio (Figs. 5, 6).** Audio alone scores 100% throughout; at 4 kbps MSP is about 100% against about 43% for concatenation and 34% for the fixed product (Fig. 5). Both streams corrupted at once, as in [[6]](#ref-6), appears only in 2007 [[2]](#ref-2).
- **Evidence base.** 440 test tokens in all, results only as curves, no significance test (§4)<!--calc-->. The authors defer speaker-independent tests on a larger dataset to future work (§6) and report a lip-model failure on one dark-skinned speaker, video-only 50% (§4).

## What the field needs next

- M06: run MSP beside an entropy-driven mapping [[6]](#ref-6) and a per-SNR weight on non-stationary noise, the case the frame-level argument (§1) is made for.
- M04 and M12: corrupt both streams at once and report numbers with test-token counts and a significance test.

## Questions for the authors

- What are the accuracies behind Figs. 3, 5 and 6, per speaker, and how often does MSP select each posterior at each SNR?
- How does MSP score at 0 dB for the speaker whose lip model failed?

## Appendix: literature search

- Dating: target first public 2005-09 (Interspeech 2005, Lisbon); prior before 2005-03, [concurrent] 2005-03 to 2006-03. ISCA papers dated September of their year.
- M06, avsr-stream-fusion-and-weighting (topic table, appended). Inclusion rule: the AVSR decoders of the population built for the 2013 journal version of this method [[3]](#ref-3) (versions merged by title, widened by a title scan of the whole collection for audio-visual recognition papers; corpora, perception studies, voice activity detectors and visual-only recognisers excluded), re-dated against 2005-09, target excluded; each decoder labelled on reading as (a) test-time weights from an estimated reliability measure, (b) test-time selection or weighting by maximising the state posterior, (c) static weights fixed at test time, or (d) no stream weighting described in the main text, and separately for whether its experiments degrade the video stream. Related-work mentions do not count. Counts: 7,345 unique studies slot-filled for M06; topic table 349 unique AVSR studies by keyword matches; population 44 unique decoders (39 prior, 5 [concurrent]). Design labels, 39 prior: (a) 9, among them [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6); (b) 0; (c) 11, among them [[8]](#ref-8) and [[11]](#ref-11); (d) 19. Usual design, no test-time adaptation: 30 of 39. Video degraded in experiments: 2 of 39, [[11]](#ref-11) and [[6]](#ref-6). [concurrent]: 5, none with posterior maximisation or video degradation. Absence check: keyword matches for max rules, maximum posteriors, stream selection and switching over the main text of the 44 decoders; the only stream-integration hit is the utterance-level max rule of [[8]](#ref-8). Outside the audio-visual population, per-frame selection among single and combined streams by minimum entropy in multi-stream audio ASR [[4]](#ref-4) is the deciding prior for the design verdict; the co-author's union model [[10]](#ref-10) is a same-group prior. Cited by the target without source text in the collection, excluded from the count: its references 2-9 (Potamianos et al. 2001, Meier et al. 1996, Heckmann et al. 2002, Zhang et al. 2002, Luettin et al. 2001, Gravier et al. 2002, Garg et al. 2003, Heckmann et al. 2001). Known-item recall: 2 of 2 decoders before 2005-03 cited by the 2013 journal version and present in the collection are in the population (1.0). Read at the matching passage: [[4]](#ref-4), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Seymour, R., Ming, J., Stewart, D. “A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition.” *Interspeech*, 2005, 1229-1232. doi:[10.21437/Interspeech.2005-375](https://doi.org/10.21437/Interspeech.2005-375). Target; Interspeech 2005, Lisbon. [wiki: isca-seymour05_postfusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour05_postfusion/article.md)
2. <a id="ref-2"></a>Seymour, R., Stewart, D., Ming, J. “Audio-visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Later; same group; speaker-independent replication on XM2VTS. [later] [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md) [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md)
3. <a id="ref-3"></a>Stewart, D., Seymour, R., Pass, A., Ming, J. “Robust Audio-Visual Speech Recognition Under Noisy Audio-Video Conditions.” *IEEE Transactions on Cybernetics*, 2014, 44(2), 175-184. doi:[10.1109/TCYB.2013.2250954](https://doi.org/10.1109/TCYB.2013.2250954). Later; same group; journal version of the 2007 method, MSP as comparator. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-audio-visual-speech-recognition-under-noisy-audio-video-conditions) [wiki: doi-10.1109-tcyb.2013.2250954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcyb.2013.2250954/article.md)
4. <a id="ref-4"></a>Misra, H., Bourlard, H., Tyagi, V. “New Entropy Based Combination Rules in HMM/ANN Multi-Stream ASR.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP)*, 2003, II-741-744. doi:[10.1109/ICASSP.2003.1202473](https://doi.org/10.1109/ICASSP.2003.1202473). Prior; audio-only multi-stream ASR; per-frame minimum-entropy expert selection (Sec. 3.3).
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
7. <a id="ref-7"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Later; DPC-Net, LRS2 joint corruption in Table VI. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md)
8. <a id="ref-8"></a>Lucey, S., Sridharan, S., Chandran, V. “An Investigation of HMM Classifier Combination Strategies for Improved Audio-Visual Speech Recognition.” *Eurospeech*, 2001, 1185-1188. doi:[10.21437/Eurospeech.2001-309](https://doi.org/10.21437/Eurospeech.2001-309). Prior; AVLetters, utterance-level max rule in Fig. 3. [wiki: isca-lucey01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey01_eurospeech/article.md)
9. <a id="ref-9"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-Based Video Features for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
10. <a id="ref-10"></a>Ming, J., Jancovic, P., Smith, F. J. “Robust Speech Recognition Using Probabilistic Union Models.” *IEEE Transactions on Speech and Audio Processing*, 2002, 10(6), 403-414. doi:[10.1109/TSA.2002.803439](https://doi.org/10.1109/TSA.2002.803439). Prior; same group (co-author Ming).
11. <a id="ref-11"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; real office and automobile video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.
- [Problems associated with current area-based visual speech feature extraction techniques](../problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques/) (2005). No earlier result on its CUAVE split; 42.74% error on seen speakers trails later unseen-speaker work (17%). Mean removal and the front-end diagnosis came earlier; 'speaker independent' is a mislabel.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Lip Localization and Viseme Classification for Visual Speech Recognition](../lip-localization-and-viseme-classification-for-visual-speech-recognition-alife/) (2007). No shared measure: 72.73% on three French lip-read syllables from 33 test tokens. The dark-mouth feature credited for the result had a 2001 precedent and is never tested by removal.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
