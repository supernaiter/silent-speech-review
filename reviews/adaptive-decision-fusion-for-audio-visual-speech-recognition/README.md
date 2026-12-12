# Adaptive Decision Fusion for Audio-Visual Speech Recognition

Jong-Seok Lee, Cheol Hoon Park. In: Speech Recognition, Technologies and Applications (F. Mihelič, J. Žibert, eds.), I-Tech, Vienna, 2008, pp. 275-296. [doi:10.5772/6364](https://doi.org/10.5772/6364)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced isolated words read aloud, each three times | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Word or unit labels |  | ● Standard (–) |
| M03 Train / calibrate | Neural network (5 hidden neurons) maps acoustic and visual reliabilities to one weight per utterance; interval targets; trained on white noise only | Weights set automatically or trained | 23 of 40 | ● Standard (23 of 40 earlier systems stating a rule set weights automatically; fitted maps across noise conditions existed (Heckmann et al. 2001 and 2003, Makkook 2007); the estimator is from the authors' concurrent journal paper, which appeared first.) |
| M04 Use-time act | Voiced speech, audio and mouth video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone (16 kHz) and 720x480 mouth-region video at 30 Hz; NOISEX-92 noise added | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | MFCC and PCA lip-pixel features; whole-word HMMs per stream; weighted sum of log-likelihoods | HMM recognizers with stream integration |  | ● Standard (Decision rule taken from earlier work (Sec. 3.1).) |
| M07 Runtime aids | Closed sets of 11 digits or 16 city names; no language model | Closed vocabulary |  | ● Standard (–) |
| M08 Output | One isolated word per utterance | Word class |  | ● Standard (–) |
| M09 Confirmation | None (offline study) | None |  | – Not applicable (–) |
| M10 Correction | None (offline study) | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted word labels | Prompt labels |  | ● Standard (–) |
| M12 Evaluation | Speaker-independent jackknife (42 train, 14 test speakers, 4 folds); 4 noises; error rates against audio-only and video-only | Word error rate over noise types and SNRs |  | ● Standard (No audio-visual baseline with another weight rule; per-condition values in figures only.) |
| M13 Hardware & limits | Offline desktop processing | Offline processing |  | ● Standard (–) |

</details>

## Verdict

The chapter's 39.4% (DIGIT) and 60.4% (CITY) average relative error reductions over audio-only on two Korean isolated-word sets [[1]](#ref-1) have no counterpart from another group, but the authors' journal paper, online in July 2008, four months earlier, already presents the neural-network integration in speaker-independent isolated-word tests [[2]](#ref-2) ([concurrent] under the six-month rule), and the chapter re-presents it; as an example of the design today, a reliability-fed fusion network cuts word errors by 51% against a hybrid audio-only baseline on the noisy LRS2 test set, 43% against a stronger end-to-end one [[3]](#ref-3), a task with no shared number. The one changed component, a learned map from two reliability values to the stream weight (M03), is standard: 23 of the 40 earlier recognizers that state a weight rule set it automatically or by training, and three fit a reliability-to-weight map across noise conditions [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (Appendix). What this line of work adds, journal paper and chapter, is interval targets (Eq. 9) and training on white noise only (Sec. 3.3). The strongest overreach is the claim that the network produces appropriate weights: audio-visual results are compared with single streams only (Figs. 12-13), so the gain measures fusion, not the estimator against a fixed or SNR-mapped weight. The preference for decision over feature fusion is not tested, as the authors' own "still arguable" (Sec. 2.3) concedes.

## Against the field, component by component

### M03 Calibration: setting the audio-video weight from stream reliabilities

**Usual approach:** Of 74 earlier audio-visual recognizers, 40 state how the audio and video weights are set: 23 automatically or by training, 9 manually per noise condition, 8 fixed or not at all (Appendix). Automatic rules compute the weight from a confidence such as entropy [[7]](#ref-7) or fit a map on data: sigmoid [[4]](#ref-4) or polynomial [[5]](#ref-5) from entropy over five noises at 12 SNR levels, N-best dispersion over five noises [[6]](#ref-6), an SNR estimate [[8]](#ref-8), both streams' confidences on clean held-out data [[9]](#ref-9), and audio and visual likelihoods to dynamic weights [[10]](#ref-10). The chapter maps one reliability per stream to one weight per utterance with a five-neuron network (Secs. 3.3, 4.5).

**State of the art:** [Later] work moved the idea to dynamic weights: a perceptron from reliability features trained on oracle weights gives a 23.72% average relative error reduction over the best baseline on GRID (2014) [[11]](#ref-11), and a fusion network with reliability inputs (2022) beats oracle dynamic weighting [[3]](#ref-3). Neither shares the chapter's corpus, so the gap has no number; one weight per utterance sits below these frame-level estimators.

The closest fitted maps see every noise they are tested on [[4]](#ref-4), [[6]](#ref-6); the chapter fits on one noise, and the three left out are its best-designed test (Secs. 3.3, 4.5). It stays standard: the estimator is a fitted map of a known kind, the held-out test is an evaluation choice, and both appear first in the journal paper [[2]](#ref-2). The reliability measure is standard too: the chapter finds the maximum-difference measure best of four (Figs. 10-11), while Potamianos and Neti had compared three [[9]](#ref-9) and Heckmann et al. entropy, dispersion and voicing [[4]](#ref-4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced isolated words read aloud, each three times | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels only | Word or unit labels | – | standard |
| M03 Training and adaptation | Neural network (5 hidden neurons) maps acoustic and visual reliabilities to one weight per utterance; interval targets; trained on white noise only | Weights set automatically or trained (23) | – | standard |
| M04 Use-time action | Voiced speech, audio and mouth video | Voiced speech | – | standard |
| M05 Sensors | Microphone (16 kHz) and 720x480 mouth-region video at 30 Hz; NOISEX-92 noise added | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | MFCC and PCA lip-pixel features; whole-word HMMs per stream; weighted sum of log-likelihoods | HMM recognizers with stream integration | – | standard |
| M07 Lexicon and LM | Closed sets of 11 digits or 16 city names; no language model | Closed vocabulary | – | standard |
| M08 Output | One isolated word per utterance | Word class | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompt labels | – | standard |
| M12 Evaluation | Speaker-independent jackknife (42 train, 14 test speakers, 4 folds); 4 noises; error rates against audio-only and video-only | Word error rate over noise types and SNRs | – | standard |
| M13 Device and cost | Offline desktop processing | Offline processing | – | standard |

## Where the claims outrun the evidence

- No audio-visual baseline with another weight rule. The 39.4% and 60.4% reductions are against audio-only (Sec. 4.5); "successfully works for untrained noise conditions" (Sec. 4.5, item 4) rests on fused error staying at or below both single streams (Figs. 12-13) and on weights falling with SNR (Fig. 14), not on a comparison with fixed, per-SNR or SNR-mapped weights.
- Part of the test is not held out in noise: white noise at clean, 20, 10 and 0 dB trains the network (Sec. 3.3) and is also a test noise, so the averages mix seen and unseen conditions.
- Decision fusion is called preferable ("it has been shown", Sec. 1), yet Sec. 2.3 calls the choice "still arguable" and no feature-fusion recognizer is run.
- The ranking of reliability measures (Figs. 10-11) has no spread over the four jackknife folds; the explanation offered, after Lewis and Powers, uses constructed example vectors rather than measured reliabilities (Sec. 4.5).

## What the field needs next

- M03: on unseen noises, compare the learned weight with the per-utterance oracle, the best fixed weight and an SNR-mapped weight; this sizes the estimator rather than fusion.
- M03: keep the held-out-noise design at frame level and on continuous speech, the step [later] work took [[11]](#ref-11).
- M12: report per-condition error tables with the spread over jackknife folds, so that measure rankings can be tested.

## Questions for the authors

- What target is used for training utterances that no weight recognises correctly, and how many are there per noise level?
- Is the weight network retrained in each jackknife fold on training speakers only?
- Are the reliabilities normalised, and with the same constants for unseen noises?
- Which DIGIT and CITY results, if any, are new relative to the journal paper [[2]](#ref-2)?
- Which audio-visual error rates underlie the 39.4% and 60.4% averages?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out); perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and single-modality studies excluded; versions merged by title; every recognizer the target cites and the members of the topic table's earlier dated populations added; target excluded. Dated against 2008-11: prior before 2008-05, [concurrent] 2008-05 to 2009-05, [later] after 2009-05. Each labelled for how the audio and video weights are set (automatically or by training; manually per condition; none or fixed; not stated; unclassified when no description of the rule is available). Counts: 1011 unique studies of all years by keyword matches; 7345 with the processing slot filled; every candidate given an include or exclude decision, those first public after 2009-05 excluded as [later]; recognizers outside the keyword candidates added after a title and modality check of the collection, among them [[8]](#ref-8). Prior population 74, of which 61 classified and 13 unclassified (no source text and no rule described by a citing text or abstract): automatic or trained 23, manually per condition 9, none or fixed 8, not stated 21; 23 of the 40 that state a rule (confirmed, per-study labels). Added from outside the collection: [[10]](#ref-10) (automatic or trained, from its abstract) and the authors' earlier audio-visual recognizer [[12]](#ref-12) (weight rule not given in its abstract; unclassified; no results on these sets in its abstract). [Concurrent] included 6, among them [[2]](#ref-2). Earlier recognizers that fit a reliability-to-weight map across noise conditions, read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); SNR-to-weight map: [[8]](#ref-8); confidence-to-exponent map on clean held-out data: [[9]](#ref-9). Train-on-one-noise, test-on-other-noises designs among the 23 automatic priors: none found among the 12 with source text (keyword check for unseen or untrained noise conditions); 11 have no source text. State of the art read: [[3]](#ref-3), [[11]](#ref-11). Known-item recall of the keyword candidates for the audio-visual recognizers the target cites that are in the collection: 0.75 (3 of 4); the missed one, Dupont and Luettin 2000, was added to the population. Recall reported for the topic's earlier dated populations (to 2001-09): 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition, Technologies and Applications (F. Mihelič and J. Žibert, eds.), I-Tech, Vienna*, 2008, 275–296. doi:[10.5772/6364](https://doi.org/10.5772/6364). Target. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
2. <a id="ref-2"></a>Lee, J., Park, C. H. “Robust Audio-Visual Speech Recognition Based on Late Integration.” *IEEE Transactions on Multimedia*, 2008, 10(5), 767–779. doi:[10.1109/TMM.2008.922789](https://doi.org/10.1109/TMM.2008.922789). Concurrent (online 2008-07-17, four months before the target); same authors; source of the neural-network weight estimator (target Sec. 3.3). [concurrent]
3. <a id="ref-3"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
4. <a id="ref-4"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1023–1026. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec) [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
5. <a id="ref-5"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
6. <a id="ref-6"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior. [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
7. <a id="ref-7"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
8. <a id="ref-8"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
10. <a id="ref-10"></a>Marcheret, E., Libal, V., Potamianos, G. “Dynamic Stream Weight Modeling for Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2007)*, 2007. doi:[10.1109/ICASSP.2007.367227](https://doi.org/10.1109/ICASSP.2007.367227). Prior.
11. <a id="ref-11"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech 2014*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Later; MLP from reliability features to dynamic stream weights. [later] [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
12. <a id="ref-12"></a>Lee, J., Park, C. H. “Temporal filtering of visual speech for audio-visual speech recognition in acoustically and visually challenging environments.” *Proceedings of the 9th International Conference on Multimodal Interfaces (ICMI 2007)*, 2007, 220–227. doi:[10.1145/1322192.1322231](https://doi.org/10.1145/1322192.1322231). Prior; same authors.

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
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)


## More reviews in Lip & face video

- [The challenge of multispeaker lip-reading](../the-challenge-of-multispeaker-lip-reading/) (2008). Evaluation and MLLR adaptation are standard: both were measured before; two conflicting speaker-independent AAM figures (0.21 vs a Table 2 mean of 0.083).
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.
- [Comparison of human and machine-based lip-reading](../comparison-of-human-and-machine-based-lip-reading/) (2009). Machine beat untrained viewers on six silent letters only with shape-only displays (74% vs 43%), on talkers it had trained on; with real video the gap was 3.6 points and not significant.
- [Information Theoretic Feature Extraction for Audio-Visual Speech Recognition](../information-theoretic-feature-extraction-for-audio-visual-speech-recognition/) (2009). Its 92.0% connected-digit accuracy at 10 dB babble noise has no matched comparison; the redundancy-aware selection comes from the authors' 2007 paper, which this article extends.
- [Multistream Articulatory Feature-Based Models for Visual Speech Recognition](../multistream-articulatory-feature-based-models-for-visual-speech-recognition/) (2009). Beats the authors’ own 2005 results on the same data (rank 125.6 vs 149.4; 79% vs 65.8%), via a teeth feature and retrained classifiers; one or two speakers, no tests.
- [Voice activity detection based on fusion of audio and visual information](../voice-activity-detection-based-on-fusion-of-audio-and-visual-information/) (2009). No shared measure: 4.7% clean and 8.0% at 0 dB detection error on its own corpus, but weights were tuned on test results and the fusion ranking shifts with noise and confounds features.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
