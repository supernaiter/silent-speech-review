# Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study

Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. Proc. Interspeech 2015, 2015, pp. 2405-2409. DOI: [10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read sentences, one speaker | Speaker-specific paired recordings |  | ● Standard (From the group's 2014 corpus.) |
| M02 Teacher signal | Paired audio as regression target | Paired audio |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Network mapping 6 new coils onto the 7-coil reference, 50 shadowed sentences | Per-speaker or per-session calibration before the mapping |  | ● Standard (Precedent [@berry2014virtual]; scored on its own calibration sentences.) |
| M04 Use-time act | Silent articulation with real-time synthetic feedback, one speaker | Overt or mouthed speech without feedback |  | ● Standard (Feedback benefit not tested.) |
| M05 Sensing | NDI Wave EMA, 7 coils (reference), 6 coils (test) | EMA midsagittal coils |  | ● Standard (Upper-lip coil dropped in the test session.) |
| M06 Decoding | Causal DNN (10 past frames), MLSA, closed loop on silent articulation | Offline mapping of recorded articulation | 11 of 16 | ▲ Ahead (First direct closed loop from silent articulation measured as articulator motion (Appendix).) |
| M07 Runtime aids | None (open vocabulary) | None in direct synthesis |  | ● Standard (Grammar constraint only in the scoring recognizer.) |
| M08 Output | Whispered-like audio (white-noise excitation) | Vocoder audio |  | ● Standard (Voicing lost; voiced/unvoiced pairs pooled for scoring.) |
| M09 Confirmation | Immediate playback through headphones | Live playback in closed loops |  | ● Standard (Live playback, as in earlier closed loops.) |
| M10 Correction | None | None |  | – Not applicable (Pilot without correction.) |
| M11 Eval reference | Intended item as label; listener forced choice | Intended item |  | ● Standard (Scoring HMMs trained on the same speaker.) |
| M12 Evaluation | Phone HMMs and 10 listeners, forced choice | Listener identification or transcription |  | ● Standard (No open-loop control; item counts not stated.) |
| M13 Hardware & limits | Laboratory EMA, Max/MSP, audio chain under 50 ms | Laboratory articulograph |  | ● Standard (End-to-end delay not measured.) |

</details>

## Verdict

At publication this was the first real-time, frame-by-frame conversion of silently articulated speech, measured as articulator motion, into audible speech: ten listeners identified 56.8% of phones from one speaker's closed-loop output (22-way, chance 7.4%), against 78.8% for the same synthesizer fed reference articulation [[1]](#ref-1), and none of the 16 earlier systems in the Appendix gives a comparable figure; the best later closed-loop result in this setting, the group's four-speaker study, reached 86% for 7 vowels and 49% for 7 voiced consonants on 7-way choices (chance 14%) [[2]](#ref-2). The closed-loop mapping is ahead as a first demonstration; the session calibration is standard. The motivating hypothesis that feedback helps the silent speaker is not tested: there is no open-loop condition (Abstract; Sec. 2.2.2). The authors blame the 22-point loss<!--calc--> mainly on lip features and the missing upper-lip coil (Sec. 4) and also raise the modal-speech calibration (Sec. 3.4); no condition separates them. The novelty sentence of Sec. 1 holds only for non-acoustic articulatory input: frame-wise murmur conversion already ran in real time [[3]](#ref-3), and online playback from silent input had run for digits and phrases [[4]](#ref-4), [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: articulatory-to-acoustic mapping in closed loop

**Usual approach:** 11 of the 16 earlier systems that produce speech audio from a non-acoustic signal map recorded data offline (Appendix), including the group's 2014 network [[6]](#ref-6) and an ultrasound model with real-time operation left to future work [[7]](#ref-7). The paper runs it on 10 past frames, audio chain under 50 ms (Sec. 2.2.2).

**State of the art:** The five earlier closed loops (Appendix) produced vowels from intracortical signals (2009) [[8]](#ref-8), formant speech from hand gestures (2008) [[9]](#ref-9), two vowels in an unfamiliar synthesizer space from articulograph coils (2014) [[10]](#ref-10), or classified silent input and played back recordings: digits after a few seconds (2011) [[4]](#ref-4), phrases from a set of sixty after 1.403 to 3.086 s (2014) [[5]](#ref-5). The best later result from silent articulation is the 2016 follow-up with voiced excitation and four speakers, 86% and 49% on 7-way choices (chance 14%) [[2]](#ref-2), [later]. A 2018 magnetic-sensor app scored speech read aloud [[11]](#ref-11), [later]. Later neural closed loops used scalp EEG [[12]](#ref-12), depth electrodes [[13]](#ref-13) and intracortical arrays at 43.75% median word error [[14]](#ref-14); an offline causal cortical reconstruction reached r = 0.528 [[15]](#ref-15), all [later].

None of the 16 earlier systems (Appendix) converts a speaker's own silent articulator motion frame by frame while the speaker listens; that capability is first shown here. Verdict: ahead (first demonstration). It rests on one speaker, scored by recognizers (49.2%) and listeners (56.8%) (Table 2).

### M03 Calibration: new sensor setup mapped onto the reference session

**Usual approach:** The closest earlier calibration before an articulatory synthesizer is per speaker [[10]](#ref-10); EMG recognizers adapted to a new session with 40 sentences (15.66% WER) [[16]](#ref-16). The paper trains a small network on 50 sentences shadowed in synchrony (Sec. 2.2.1).

**State of the art:** The 2016 follow-up used a linear map across speakers, tested on 10 held-out calibration sentences [[2]](#ref-2), [later]; a [concurrent] 2015 study used Procrustes transforms [[17]](#ref-17).

On the calibration corpus the acoustic recognizer falls from 62.42% with reference articulation to 50.33% after mapping (Table 1), a 19.4% relative loss<!--calc-->. Table 1 is scored on the calibration data the mapping was trained on, drawn from the synthesizer's training corpus, and no held-out split is stated (Sec. 2.2.1, Sec. 3.3), so 50.33% is an upper bound; no linear baseline is given. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read sentences, one speaker | Speaker-specific paired recordings | – | standard |
| M02 Training-only supervision | Paired audio as regression target | Paired audio | – | standard |
| M03 Training and adaptation | Network mapping 6 new coils onto the 7-coil reference, 50 shadowed sentences | Per-speaker or per-session calibration before the mapping | – | standard |
| M04 Use-time action | Silent articulation with real-time synthetic feedback, one speaker | Overt or mouthed speech without feedback | – | standard |
| M05 Sensors | NDI Wave EMA, 7 coils (reference), 6 coils (test) | EMA midsagittal coils | – | standard |
| M06 Processing and decoding | Causal DNN (10 past frames), MLSA, closed loop on silent articulation | Offline mapping of recorded articulation (11) | 86% vowels, 49% voiced consonants, 7-way (chance 14%) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None (open vocabulary) | None in direct synthesis | – | standard |
| M08 Output | Whispered-like audio (white-noise excitation) | Vocoder audio | – | standard |
| M09 Confirmation | Immediate playback through headphones | Live playback in closed loops | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Intended item as label; listener forced choice | Intended item | – | standard |
| M12 Evaluation | Phone HMMs and 10 listeners, forced choice | Listener identification or transcription | – | standard |
| M13 Device and cost | Laboratory EMA, Max/MSP, audio chain under 50 ms | Laboratory articulograph | Audio chain under 30 ms [[2]](#ref-2) | standard |

## Where the claims outrun the evidence

- Sec. 1 says real-time sentence conversion from silent articulation had not been described. Frame-wise murmur-to-whisper conversion ran in real time [[3]](#ref-3), and online systems played back recordings for silent digits, with a co-author [[4]](#ref-4), and mouthed phrases [[5]](#ref-5); none is cited.
- Table 1 isolates the coil-plus-mapping loss on modal speech, but only on training sentences; no condition separates the lost upper-lip coil from mapping error, or silent from modal articulation on the same items (Sec. 4).
- Sec. 4 says the recognizers do not differ on reference data; true for Table 1 (98.01% and 97.68%), but Table 2's reference row is 73.8% (articulatory) against 89.2% (acoustic).
- The 56.8% is forced-choice phone identification with six voiced/unvoiced pairs pooled, 12 consonant categories plus 10 vowels (Sec. 3.1.2), not sentence intelligibility.

## What the field needs next

1. M04 and M06: the same items with and without feedback.
2. M03 and M05: held-out calibration sentences and a synthesizer retrained without the upper-lip coil.
3. M12: open transcription of closed-loop sentences; the follow-up kept forced choice [[2]](#ref-2).
4. M13: measured delay from articulator movement to sound.

## Questions for the authors

- What was the end-to-end delay?
- Was Table 1 scored on the 50 sentences used to train the calibration network?
- Why does the articulatory recognizer reach 98.01% on calibration but 73.8% on real-time reference data?

## Appendix: literature search

Population, one for all slots: systems that produce speech audio from a measured non-acoustic signal (neural, EMG, articulography, ultrasound, video, hand gesture), by direct synthesis or by recognition followed by playback. Candidates: the keyword-matched studies of the causal-synthesis topic table, the point-tracking articulography-to-speech studies, every decoder the target cites, and closed loops found by a main-text keyword search of the whole collection; versions merged by title. Excluded: reviews, inversion, talking heads, recognizers without audio output, and conversion from acoustic input (whisper, non-audible murmur, electrolarynx). Prior: first public before 2015-03; [concurrent] 2015-03 to 2016-03. Prior population: 16 unique studies (10 direct offline, 3 direct closed loop, 2 recognition followed by playback in closed loop, 1 recognition followed by synthesis offline; design labels assigned per study). [Concurrent]: 5, all offline. Every candidate's decision is listed in the audit.

- M06, causal-closed-loop-speech-synthesis. Inclusion rule: studies that synthesize speech acoustics from a non-acoustic signal online, in real time, with the audio played back to the user while or right after they speak; offline studies only when they simulate causal frame-level inference. Topic table counts: 7,345 slot-filled unique studies, 87 keyword-matched unique studies (all years). Closed loops among the 16 prior studies: 5; direct closed loops from silent articulation: 0. Recall check: 85 main-text keyword matches among papers dated up to 2015, all checked by title and abstract; a title search over all dates added the 2014 articulograph interface. Known-item recall: 1.0 for the table's own seeds; for this review's five prior closed loops, 2 of 5 by the table keywords and 5 of 5 after the added search. Deciding priors read: [[10]](#ref-10), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), [[7]](#ref-7), [[3]](#ref-3), [[6]](#ref-6).
- M03, articulatory-speech-model-speaker-session-adaptation. Inclusion rule: models that map a non-acoustic speech signal to speech, text or articulatory output and adapt a trained model to a new speaker or recording session with target data. Topic table counts: 1,526 slot-filled unique studies, 93 keyword-matched unique studies (all years). Within the population above, the calibration precedent read is [[10]](#ref-10); [[17]](#ref-17) is [concurrent]; [[16]](#ref-16) is the recognition precedent the target cites. No design count is given for this slot. Known-item recall of the table's seeds: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). Target. Version of record, ISCA archive. [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md) [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md)
2. <a id="ref-2"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
3. <a id="ref-3"></a>Moriguchi, T., Toda, T., Sano, M., Sato, H., Neubig, G., Sakti, S., et al. “A Digital Signal Processor Implementation of Silent/Electrolaryngeal Speech Enhancement based on Real-Time Statistical Voice Conversion.” *Proc. Interspeech 2013*, 2013, 3072-3076. doi:[10.21437/Interspeech.2013-670](https://doi.org/10.21437/Interspeech.2013-670). [wiki: isca-moriguchi13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13_interspeech/article.md) [wiki: isca-moriguchi13-elsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-moriguchi13-elsp/article.md)
4. <a id="ref-4"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP 2011), Montreal*, 2011. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
5. <a id="ref-5"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul) [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
6. <a id="ref-6"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust Articulatory Speech Synthesis using Deep Neural Networks for BCI Applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications) [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
7. <a id="ref-7"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-articulatory-to-acoustic-mapping-using-phone-based-trajectory-hmm-for-a-silent-speech-int) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md) [wiki: isca-hueber12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12_interspeech/article.md) [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md)
8. <a id="ref-8"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A wireless brain-machine interface for real-time speech synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md)
9. <a id="ref-9"></a>Fels, S., Pritchard, R., Vatikiotis-Bateson, E. “Building a Portable Gesture-to-Audio/Visual Speech System.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/fels08_avsp.html> [wiki: isca-fels08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fels08_avsp/article.md) [wiki: avsp-fels08_divas](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-fels08_divas/article.md)
10. <a id="ref-10"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and Kinematic Characteristics of Vowel Production through a Virtual Vocal Tract in Dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
11. <a id="ref-11"></a>Gonzalez, J. A., Green, P. D. “A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy.” *Revista de Logopedia, Foniatría y Audiología*, 2018, 38, 148-154. doi:[10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004). [later] [wiki: doi-10.1016-j.rlfa.2018.07.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.rlfa.2018.07.004/article.md)
12. <a id="ref-12"></a>Brumberg, J. S., Pitt, K. M., Burnison, J. D. “A Noninvasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2018, 26(5), 874-881. doi:[10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425). [later] [wiki: doi-10.1109-tnsre.2018.2808425](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2018.2808425/article.md)
13. <a id="ref-13"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
14. <a id="ref-14"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
15. <a id="ref-15"></a>Herff, C., Diener, L., Angrick, M., Mugler, E., Tate, M. C., Goldrick, M. A., et al. “Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md) [wiki: pmc-6882773-b2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-b2speech/article.md) [wiki: pmc-6882773-braintospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-braintospeech/article.md)
16. <a id="ref-16"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proc. International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
17. <a id="ref-17"></a>Aryal, S., Gutierrez-Osuna, R. “Articulatory-based conversion of foreign accents with deep neural networks.” *Proc. Interspeech 2015*, 2015, 3385-3389. doi:[10.21437/Interspeech.2015-145](https://doi.org/10.21437/Interspeech.2015-145). [concurrent] [wiki: isca-aryal15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aryal15_interspeech/article.md)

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
- [`components/M03/articulatory-speech-model-speaker-session-adaptation.csv`](../../components/M03/articulatory-speech-model-speaker-session-adaptation.csv): M03 topic "articulatory-speech-model-speaker-session-adaptation", every candidate paper with its decision (1526 slot-filled, 93 pattern match, usual design in 17, 5 read in full)
- [`components/M06/causal-closed-loop-speech-synthesis.csv`](../../components/M06/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)


## More reviews in Other sensors

- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Toward a Silent Speech Interface Based on Unspoken Speech](../toward-a-silent-speech-interface-based-on-unspoken-speech/) (2012). About 40% on five imagined words with a consumer headset, below an earlier 45.5% from block-ordered recordings; this corpus was also block-recorded, so the result does not isolate imagery.
- [Multimodal Deep Learning](../multimodal-deep-learning/) (2011). Best visual-only AVLetters result when published (64.4% vs 58.85%), now well behind (81.85%); the lead comes from audio used only in training, with extra unlabeled data.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
