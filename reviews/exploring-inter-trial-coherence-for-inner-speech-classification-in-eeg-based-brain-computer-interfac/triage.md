# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Radwan et al. 2025 (pmc-11802819-stochovf, Sec. 1 and Table 3) report Merola et al. 2023 at 27.5%, 33.9% and 25.8% on the same dataset, with all subjects pooled. Crossref dates Merola to 2023-06-07, which makes it prior. | Merola added as a prior with no record. Counts changed to "of 4" in the Verdict, M06, M12, Appendix, slots (n=4; M06 matched 3), audit slug keys and extra.json. The Appendix now notes the addition from related work. |
| 2 | accept in part | Radwan et al. report 68.2% for Abdulghani et al. on "a publicly available Spanish dataset". Crossref gives 2024 and the evaluator gives 2024-10-07; either way it is concurrent. The protocol was not stated. | Appendix lists it as concurrent and gives its source; no protocol is stated. |
| 3 | accept | Gasparini Sec. 4.2 runs the DL models with "nested cross-validation"; the four folds in Sec. 4.1 apply to SVM and XGBoost. | Verdict, M12 usual approach, standing.prior_best, ref note. |
| 4 | accept | Sec. 5 states the 33.35 as a gain over SVM on PSD (59.55 - 26.20). | Claims-outrun bullet reworded. |
| 5 | accept | Gasparini Table 3 lists 31.3% for BiLSTM on PSD features; the target's Table 4 omits the raw-signal rows. | Verdict sentence and question reworded. |
| 6 | accept | The paper is silent on fold-internal fitting, so the review's point is an inference from the order of the sections. | The Verdict now says "as described, ... would help". `short` now says "is not established". |
| 7 | accept in part | The M06 cell should show a result under the same per-participant condition. | M06 cell and audit slug state_of_the_art changed to 90.23% (Abdalla v3, 5-fold). The M12 cell keeps the nested-CV figure, since that slot is the protocol. The suggestion to mention Abdalla's 64.09% "subject-independent" score was not applied: the published review of that paper finds those folds pool participants. |
| 8 | accept | Abdalla v3 says "using 5-fold cross-validation"; it does not say random. | Verdict, M06 state of the art, ref note, standing.today. |
| 9 | accept | The denominator was missing from slots. | n=4 for M06 and M12, and the table re-rendered. |
