# Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition

Jun Wang, Ashok Samal, Jordan R. Green. Proc. Interspeech 2014, Singapore, pp. 1179-1183, 2014. [doi:10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Seven healthy English talkers, one session, 12 short phrases, 2,076 samples | Small closed phrase sets from a few healthy talkers |  | ● Standard (Authors concede the small phrase set (Sec. 4).) |
| M02 Teacher signal | Phrase labels from the prompt list | Prompt labels |  | ● Standard (No audio used in training or test.) |
| M03 Train / calibrate | Per-utterance translation, per-axis scaling and lip-axis rotation, no enrollment data | Adaptation on labelled data of the test speaker or session | 6 of 8 | ▲ Ahead (0 of 8 priors apply across-speaker Procrustes alignment; the transform is older in phonetics and the group's speaker-dependent classifier.) |
| M04 Use-time act | Audible speech at habitual rate and loudness | Audible articulation in flesh-point recognizers |  | ● Standard (Title says silent; data are audible (Sec. 3.1).) |
| M05 Sensing | EMA AG500; TT, TB, UL, LL; y and z; 20 Hz low-pass | Four tongue and lip sensors |  | ● Standard (Sensor set from the group's earlier work.) |
| M06 Decoding | RBF-SVM over trajectories resampled to 40 points | Template or SVM classifiers on segmented utterances |  | ● Standard (Same classifier family as the group's 2012 work.) |
| M07 Runtime aids | None (closed-set classification) | None for closed sets |  | – Not applicable (No language model needed.) |
| M08 Output | One of 12 phrase labels | Class label |  | ● Standard (Speech output only in the concept figure.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted phrase identity | Prompt text |  | ● Standard (Mispronounced samples excluded; count not given.) |
| M12 Evaluation | Leave-one-speaker-out (7 folds); speaker-dependent leave-one-sample-out; paired t-test | Within-speaker cross-validation |  | ● Standard (Speaker-dependent baseline has about one sixth of the training data and no normalization.) |
| M13 Hardware & limits | Wired EMA in the laboratory | Laboratory articulography |  | ● Standard (Authors concede EMA is too cumbersome for clinical use.) |

</details>

## Verdict

At publication, the paper's 95.90% leave-one-speaker-out accuracy on 12 phrases from seven talkers [[1]](#ref-1) had no matched predecessor; the closest earlier speaker-independent flesh-point recognizer reached 29% phone accuracy against 45% speaker-dependent on two speakers [[2]](#ref-2), and no later work reports this task, the group's later speaker-independent work reaching 33.9% phoneme error rate at best [[3]](#ref-3). The one changed component, speaker normalization, is ahead as a first demonstration: of 8 earlier normalized or adapted recognizers on non-acoustic signals, none applies across-speaker Procrustes alignment (Appendix), although Procrustes speaker normalization of articulator data already existed outside recognition [[4]](#ref-4). The strongest overreach is the word "silent": the talkers spoke at habitual loudness (§3.1). The claim that normalization reaches the speaker-dependent level (95.90% against 94.31%) rests on a speaker-dependent system with about one sixth of the training data and no normalization (§2.3)<!--calc-->. Which of the three steps carries the 27.27-point gain stays open; later group work found rotation the effective step and scaling harmful [[5]](#ref-5), [[6]](#ref-6)<!--calc-->.

## Against the field, component by component

### M03 Speaker normalization: per-utterance Procrustes alignment

**Usual approach:** Six of the 8 earlier normalized or adapted recognizers on non-acoustic signals (Appendix) adapt on labelled data from the test speaker or session: MAP and MLLR in lipreading [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), MLLR or speaker adaptive training in EMG [[10]](#ref-10), [[11]](#ref-11), supervised feature-space adaptation [[12]](#ref-12). The paper applies translation, per-axis scale and rotation per utterance, the reading of §2.2.2 that the group's later paper confirms [[6]](#ref-6), and needs no enrollment data (§4).

**State of the art:** No later work reports the 12-phrase task. The best later speaker-independent flesh-point result (2017) is 33.9% phoneme error rate on 132 phrases from seven speakers, with Procrustes, deep CCA using an acoustic view in training, fMLLR and a trigram phoneme model [[3]](#ref-3). There Procrustes alone lowers DNN-HMM phoneme error from 47.2% to 42.9% (Table 2), a 9% relative reduction, against an 87% relative reduction of phrase error here<!--calc-->; for word error, Procrustes alone was slightly worse than no normalization [[6]](#ref-6).

The Procrustes operation itself is older: the group's own speaker-dependent vowel classifier removed location, scale and rotation per shape [[13]](#ref-13), and Li and Wang normalized multi-speaker EMA by Procrustes without a recognizer [[4]](#ref-4). Among recognizers, only one prior normalizes geometry, by location alone [[14]](#ref-14); label-free normalization exists per session [[12]](#ref-12) and as per-speaker z-scores in lipreading [[15]](#ref-15). Cross-speaker EMG systems were clearly worse than speaker-dependent ones [[10]](#ref-10), as was the cross-speaker EMA system [[2]](#ref-2); this paper is the first in the Appendix population whose speaker-independent recognizer reaches its own speaker-dependent figure. A [concurrent] EMG study adapts without labels but needs data from use [[16]](#ref-16). Verdict: ahead, as a first demonstration for flesh-point recognition, not as a new transform.

Two findings limit the gain. Per-utterance normalization also removes within-speaker variation, and the speaker-dependent condition was not normalized (§2.3); between-speaker normalization is not separated from per-item standardization. The per-axis scaling (§2.2.1) is not a similarity transform; it changes the trajectory's aspect ratio, and the group's next study dropped it because it worsened recognition [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Seven healthy English talkers, one session, 12 short phrases, 2,076 samples | Small closed phrase sets from a few healthy talkers | – | standard |
| M02 Training-only supervision | Phrase labels from the prompt list | Prompt labels | – | standard |
| M03 Training and adaptation | Per-utterance translation, per-axis scaling and lip-axis rotation, no enrollment data | Adaptation on labelled data of the test speaker or session, 6 of 8 prior (6) | – | ahead |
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

- **Silent speech.** The talkers "repeated the list multiple times at their habitual speaking rate and loudness" (§3.1). Audible and non-audible articulation differ substantially in EMG [[12]](#ref-12), and the group's 2015 study recorded silently articulated phrases [[5]](#ref-5). The 95.90% holds for audible speech only.
- **Speaker-independent matches speaker-dependent.** The speaker-dependent system trains on about 296 samples of one talker, each speaker-independent fold on about 1,779 (§2.3, §3.4)<!--calc-->. The 1.59-point lead is a training-size effect as much as a normalization effect<!--calc-->.
- **Scale factor.** §2.2.1 defines it from the sum of squares, §2.2.2 from the sum of all data points, which is zero on centred data.
- The authors concede the small phrase set and the offline setting (§4).

## What the field needs next

- M03: normalize the speaker-dependent condition too and ablate translation, scale and rotation, with per-speaker accuracy.
- M04: train on audible and test on silently mouthed articulation from the same talkers.
- M12: match training-set size between speaker-dependent and speaker-independent systems.

## Questions for the authors

- How was the RBF parameter λ, "an empirical parameter" (§2.3), chosen, and was any held-out speaker used?
- Please confirm that centroid, scales and angle are computed per utterance; §2.2.2 says both "each speaker" and "that shape". Which scale definition was used?
- What did the paired t-test pair: the seven folds or individual samples?

## Appendix: literature search

**M03, topic articulatory-recognizer-speaker-adaptation.** Inclusion rule: recognizers that decode text from non-acoustic speech signals (articulatory imaging, EMA, EMG, lip video, neural recordings) and apply speaker, session or speaking-mode adaptation of features or model and report an unadapted comparison; acoustic-only ASR, synthesis, articulatory phonetics without a recognizer, reviews and supervised retraining on all target data are excluded; versions counted once. Topic table counts: 1,526 slot-filled unique studies, 48 unique studies with keyword matches; field usual approach in the topic table, fMLLR with speaker adaptive training, 27 of 48 (keyword matches, all years). Population at the target's time (prior = first public before 2014-03; [concurrent] = 2014-03 to 2015-03): 8 unique prior studies [[14]](#ref-14), [[7]](#ref-7), [[8]](#ref-8), [[12]](#ref-12), [[10]](#ref-10), [[15]](#ref-15), [[11]](#ref-11), [[9]](#ref-9), all read at their method and results passages. Design counts (a study can count twice): adaptation on labelled data of the test speaker or session 6 of 8; label-free normalization 3 of 8; location normalization 1 of 8; rotation and scale of articulator geometry 0 of 8. Excluded with reasons: Procrustes without a recognizer [[4]](#ref-4); a speaker-dependent Procrustes-distance classifier [[13]](#ref-13); a cross-speaker EMA recognizer whose coordinate normalization has no unnormalized comparison [[2]](#ref-2). Every topic candidate and every recognizer the target cites has an include or exclude decision in the audit. Recall sample: 418 unique main-text keyword matches (adaptation, normalization, Procrustes, MLLR, z-score and per-speaker normalization terms) among collection papers up to 2014 with a non-acoustic signal; 30 sampled (seed 1), 1 in scope and added [[9]](#ref-9); an earlier sample without the z-score terms (325 matches, 30 sampled) added [[7]](#ref-7). Known-item recall: 1.0 for the topic table's earlier seeds; 0.12 for this review's eight priors (1 of 8 among the topic candidates). State of the art: [[3]](#ref-3), 33.9% phoneme error rate, read at Table 2 and §4.3. Standing anchor: 6 flesh-point recognizers first public before 2014-03 checked at their method passages, 1 with an unseen-speaker test [[2]](#ref-2); an older speaker-independent result from tongue and jaw coils on German VCV items (56.7%) is reported in [[17]](#ref-17). Later same-group work read: [[5]](#ref-5), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md) [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md)
2. <a id="ref-2"></a>Newman, J. L., Theobald, B., Cox, S. J. “Limitations of Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/newman10_avsp.html> [wiki: isca-newman10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-newman10_avsp/article.md)
3. <a id="ref-3"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Multiview Representation Learning via Deep CCA for Silent Speech Recognition.” *Proc. Interspeech 2017*, 2017, 2769-2773. doi:[10.21437/Interspeech.2017-952](https://doi.org/10.21437/Interspeech.2017-952). [later] [wiki: isca-kim17g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_interspeech/article.md) [wiki: isca-kim17g_ssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_ssr/article.md) [wiki: isca-kim17g_dcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g_dcca/article.md) [wiki: isca-kim17g-deepcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim17g-deepcca/article.md)
4. <a id="ref-4"></a>Li, S., Wang, L. “Cross Linguistic Comparison of Mandarin and English EMA Articulatory Data.” *Proc. Interspeech 2012*, 2012, 903-906. doi:[10.21437/Interspeech.2012-272](https://doi.org/10.21437/Interspeech.2012-272). [wiki: isca-li12c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li12c_interspeech/article.md)
5. <a id="ref-5"></a>Wang, J., Hahm, S. “Speaker-Independent Silent Speech Recognition with Across-Speaker Articulatory Normalization and Speaker Adaptive Training.” *Proc. Interspeech 2015*, 2015, 2415-2419. doi:[10.21437/Interspeech.2015-522](https://doi.org/10.21437/Interspeech.2015-522). [later] [wiki: isca-wang15g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g_interspeech/article.md) [wiki: isca-wang15g-spkindep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang15g-spkindep/article.md)
6. <a id="ref-6"></a>Kim, M., Cao, B., Mau, T., Wang, J. “Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2323-2336. doi:[10.1109/TASLP.2017.2758999](https://doi.org/10.1109/TASLP.2017.2758999). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm) [wiki: doi-10.1109-taslp-2017-2758999](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2758999/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. Eurospeech 2003*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
8. <a id="ref-8"></a>Lucey, P., Dean, D., Sridharan, S. “Problems Associated with Current Area-Based Visual Speech Feature Extraction Techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
9. <a id="ref-9"></a>Seko, T., Ukai, N., Tamura, S., Hayamizu, S. “Improvement of Lipreading Performance Using Discriminative Feature and Speaker Adaptation.” *Proc. Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/seko13_avsp.html> [wiki: isca-seko13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seko13_avsp/article.md)
10. <a id="ref-10"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
11. <a id="ref-11"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. BIOSIGNALS 2011*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
12. <a id="ref-12"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
13. <a id="ref-13"></a>Wang, J., Green, J. R., Samal, A., Marx, D. B. “Quantifying Articulatory Distinctiveness of Vowels.” *Proc. Interspeech 2011*, 2011, 277-280. doi:[10.21437/Interspeech.2011-109](https://doi.org/10.21437/Interspeech.2011-109). [wiki: isca-wang11c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang11c_interspeech/article.md)
14. <a id="ref-14"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 98)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
15. <a id="ref-15"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving Visual Features for Lip-reading.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
16. <a id="ref-16"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation) [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
17. <a id="ref-17"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-recognition-using-articulatory-data) [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)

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
- [`components/M03/articulatory-recognizer-speaker-adaptation.csv`](../../components/M03/articulatory-recognizer-speaker-adaptation.csv): M03 topic "articulatory-recognizer-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 48 pattern match, usual design in 27, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome](../brain-computer-interface-with-language-model-electroencephalography-fusion-for-locked-in-syndrome/) (2014). Fusing an n-gram model was standard: 10 earlier spellers did, the group's 2012 RSVP Keyboard among them. No condition without the language model is tested; new is the size of the LIS cohort.
- [Decoding spectrotemporal features of overt and covert speech from the human cortex](../decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex/) (2014). Overt-trained ECoG decoding of covert reading, spectral outputs and the overt-recording covert reference are standard; DTW-aligned rest reaches r 0.30 vs covert 0.34.
- [Direct classification of all American English phonemes using signals from functional speech motor cortex](../direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co/) (2014). Phoneme-onset events within words are ahead as a protocol; full-inventory classification predates it (Brumberg 2011); the 36% headline is consonants only, on hand-labelled onsets.
- [Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals](../joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals/) (2014). First ECoG detector scored against the timing of spoken speech (98.8%, one patient); the figure is a speech-window hit rate with no false-alarm rate, and every setting was picked on the scored folds.
- [Neural decoding of single vowels during covert articulation using electrocorticography](../neural-decoding-of-single-vowels-during-covert-articulation-using-electrocorticography/) (2014). Covert isolated-vowel decoding, per-electrode SVM maps and uncorrected tests are standard; the one robust Broca beta result contradicts the abstract.
- [Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications](../robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications/) (2014). Trailed a GMM baseline on phones and matched it for listeners on clean EMA, but degraded far less under added input noise, a first; one speaker and synthetic noise only.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
