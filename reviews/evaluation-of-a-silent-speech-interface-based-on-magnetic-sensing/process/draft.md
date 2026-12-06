# Evaluation of a Silent Speech Interface Based on Magnetic Sensing

Robin Hofe, Stephen R. Ell, Michael J. Fagan, James M. Gilbert, Phil D. Green, Roger K. Moore, Sergey I. Rybchenko. Interspeech 2010, 246-249, 2010. [doi:10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102)

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), magnets glued to lips and tongue read by six dual-axis magnetometers, and the recognizer input (M06), raw field values and their time derivatives fed to whole-word HMMs; both are standard. The sensing design is the group's own 2008 system [[2]](#ref-2), and velocity-only features, absent from the 3 prior articulography recognizers (Appendix), beat position features (98.7% against 88.5% word accuracy, Table 3) for one speaker, one day and one random partition, with no spread reported. The strongest confound is the protocol (M12): the words were spoken aloud with auditory feedback (§3.3, §6.1), sessions were pooled and re-split at random (§4.3), and test words were cut at audio endpoints given to the recognizer (§4.3), so the result measures overt articulation of one speaker, not silent speech. Later PMA work reached 82.72% to 90.97% for three speakers on 71 words [[3]](#ref-3) [later]. The large-vocabulary prospect of §7 is unsupported; the same sensor gave 43.95% phone error on sentences in 2017 [[4]](#ref-4) [later].

## Against the field, component by component

### M05 Sensors: magnets on the articulators

