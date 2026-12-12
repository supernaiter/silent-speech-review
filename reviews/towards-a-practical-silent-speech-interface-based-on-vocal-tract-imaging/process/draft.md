# Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging

Denby, Cai, Hueber, Roussel, Dreyfus, Crevier-Buchman, Pillot-Loiseau, Chollet, Manitsaris, Stone. Proc. 9th International Seminar on Speech Production (ISSP), Montreal, 2011, 89–94. [hal:halshs-00609106](https://shs.hal.science/halshs-00609106)

## Verdict

At publication the headline, 94% word accuracy on 100 silently articulated dialing instructions from one speaker with a 47-word task grammar, offline (Sec. 3.1) [[1]](#ref-1), had no matched predecessor: the nearest silent word scores were 64.5% for 50 isolated words with silent references on the group's earlier helmet [[2]](#ref-2) and 95.13% for 65 mouthed words with surface EMG over nine speakers [[3]](#ref-3); the dialing set was never rescored, and the closest later online closed-set result is 96.67% to 100% on 60 mouthed phrases with articulography [[4]](#ref-4) [later]<!--calc-->. Both changed components are standard: the lighter helmet (M05) follows the group's 2010 helmet and is described, not measured. The online digit demonstrator (M13) is the earliest online test among 28 earlier non-acoustic recognizers (Appendix), but online lip reading and an EMG-controlled browser came before it [[5]](#ref-5), [[6]](#ref-6), and it reports neither a trial count nor a latency. The strongest overreach is the "100%" with vocalized templates after "a little practice" (Sec. 3.2): it contradicts the group's own 45.7% for the same crossed design [[2]](#ref-2) without a denominator.

## Against the field, component by component

### M05 Sensors: a lighter home-made helmet

**Usual approach:** Of 8 earlier ultrasound speech decoders, 7 fixed head and probe in a head-and-transducer support [[7]](#ref-7), all from this group; the eighth, the group's 2010 study, moved to a commercial probe-stabilization helmet [[2]](#ref-2) (Appendix). The paper builds a lighter home-made helmet with an infrared lip camera (Sec. 2).

**State of the art:** In 2021 the TaL corpus fitted each of 81 speakers with the UltraFit stabilising helmet [[8]](#ref-8) [later]; helmet mounting is now routine.

The authors themselves state why the 2010 helmet fell short: too cumbersome, lighting-dependent and offline (Sec. 1). The fix is asserted: no weight, battery life or head-movement test is reported and no earlier rig is run on the dialing task, so the 94% shows the helmet data are usable, not that the helmet is better. Verdict: standard.

### M13 Device: battery operation and an online digit test

**Usual approach:** None of 28 earlier non-acoustic recognizers reports a recognizer speed or an online test (Appendix); all score recorded data offline, including the group's own [[2]](#ref-2).

**State of the art:** In 2014 an online mouthed-phrase test with articulography reached 96.67% to 100% for three participants with a latency of 1.403 to 3.086 seconds [[4]](#ref-4) [later].

Online recognition was not new across signals: real-time lip reading was already reported [[5]](#ref-5), and an EMG-controlled web browser had been built by Jorgensen and colleagues, as described by [[6]](#ref-6). The test itself is a demonstration rather than a measurement: one speaker, ten classes (chance 10%<!--calc-->), "a few seconds" of processing (Sec. 3.2), and no trial count. The battery and carrying-case claim (Sec. 2) has no mobile test, and the authors concede that the laptop interface is unsuited to portable use (Sec. 4). Verdict: standard.

### M04 Use-time action: vocalized templates tested on silent digits

**Usual approach:** 4 earlier studies applied overt-trained decoders to silent articulation, 3 with surface EMG and 1, the group's 2010 helmet study, with ultrasound and lips (Appendix).

**State of the art:** In 2005, on ten English digits, EMG models trained on audible speech scored 73.8% on non-audible speech, against 96.8% when trained on non-audible speech [[6]](#ref-6).

On the earlier helmet the same crossed design gave 45.7% against 64.5% with silent references and 75.3% vocalized [[2]](#ref-2), and that paper concluded that "vocalized training data cannot be used directly". The "100%" here (Sec. 3.2) reverses this on a 5 times smaller vocabulary<!--calc-->, after practice in which the speaker hears the matched playback and can adjust articulation to the templates. That is user adaptation, not transfer. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent dialing instructions (offline); one vocalized template per digit (online) | Read prompts in the target mode | – | standard |
| M02 Training-only supervision | Prompt text only | Prompt text | – | not applicable |
| M03 Training and adaptation | Speaker-dependent, one speaker | Speaker-dependent | – | standard |
| M04 Use-time action | Silent dialing; vocalized templates tested on silent digits | Overt-trained decoder tested on silent data (4) | 73.8% on 10 EMG digits, audible-trained [[6]](#ref-6) | standard |
| M05 Sensors | Home-made lightweight helmet: probe, infrared lip camera, microphone | Head-and-transducer support (7) | UltraFit helmet, 81 TaL speakers [[8]](#ref-8) [later] | standard |
| M06 Processing and decoding | EigenTongues/EigenLips, triphone HMMs (offline); 30 DCT coefficients, DTW (online) | PCA image features with HMMs | – | standard |
| M07 Lexicon and LM | Dialing task grammar, 47 words; 10 digit templates | Closed vocabulary | – | standard |
| M08 Output | Word labels; playback of the stored vocalized digit | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 100 random test instructions; recordings posted online | Held-out prompts | – | standard |
| M12 Evaluation | Word accuracy, one test set, one speaker | One speaker per model | – | not reported |
| M13 Device and cost | Battery-powered case; online digit test, a few seconds per utterance | No speed or online test (28) | 96.67-100% online, 60 phrases, EMA, 1.403-3.086 s [[4]](#ref-4) [later] | standard |

## Where the claims outrun the evidence

- Robustness to lighting (Sec. 3.1): the two sessions differ in lighting, but the 100-instruction test set is drawn at random from all 400, so both conditions are in training and no per-session or cross-session score is given. The test does not address the stated aim.
- "Useful for performing visuo-phonetic speech recognition in online applications" (Sec. 4): the online test used whole-word DTW on DCT features (Sec. 3.2); the phone-based recognizer ran only offline (Sec. 3.1).
- "Word accuracy" (Sec. 3.1) is not defined; insertions are not reported.
- To its credit, the paper posts the dialing recordings, with a lapel-microphone track showing the silent condition (Sec. 3.1).

## What the field needs next

- M12: train on one lighting session and test on the other, with per-session word accuracy.
- M13: an online test with a trial count, latency per utterance and a moving speaker.
- M04: vocalized templates on silent digits before and after feedback, with counts.

## Questions for the authors

- How many online digit trials were run, and how many failed before the 100%?
- How were the 100 test instructions split between the two lighting sessions?
- What do the helmet and the full system weigh, and how long does the battery last?

## Appendix: literature search

- M05, ultrasound-probe-head-stabilization. Inclusion rule: ultrasound tongue-imaging speech decoders (recognition, classification of speech units, or synthesis, with or without lip video), classified by how probe and head are held; phonetics, tongue modelling, contour tracking, biofeedback, corpora without a decoder and reviews excluded; versions merged by title; dated against 2011-06 (prior before 2010-12, [concurrent] 2010-12 to 2011-12). Counts: 7,329 slot-filled; 94 unique studies (keyword matches); 8 prior unique decoders: head-and-transducer support 7, helmet 1 [[2]](#ref-2); 3 [concurrent], all by the same group. Read in full: [[7]](#ref-7), [[2]](#ref-2) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0 (3 seeds).
- M13, articulatory-signal-recognizer-runtime. Inclusion rule: the topic table's population (recognizers that output phones, words or sentences from non-acoustic articulatory or neural signals measured on the speaker; lip-video-only recognizers and acoustic input at test excluded), re-dated against 2011-06 and classified by whether the main text reports recognizer speed or an online test. Counts: 6,075 slot-filled; 287 candidate studies (keyword matches); 28 prior unique included, 0 reporting speed or an online test; [concurrent]: the group's ICPhS and Interspeech 2011 papers [[9]](#ref-9) report decoding speed. Boundary cases from read priors: online lip reading [[5]](#ref-5); an EMG-controlled browser described in [[6]](#ref-6). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2) (prior); [[4]](#ref-4) (state of the art). Known-item recall 1.0 (3 seeds).
- M04, overt-to-silent-transfer. Inclusion rule: decoders trained only on overt speech applied to silent speech without retraining, any signal; models used only for alignment or initialization excluded; dated against 2011-06. Counts: 5,595 slot-filled; 33 unique studies (keyword matches); 4 prior unique (surface EMG 3, ultrasound and lips 1), 1 [concurrent]. Read in full: [[6]](#ref-6), [[2]](#ref-2) (prior). Known-item recall 1.0 (3 seeds).
- Standing anchors: [[3]](#ref-3) (mouthed isolated words, EMG), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-a-practical-silent-speech-interface-based-on-vocal-tract-imaging.bib](towards-a-practical-silent-speech-interface-based-on-vocal-tract-imaging.bib).

1. <a id="ref-1"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP)*, 2011, 89-94. <https://shs.hal.science/halshs-00609106> Target. [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
2. <a id="ref-2"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; same group; earlier helmet and crossed vocalized/silent DTW test; deciding prior for M04, M05, M13. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
3. <a id="ref-3"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; mouthed isolated-word EMG recognition; standing anchor. [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
4. <a id="ref-4"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Later; online closed-set mouthed phrase test; state of the art for M13. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
5. <a id="ref-5"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Prior; reports earlier real-time lip reading; boundary case for M13. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
6. <a id="ref-6"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; crossed audible/non-audible EMG digit test; deciding prior for M04 and M13. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Prior; same group; fixed head-and-transducer support. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile) [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md)
8. <a id="ref-8"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Later; helmet-mounted ultrasound and lip video across 81 speakers; state of the art for M05. [later] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md)
9. <a id="ref-9"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Concurrent; same group and helmet; decoding speed reported. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md)
