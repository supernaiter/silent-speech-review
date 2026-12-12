# Adaptive Decision Fusion for Audio-Visual Speech Recognition

Jong-Seok Lee, Cheol Hoon Park. In: Speech Recognition, Technologies and Applications (F. Mihelič, J. Žibert, eds.), I-Tech, Vienna, 2008, pp. 275-296. [doi:10.5772/6364](https://doi.org/10.5772/6364)

## Verdict

No earlier result shares the headline measure: the 39.4% (DIGIT) and 60.4% (CITY) average relative error reductions over audio-only on two Korean isolated-word sets [[1]](#ref-1) have no earlier counterpart, the weight estimator is taken from the authors' [concurrent] journal paper [[2]](#ref-2), and today a reliability-fed fusion network reports 51% over audio-only on LRS2 and LRS3 [[3]](#ref-3), a different task with no shared number. The one changed component, a learned map from two reliability values to the stream weight (M03), is standard: 22 of the 39 earlier recognizers that state a weight rule set the weight automatically or by training, and four already fit such a mapping on data from several noise conditions [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (Appendix). What the chapter adds is interval targets for the regressor (Eq. 9) and a held-out-noise test: the network sees white noise only (Sec. 3.3). The strongest overreach is the claim that the network produces appropriate weights: audio-visual results are compared with single streams only (Figs. 12-13), so the gain measures fusion, not the estimator against a fixed or SNR-mapped weight. The preference for decision over feature fusion is not tested, as the authors' own "still arguable" (Sec. 2.3) concedes.

## Against the field, component by component

### M03 Calibration: setting the audio-video weight from stream reliabilities

**Usual approach:** Of 72 earlier audio-visual recognizers, 39 state how the audio and video weights are set: 22 automatically or by training, 9 manually per noise condition, 8 fixed or not at all (Appendix). Automatic rules compute the weight directly from a confidence such as entropy [[8]](#ref-8) or fit a mapping on data: exponents as piecewise-constant functions of both streams' confidences [[4]](#ref-4), a polynomial from entropy fitted over 60 noise scenarios [[5]](#ref-5), a neural SNR estimate mapped to the weight [[6]](#ref-6), N-best dispersion mapped to weights by maximising conditional likelihood [[7]](#ref-7). The chapter maps one reliability per stream to one weight per utterance with a five-neuron network (Secs. 3.3, 4.5).

**State of the art:** [Later] work moved the idea to dynamic weights: a perceptron from reliability features trained on oracle weights gives a 23.72% average relative error reduction over the best baseline on GRID (2014) [[9]](#ref-9), and a fusion network with reliability inputs reaches 51% over audio-only on LRS2 and LRS3 (2022), beating oracle dynamic weighting [[3]](#ref-3). Neither shares the chapter's corpus, so the gap has no number; by design one weight per utterance sits below these frame-level estimators.

The closest prior fits the entropy-to-weight map over five noise types at 12 SNR levels [[5]](#ref-5); the chapter feeds both streams to a neural network and fits it on one noise type, and the three noises left out of training are its best-designed test (Secs. 3.3, 4.5). The reliability measure is standard too: the chapter finds the maximum-difference measure best of four (Figs. 10-11), while Potamianos and Neti had compared three, on phonetic classification [[4]](#ref-4), and Heckmann et al. entropy, dispersion and voicing [[10]](#ref-10). The estimator is attributed to the authors' [concurrent] journal paper [[2]](#ref-2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced isolated words read aloud, each three times | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels only | Word or unit labels | – | standard |
| M03 Training and adaptation | Neural network (5 hidden neurons) maps acoustic and visual reliabilities to one weight per utterance; interval targets; trained on white noise only | Weights set automatically or trained (22 of 39 stating a rule) (22) | – | standard |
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
- The ranking of reliability measures (Figs. 10-11) has no spread over the four jackknife folds, and its explanation uses constructed example vectors (Sec. 4.5).

## What the field needs next

- M03: on unseen noises, compare the learned weight with the per-utterance oracle, the best fixed weight and an SNR-mapped weight; this sizes the estimator rather than fusion.
- M03: keep the held-out-noise design at frame level and on continuous speech, the step [later] work took [[9]](#ref-9).
- M12: report per-condition error tables with the spread over jackknife folds, so that measure rankings can be tested.

## Questions for the authors

- What target is used for training utterances that no weight recognises correctly, and how many are there per noise level?
- Is the weight network retrained in each jackknife fold on training speakers only?
- Are the reliabilities normalised, and with the same constants for unseen noises?
- Are the DIGIT and CITY results those of the journal paper [[2]](#ref-2)?
- Which audio-visual error rates underlie the 39.4% and 60.4% averages?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out); perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and single-modality studies excluded; versions merged by title; every recognizer the target cites and the members of the topic table's earlier dated populations added; target excluded. Dated against 2008-11: prior before 2008-05, [concurrent] 2008-05 to 2009-05, [later] after 2009-05. Each labelled for how the audio and video weights are set (automatically or by training; manually per condition; none or fixed; not stated; unclassified when no description of the rule is available). Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision, those first public after 2009-05 excluded as [later]; recognizers outside the keyword candidates added after a title and modality check of the collection, among them [[6]](#ref-6). Prior population 72, of which 60 classified and 12 unclassified (no source text and no rule described by a citing text): automatic or trained 22, manually per condition 9, none or fixed 8, not stated 21; 22 of the 39 that state a rule (confirmed, per-study labels). [Concurrent] included 6, among them [[2]](#ref-2). Earlier recognizers that fit a reliability-to-weight or SNR-to-weight mapping on data from several noise conditions, read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). State of the art read: [[3]](#ref-3), [[9]](#ref-9). Known-item recall of the keyword candidates for the audio-visual recognizers the target cites that are in the collection: 0.75 (3 of 4); the missed one, Dupont and Luettin 2000, was added to the population. Recall reported for the topic's earlier dated populations (to 2001-09): 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptive-decision-fusion-for-audio-visual-speech-recognition.bib](adaptive-decision-fusion-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition, Technologies and Applications (F. Mihelič and J. Žibert, eds.), I-Tech, Vienna*, 2008, 275–296. doi:[10.5772/6364](https://doi.org/10.5772/6364). Target. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
2. <a id="ref-2"></a>Lee, J., Park, C. H. “Robust Audio-Visual Speech Recognition Based on Late Integration.” *IEEE Transactions on Multimedia*, 2008, 10(5), 767–779. doi:[10.1109/TMM.2008.922789](https://doi.org/10.1109/TMM.2008.922789). Concurrent; same authors; source of the neural-network weight estimator (target Sec. 3.3). [concurrent]
3. <a id="ref-3"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of Image Distortions on Audio-Visual Speech Recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
6. <a id="ref-6"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
7. <a id="ref-7"></a>Makkook, M. A. “A Multimodal Sensor Fusion Architecture for Audio-Visual Speech Recognition.” *MASc thesis, University of Waterloo*, 2007. <http://hdl.handle.net/10012/3065> Prior. [wiki: oa-W2257285929](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2257285929/article.md)
8. <a id="ref-8"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
9. <a id="ref-9"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech 2014*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Later; MLP from reliability features to dynamic stream weights. [later] [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
10. <a id="ref-10"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1023–1026. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec) [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
