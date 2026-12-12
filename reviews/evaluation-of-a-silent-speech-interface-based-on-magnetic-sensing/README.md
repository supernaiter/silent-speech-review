# Evaluation of a Silent Speech Interface Based on Magnetic Sensing

Robin Hofe, Stephen R. Ell, Michael J. Fagan, James M. Gilbert, Phil D. Green, Roger K. Moore, Sergey I. Rybchenko. Interspeech 2010, 246-249, 2010. [doi:10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read words, parallel audio | Overt speech with parallel audio |  | ● Standard (Random order (§4.1).) |
| M02 Teacher signal | Prompt labels | Prompt or transcript labels |  | ● Standard (Two relabelled (§4.2).) |
| M03 Train / calibrate | Speaker-dependent HMM training | Speaker-dependent training |  | ● Standard (No calibration protocol.) |
| M04 Use-time act | Overt speech with auditory feedback | Overt articulation |  | ● Standard (No silent condition (§3.3).) |
| M05 Sensing | 7 glued magnets, 6 dual-axis magnetometers | EMA coil tracking with positions | 4 of 5 | ● Standard (Patent 2005 (§2), [@fagan2008development].) |
| M06 Decoding | Whole-word HMM, field derivatives | HMM on positions plus derivatives | 3 of 4 | ● Standard (98.7% vs 88.5%, one speaker (Table 3).) |
| M07 Runtime aids | None, 57-way forced choice | None |  | ● Standard (Closed set (§4.3).) |
| M08 Output | Word labels | Text labels |  | ● Standard (Proposed uses untested.) |
| M09 Confirmation | None, offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | None, offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt labels, audio-checked | Prompt labels |  | ● Standard (Audio-checked labels (§4.2).) |
| M12 Evaluation | One overt speaker, pooled sessions | No laryngectomy participant | 5 of 6 | ● Standard (Audio endpoints given (§4.3).) |
| M13 Hardware & limits | Glued pellets, laboratory recording | Laboratory articulography |  | ● Standard (Implants proposed only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), magnets glued to lips and tongue read by six dual-axis magnetometers, and the recognizer input (M06), raw field values and their time derivatives fed to whole-word HMMs; both are standard. The sensing design goes back to the group's 2005 patent application (§2) and earlier recognizer [[2]](#ref-2), and first derivatives alone beat the raw field values, which the authors treat as positions (98.7% against 88.5% word accuracy, Table 3; §6.2), for one speaker, one day and one random partition. The strongest confound is the protocol (M12), much of it stated by the authors: the words were spoken aloud with auditory feedback (§3.3, §6.1), sessions were pooled and re-split (§4.3), and audio endpoints were given to the recognizer (§4.3, §6.1), so the result measures overt articulation of one speaker, not silent speech. The journal version later reported 98.80% against 99.70% for audio on the same 57 words [[3]](#ref-3) [later], and three speakers reached 82.72% to 90.97% on 71 words with a vocabulary grammar [[4]](#ref-4) [later]. The large-vocabulary prospect of §7 is unsupported; the same sensing principle gave 43.95% frame-wise phone error on sentences in 2017 [[5]](#ref-5) [later].

## Against the field, component by component

### M05 Sensors: magnets on the articulators

**Usual approach:** Before 2010-03, 4 of 5 classified prior recognizers in the setting tracked EMA coils and recognised from positions [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); the fifth is the group's own magnet recognizer [[2]](#ref-2) (confirmed, Appendix). The paper keeps that principle without position recovery (§2).

**State of the art:** Within the setting, the PMA frame gave 82.72% to 90.97% (WordRec) for three speakers on 71 words in 2013 [[4]](#ref-4) [later], and an intra-oral PMA unit 75.7% on connected digits for one speaker in 2016, below its predecessor [[10]](#ref-10) [later]. Outside it, magnetometers without articulator magnets reached 85.95% on 12 silent commands over 9 participants in 2025 [[11]](#ref-11) [later]. None is like-for-like with one speaker's overt words.

Reference sensors and pellet placement are the authors' own future work (§6.3). The group's journal report is [concurrent] [[12]](#ref-12). Verdict: standard; the principle predates the paper and one speaker gives no repetition.

### M06 Processing: velocity-only HMM features

**Usual approach:** HMMs were the default for non-acoustic recognizers (14 of 16 prior at 2010-03, Appendix). Of the 4 prior articulography recognizers with a classified feature design, 3 add derivatives to positions [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9) and 1 uses positions alone [[8]](#ref-8); none of the 4 uses derivatives alone, and 2 are unresolved (Appendix). The paper feeds raw field values, then first derivatives alone (Table 2).

**State of the art:** On the target's 57 words the journal version reported 98.80% against 99.70% for audio [[3]](#ref-3) [later], as cited in [[13]](#ref-13) [later]. In 2017 frame-wise phone classification of sentences gave 43.95% PER against 32.68% from audio over 6 speakers [[5]](#ref-5) [later].

Errors fell from 131 (Sensor) to 15 (SensorDex) of 1,138 items, 89% fewer<!--calc-->; the authors flag this for follow-up (§5). Two explanations compete with kinematics: differentiation also removes head-motion offset left by median subtraction (§3.3, §3.4), and SensorDex halves SensorD's vector from 24 to 12 for single-Gaussian models (Table 2)<!--calc-->. The group's 2013 study went back to positions plus first derivatives [[4]](#ref-4). Verdict: standard; one speaker and one partition.

### M12 Evaluation: one overt speaker, pooled sessions

**Usual approach:** At the target time 0 of 6 prior decoders naming laryngectomy as the use tested a laryngectomy user (5 none, 1 unresolved; confirmed, Appendix), and articulography recognizers used one or two speakers with within-corpus folds [[9]](#ref-9), [[7]](#ref-7); the paper follows both.

**State of the art:** In 2026 one laryngectomy patient reached 20.2% listener WER on 19 held-out phrases with sEMG synthesis [[14]](#ref-14) [later]; signal, task and metric differ.

The authors state the single speaker (§3.1), same-day sessions keeping the pellets in place (§4.1), pooling to cancel drift (§4.3), and the feedback and endpointing issues (§6.1). Left out: test folds share sessions and pellets with training, and the McNemar tests (§5) use one partition, so no spread is reported. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read words, parallel audio | Overt speech with parallel audio | – | standard |
| M02 Training-only supervision | Prompt labels | Prompt or transcript labels | – | standard |
| M03 Training and adaptation | Speaker-dependent HMM training | Speaker-dependent training | – | standard |
| M04 Use-time action | Overt speech with auditory feedback | Overt articulation | – | standard |
| M05 Sensors | 7 glued magnets, 6 dual-axis magnetometers | EMA coil tracking with positions (confirmed 4) | 82.72-90.97% WordRec, 3 speakers, 2013 [[4]](#ref-4) | standard |
| M06 Processing and decoding | Whole-word HMM, field derivatives | HMM on positions plus derivatives (confirmed 3) | 98.80% vs 99.70% audio, 57 words [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None, 57-way forced choice | None | – | standard |
| M08 Output | Word labels | Text labels | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Prompt labels, audio-checked | Prompt labels | – | standard |
| M12 Evaluation | One overt speaker, pooled sessions | No laryngectomy participant (confirmed 5) | 20.2% listener WER, laryngectomy, 2026 [[14]](#ref-14) | standard |
| M13 Device and cost | Glued pellets, laboratory recording | Laboratory articulography | – | standard |

## Where the claims outrun the evidence

- §7 states 98% for the best of four feature conditions compared on the test folds; no selection data are described (§4.3, §4.4).
- Large-vocabulary reach (§7) is untested; 43.95% frame-wise phone error [[5]](#ref-5) [later] argues against it.
- Voicing discrimination (bond/pond, Table 4; §6.2) comes from voiced speech, where voicing also changes articulatory timing<!--calc-->; the group later found that PMA carries little voicing information [[13]](#ref-13) [later].
- No chance level is given for the 57-way forced choice (§4.3); it is 1.8%<!--calc-->.

## What the field needs next

1. M12: test sessions recorded after re-attaching the magnets on another day, beyond the speakers and patients planned in §3.1.
2. M06: velocity-only features against high-pass-filtered field values and against SensorD at matched dimension, over several partitions.
3. M04: the silent trials planned in §6.1, endpointed in the sensor signal.

## Questions for the authors

- On which data were the feature conditions and the HMM topology chosen?
- Does the velocity advantage survive when sessions, not random items, are held out?

## Appendix: literature search

Setting for M05 and M06: recognizers that output phones or words as text from measured articulator point tracking (EMA coils, or magnets sensed by magnetometers as in PMA); acoustic input at test, acoustic-to-articulatory inversion, synthesis, talking heads, displays, corpora, tools and reviews excluded; versions merged by title. Prior = first public before 2010-03 (target first public 2010-09); [concurrent] 2010-03 to 2011-03; [later] after 2011-03. The M12 topic keeps a cross-signal setting, because the user group, not the sensor, defines it. Same-group designs: the 2005 patent application (the target's reference 3, §2) and [[2]](#ref-2) (first public 2007-06; reference 4) prior; [[12]](#ref-12) [concurrent] (reference 7, then submitted); [[3]](#ref-3), [[4]](#ref-4), [[13]](#ref-13), [[10]](#ref-10) and [[5]](#ref-5) [later].

- **M05 / articulography-recognizer-sensing.** Inclusion rule: recognizers of phones or words from measured articulator point tracking, classified by sensing principle (EMA coil positions; magnets read by magnetometers without position recovery). Counts: 7,329 slot-filled; 88 unique studies pattern match, each with an include or exclude decision, plus [[6]](#ref-6), [[2]](#ref-2) and [[15]](#ref-15) from the reference lists of the target and of [[7]](#ref-7). Prior in the setting: 6 unique studies; EMA coil positions 4, magnets and magnetometers 1, unclassified 1 ([[15]](#ref-15)). [[8]](#ref-8) is included because it also models measured EMA traces (§1); Demange 2011 and Molina 2011 are excluded (acoustic input at test). [later] in the setting: 11 unique studies (8 EMA, 3 PMA). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10). Known-item recall 0.8 (4 of 5 seeds).
- **M06 / articulatory-signal-speech-recognizer.** Inclusion rule: recognizers of phones, words or sentences from non-acoustic production signals measured on the speaker, by recognizer family. Counts: 118 unique studies pattern match; at 2010-03, HMM 14 of 16 prior (pattern match). In the setting: HMM 3 and linear dynamic models 1 of 4 classified; positions plus derivatives 3, positions alone 1, derivatives alone 0; unresolved 2 ([[2]](#ref-2), [[15]](#ref-15)). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[13]](#ref-13), [[5]](#ref-5). Known-item recall 0.5.
- **M12 / laryngectomy-participant-silent-speech-evaluation.** Inclusion rule: non-acoustic decoders whose text names laryngectomy as the intended use, by whether people with a laryngectomy are tested. Counts: 49 unique studies pattern match. At 2010-03: 6 prior unique studies, laryngectomy participant tested 0, none 5, unresolved 1 ([[2]](#ref-2), participant status not stated); [concurrent] 1. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). Target. [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
2. <a id="ref-2"></a>Fagan, M. J., Ell, S. R., Gilbert, J. M., Sarrazin, E., Chapman, P. M. “Development of a (silent) speech recognition system for patients following laryngectomy.” *Medical Engineering & Physics*, 2008, 30(4), 419-425. doi:[10.1016/j.medengphy.2007.05.003](https://doi.org/10.1016/j.medengphy.2007.05.003).
3. <a id="ref-3"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Small-vocabulary speech recognition using a silent speech interface based on magnetic sensing.” *Speech Communication*, 2013, 55(1), 22-32. doi:[10.1016/j.specom.2012.02.001](https://doi.org/10.1016/j.specom.2012.02.001). [later]
4. <a id="ref-4"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [later] [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Cheah, L. A., Green, P. D., Gilbert, J. M., Ell, S. R., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing and Deep Learning for a Phonetically Rich Vocabulary.” *Proc. Interspeech 2017*, 2017, 3986-3990. doi:[10.21437/Interspeech.2017-802](https://doi.org/10.21437/Interspeech.2017-802). [later] [wiki: isca-gonzalez17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_interspeech/article.md) [wiki: isca-gonzalez17_pmassl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17_pmassl/article.md) [wiki: isca-gonzalez17-magdeep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez17-magdeep/article.md)
6. <a id="ref-6"></a>Zlokarnik, I. “Adding articulatory features to acoustic features for automatic speech recognition.” *The Journal of the Acoustical Society of America*, 1995, 97(5 Supplement), 3246. doi:[10.1121/1.411699](https://doi.org/10.1121/1.411699). Meeting abstract.
7. <a id="ref-7"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
8. <a id="ref-8"></a>Frankel, J., Richmond, K., King, S., Taylor, P. “An automatic speech recognition system using neural networks and linear dynamic models to recover and model articulatory traces.” *Proc. ICSLP 2000*, 2000, 4, 254-257. doi:[10.21437/ICSLP.2000-799](https://doi.org/10.21437/ICSLP.2000-799). [wiki: isca-frankel00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-frankel00_icslp/article.md)
9. <a id="ref-9"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
10. <a id="ref-10"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Gilbert, J. M., Ell, S. R., Green, P. D., et al. “Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS 2016)*, 2016, 108-116. doi:[10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116). [later] [wiki: doi-10.5220-0005824501080116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005824501080116/article.md) [wiki: doi-10.1007-978-3-319-54717-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54717-6/article.md)
11. <a id="ref-11"></a>Dash, D., Kittle, E., Gerrard, I., Csaky, R., Gonzalez, G., Taylor, D., et al. “Silent Speech Recognition with Wearable Magnetometers.” *bioRxiv*, 2025. doi:[10.1101/2025.08.04.668236](https://doi.org/10.1101/2025.08.04.668236). [later] [wiki: doi-10.1101-2025.08.04.668236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.04.668236/article.md)
12. <a id="ref-12"></a>Gilbert, J. M., Rybchenko, S. I., Hofe, R., Ell, S. R., Fagan, M. J., Moore, R. K., et al. “Isolated word recognition of silent speech using magnetic implants and sensors.” *Medical Engineering & Physics*, 2010, 32(10), 1189-1197. doi:[10.1016/j.medengphy.2010.08.011](https://doi.org/10.1016/j.medengphy.2010.08.011). [concurrent]
13. <a id="ref-13"></a>Gonzalez, J. A., Cheah, L. A., Bai, J., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Analysis of Phonetic Similarity in a Silent Speech Interface based on Permanent Magnetic Articulography.” *Proc. Interspeech 2014*, 2014, 1018-1022. doi:[10.21437/Interspeech.2014-266](https://doi.org/10.21437/Interspeech.2014-266). [later] [wiki: isca-gonzalez14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14_interspeech/article.md) [wiki: isca-gonzalez14-pma](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gonzalez14-pma/article.md)
14. <a id="ref-14"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5), e70559. doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559). [later] [wiki: doi-10.1002-lio2.70559](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-lio2.70559/article.md) [wiki: pmc-13537912-larysemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-larysemg/article.md) [wiki: pmc-13537912-semg-larynx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semg-larynx/article.md) [wiki: pmc-13537912-semglar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13537912-semglar/article.md)
15. <a id="ref-15"></a>Frankel, J., King, S. “ASR - articulatory speech recognition.” *Proc. Eurospeech 2001*, 2001, 599-602. doi:[10.21437/Eurospeech.2001-159](https://doi.org/10.21437/Eurospeech.2001-159).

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
- [`components/M05/articulography-recognizer-sensing.csv`](../../components/M05/articulography-recognizer-sensing.csv): M05 topic "articulography-recognizer-sensing", every candidate paper with its decision (7329 slot-filled, 88 pattern match, usual design in 3, 6 read in full)
- [`components/M06/articulatory-signal-speech-recognizer.csv`](../../components/M06/articulatory-signal-speech-recognizer.csv): M06 topic "articulatory-signal-speech-recognizer", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 5 read in full)
- [`components/M12/laryngectomy-participant-silent-speech-evaluation.csv`](../../components/M12/laryngectomy-participant-silent-speech-evaluation.csv): M12 topic "laryngectomy-participant-silent-speech-evaluation", every candidate paper with its decision (6960 slot-filled, 49 pattern match, usual design in 35, 38 read in full)


## More reviews in Lip & face video

- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/) (2010). No shared measure: a live lip-motion gate for speech recognition that matched its audio-only detector in mall noise and lost 8 points in office noise; the detector itself is never scored.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
