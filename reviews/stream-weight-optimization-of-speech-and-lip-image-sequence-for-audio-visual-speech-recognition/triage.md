# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Eurospeech 1997 (doi:10.21437/Eurospeech.1997-464) checked on the ISCA PDF. It uses the same ATR 5240-word list, 4740 training words and 100- and 500-word tests, and sweeps the stream weight per SNR with white noise (Sec. 4, Figs. 5-6). Its speaker is one male, so the recordings are not the target's female-speaker corpus, and "no shared measure" stands. | Verdict s1; M03 usual approach; claims bullet 4; Questions; Appendix (population 24, 17 classified, 9 of 14); verdict.json standing (paper, basis); audit decision nowiki-nakamura1997-improved (manually per condition); refs |
| 2 | accept | Cox 1997 Sec. 5: "The EDCM technique requires an estimation of the SNR." The clause the review had quoted describes the general confidence ratio. | M03 paragraph; notes p9; audit read_fulltext quote replaced |
| 3 | accept | Fig. 6, right panel, 1000-word dictionary, read at 300 dpi: proposal 98.2/96.6/89.8/72.0/56.6 against audio-only 98.2/97.0/74.6/15.8/1.4 and video-only 54.8. | Verdict s2; new first claims bullet quoting Sec. 4.4; notes f2, t25; slots M12 note |
| 4 | accept | The gains come from Fig. 6. Fig. 6 averages five sets of 15 words, credited to the authors. Dictionary size has little effect (500 words: 56.9 at 0 dB, 71.3 at 10 dB). | Fig. 6 cited; question on absolute points removed; extra.json verification_status; dictionary bullet |
| 5 | accept | Audit decisions confirm the split. | Appendix population sentence; Adjoudani labelled from a citing description |
| 6 | accept | The reasons on the cited-by-another-study entries and the [later] boundary were carried over from the hybrid review's key. | Audit decisions under this review's key: "cited by the 2001 hybrid ANN/HMM study"; boundary 2001-04; ICASSP 2001 entry marked [later] |
| 7 | accept in part | The audit role vocabulary (target, sota, prior) has no "concurrent" value. | Miyajima removed from the audit read_fulltext and read_prior; notes roles set to concurrent; text keeps [concurrent] |
| 8 | accept | Optional clarification. | M03 verdict sentence: the few-word bisection is never compared with another estimator |
| 9 | accept | Crossref gives vol. 6 for Potamianos & Graf and pp. 547-550 for Duchnowski. | refs.json |
| 10 | accept | — | "earlier weighting studies [cox; jourlin]" |
