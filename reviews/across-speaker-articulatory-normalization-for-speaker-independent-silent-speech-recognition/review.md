# Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition

Jun Wang, Ashok Samal, Jordan R. Green. Proc. Interspeech 2014, Singapore, pp. 1179-1183, 2014. [doi:10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299)

## Verdict

At publication, the paper's 95.90% leave-one-speaker-out accuracy on 12 phrases from seven talkers [[1]](#ref-1) had no matched predecessor: the only earlier speaker-independent result from tongue and lip coils alone was 56.7% isolated-word recognition on two subjects, cited in [[2]](#ref-2), and none of the 5 earlier flesh-point recognizers in the Appendix tested an unseen speaker; no later work reports this task; the group's later speaker-independent work reports phonemes, best 33.9% phoneme error rate [[3]](#ref-3). The one changed component, speaker normalization, is ahead: none of the 6 earlier normalized or adapted recognizers on non-acoustic signals rotates and scales articulator geometry from the test utterance alone (Appendix), and the closest prior is location-only normalization in 1998 lipreading [[4]](#ref-4). The strongest overreach is the word "silent": the talkers spoke at habitual loudness (§3.1). The claim that normalization reaches the speaker-dependent level (95.90% against 94.31%) rests on a speaker-dependent system with about one sixth of the training data and no normalization (§2.3)<!--calc-->. Which of the three steps carries the 27.27-point gain stays open; the group later dropped scaling because it hurt [[5]](#ref-5)<!--calc-->.

## Against the field, component by component

### M03 Speaker normalization: per-utterance Procrustes alignment

**Usual approach:** Five of the 6 earlier normalized or adapted recognizers on non-acoustic signals (Appendix) adapt on labelled data from the test speaker or session: MAP and MLLR in lipreading [[6]](#ref-6), [[7]](#ref-7), MLLR or speaker adaptive training in EMG [[8]](#ref-8), [[9]](#ref-9), supervised feature-space adaptation [[10]](#ref-10). The paper computes a translation, a per-axis scale and a rotation from each test utterance and needs no enrollment data (§2.2.2, §4).

**State of the art:** No later work reports the 12-phrase task. The best later speaker-independent flesh-point result (2017) is 33.9% phoneme error rate on 132 phrases from seven speakers, with Procrustes, deep CCA using an acoustic view in training, fMLLR and a trigram phoneme model [[3]](#ref-3). There Procrustes alone lowers the DNN-HMM error from 47.2% to 42.9% (Table 2), 4.3 points against this paper's 27.27<!--calc-->.

Only one prior normalizes geometry, and only by location: with intensity normalization it cut the error rate by 76% in leave-one-speaker-out digit lipreading [[4]](#ref-4). Maier-Hein et al. normalize without labels, but per session of the same speaker [[10]](#ref-10). Cross-speaker EMG systems were clearly worse than speaker-dependent ones [[8]](#ref-8); this paper is the first in the Appendix population whose speaker-independent recognizer reaches its own speaker-dependent figure. A [concurrent] EMG study adapts without labels but needs data from use [[11]](#ref-11). Verdict: ahead, by design and as a first demonstration for flesh-point signals, though location normalization for speaker-independent lipreading is 16 years older<!--calc-->.

Two findings limit the gain. The normalization runs per utterance, so it also removes within-speaker variation, and the speaker-dependent condition was not normalized (§2.3); between-speaker normalization is not separated from per-item standardization. And the per-axis scaling (§2.2.1) is not the similarity transform of the Procrustes analysis the paper cites; it changes the trajectory's aspect ratio. The group's next study left scaling out because it worsened speaker-independent recognition [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Seven healthy English talkers, one session, 12 short phrases, 2,076 samples | Small closed phrase sets from a few healthy talkers | – | standard |
| M02 Training-only supervision | Phrase labels from the prompt list | Prompt labels | – | standard |
| M03 Training and adaptation | Per-utterance translation, per-axis scaling and lip-axis rotation, no enrollment data | Adaptation on labelled data of the test speaker or session, 5 of 6 prior (5) | – | ahead |
| M04 Use-time action | Audible speech at habitual rate and loudness | Audible articulation in flesh-point recognizers | – | standard |
| M05 Sensors | EMA AG500; TT, TB, UL, LL; y and z; 20 Hz low-pass | Four tongue and lip sensors | – | standard |
| M06 Processing and decoding | RBF-SVM over trajectories resampled to 40 points | Template or SVM classifiers on segmented utterances | – | standard |
| M07 Lexicon and LM | None (closed-set classification) | None for closed sets | – | not applicable |
| M08 Output | One of 12 phrase labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted phrase identity | Prompt text | – | standard |
| M12 Evaluation | Leave-one-speaker-out (7 folds); speaker-dependent leave-one-sample-out; paired t-test | Within-speaker cross-validation | – | standard |
| M13 Device and cost | Wired EMA in the laboratory | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- **Silent speech.** The paper frames the system as a silent speech interface, but the talkers "repeated the list multiple times at their habitual speaking rate and loudness" (§3.1). Audible and non-audible articulation differ substantially in EMG [[10]](#ref-10), and the group's 2015 study recorded silently articulated phrases [[5]](#ref-5). The 95.90% holds for audible speech only.
- **Speaker-independent matches speaker-dependent.** The speaker-dependent system trains on about 296 samples of one talker, each speaker-independent fold on about 1,779 (§2.3, §3.4)<!--calc-->. The 1.59-point lead of the normalized system is a training-size effect as much as a normalization effect<!--calc-->.
- **Online use.** The method "does not require pre-recorded training data" (§4), but each utterance is resampled to 40 points over its whole duration (Fig. 2), so the transform exists only once the utterance ends.
- The authors concede the small phrase set and the offline setting (§4).

## What the field needs next

- M03: normalize the speaker-dependent condition too and ablate translation, scale and rotation, with per-speaker accuracy.
- M04: train on audible and test on silently mouthed articulation from the same talkers.
- M12: match training-set size between speaker-dependent and speaker-independent systems.
- M06: test per-utterance normalization on unsegmented continuous input.

## Questions for the authors

- How was the RBF parameter λ, "an empirical parameter" (§2.3), chosen, and was any held-out speaker used?
- Are centroid, scales and angle computed per utterance or per speaker? §2.2.2 says both "each speaker" and "that shape".
- What did the paired t-test pair: the seven folds or individual samples?
- What were the per-speaker accuracies behind Fig. 5?

## Appendix: literature search

**M03, topic articulatory-recognizer-speaker-adaptation.** Inclusion rule: recognizers that decode text from non-acoustic speech signals (articulatory imaging, EMA, EMG, lip video, neural recordings) and apply speaker, session or speaking-mode adaptation of features or model and report an unadapted comparison; acoustic-only ASR, synthesis, articulatory phonetics without a recognizer, reviews and supervised retraining on all target data are excluded; versions counted once. Topic table counts: 1,526 slot-filled unique studies, 48 unique studies with keyword matches; field usual approach in the topic table, fMLLR with speaker adaptive training, 27 of 48 (pattern match, all years). Population at the target's time (prior = first public before 2014-03; [concurrent] = 2014-03 to 2015-03): 6 unique prior studies [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9), all read at their method and results passages. Design counts (a study can count twice): adaptation on labelled data of the test speaker or session 5 of 6; label-free normalization from test data 2 of 6; location normalization 1 of 6; rotation and scale of articulator geometry 0 of 6. Every topic candidate and every recognizer the target cites has an include or exclude decision in the audit. Recall sample: 325 unique main-text keyword matches among collection papers up to 2014 with a non-acoustic signal; 30 sampled (seed 1), 2 in scope, one already in the population and one added [[6]](#ref-6). Known-item recall: 1.0 for the topic table's earlier seeds; 0.17 for this review's six priors (1 of 6 among the topic candidates). State of the art: [[3]](#ref-3), 33.9% phoneme error rate, read at Table 2 and §4.3. Standing anchor: 5 flesh-point recognizers first public before 2014-03 checked at their method passages, 0 with an unseen-speaker test; the earlier speaker-independent EMA word result is reported in [[2]](#ref-2). Later same-group work read: [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md) [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Multiview Representation Learning via Deep CCA for Silent Speech Recognition.” *Proc. Interspeech 2017*, 2017, 2769-2773. doi:[10.21437/Interspeech.2017-952](https://doi.org/10.21437/Interspeech.2017-952). [later] [wiki: isca-kim17g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_interspeech/article.md) [wiki: isca-kim17g_ssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_ssr/article.md) [wiki: isca-kim17g_dcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_dcca/article.md) [wiki: isca-kim17g-deepcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g-deepcca/article.md)
4. <a id="ref-4"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
5. <a id="ref-5"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415-2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). [later] [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md) [wiki: isca-wang15g-spkindep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g-spkindep/article.md)
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. Eurospeech 2003*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
7. <a id="ref-7"></a>Lucey, P., Dean, D., Sridharan, S. “Problems Associated with Current Area-Based Visual Speech Feature Extraction Techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
8. <a id="ref-8"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
9. <a id="ref-9"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
10. <a id="ref-10"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
11. <a id="ref-11"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
