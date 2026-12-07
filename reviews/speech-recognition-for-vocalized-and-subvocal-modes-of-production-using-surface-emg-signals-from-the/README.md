# Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face

Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., Chen, N., De Luca, C. J. · Interspeech 2008 · 2008 · [doi:10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One model set per mode | One mode per study |  | ● Standard (Unchanged; no cross-mode training.) |
| M02 Teacher signal | Prompted word labels | Prompted labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Speaker-dependent Baum-Welch | Speaker-dependent HMM training |  | ● Standard (Unchanged.) |
| M04 Use-time act | Vocalized, mouthed, rehearsed | One mode per recording | 9 of 16 | ● Standard (9 of 10 recordings with a stated mode use one; 6 unresolved; Maier-Hein et al. 2005 paired audible and non-audible.) |
| M05 Sensing | 11 bar sensors, six regions | One to seven channels | 11 of 16 | ● Standard (11 of 16 recordings state a count, most often three; 5 unresolved; array size not tested.) |
| M06 Decoding | Word HMM; MFCC plus co-activation | HMM recognizer | 7 of 19 | ● Standard (7 of 16 resolved priors use HMMs, 6 neural networks; 3 unresolved; co-activation not ablated.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set of 65 word models.) |
| M08 Output | Word label | Word label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted words, countdown cue | Prompted words |  | ● Standard (Unchanged.) |
| M12 Evaluation | 9 speakers; session-mixed split | Two or more speakers | 10 of 16 | ● Standard (10 of 12 recordings with a stated count test two or more speakers; 1 of 16 holds out a session.) |
| M13 Hardware & limits | Wet sensors, lab, offline | Wet electrodes, offline |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the production mode (M04), the sensor array (M05) and the front end (M06); all three are standard against 16 earlier sEMG recordings (Appendix). The mode comparison follows [[2]](#ref-2), the 11-site array is untested, and the word HMM follows [[3]](#ref-3). The strongest confound is the split: later papers on the same corpus report two recording sessions feeding both training and test [[4]](#ref-4), [[5]](#ref-5), and a held-out session there drops mouthed MFCC-SVM accuracy from 80.77% to 38.85% [[5]](#ref-5). The claim that 92.1% and 86.7% "exceed those reported in the previous literature" (Sec. 5) is unsupported, not refuted: no earlier silent test exceeds 32 words (Appendix), and mouthed digits, 96.7%, match the 97% the authors cite for Maier-Hein and colleagues (Sec. 1). The mental-rehearsal null result is reported with half the training tokens and no stated chance level (Sec. 2.3, Sec. 3.2).

## Against the field, component by component

### M04 Use-time action: three modes in the same speakers

**Usual approach:** 9 of 10 earlier sEMG recordings with a stated mode use one (Appendix); one recorded audible and non-audible digits from the same three speakers [[2]](#ref-2). The paper adds mental rehearsal, with one model set per mode.

**State of the art:** 95.3% on 64 silent words, eight speakers, held-out sessions, EEG plus EMG, pooled pretraining [[6]](#ref-6) [later] (2025), against 86.7% here.

Unlike [[2]](#ref-2) (73.8% for audible models on non-audible data), the target never crosses modes (Sec. 2.3); the mouthed loss is 5.4 points, word error 7.9% to 13.3% (inference). The authors check attention by respiration and trace the opposite claim [[7]](#ref-7) to its subjects' training and feedback (Sec. 4); yet rehearsal had two training tokens per word against four (Sec. 2.3), and chance, 1.5% (inference), is not given. Verdict: standard.

### M05 Sensors: 11 neck and face sites

**Usual approach:** One to seven channels, most often three (4 of 11 earlier recordings with a stated count; Appendix). The paper uses 11 sensors in six regions.

**State of the art:** Four textile channels give 96% on 10 silent words (four subjects pooled, random 80/20 sample split) [[8]](#ref-8) [later] (2025).

It claims more sensors (Sec. 1) but tests no smaller set. The one earlier comparison found 5, 6 and 7 electrodes not significantly different [[2]](#ref-2); on this corpus five sensors per speaker chosen by mutual information gave 80.6% mouthed against 79.7% for all 11 [[4]](#ref-4) [later]. Verdict: standard.

### M06 Processing and decoding: co-activation features, EMG-only detection

**Usual approach:** HMM recognizers, the most common family (7 of 16 resolved papers, neural networks 6; Appendix), such as six-state single-Gaussian word HMMs [[3]](#ref-3). The paper adds pairwise co-activation features from gross-motor EMG (Sec. 2.2.1) and detects words from EMG alone.

**State of the art:** On this corpus and split, fused MFCC and wavelet SVMs reach 95.13% mouthed, against 80.77% for MFCC SVMs [[5]](#ref-5) [later] (2010).

With no feature table (Sec. 2.2.1), the gap to an MFCC HMM on the same corpus and split, 79.7% [[4]](#ref-4), is 7.0 points, confounded by its trigger-based segmentation (inference). Earlier systems cut words by audio [[3]](#ref-3) or push-to-talk [[9]](#ref-9); the EMG detector lowers its threshold until every token is labelled (Sec. 2.2.2), so detection errors go unmeasured. Verdict: standard.

### M12 Evaluation: nine speakers, session-mixed split

**Usual approach:** Two or more speakers (10 of 12 earlier recordings with a stated count); of 16, 5 split within a recording or pool sessions, 1 holds one out, 10 are unstated (Appendix); only [[10]](#ref-10) tested more than nine (ten, per the target).

**State of the art:** 95.3% on 64 silent words, eight speakers, held-out sessions, EEG plus EMG [[6]](#ref-6) [later] (2025); on this corpus a held-out session gave 38.85% against 80.77% with MFCC SVMs [[5]](#ref-5) [later] (2010).

Raugas et al. use the target's own training and test sets: instances 1 and 3 of both sessions train, instance 2 of each tests [[5]](#ref-5); their held-out session is also described as training on part of session two. The one prior with a held-out session lost 21.1 points [[2]](#ref-2) and this corpus 41.9 (inference). With 1 of 16 priors holding out a session (Appendix), it is not behind. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One model set per mode | One mode per study | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompted labels | – | standard |
| M03 Training and adaptation | Speaker-dependent Baum-Welch | Speaker-dependent HMM training | – | standard |
| M04 Use-time action | Vocalized, mouthed, rehearsed | One mode per recording (confirmed 9) | [[6]](#ref-6) (2025): 95.3%, held-out sessions | standard |
| M05 Sensors | 11 bar sensors, six regions | One to seven channels (confirmed 11) | [[8]](#ref-8) (2025): 96%, 4 channels | standard |
| M06 Processing and decoding | Word HMM; MFCC plus co-activation | HMM recognizer (confirmed 7) | [[5]](#ref-5) (2010): 95.13%, same corpus | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted words, countdown cue | Prompted words | – | standard |
| M12 Evaluation | 9 speakers; session-mixed split | Two or more speakers (confirmed 10) | [[6]](#ref-6) (2025): 95.3%, held-out sessions | standard |
| M13 Device and cost | Wet sensors, lab, offline | Wet electrodes, offline | – | standard |

## Where the claims outrun the evidence

- "These recognition rates exceed those reported in the previous literature" (Sec. 5): no earlier silent test exceeds 32 words [[9]](#ref-9), and the cited 97% for mouthed digits [[2]](#ref-2) is within one of 180 test digits of 96.7% here (inference); the other comparators are 60 vocalized Korean words [[11]](#ref-11) [concurrent] and a 108-word, 68% figure (Sec. 1) that matches continuous sentences in [[12]](#ref-12), not the cited [[13]](#ref-13) (inference).
- Sec. 3.1 counts two vocalized digit errors; Table 1 lists three subjects at 95.0%, three errors at 20 test digits each (inference).
- Most of the mouthed loss is assigned to Subject 9 (Sec. 3.1); that 20-point gap is 41% of the summed per-subject loss (Table 1; inference).
- The new-user claim of four repetitions (Sec. 4) rests on session-mixed tests.

## What the field needs next

- M12: mouthed accuracy on a held-out session, chance stated.
- M05: subset search over the 11 sites on held-out sessions.
- M04: vocalized-to-mouthed transfer, and rehearsal with matched training tokens.
- M06: co-activation against MFCCs alone, same HMM.

## Questions for the authors

- Were the tokens recorded in two sessions, and did each test token share its session with training tokens?
- What did MFCCs alone give, and which data chose the features?
- Were digit results decoded over the digit models only (Table 1)?

## Appendix: literature search

**Setting and window.** One population for all four topics: surface-EMG speech recognizers first public before 2008-03 (target first public 2008-09; [concurrent] 2008-03 to 2009-03; [later] after 2009-03), 19 papers after merging versions, 16 recordings. M04, M05 and M12 count recordings: the four Karlsruhe single-speaker reports share one, and the Chan et al. 2001 conference and journal papers (target reference 1) share one, the conference data being "a subset of the data used in the previous study" [[3]](#ref-3); M06 counts papers. Read: Chan et al. 2001 [[3]](#ref-3), Jorgensen et al. 2003 (IJCNN), Manabe et al. 2003 [[14]](#ref-14), Maier-Hein et al. 2005 [[2]](#ref-2), Betts and Jorgensen 2005 (NASA technical memorandum, target reference 2), Jou et al. ICASSP 2006 [[13]](#ref-13), Jou et al. Interspeech 2006 [[12]](#ref-12), Walliczek et al. 2006 [[9]](#ref-9), Jou et al. ICASSP 2007, Wand et al. Interspeech 2007. As the target describes them (Sec. 1): Manabe and Zhang 2004 [[10]](#ref-10), Jorgensen and Binsted 2005 [[7]](#ref-7). As Betts and Jorgensen describe them (their Sec. 2.2): Sugie and Tsunoda 1985 (3 channels, three speakers, finite automaton), Morse 1985 with Morse and O'Brien 1986 (4 channels, two speakers, maximum likelihood), Morse et al. 1991 (neural network), Chan et al. 2002 (fusion of acoustic and EMG recognizers), Kumar et al. 2004 (3 channels, three speakers, neural network); Morse et al. 1989 is listed there without a description. Scheme et al. 2007 (IEEE TBME, cited by [[4]](#ref-4) and [[5]](#ref-5)) is unresolved in all four topics. Same-group priors: no sEMG speech recognizer by Meltzner, Sroka, Heaton, Gilmore, Colby, Roy, Chen or De Luca is first public before 2008-03; Goldstein, Heaton et al. 2004 (IEEE TBME) control an electrolarynx by neck-strap EMG and are not a recognizer; a March 2007 BAE Systems report on the corpus, cited by [[5]](#ref-5), is not public. [concurrent]: [[11]](#ref-11), [[15]](#ref-15). Same boundary in every slot.

**M04 unvoiced-speech-recognition.** Inclusion rule: surface-EMG recognizers before 2008-03 classified by the production modes recorded and tested in the same speakers; imagined-speech EEG, acoustic whisper and murmur recognizers and reviews outside; versions once. Counts (published table, all years): slot-filled 5,595 unique studies; pattern match 506 unique studies. At the target's time (16 recordings): vocalized only 4, silent only 3, sub-auditory or mental rehearsal only 2 (Jorgensen et al. 2003, silent reading with "little if any external movement", and Jorgensen and Binsted 2005, mental rehearsal as the target describes it), vocalized and silent in the same speakers 1, three modes 0, unresolved 6. Usual design: one mode per recording, 9 of 10 resolved. The largest earlier silent vocabulary is 32 words [[9]](#ref-9). Known-item recall of the published table 1.0. Read: [[2]](#ref-2), [[14]](#ref-14); state of the art [[6]](#ref-6).

**M05 facial-emg-channel-layout.** Inclusion rule: surface-EMG recognizers before 2008-03 classified by channel count and by whether count or placement is compared with accuracy. Counts (published table, all years): slot-filled 7,329 unique studies; pattern match 17 unique studies. At the target's time (16 recordings): 1 channel 1, 2 pairs recorded and 1 evaluated 1, 3 channels 4, 4 channels 1, 5 channels 1, 6 channels 1, 7 channels 2, unresolved 5; count compared with accuracy 1. Usual design: one to seven channels, 11 of 16. Known-item recall of the published table 0.0. Read: [[2]](#ref-2), [[3]](#ref-3); [later] [[4]](#ref-4); state of the art [[8]](#ref-8).

**M06 articulatory-signal-speech-recognizer.** Inclusion rule: surface-EMG recognizers before 2008-03 classified by recognizer family and front end. Counts (published table, all years): slot-filled 7,345 unique studies; pattern match 118 unique studies. At the target's time (19 papers): word-level HMM 4, continuous phone HMM 3, neural network 6 (Jorgensen and Binsted 2005 as Betts and Jorgensen describe it), articulatory-feature classifiers 1, maximum likelihood or finite automaton 2, unresolved 3. Usual design: HMM, the most common family, 7 of 16 resolved. Known-item recall of the published table 0.5. Read: [[3]](#ref-3), [[2]](#ref-2); state of the art [[5]](#ref-5).

**M12 emg-decoder-speaker-and-session-count.** Inclusion rule: surface-EMG recognizers before 2008-03 classified by speakers tested and by whether a recording session is held out. Counts (published table, all years): slot-filled 6,960 unique studies; pattern match 126 unique studies. At the target's time (16 recordings): two or more speakers 10, one speaker 2, unresolved 4; held-out session 1, within one recording or pooled random split 5, unresolved 10; two or more speakers with a within-recording or pooled split 3. Usual design: two or more speakers, 10 of 12 resolved. Known-item recall of the published table 0.67. Read: [[2]](#ref-2); [later] [[4]](#ref-4), [[5]](#ref-5); state of the art [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Conference version; the same title appeared in IEEE Engineering in Medicine and Biology Magazine 21 (2002), doi:10.1109/MEMB.2002.1044184 [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
4. <a id="ref-4"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information Analysis for Feature and Sensor Subset Selection in Surface Electromyography Based Speech Recognition.” *Proc. Interspeech 2010*, 2010, 1205-1208. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). [later] [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md) [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md)
5. <a id="ref-5"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [later] [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
6. <a id="ref-6"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Proc. Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md)
7. <a id="ref-7"></a>Jorgensen, C., Binsted, K. “Web Browser Control Using EMG Based Sub Vocal Speech Recognition.” *Proc. 38th Annual Hawaii International Conference on System Sciences (HICSS 2005)*, 2005, 294c. doi:[10.1109/HICSS.2005.683](https://doi.org/10.1109/HICSS.2005.683).
8. <a id="ref-8"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md)
9. <a id="ref-9"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
10. <a id="ref-10"></a>Manabe, H., Zhang, Z. “Multi-stream HMM for EMG-based speech recognition.” *Proc. 26th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2004)*, 2004, 4389-4392. doi:[10.1109/IEMBS.2004.1404221](https://doi.org/10.1109/IEMBS.2004.1404221).
11. <a id="ref-11"></a>Lee, K. “EMG-Based Speech Recognition Using Hidden Markov Models With Global Control Variables.” *IEEE Transactions on Biomedical Engineering*, 2008, 55(3), 930-940. doi:[10.1109/TBME.2008.915658](https://doi.org/10.1109/TBME.2008.915658). [concurrent]
12. <a id="ref-12"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
13. <a id="ref-13"></a>Jou, S., Maier-Hein, L., Schultz, T., Waibel, A. “Articulatory Feature Classification Using Surface Electromyography.” *Proc. IEEE ICASSP 2006*, 2006, I-605-I-608. doi:[10.1109/ICASSP.2006.1660093](https://doi.org/10.1109/ICASSP.2006.1660093). [wiki: doi-10.1109-icassp.2006.1660093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2006.1660093/article.md)
14. <a id="ref-14"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
15. <a id="ref-15"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [concurrent] [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)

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
- [`components/M04/unvoiced-speech-recognition.csv`](../../components/M04/unvoiced-speech-recognition.csv): M04 topic "unvoiced-speech-recognition", every candidate paper with its decision (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- [`components/M05/facial-emg-channel-layout.csv`](../../components/M05/facial-emg-channel-layout.csv): M05 topic "facial-emg-channel-layout", every candidate paper with its decision (7329 slot-filled, 17 pattern match, usual design in 2, 2 read in full)
- [`components/M06/articulatory-signal-speech-recognizer.csv`](../../components/M06/articulatory-signal-speech-recognizer.csv): M06 topic "articulatory-signal-speech-recognizer", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 5 read in full)
- [`components/M12/emg-decoder-speaker-and-session-count.csv`](../../components/M12/emg-decoder-speaker-and-session-count.csv): M12 topic "emg-decoder-speaker-and-session-count", every candidate paper with its decision (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)


## More reviews in Surface EMG

- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams (M06) are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Towards a Practical Silent Speech Recognition System](../towards-a-practical-silent-speech-recognition-system/) (2014). Window and sensor-subset changes are standard (M05, M06); per-speaker window gain conflicts with Table 2; one session per speaker (M12, behind); no stated LM (M07).
- [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/) (2014). Unlabelled MLLR session adaptation (M03) is standard, not ahead: Maier-Hein et al. 2005 adapted without labels; confidence weighting is not ablated and the adaptation list comes from corpus text.
- [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/) (2017). Only new mapping work (M06) is a BLSTM and a 4-way ranking, standard; direct route (M08) unchanged; no silent test (M04) or listener transcription (M12), behind; identity/mood retention unmeasured.
- [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/) (2017). Tests seven laryngectomees where 0 of 35 earlier laryngectomy-motivated decoders did (M12, ahead); subset search standard (M05); 10.3% WER rests on a test-sentence grammar (M07, behind).
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