**Usual approach:** Before 2010-03 all 3 prior recognizers in the setting tracked EMA coils and recognised from reconstructed positions [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (pattern match, Appendix). The paper reverses source and sensor and drops position recovery (§2), a design its authors had published in 2008 [[2]](#ref-2) and cite (§1).

**State of the art:** In 2025, head-worn magnetometers without articulator magnets reached 85.95% (SD 6.56%) on 12 silently articulated commands over 9 participants, in a shielded room [[8]](#ref-8) [later]; in 2013 the PMA frame gave 82.72% to 90.97% for three speakers on 71 words [[3]](#ref-3) [later]. Neither is like-for-like with one speaker's 57 overt words.

Without an earth-field reference, head movement (§3.3) is handled by 2-s median subtraction (§3.4); the authors list reference sensors as open work (§6.3). The group's journal report is [concurrent] [[9]](#ref-9). Verdict: standard; the principle predates the paper and one speaker gives no repetition.

### M06 Processing: velocity-only HMM features

**Usual approach:** HMMs were the default for non-acoustic recognizers (10 of 12 prior, pattern match, Appendix); of the 3 prior articulography recognizers, 2 append first and second derivatives to positions [[5]](#ref-5), [[7]](#ref-7), 1 uses positions alone [[6]](#ref-6), and none uses derivatives alone (Appendix). The paper keeps the HMM and feeds raw field values, then their first derivatives alone (Table 2).

**State of the art:** For PMA isolated words the best later result (2013) is 90.97% word accuracy for the speaker the frame was built for, 82.72% and 84.91% for two new speakers (71 words, HMM) [[3]](#ref-3) [later]; in 2017 frame-wise phone classification of sentences gave 43.95% PER from PMA against 32.68% from audio over 6 speakers [[4]](#ref-4) [later].

Errors fell from 131 (Sensor) to 15 (SensorDex) of 1,138 items, an 89% relative reduction (inference), and the authors flag the result for follow-up (§5). Differentiation is a high-pass filter, so it also removes the head-motion offset left by median subtraction (§3.3, §3.4); adding positions back (SensorD) drops accuracy to 96.8% (Table 3), consistent with drift rather than kinematics (inference). Verdict: standard; new against the Appendix population, but one speaker and one partition.

### M12 Evaluation: one overt speaker, pooled sessions

**Usual approach:** At the target time 0 of 5 prior decoders naming laryngectomy as the use tested a laryngectomy user (4 none, 1 unresolved; confirmed, Appendix), and articulography recognizers used one or two speakers with within-corpus folds [[7]](#ref-7), [[5]](#ref-5), as the paper does.

**State of the art:** In 2026 one laryngectomy patient reached 20.2% listener WER on 19 held-out phrases with sEMG synthesis [[10]](#ref-10) [later]; signal, task and metric differ.

The one speaker had normal speech (§3.1) and spoke aloud (§3.3), with auditory feedback, as the authors concede (§6.1). The four same-day sessions were pooled before the random split (§4.1, §4.3), so test folds share sessions with training, and audio endpoints were given to the recognizer (§4.2, §4.3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read words, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Prompt labels | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMM training | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech with auditory feedback | Overt articulation | – | standard |
| M05 Sensors | 7 glued magnets, 6 dual-axis magnetometers | EMA coil tracking with positions (pattern match 3) | 85.95%, 12 silent commands, 9 users, 2025 [[8]](#ref-8) | standard |
| M06 Processing and decoding | Whole-word HMM, field derivatives | HMM on positions plus derivatives (pattern match 2) | 90.97%, PMA, 71 words, 2013 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None, 57-way forced choice | None | – | standard |
| M08 Output | Word labels | Text labels | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Prompt labels, audio-checked | Prompt labels | – | standard |
| M12 Evaluation | One overt speaker, pooled sessions | No laryngectomy participant (confirmed 4) | 20.2% listener WER, laryngectomy, 2026 [[10]](#ref-10) | standard |
| M13 Device and cost | Glued pellets, laboratory recording | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- The 98% of §7 rounds the best of four feature conditions compared on the test folds; no selection data are described (§4.3, §4.4).
- Large-vocabulary reach (§7) has no experiment behind it; 43.95% phone error on sentences [[4]](#ref-4) [later] argues against it.
- Voicing discrimination (bond/pond, Table 4; §6.2) comes from voiced speech, where voicing also changes articulatory timing (inference); b/p confusions stayed at 15.8% over three speakers in 2013 [[3]](#ref-3) [later].
- No chance level is given for the 57-way forced choice (§4.3); it is 1.8% (inference).

## What the field needs next

1. M04 and M12: the 57 words mouthed without voice, endpointed in the sensor signal.
2. M12: test sessions after re-attaching the magnets on another day, and more speakers.
3. M06: velocity-only features against high-pass-filtered field values over several partitions.
4. M05: earth-field reference sensors against median subtraction on the same recordings.

## Questions for the authors

- On which data were the feature conditions and the HMM topology chosen?
- Was the 0 to 200 normalisation computed over all data, test folds included?
- Does the velocity advantage survive when sessions, not random items, are held out?

## Appendix: literature search

Setting for M05 and M06: recognizers that output phones or words as text from measured articulator point tracking (EMA coils, or magnets sensed by magnetometers as in PMA); acoustic input at test, acoustic-to-articulatory inversion, synthesis, talking heads, displays, corpora, tools and reviews excluded; versions merged by title. Prior = first public before 2010-03 (target first public 2010-09); [concurrent] 2010-03 to 2011-03; [later] after 2011-03. The M12 topic keeps the published cross-signal setting, because the user group, not the sensor, defines it. Same-group designs: [[2]](#ref-2) prior (PMA recognizer, the target's reference 4); [[9]](#ref-9) [concurrent] (the target's reference 7, then submitted); [[3]](#ref-3) and [[4]](#ref-4) [later].

- **M05 / articulography-recognizer-sensing.** Inclusion rule: recognizers of phones or words from measured articulator point tracking, classified by sensing principle (EMA coil positions; magnets read by magnetometers without position recovery). Counts: 7,329 slot-filled; 88 unique studies pattern match, each with an include or exclude decision. Prior in the setting: 3 unique studies, EMA coil positions 3 of 3, magnets and magnetometers 0 of 3, unclassified 0. [later] in the setting: 12 unique studies (10 EMA, 2 PMA). Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8). Known-item recall 0.8 (4 of 5 seeds).
- **M06 / articulatory-signal-speech-recognizer.** Inclusion rule: same rule as the existing topic (recognizers of phones, words or sentences from non-acoustic production signals, by recognizer family). Counts: 118 unique studies pattern match; published dated usual design: HMM on frame features, 10 of 12 prior (pattern match). In the setting at 2010-03: HMM 2 of 3, neural network with linear dynamic models 1 of 3; positions plus first and second derivatives 2 of 3, positions alone 1 of 3, derivatives without positions 0 of 3, raw sensor values 0 of 3; unclassified 0. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 0.5.
- **M12 / laryngectomy-participant-silent-speech-evaluation.** Inclusion rule: same rule as the existing topic (non-acoustic decoders whose text names laryngectomy as the intended use, by whether people with a laryngectomy are tested). Counts: 49 unique studies pattern match. At 2010-03: 5 prior unique studies, laryngectomy participant tested 0, none 4, unresolved 1 ([[2]](#ref-2), participant status not stated); [concurrent] 2. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing.bib](evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing.bib).

1. <a id="ref-1"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Target. [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
2. <a id="ref-2"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003).
3. <a id="ref-3"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [later] [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
4. <a id="ref-4"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [later] [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md)
5. <a id="ref-5"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
6. <a id="ref-6"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *Proc. ICSLP 2000*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
7. <a id="ref-7"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
8. <a id="ref-8"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [later] [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
9. <a id="ref-9"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011). [concurrent]
10. <a id="ref-10"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5), e70559. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md)
