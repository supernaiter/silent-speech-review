# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The three earlier figures above 54.13% fitted features, templates or settings on data that included their test trials, or stated no partition (Tasin Sec. 2.7 and 3.1; Lopez-Bernal Sec. 2.3.2; Wei Table 6). Gasparini et al. use nested cross-validation per subject (Sec. 4.2). Radwan et al. chose their seed by test accuracy (Sec. 2.3), so their 46.6% is not used as a clean anchor. | Standing set to "no shared measure"; Verdict sentence 1, `short`, `standing` rewritten |
| 2 | accept | Sec. 3 picks the best of 5 × 4 × 3 configurations on the same CV results; λ "empirically set to 0.005" (Sec. 2.3). Van Dyck Table 4 gives PSD-RF 23.0% under random nested folds. | Verdict sentence 3; new line in "Where the claims outrun the evidence"; M12 table cell |
| 3 | accept | By the review's own count, 6 of 11 priors use learned networks. | M06 Usual approach; table cell |
| 4 | accept | Radwan et al. Sec. 2.2 lists DWT and CAR combined with DWT among their feature extractors. | Count 3→4 in M06 and Appendix; audit slug-suffixed keys; extra.json |
| 5 | accept | 67.5% appears in Lopez-Bernal Table 2 (subject 1 session 1; subject 7 session 2) and Table 1 (subject 1 session 3). | Claims bullet reworded |
| 6 | accept | The published review of the dual-branch model states that its fitting steps are not shown to sit inside the folds. | M06 State of the art; standing.today |
| 7 | accept in part | Added as the reviewer's inference, marked with calc, with no causal claim. | M06 confound sentence |
| 8 | accept in part | The cells keep the benchmark, now labelled "Nested-CV benchmark", the same way in M06 and M12. | slots.json M06, M12 |
| 9 | accept | Tasin Sec. 3.1: "at K = 590, which is the highest among all the feature sets". | M06 not-behind sentence; standing.prior_best |

Counts: 6 accepted, 3 accepted in part, 0 rejected.
