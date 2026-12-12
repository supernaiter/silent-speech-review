# Triage: analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Table IV: per-window CNN+LSTM 87.1/82.8/86.6 against 87.3/85.9/87.5; the majority-vote row 90.1/85.1/89.4 uses another scorer; unfiltered input 0.8735/0.8582/0.8699 (Tables I-III). Standing changed to "level with the best", not "new best": the copied numbers' protocol is not stated and the reimplementation, not the band stop, carries the lead | Verdict sentence 1, M06 paragraph, verdict.json short/standing/position, slots, linkedin.txt |
| 2 | accept | The M12 test unit was classified at the split passage for the same 26-study population as M06: whole trials or participants held out 7 of 18 (Deng 2010, Jahangiri 2019, Saha 2019, Tottrup 2019, Chengaiyan 2020, Sharon and Murthy 2020 x2); 1 windows; 10 unit not stated | M12 section and verdict changed to behind; slots; Appendix; M12 audit slug keys; extra.json |
| 3 | accept | Trier classifies three coarse categories from band power; the authors link alpha to the closed-eyes task | Verdict and M12 reworded as inference, with the task difference named |
| 4 | accept | Trier Table III 52.83 ± 4.64 (subset chosen on the same folds); Elwasify 78.86 ± 4.73 LOSO with calibration | M12 State of the art; audit |
| 5 | accept | Elwasify Sec. 4.1, "± 0.26–0.48 across models", five seeds | Verdict and M06 |
| 6 | accept | Elwasify Strategy 1, stratified 90:10, seeds 1-5, ICA-assisted filtering | M06 State of the art; standing.today; slots |
| 7 | accept | The target cites [11] only for windowing (Sec. III.A) and Table IV | M06 usual approach: "1D-CNN-LSTM on Kumar and Scheme's windowing" |
| 8 | accept | Wang 2018 decodes letters viewed on screen and read silently | "closest task" and "reverse" phrases dropped; now "letters viewed on screen and read silently" |
| 9 | accept in part | The year label is now Jahangiri 2019 (online 2018-12) in the Appendix. Jahangiri and Sepulveda 2017 has no text in the collection, so it stays unclassified (a title is not a design); Koizumi et al. falls outside the stated population | Appendix; verification_status |
| 10 | accept | Aligned with findings 1 and 5; "spread" now refers to the five-seed spread | linkedin.txt; claims-outrun item reworded to "differences between conditions" |
