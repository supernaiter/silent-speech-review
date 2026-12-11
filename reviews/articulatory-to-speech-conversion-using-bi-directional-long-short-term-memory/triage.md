# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | "with source text" describes the collection, not the field | Verdict, M06 Usual approach now "of 19 earlier ... (Appendix)" |
| 2 | accept | Gonzalez et al. Interspeech 2017 (Sec. 3.1, Table 1) and the TASLP 2017 article report the same six PMA speakers and the same GMM/DNN/RNN/BiRNN comparison | Population merged to 21 studies, 19 with source text; predicted excitation 3 of 19, bidirectional 1; Verdict, M06, claims-outrun bullet, Appendix, audit, slots, extra.json |
| 3 | accept | Liu et al. 2016 Table 3 casRNN power 0.560; Tables 4-5 casDNN11 20.29% and 22.76 Hz; Table 1 LSTM-RNN 3.09 dB on non-silent frames; target Sec. 4.1 sets the MCD aside | New sentence in the first claims-outrun bullet; notes p8, p10, t21 |
| 4 | accept | Liu et al. Sec. 3: STRAIGHT F0 with exponential-decay interpolation; target Sec. 3.1.1: WORLD continuous log F0; frames scored not stated in Sec. 4.1 | M06 data-matching sentence; new question; notes p9, t22, t23 |
| 5 | accept | The marked clause was a judgement, not arithmetic | Marker removed from the State of the art line |
| 6 | reject | The label set is fixed (new best / level / below / first of its kind / no shared measure); "no matched split" is not a valid value | `standing.basis` reworded to name split, training set, F0 extractor and system mix as the reasons |
| 7 | accept | Target Sec. 4.2.3 cites a transcription test by Kello and Plaut; TASLP 2017 reports open transcription (about 75% words correct) | Last Verdict sentence; M12 note in slots |
| 8 | accept | extra.json gave the all-years vocoder count as the usual approach | extra.json usual_approach = at-time count (14 of 19, confirmed); all-years count kept under its own key with "keyword matches, main text" wording |
| 9 | accept | M06 has an audited design count | slots.json M06 matched 14, n 19, field "F0 copied from speech or fixed" |
| 10 | accept | Target Sec. 4.2.2 names the 65 test-subset sentences as stimuli | Question reduced to overlap with Liu et al.'s test set |
| 11 | accept (drop) | The concurrent Speech Communication article is outside the collection and its split and errors are not available here | Body sentence removed; the work stays in the Appendix as [concurrent] |
| 12 | accept | arXiv 2409.02451 Abstract, Sec. 4.1.1, 4.3: 6.67% WER scored by Whisper-Large, F0 (CREPE) and loudness from the recorded speech | M06 State of the art line; standing.today; new reference [later]; notes s1-s3; audit read entry |

Counts: 10 accepted, 1 accepted by dropping (11), 1 rejected (6).
