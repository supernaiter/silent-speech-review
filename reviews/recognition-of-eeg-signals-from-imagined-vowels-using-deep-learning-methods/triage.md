# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | § 3.2.1 gives the image counts per database ("for a total of 9440 images"); BD1 is 1024 Hz (§ 3.1.1) with no resampling stated; § 4.1 does not say how windows are grouped. | M12 section reworded: leakage is conditional on a window-level split, and the count inconsistency is stated (about 3.1 and 1.0 windows per repetition); "undoes" changed to "leaves unsupported"; Verdict, standing basis, short line and Questions updated. |
| 2 | accept | Cooney et al. 2020, Sec. 2.4: "In the original study, the linear SVM implemented one-vs-one multi-class classification". | M06 usual approach now 6 of 8 one multi-class model only, 1 of 8 one-vs-one voting (Cooney 2020); credits § 5; table, slots (matched 6), Appendix and audit slug keys updated. Verdict stays standard. |
| 3 | accept | Simistira Liwicki et al. 2022, Sec. 1: the CNN was "trained on the raw EEG data of all subjects but one" and fine-tuned on part of the remaining subject. | standing.prior_best and task reworded; Verdict says the 35.68% came from a CNN pretrained on the other participants. |
| 4 | accept | Carvalho et al. 2024, Methods: the selected model "is now tested on the time-connected trials". | "held-out trials" replaced by "tested on time-connected whole trials" in M06, M12, table, slots, standing and audits. |
| 5 | accept | Cooney et al. 2020: "mean accuracies ranging from 28.95% to 30.25%". | M06 and M12 text now give 28.95–30.25% / up to 30.25%; audit prior_best_read updated. |
| 6 | accept | Carvalho's 36.8% uses the six bilateral electrodes, not a left-only montage. | M05 table cell and slot sota set to "–"; prose states that none exists for a left-only montage. |
| 7 | accept | BD1 classes are in random order (Singh and Gumaste); block order affects only BD2. | Verdict last sentence now separates window-level scoring (65.62%) from block order (85.66%). |
| 8 | accept | 65.62/35.68 = 1.84 is the reviewer's arithmetic. | <!--calc--> added in the Verdict's first sentence. |
| 9 | accept | open_items held process notes. | Substance moved into the body (findings 1 and 3); open_items removed from verification_status. |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
