# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | RFID Tattoo (Proc. ACM IMWUT 3(4), 2019-12, doi:10.1145/3369812): abstract reports 86% on the top-100 English words, 10 users, without sound; the 2024 smart-mask paper in the collection describes it the same way. It meets the inclusion rule and is prior. Population recounted to 7 (contactless 4, throat 1, RF element on the skin 2, skin transmission recognizing words 0). WiHear's vocabulary and accuracy are not stated, since no source was read. | Verdict; M05 usual approach; Appendix; verdict.json standing (prior_best, basis); audit slug keys; refs |
| 2 | accept | Lee and Yu: placement check before each pronunciation (Sec. II), 16 training and 3 validation sessions per fold (Sec. III), one participant. Not matched to re-taped antennas with 2 training sessions. | Verdict; M05 State of the art; M05 table cell; verdict.json today |
| 3 | accept in part | Birkholz et al. 2018 read at its abstract (two antennas on cheek and below chin, transmission and reflection spectra, 25 phonemes, 93% and 85%); RFID Tattoo read at its abstract. "Static" dropped. M05 restated as ahead by first demonstration (first word recognizer from skin-antenna transmission); the verdict stands. | Verdict; M05 section; audit read and verdict keys; notes bk1, rt2 |
| 4 | accept | Fig. 6: set 6 for both speakers gives (42.80 + 82.60)/2 = 62.70%. | Claims bullet 2; Verdict sentence on fixed sets removed |
| 5 | accept | Fig. 6 stars and caption; Methods: hyperparameters chosen on validation data, sub-optimal test values kept. | Verdict; claims bullet 2 |
| 6 | accept | "within speakers" replaced by "sessions mixed in training and test". | Verdict; M05 State of the art; standing |
| 7 | accept | The authors call BiLSTMs "a somewhat standard classifier" (Discussion); the note now says the classifier is imported from other signal types, with no radar comparison. | slots M06 note; notes t40 |
| 8 | accept | M12 note rewritten. | slots M12 |
| 9 | accept | verification_status reworded as plain data. | extra.json |
| 10 | reject in part | The textile strain sensor is a read entry of the published topic table that must stay cited for the M05 verdict. It is kept only in the Appendix, labelled as not RF and excluded. | Appendix |
| 11 | accept | GEMS 77% dropped from the list of earlier word accuracies. | Appendix |
