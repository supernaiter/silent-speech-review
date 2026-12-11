# Triage: The effect of perceived auditory feedback on speech BCI decoding performance

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 2.2: the volume indicator and Psychtoolbox were used only in the MaskedFeedback task; Presentation was used for the Feedback task; both tasks included overt, whispered and mimed trials, and only the overt trials were analysed. | Verdict sentence 3; M04 (dropped "cleaner"); first claims bullet (order, software, meter, unanalysed mimed trials); Next (decode the mimed trials of both tasks); Questions (mimed-trial accuracies); short |
| 2 | accept | pmc-10854295-falsepos (medRxiv 2024-01, same group): same Do-Re-Mi overt/whispered/mimed task, five HD-ECoG participants; mimed production classified against rest at 83.90% (chance 64.08%). Speech-activity detectors are now included under one rule, so the prior count is 8 of 8 (detectors: Soroush, Schippers 2024). | Inclusion rule (content or speech activity); audit decisions, population, usual_approach (n = 8, pids), read_fulltext; slots M04; extra.json; verdict standing basis ("eight"); body, table and Appendix; new reference |
| 3 | accept | Herff et al. 2011 ran the contrast on EMG; the boundary to neural recordings is now stated in the Appendix and in the inclusion rule. | M04 verdict line ("first demonstration in neural decoding ... contrast run on muscle signals in 2011"); Verdict sentence 2; Appendix boundary sentence; slots note |
| 4 | accept | Sec. 1 cites Luo 2023 and Willett 2023 and argues that miming differs through laryngeal activation. | Verdict sentence 4 credits and answers it; ALS bullet notes different days and separate decoders |
| 5 | accept | Normal approximation for 10 vs 10 gives 0.00016 to 0.00018; the number of bootstrap samples is not stated (Sec. 2.7); 10 vs 12 repetitions cannot be paired by fold. | Verdict wording ("the reported U values imply ten bootstrap samples"); bullet now gives p of about 0.0002; M12 next step changed to a permutation of task labels over held-out epoch predictions with ten repetitions per task |
| 6 | accept | Sec. 3.3 gives ranges only; Fig. 4A holds the per-participant values. | State of the art: "lower and upper range ends ... per-participant values appear only in Fig. 4A" |
| 7 | accept | The rendered cell repeated the count. | slots.json M04 field shortened; the cell now gives (8) once |
| 8 | accept | Process wording about the source text. | Appendix: "classified from its abstract"; verification_status and audit source note reworded |

Counts: 8 accepted, 0 accepted in part, 0 rejected.
Gates after triage: check_review 0 FAIL / 0 WARN (body 6,688 characters); verify_quotes 58 found, 0 missing; audit_tally passes. claims.md rebuilt and remapped (30 rows, none open); compact.md rebuilt.
