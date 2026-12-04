# Towards a Practical Silent Speech Recognition System

Deng, Y., Heaton, J. T., Meltzner, G. S. · Interspeech 2014 · [doi:10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296)

## Verdict

The paper [[1]](#ref-1) changes the front end and recognizer (M06) and the sensor set (M05); both are standard (Appendix): window comparisons predate it [[2]](#ref-2), [[3]](#ref-3), and this group already used 50 ms sEMG windows [[4]](#ref-4), [[5]](#ref-5). The per-speaker window gain, 35.8% to 20.0% mean WER (Table 3), does not hold together: the chosen settings give 7.2% and 23.4% for subjects 1 and 2, values absent from the 12-setting grid of Table 2. The 11.2% mean WER comes from one session per speaker with no stated language model (M07, not reported), while 3 of 12 earlier sEMG recognizers tested held-out speakers or sessions (M12, behind; Appendix). Four sensors raise WER from 11.2% to 15.2%, 36% relative (inference), not "little impact" (Abstract).

## Against the field, component by component

### M06 Processing: window choice and recognizer

**Usual approach:** Of 19 prior sEMG speech decoders that state their window (pattern match, passages read, unique studies; Appendix), 16 fix one setting for all speakers: 27 ms with a 10 ms shift in 9, all from one laboratory [[6]](#ref-6), 50 to 54 ms in 4; 3 compare settings [[2]](#ref-2), [[3]](#ref-3). The paper picks a window per speaker from a 12-setting grid (Sec. 3.2), which none of the 19 does (Appendix). Decision-tree units and LDA each appear in 4 of 10 prior sEMG phone recognizers [[7]](#ref-7); SGMM in none in the setting (Appendix).

**State of the art:** The group's laryngectomy study (2017, [later]) gets 10.3% WER with per-subject windows against 11.4% for the best fixed 30 ms / 20 ms setting [[8]](#ref-8), a 1.1-point gap (inference), not the 8.2 points of Table 3 (inference). Decoding: 12.2% WER, one speaker, open vocabulary (2024, [later]) [[9]](#ref-9), not comparable with 11.2% on 88- to 167-word tasks (Table 1).

That sEMG needs "a long window and/or window shift" (Sec. 3.1) restates the group's 2009 setup, 50 ms windows at 40 frames/s against 25 ms at 100 for audio [[5]](#ref-5); the grid stops at 40 ms (Sec. 3.1). In Table 3 the baseline and uniform values for subjects 1 and 2 equal Table 2 cells, but the per-speaker values match none, and subject 2's 23.4% lies 4.8 points below the best cell, 28.2% (inference). SGMM lowers WER from 13.7% to 11.2%, in all six subjects (Tables 5, 6), but is the acoustic-ASR recipe used unchanged (Sec. 4.2.4). Verdict: standard, by the yardstick the published M06 verdicts apply to transferred acoustic-ASR modeling (Appendix).

### M05 Sensors: four of eight by monophone screening

**Usual approach:** Three prior sEMG studies choose electrode subsets (Appendix): a search over trained models by this group, 11 sensors cut to 8 [[10]](#ref-10), single-channel ranking, and mutual-information ranking, 80.6% against 79.6% accuracy with all 11 [[11]](#ref-11). The paper screens 70 subsets with a monophone model and checks three with SGMM (Sec. 4.3), which none of the 3 priors does (Appendix).

**State of the art:** Hwang et al. (2026, [later]) train a model for each of the 70 four-channel subsets, best 47.2% WER on EMG-to-speech, one speaker, and find subsets that "greedy or heuristic methods" miss [[12]](#ref-12).

The rank agreement covers 3 of 70 subsets, with subjects and test sets unstated (Table 7). Verdict: standard: the search is the group's 2009 design [[10]](#ref-10), and the shortcut is shown once.

### M12 Evaluation: one session per speaker

**Usual approach:** Of 12 prior WER-scored sEMG recognizers, 9 are not classified as testing a held-out speaker or session and 3 are [[7]](#ref-7), [[6]](#ref-6), [[13]](#ref-13) (Appendix). Each subject here recorded one two-hour session (Sec. 2.1).

**State of the art:** 21.93% WER on held-out sessions, 108 test words (2011) [[13]](#ref-13); 12.2% on one speaker today (2024) [[9]](#ref-9).

Held-out tasks with 36 to 70 unseen words (Table 1) are a strength, though earlier tests also held words out: 35 of 108 decoding words were in training [[14]](#ref-14). One sensor placement covers all data, so the 11.2% excludes re-attachment. Sec. 5 concedes speaker dependence only. Verdict: behind (best comparable work): 3 earlier recognizers meet the condition; the best was read.

### M07 Use-time constraint: not stated

**Usual approach:** 10 of 12 prior WER-scored sEMG recognizers use a trigram Broadcast News language model over 101 or 108 test words [[15]](#ref-15) (Appendix).

**State of the art:** LLM rescoring, 12.2% WER (2024) [[9]](#ref-9).

No lexicon or language model is named (Secs. 4.1-4.2), though unseen test words need one. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted mouthing, one 2-h session | Prompted read speech | – | standard |
| M02 Training-only supervision | Sentence transcripts only | Transcript-only supervision | – | standard |
| M03 Training and adaptation | Speaker-dependent models, 6 subjects | Speaker-dependent training | – | standard |
| M04 Use-time action | Silent mouthing | Silent mouthing | – | standard |
| M05 Sensors | 4 of 8 sensors; monophone screen, SGMM check | Search over trained models, of 3 prior (confirmed 1) | [[12]](#ref-12) (2026): 47.2% WER, all 70 subsets, 1 speaker | standard |
| M06 Processing and decoding | Per-speaker window; KALDI triphone, HLDA, SGMM | One fixed window, of 19 prior (pattern match 16) | [[9]](#ref-9) (2024): 12.2% WER, 1 speaker | standard |
| M07 Lexicon and LM | Not stated | Trigram LM, of 12 prior (confirmed 10) | [[9]](#ref-9) (2024): 12.2% WER, LLM rescoring | not reported |
| M08 Output | Word sequence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Offline evaluation | – | not applicable |
| M10 Correction | None (offline) | Offline evaluation | – | not applicable |
| M11 Reference construction | Prompt texts; unseen test words | Prompt text as reference | – | standard |
| M12 Evaluation | 6 speakers, one session each | No held-out speaker or session, of 12 prior (pattern match 9) | [[13]](#ref-13) (2011): 21.93% WER, held-out sessions | behind |
| M13 Device and cost | 8 wireless sensors, laboratory | Laboratory sEMG acquisition | – | standard |

## Where the claims outrun the evidence

- "Push the state-of-the-art" (Sec. 5) rests on Sec. 1 figures mixing accuracy and WER, vocalized and silent speech.
- "At the 10% level" (Sec. 5) hides a 1.4% to 22.4% subject range (Table 6); no spread reported.
- The 199 validation sentences come from two test tasks; separation is not stated (Sec. 2.1).
- Table 6 says MLLR, the text MLLT; the SGMM gain is 18.5% (Sec. 4.2.4) but 18.2% from the means (inference).
- A portable device is future work (Sec. 5), yet the group showed a "portable, self-contained" system in 2013 [[16]](#ref-16).

## What the field needs next

- M12: a re-attached second session decoded with first-session models.
- M06: windows chosen on validation data only, 50 ms included.
- M05: SGMM scores for all 70 subsets.
- M07: the lexicon and language model, with perplexity.

## Questions for the authors

- On which data are Tables 2 and 3 scored, and which setting did each speaker get?
- Which subjects and tasks produce Table 7?

## Appendix: literature search

Setting for all topics: speech decoders (recognition or synthesis) from non-acoustic speech-production signals measured on the speaker; lip-video-only and acoustic-microphone systems excluded. Counts use the surface-EMG subset, the target's task; novelty is checked across the setting and against the acoustic-ASR lineage a component came from. Same-group papers count as separate prior designs; versions are merged. Dated population: prior = first public before 2014-03 (target first public 2014-09); [concurrent] 2014-03 to 2015-03; [later] after 2015-03.

**M06 emg-feature-window-parameters** (new). Inclusion rule: surface-EMG speech decoders whose full text states the analysis window and shift, classified as one fixed setting, a comparison of settings, or a per-speaker setting chosen on held-out data; non-decoders, audio-side settings, theses and reviews excluded. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 126 unique studies; full-text design patterns: window comparison 11, per-speaker window 1, long window 13, short window 10; known-item recall 0.5. At the target's time: 19 prior decoders: one fixed setting 16 (27 ms / 10 ms 9, all one laboratory; 50-54 ms 4; other 3), comparison of settings 3 (one, Lam et al. 2005, named by citation in a 2010 thesis), per-speaker choice 0; 0 unclassified. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); window passages of the other 13; state of the art [[8]](#ref-8).

**M06 articulatory-recognizer-unit-and-context-modeling** (published table, extended). Inclusion rule: recognizers of phones, words or sentences from non-acoustic speech-production signals, classified by acoustic-model unit design; acoustic-input and lip-video-only recognizers excluded. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 118 unique studies; known-item recall 0.75. At the target's time: 10 prior sEMG phone recognizers: decision-tree context-dependent units 4, LDA over stacked frames named 4, SGMM 0 (full-text pattern over the whole wiki: first in the target, then [later] work from 2016). Read: [[3]](#ref-3), [[6]](#ref-6); state of the art [[9]](#ref-9).

**M05 emg-speech-electrode-subset** (published table, extended). Inclusion rule: surface-EMG speech studies that evaluate a reduced subset of their electrodes or rank electrodes, classified by how the subset is chosen; fixed arrays, data subsets, reviews and non-speech studies excluded. Ledger counts (all years): slot-filled 7,329 unique studies; pattern match 42 unique studies. At the target's time: 3 prior studies: search over trained models 1 [[10]](#ref-10), named by citation in the target; single-channel ranking 1 (Jou et al. ICASSP 2006); mutual-information ranking 1 [[11]](#ref-11); cheaper-model screening 0; 0 unclassified. Read: [[11]](#ref-11); state of the art [[12]](#ref-12).

**M07 emg-recognition-grammar-and-language-model** (published table, extended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint their full text names. Ledger counts (all years): slot-filled 119 unique studies; pattern match 64 unique studies; known-item recall 0.67. At the target's time: 12 prior WER-scored sEMG recognizers: trigram Broadcast News language model over a word list 10, word list with no named model 1, isolated-word classification 1, grammar 0, not stated 0. Isolated-word accuracy studies of the same group (2008, 2009) and its 2013 demonstration excluded. Read: [[15]](#ref-15); the other 11 as classified in the published table; state of the art [[9]](#ref-9).

**M12 emg-decoder-speaker-and-session-count** (published table, extended). Inclusion rule: surface-EMG speech decoders classified by how many speakers are tested and whether a held-out speaker or re-attached session is tested; reviews and non-decoders excluded; versions once. Ledger counts (all years): slot-filled 6,960 unique studies; pattern match 126 unique studies; known-item recall 0.67. At the target's time, within the 12 WER-scored recognizers of M07: held-out speakers 2 [[7]](#ref-7), [[6]](#ref-6), held-out sessions 1 [[13]](#ref-13), not classified as held out 9. [concurrent]: Wand et al. 2014, session-independent test on a 2,102-word list. Read: [[13]](#ref-13), [[7]](#ref-7), [[6]](#ref-6), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-a-practical-silent-speech-recognition-system.bib](towards-a-practical-silent-speech-recognition-system.bib).

1. <a id="ref-1"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
2. <a id="ref-2"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
3. <a id="ref-3"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
5. <a id="ref-5"></a>Deng, Y., Patel, R., Heaton, J. T., Colby, G., Gilmore, L. D., Cabrera, J., et al. “Disordered Speech Recognition Using Acoustic and sEMG Signals.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-227](https://doi.org/10.21437/Interspeech.2009-227). [wiki: isca-deng09-semgdisord](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09-semgdisord/article.md) [wiki: isca-deng09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng09_interspeech/article.md)
6. <a id="ref-6"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
7. <a id="ref-7"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009, Porto*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
8. <a id="ref-8"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons With Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2386-2398. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy) [wiki: doi-10.1109-taslp.2017.2740000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2740000/article.md)
9. <a id="ref-9"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
10. <a id="ref-10"></a>Colby, G., Heaton, J. T., Gilmore, L. D., Sroka, J., Deng, Y., Cabrera, J., et al. “Sensor Subset Selection for Surface Electromyography Based Speech Recognition.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2009)*, 2009, 473-476. doi:[10.1109/ICASSP.2009.4959623](https://doi.org/10.1109/ICASSP.2009.4959623).
11. <a id="ref-11"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information analysis for feature and sensor subset selection in surface electromyography based speech recognition.” *Proc. Interspeech 2010*, 2010. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md) [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md)
12. <a id="ref-12"></a>Hwang, I., Lee, J., Lee, K. “EMG-to-Speech with Fewer Channels.” *arXiv preprint*, 2026. arXiv:[2602.06460](https://arxiv.org/abs/2602.06460). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg-to-speech-with-fewer-channels) [wiki: arxiv-2602.06460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.06460/article.md)
13. <a id="ref-13"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-emg-based-speech-recognition) [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
14. <a id="ref-14"></a>Jou, S. S., Schultz, T., Waibel, A. “Continuous Electromyographic Speech Recognition with a Multi-Stream Decoding Architecture.” *Proc. IEEE ICASSP 2007*, 2007, 401-404. doi:[10.1109/ICASSP.2007.366934](https://doi.org/10.1109/ICASSP.2007.366934). [wiki: doi-10.1109-icassp.2007.366934](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2007.366934/article.md)
15. <a id="ref-15"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. BIOSIGNALS 2010*, 2010. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
16. <a id="ref-16"></a>Meltzner, G. S., Heaton, J. T., Deng, Y. “The MUTE Silent Speech Recognition System.” *Proc. Interspeech 2013 (Show and Tell)*, 2013. <https://www.isca-archive.org/interspeech_2013/meltzner13_interspeech.html> [wiki: isca-meltzner13-mute](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner13-mute/article.md) [wiki: isca-meltzner13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner13_interspeech/article.md)
