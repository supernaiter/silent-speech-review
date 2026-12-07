# Towards a Practical Silent Speech Recognition System

Deng, Y., Heaton, J. T., Meltzner, G. S. · Interspeech 2014 · [doi:10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted mouthing, one 2-h session | Prompted read speech |  | ● Standard (Group protocol since 2008.) |
| M02 Teacher signal | Sentence transcripts only | Transcript-only supervision |  | ● Standard (No audio target.) |
| M03 Train / calibrate | Speaker-dependent models, 6 subjects | Speaker-dependent training |  | ● Standard (Authors concede speaker dependence (Sec. 5).) |
| M04 Use-time act | Silent mouthing | Silent mouthing |  | ● Standard (No vocalized condition in this paper.) |
| M05 Sensing | 4 of 8 sensors; monophone screen, SGMM check | Electrode subset selection | 1 of 3 | ● Standard (Proxy ranking before recognition: Sridhar 2010 (read); same-group search by citation; rank check on 3 of 70.) |
| M06 Decoding | Per-speaker window; KALDI triphone, HLDA, SGMM | Window setting; HMM phone units | 16 of 19 | ● Standard (Window comparisons and 50 ms sEMG windows predate it; SGMM transferred unchanged from acoustic ASR.) |
| M07 Runtime aids | Not stated | Use-time constraint | 10 of 12 | ✕ Not reported (No lexicon, grammar or LM named (Secs. 4.1-4.2).) |
| M08 Output | Word sequence text | Text output |  | ● Standard |
| M09 Confirmation | None (offline) | Offline evaluation |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Offline evaluation |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt texts; unseen test words | Prompt text as reference |  | ● Standard (Unseen-word counts given (Table 1).) |
| M12 Evaluation | 6 speakers, one session each | Speaker and session hold-out | 9 of 12 | ▼ Behind (Best comparable work: Wand and Schultz 2011, audible EMG, 2 speakers, trigram LM over 108 test words.) |
| M13 Hardware & limits | 8 wireless sensors, laboratory | Laboratory sEMG acquisition |  | ● Standard (Portable device named as future work; group demonstrated one in 2013.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the front end and recognizer (M06) and sensor set (M05), both standard (Appendix): window comparisons predate it [[2]](#ref-2), [[3]](#ref-3), and this group used 50 ms windows earlier [[4]](#ref-4), [[5]](#ref-5). The per-speaker window gain, 35.8% to 20.0% mean WER (Table 3), does not hold together: subjects 1 and 2 get 7.2% and 23.4%, values absent from the 12-setting grid of Table 2. The 11.2% mean WER comes from one session per speaker with no stated lexicon or language model (M07, not reported); 3 of 12 earlier sEMG recognizers tested held-out speakers or sessions (M12, behind; Appendix). The authors' own 4-point rise for four sensors (Sec. 4.3) is 36% relative if Table 7 shares the Table 6 data (inference), not "little impact" (Abstract).

## Against the field, component by component

### M06 Processing: window choice and recognizer

**Usual approach:** Of 19 prior sEMG speech decoders that state their window (pattern match, passages read, unique studies; Appendix), 16 fix one setting for all speakers, 27 ms with a 10 ms shift in 9, all from one laboratory [[6]](#ref-6), and 50 to 54 ms in 4; 3 compare settings, one known only by citation [[2]](#ref-2), [[3]](#ref-3). The paper picks a window per speaker on validation data (Sec. 3.2); none of the 19, nor any prior full-text hit, does (Appendix). Of 10 prior sEMG phone recognizers, 9 use LDA on stacked frames, 6 tree or bundled units [[7]](#ref-7), none SGMM (Appendix).

**State of the art:** The group's laryngectomy study (2017, [later]; 8 speakers) gets 10.3% WER with per-subject windows and 11.4% with its best fixed setting, 30 ms with 20 ms overlap, a 10 ms shift [[8]](#ref-8): the baseline this paper calls far from optimum, with a 1.1-point gap, not 8.2 (Table 3) (inference). Decoding: 12.2% WER, silent EMG, one speaker (2024, [later]) [[9]](#ref-9).

The authors note "large variability in windowing parameters" and a 54 ms prior (Sec. 3), but not their own 50 ms windows [[5]](#ref-5); the grid stops at 40 ms (Sec. 3.1). In Table 3 the baseline and uniform values for subjects 1 and 2 equal Table 2 cells, but the per-speaker values match none; subject 2's 23.4% lies 4.8 points below the best cell, 28.2% (inference). SGMM lowers WER from 13.7% to 11.2% in all six subjects (Tables 5, 6), as an unchanged acoustic-ASR recipe (Sec. 4.2.4). Verdict: standard, the published M06 yardstick for transferred acoustic-ASR modeling (Appendix).

### M05 Sensors: four of eight by monophone screening

**Usual approach:** Three prior sEMG studies choose electrode subsets (Appendix): mutual-information ranking before recognition, 5 of 11 sensors at 80.6% against 79.6% accuracy with all 11 [[10]](#ref-10); single-channel ranking; and this group's search over subsets, 11 cut to 8 [[11]](#ref-11), known only through the target's citation and the group's later description [[8]](#ref-8). The paper's monophone screen of 70 subsets (Sec. 4.3) is another cheap proxy.

**State of the art:** Hwang et al. (2026, [later]) train all 70 four-channel subsets, best 47.2% WER on EMG-to-speech, one speaker, and find what "greedy or heuristic methods" miss [[12]](#ref-12).

Rank agreement covers 3 of 70 subsets; subjects and test sets are unstated (Table 7). Verdict: standard: proxy ranking predates it [[10]](#ref-10), and the monophone variant is shown once.

### M12 Evaluation: one session per speaker

**Usual approach:** Of 12 prior WER-scored sEMG recognizers, 9 train and test within the same sessions, as here (one two-hour session per subject, Sec. 2.1); 3 test held-out speakers [[7]](#ref-7), [[6]](#ref-6) or sessions [[13]](#ref-13) (Appendix).

**State of the art:** Best comparable work: 21.93% WER on held-out sessions, audible EMG, 2 speakers, trigram language model over 108 test words (2011) [[13]](#ref-13).

Held-out tasks with 36 to 70 unseen words (Table 1) are a strength, though earlier tests did likewise: 35 of 108 decoding words were in training [[14]](#ref-14). One sensor placement covers all data, though the paper cites session-independent work (its references 8, 9). Verdict: behind: 3 earlier recognizers meet it; the best was read.

### M07 Use-time constraint: not stated

**Usual approach:** All 12 prior WER-scored sEMG recognizers state it, 10 a trigram language model over 101 or 108 test words [[15]](#ref-15) (Appendix).

**State of the art:** 12.2% WER with LLM rescoring (2024) [[9]](#ref-9).

No lexicon or language model is named (Secs. 4.1-4.2), though unseen test words need a lexicon. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted mouthing, one 2-h session | Prompted read speech | – | standard |
| M02 Training-only supervision | Sentence transcripts only | Transcript-only supervision | – | standard |
| M03 Training and adaptation | Speaker-dependent models, 6 subjects | Speaker-dependent training | – | standard |
| M04 Use-time action | Silent mouthing | Silent mouthing | – | standard |
| M05 Sensors | 4 of 8 sensors; monophone screen, SGMM check | Search over trained models (by citation), of 3 prior (confirmed 1) | [[12]](#ref-12) (2026): 47.2% WER, all 70 subsets, 1 speaker | standard |
| M06 Processing and decoding | Per-speaker window; KALDI triphone, HLDA, SGMM | One fixed window, of 19 prior (pattern match 16) | [[8]](#ref-8) (2017): 10.3% per-subject vs 11.4% fixed 30 ms / 10 ms shift | standard |
| M07 Lexicon and LM | Not stated | Trigram LM, of 12 prior (confirmed 10) | [[9]](#ref-9) (2024): 12.2% WER, LLM rescoring | not reported |
| M08 Output | Word sequence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Offline evaluation | – | not applicable |
| M10 Correction | None (offline) | Offline evaluation | – | not applicable |
| M11 Reference construction | Prompt texts; unseen test words | Prompt text as reference | – | standard |
| M12 Evaluation | 6 speakers, one session each | Within-session test, of 12 prior (pattern match 9) | [[13]](#ref-13) (2011): 21.93% WER, held-out sessions, audible EMG, 2 speakers | behind |
| M13 Device and cost | 8 wireless sensors, laboratory | Laboratory sEMG acquisition | – | standard |

## Where the claims outrun the evidence

- "[P]ush the state-of-the-art" (Sec. 5) rests on Sec. 1 figures mixing accuracy and WER.
- "[A]t the 10% level" (Sec. 5) names the best subject, 1.4%, not the worst, 22.4% (Table 6).
- Windows were chosen on 199 validation sentences, half of the 398 C and T test sentences; 626 test sentences exceed 600 non-TIMIT utterances (Table 1) (inference).
- Sec. 4.2.3 calls Table 5 "Table 6"; Table 6 says MLLR, the text MLLT; the SGMM gain is 18.5% (Sec. 4.2.4) but 18.2% from the means (inference).
- A portable device is future work (Sec. 5); the group showed one in 2013 [[16]](#ref-16).

## What the field needs next

- M12: a re-attached session decoded with first-session models.
- M06: windows chosen on sentences disjoint from the tests.
- M05: SGMM scores for all 70 subsets.
- M07: the lexicon and language model.

## Questions for the authors

- Which window did each speaker get, scored on which data?
- Which subjects and tasks produce Table 7?

## Appendix: literature search

Setting for all topics: speech decoders (recognition or synthesis) from non-acoustic speech-production signals measured on the speaker; lip-video-only and acoustic-microphone systems excluded. Counts use the surface-EMG subset, the target's task; novelty is checked across the setting and against the acoustic-ASR lineage a component came from. Same-group papers count as separate prior designs; versions are merged. Dated population: prior = first public before 2014-03 (target first public 2014-09); [concurrent] 2014-03 to 2015-03; [later] after 2015-03.

**M06 emg-feature-window-parameters** (new). Inclusion rule: surface-EMG speech decoders whose full text states the analysis window and shift, classified as one fixed setting, a comparison of settings, or a per-speaker setting chosen on held-out data; non-decoders, audio-side settings, theses and reviews excluded. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 126 unique studies; full-text design patterns: window comparison 11, per-speaker window 1, long window 13, short window 10; known-item recall 0.5. At the target's time: 19 prior decoders: one fixed setting 16 (27 ms / 10 ms 9, all one laboratory; 50-54 ms 4; other 3), comparison of settings 3 (one, Lam et al. 2005, known only by citation in a 2010 thesis; the thesis is excluded as a decoder, the study it describes is counted), per-speaker choice 0; 0 unclassified. Full-text pattern for per-speaker or adaptive window selection over every wiki source text: 3 unique hits, the target, its [later] 2017 successor and one MRI study; 0 prior. Same group named by citation, window unclassified: Meltzner et al. EMBC 2011, Deng et al. MILCOM 2012 (target references 10 and 15). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); window passages of the other 13; state of the art [[8]](#ref-8).

**M06 articulatory-recognizer-unit-and-context-modeling** (published table, extended). Inclusion rule: recognizers of phones, words or sentences from non-acoustic speech-production signals, classified by acoustic-model unit design; acoustic-input and lip-video-only recognizers excluded. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 118 unique studies; known-item recall 0.75. At the target's time: 10 prior sEMG phone recognizers: LDA over stacked frames 9, decision-tree or bundled context-dependent units 6, SGMM 0, 0 unclassified (full-text pattern over the whole wiki: first in the target, then [later] work from 2016). Read: [[3]](#ref-3), [[6]](#ref-6), LDA and unit passages of the other 8; state of the art [[9]](#ref-9).

**M05 emg-speech-electrode-subset** (published table, extended). Inclusion rule: surface-EMG speech studies that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen; fixed arrays, data subsets, reviews and non-speech studies excluded. Ledger counts (all years): slot-filled 7,329 unique studies; pattern match 42 unique studies. At the target's time: 3 prior studies: search over trained models 1 [[11]](#ref-11), known only by citation, design as described in [[8]](#ref-8); single-channel ranking 1 (Jou et al. ICASSP 2006); mutual-information ranking 1 [[10]](#ref-10); cheaper-model screening 0; 0 unclassified. Read: [[10]](#ref-10); state of the art [[12]](#ref-12).

**M07 emg-recognition-grammar-and-language-model** (published table, extended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint their full text names. Ledger counts (all years): slot-filled 119 unique studies; pattern match 64 unique studies; known-item recall 0.67. At the target's time: 12 prior WER-scored sEMG recognizers: trigram Broadcast News language model over a word list 10, word list with no named model 1, isolated-word classification 1, grammar 0, not stated 0. Same group named by citation, unclassified: Meltzner et al. EMBC 2011, Deng et al. MILCOM 2012. Isolated-word accuracy studies of the same group (2008, 2009) and its 2013 demonstration excluded. Read: [[15]](#ref-15); the other 11 as classified in the published table; state of the art [[9]](#ref-9).

**M12 emg-decoder-speaker-and-session-count** (published table, extended). Inclusion rule: surface-EMG speech decoders classified by how many speakers are tested and whether a held-out speaker or re-attached session is tested; reviews and non-decoders excluded; versions once. Ledger counts (all years): slot-filled 6,960 unique studies; pattern match 126 unique studies; known-item recall 0.67. At the target's time, within the 12 WER-scored recognizers of M07: held-out speakers 2 [[7]](#ref-7), [[6]](#ref-6), held-out sessions 1 [[13]](#ref-13) (audible EMG, 2 speakers), within-session test 9, 0 unclassified; the target cites [[13]](#ref-13) and Maier-Hein et al. 2005 (session-independent). Same group named by citation, unclassified: EMBC 2011, MILCOM 2012. [concurrent]: Wand et al. 2014, session-independent test on a 2,102-word list. Read: [[13]](#ref-13), [[7]](#ref-7), [[6]](#ref-6), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
2. <a id="ref-2"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
3. <a id="ref-3"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
5. <a id="ref-5"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md)
6. <a id="ref-6"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
7. <a id="ref-7"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009, Porto*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
8. <a id="ref-8"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
9. <a id="ref-9"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
10. <a id="ref-10"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information analysis for feature and sensor subset selection in surface electromyography based speech recognition.” *Proc. Interspeech 2010*, 2010. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md) [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md)
11. <a id="ref-11"></a>Colby, G., Heaton, J. T., Gilmore, L. D., Sroka, J., Deng, Y., Cabrera, J., et al. “Sensor Subset Selection for Surface Electromyography Based Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2009)*, 2009, 473-476. doi:[10.1109/ICASSP.2009.4959623](https://doi.org/10.1109/ICASSP.2009.4959623).
12. <a id="ref-12"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
13. <a id="ref-13"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
14. <a id="ref-14"></a>Jou, S. S., Schultz, T., Waibel, A. “Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture.” *Proc. IEEE ICASSP 2007*, 2007, 401-404. doi:[10.1109/ICASSP.2007.366934](https://doi.org/10.1109/ICASSP.2007.366934). [wiki: doi-10.1109-icassp.2007.366934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2007.366934/article.md)
15. <a id="ref-15"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proceedings of the 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-Interface 2010)*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
16. <a id="ref-16"></a>Meltzner, G. S., Heaton, J. T., Deng, Y. “The MUTE Silent Speech Recognition System.” *Proc. Interspeech 2013 (Show and Tell)*, 2013. <https://www.isca-archive.org/interspeech_2013/meltzner13_interspeech.html> [wiki: isca-meltzner13-mute](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner13-mute/article.md) [wiki: isca-meltzner13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner13_interspeech/article.md)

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
- [`components/M05/emg-speech-electrode-subset.csv`](../../components/M05/emg-speech-electrode-subset.csv): M05 topic "emg-speech-electrode-subset", every candidate paper with its decision (7329 slot-filled, 42 pattern match, usual design in 10, 4 read in full)
- [`components/M06/articulatory-recognizer-unit-and-context-modeling.csv`](../../components/M06/articulatory-recognizer-unit-and-context-modeling.csv): M06 topic "articulatory-recognizer-unit-and-context-modeling", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 6 read in full)
- [`components/M06/emg-feature-window-parameters.csv`](../../components/M06/emg-feature-window-parameters.csv): M06 topic "emg-feature-window-parameters", every candidate paper with its decision (7345 slot-filled, 126 pattern match, usual design in 16, 7 read in full)
- [`components/M07/emg-recognition-grammar-and-language-model.csv`](../../components/M07/emg-recognition-grammar-and-language-model.csv): M07 topic "emg-recognition-grammar-and-language-model", every candidate paper with its decision (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)
- [`components/M12/emg-decoder-speaker-and-session-count.csv`](../../components/M12/emg-decoder-speaker-and-session-count.csv): M12 topic "emg-decoder-speaker-and-session-count", every candidate paper with its decision (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)


## More reviews in Surface EMG

- [Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation](../towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation/) (2014). Unlabelled MLLR session adaptation (M03) is standard, not ahead: Maier-Hein et al. 2005 adapted without labels; confidence weighting is not ablated and the adaptation list comes from corpus text.
- [EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals](../emg-to-speech-direct-generation-of-speech-from-facial-electromyographic-signals/) (2017). Only new mapping work (M06) is a BLSTM and a 4-way ranking, standard; direct route (M08) unchanged; no silent test (M04) or listener transcription (M12), behind; identity/mood retention unmeasured.
- [Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy](../silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy/) (2017). Tests seven laryngectomees where 0 of 35 earlier laryngectomy-motivated decoders did (M12, ahead); subset search standard (M05); 10.3% WER rests on a test-sentence grammar (M07, behind).
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.
- [Development of sEMG sensors and algorithms for silent speech recognition](../development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/) (2018). Sensors, HMM decoder and class grammar are standard; the 8.9% WER is five of six subjects of the authors' uncited 2014 table (six-subject mean 11.2%).
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams (M06) are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
