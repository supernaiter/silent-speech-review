# Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging

Denby, Cai, Hueber, Roussel, Dreyfus, Crevier-Buchman, Pillot-Loiseau, Chollet, Manitsaris, Stone. Proc. 9th International Seminar on Speech Production (ISSP), Montreal, 2011, 89–94. [hal:halshs-00609106](https://shs.hal.science/halshs-00609106)

## Verdict

At publication the headline, 94% word accuracy on 100 silently articulated dialing instructions from one speaker with a 47-entry vocabulary (3 commands, 10 digits, 34 names) and a task grammar, offline (Sec. 3.1) [[1]](#ref-1)<!--calc-->, had no matched predecessor: the nearest silent word scores were 64.5% for 50 isolated words over four French speakers with silent references on the group's earlier helmet [[2]](#ref-2) and 95.13% for 65 mouthed words with surface EMG over nine speakers, session-dependent [[3]](#ref-3). The dialing set was never rescored; the same helmet's silent recordings reached 84.16% words correct with a WSJ0 5k bigram [[4]](#ref-4) [concurrent] and became a benchmark rescored at 6.4% WER [[5]](#ref-5) [later]. Both changed components are standard: the lighter helmet (M05) is described, not measured, and the online digit demonstrator (M13) has no trial count or measured latency, unlike the group's phrasebook test on the same device two months later [[6]](#ref-6) [concurrent]. The strongest overreach is the "100%" with vocalized templates after "a little practice" (Sec. 3.2): it has no denominator and no pre-practice score.

## Against the field, component by component

### M05 Sensors: a lighter home-made helmet

**Usual approach:** Of 8 earlier ultrasound speech decoders with text, 7 fixed head and probe in a head-and-transducer support [[7]](#ref-7), all from this group; the eighth, the group's 2010 study, used a commercial probe-stabilization helmet [[2]](#ref-2) (Appendix). The paper builds a lighter home-made helmet with an infrared lip camera (Sec. 2).

**State of the art:** In 2021 the TaL corpus fitted each of 81 speakers with the UltraFit stabilising helmet [[8]](#ref-8) [later].

The authors say the 2010 helmet was too cumbersome, lighting-dependent and offline (Sec. 1). The fix is asserted: no weight, battery life or head-movement test, and no earlier rig on the dialing task, so the 94% shows the data are usable, not that the helmet is better. Verdict: standard.

### M13 Device: battery operation and an online digit test

**Usual approach:** None of the 28 earlier articulatory or neural recognizers with text reports a recognizer speed or an online test (Appendix); a 29th, an EMG-controlled web browser by Jorgensen and colleagues, described in [[9]](#ref-9), was a live interface, and real-time lip reading, outside this population, came earlier [[10]](#ref-10).

**State of the art:** In 2014 an online mouthed-phrase test with articulography reached 96.67% to 100% for three participants with a latency of 1.403 to 3.086 seconds [[11]](#ref-11) [later].

The digit test is a demonstration, not a measurement: one speaker, ten classes (chance 10%<!--calc-->), "a few seconds" of processing (Sec. 3.2), no trial count. The group's [concurrent] phrasebook test on this device gives counts: 57/60 and 60/60 phrases for two speakers and 50/60 for a laryngectomized speaker, with silent templates [[6]](#ref-6). The battery claim (Sec. 2) has no mobile test; the authors concede the laptop interface is unsuited to portable use (Sec. 4). Verdict: standard.

### M04 Use-time action: vocalized templates tested on silent digits

**Usual approach:** Silent decoders trained on silent data, as the paper's dialing test does (Sec. 3.1); 4 earlier studies tested overt-trained decoders on silent articulation, 3 with surface EMG and 1 with ultrasound and lips (Appendix).

**State of the art:** In 2021, ultrasound and lip video trained on modal speech only gave 38.42% WER on silent against 29.59% on modal sentences, one speaker [[12]](#ref-12) [later]; the closest prior, EMG on ten digits, scored 73.8% audible-trained against 96.8% silent-trained [[9]](#ref-9).

On the earlier helmet the crossed design gave 45.7% against 64.5% with silent references [[2]](#ref-2), before any practice, and its authors proposed testing whether a speaker can learn to raise that score with a real-time DTW (Sec. 6). The "100%" here (Sec. 3.2) is that test on a vocabulary five times smaller<!--calc-->, but with no trial count or pre-practice score, so neither transfer nor learning is measured. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent dialing instructions (offline); one vocalized template per digit (online) | Read prompts in the target mode | – | standard |
| M02 Training-only supervision | Prompt text only | Prompt text | – | not applicable |
| M03 Training and adaptation | Speaker-dependent, one speaker | Speaker-dependent | – | standard |
| M04 Use-time action | Silent dialing; vocalized templates tested on silent digits | Silent-trained decoders; crossed overt-to-silent test in 4 prior studies (EMG 3, ultrasound and lips 1) (4) | 38.42% silent vs 29.59% modal WER, modal-trained, one speaker [[12]](#ref-12) [later] | standard |
| M05 Sensors | Home-made lightweight helmet: probe, infrared lip camera, microphone | Head-and-transducer support (7 of 8 with text) (7) | UltraFit helmet, 81 TaL speakers [[8]](#ref-8) [later] | standard |
| M06 Processing and decoding | EigenTongues/EigenLips, triphone HMMs (offline); 30 DCT coefficients, DTW (online) | PCA image features with HMMs | – | standard |
| M07 Lexicon and LM | Dialing task grammar over 47 entries (3 commands, 10 digits, 34 names); 10 digit templates | Closed vocabulary | – | standard |
| M08 Output | Word labels; playback of the stored vocalized digit | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 100 random test instructions; recordings posted online | Held-out prompts | – | standard |
| M12 Evaluation | Word accuracy, one test set, one speaker | One speaker per model | – | not reported |
| M13 Device and cost | Battery-powered case; online digit test, a few seconds per utterance | No speed or online test (28) | 96.67-100% online, 60 phrases, EMA, 1.403-3.086 s [[11]](#ref-11) [later] | standard |

## Where the claims outrun the evidence

- Robustness to lighting (Sec. 3.1): the sessions differ only in room lights, with shades open in both, and the 100-instruction test set was drawn at random, apparently from both sessions, so no per-session or cross-session score tests the stated aim.
- "Useful for performing visuo-phonetic speech recognition in online applications" (Sec. 4): online ran whole-word DTW (Sec. 3.2); the phone-based recognizer ran offline only (Sec. 3.1).
- To its credit, the paper posts the dialing recordings, with audio showing silence (Sec. 3.1).

## What the field needs next

- M12: train on one lighting session, test on the other.
- M13: an online test with trial counts, latency and a moving speaker.
- M04: vocalized templates on silent digits before and after feedback, with counts.

## Questions for the authors

- How many online digit trials were run, and how many failed before the 100%?
- How were the 100 test instructions split between the two lighting sessions?
- What does the system weigh, and how long does the battery last?

## Appendix: literature search

- M05, ultrasound-probe-head-stabilization. Inclusion rule: ultrasound tongue-imaging speech decoders (recognition, classification of speech units, or synthesis, with or without lip video), classified by how probe and head are held; phonetics, tongue modelling, contour tracking, biofeedback, corpora without a decoder and reviews excluded; versions merged by title; dated against 2011-06 (prior before 2010-12, [concurrent] 2010-12 to 2011-12). Counts: 7,329 slot-filled; 94 unique studies (keyword matches); 8 prior unique decoders with text: head-and-transducer support 7, helmet 1 [[2]](#ref-2); the 2009 doctoral thesis, cited by the target, has no source text and is counted as a ninth with holding method unstated; 3 [concurrent], all by the same group. Read in full: [[7]](#ref-7), [[2]](#ref-2) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0 (3 seeds).
- M13, articulatory-signal-recognizer-runtime. Inclusion rule: the topic table's population (recognizers that output phones, words or sentences from non-acoustic articulatory or neural signals measured on the speaker; lip-video-only recognizers and acoustic input at test excluded), re-dated against 2011-06 and classified by whether the main text reports recognizer speed or an online test. Counts: 6,075 slot-filled; 287 candidate studies (keyword matches); 28 prior unique included with text, 0 reporting speed or an online test; a 29th without source text, the EMG-controlled web browser of Jorgensen and Binsted (2005) described in [[9]](#ref-9), counted as a live interface without a reported accuracy; lip-video-only recognizers excluded, with real-time lip reading reported in [[10]](#ref-10); [concurrent]: [[4]](#ref-4) reports decoding speed and [[6]](#ref-6) an online phrase test on the same device. Read in full: [[10]](#ref-10), [[9]](#ref-9), [[2]](#ref-2) (prior); [[6]](#ref-6) ([concurrent]); [[11]](#ref-11) (state of the art). Known-item recall 1.0 (3 seeds).
- M04, overt-to-silent-transfer. Inclusion rule: decoders trained only on overt speech applied to silent speech without retraining, any signal; models used only for alignment or initialization excluded; dated against 2011-06. Counts: 5,595 slot-filled; 33 unique studies (keyword matches); 4 prior unique (surface EMG 3, ultrasound and lips 1), 1 [concurrent]. Read in full: [[9]](#ref-9), [[2]](#ref-2) (prior); [[12]](#ref-12) (state of the art). Known-item recall 1.0 (3 seeds).
- Standing anchors: [[3]](#ref-3) (mouthed isolated words, EMG), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP)*, 2011, 89-94. <https://shs.hal.science/halshs-00609106> Target. [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
2. <a id="ref-2"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; same group; earlier helmet and crossed vocalized/silent DTW test; deciding prior for M04, M05, M13. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
3. <a id="ref-3"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). Prior; mouthed isolated-word EMG recognition; standing anchor. [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
4. <a id="ref-4"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Concurrent; same group and helmet type; silent recordings later archived as a benchmark. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md)
5. <a id="ref-5"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge benchmark with deep learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). Later; rescoring of the archived helmet recordings. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md)
6. <a id="ref-6"></a>Denby, B., Cai, J., Roussel, P., Dreyfus, G., Crevier-Buchman, L., Pillot-Loiseau, C., et al. “Tests of an Interactive, Phrasebook-Style Post-Laryngectomy Voice-Replacement System.” *Proc. 17th International Congress of Phonetic Sciences (ICPhS XVII)*, 2011, 572-575. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2011/OnlineProceedings/RegularSession/Denby/Denby.pdf> Concurrent; same group and portable system; online 60-phrase test with counts. [concurrent]
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Prior; same group; fixed head-and-transducer support. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile) [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md)
8. <a id="ref-8"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Later; helmet-mounted ultrasound and lip video across 81 speakers; state of the art for M05. [later] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md)
9. <a id="ref-9"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *Proc. IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; crossed audible/non-audible EMG digit test; deciding prior for M04 and M13. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
10. <a id="ref-10"></a>Saitoh, T., Konishi, R. “A Study of Influence of Word Lip Reading by Change of Frame Rate.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/saitoh10_avsp.html> Prior; reports earlier real-time lip reading; boundary case for M13. [wiki: isca-saitoh10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saitoh10_avsp/article.md)
11. <a id="ref-11"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). Later; online closed-set mouthed phrase test; state of the art for M13. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
12. <a id="ref-12"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus modal multi-speaker speech recognition from ultrasound and video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). Later; modal-trained ultrasound and lip recognizer tested on silent speech; state of the art for M04. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md)
