# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wei et al. report the best of IMF-combination and kernel searches with no partition unit (Results, Table 6); Tasin et al. apply MRMR per subject and evaluate with 10-fold CV "after feature extraction and selection" (Sec. 2.6.1, 2.7); Abdalla et al. report 64.09% cross-subject. | Standing set to "no shared measure"; Verdict sentence 1; standing fields; `short`; M06 "19.73 points" removed; M06 State of the art line |
| 2 | accept | Sec. 4.1 defines F_all in R^(N_trials x 128); Sec. 3.1 gives 80/20 with ten seeds over "transient neural states"; Sec. 5.1 gives 80/10/10 of trials; no stride stated. | Verdict sentence 3 (three descriptions); M12 rewritten: leakage as possibility not excluded; undone conclusions now the state-of-the-art claim and the baseline margin without spread (Table 2 vs SD 4.81, Table 3) |
| 3 | accept | Gasparini 36.12% is raw all-channel BiLSTM; the target's Bi-GRU input and protocol differ. | Removed from Verdict; M12 reworded as "Table 2 does not show what the graph adds" |
| 4 | accept | Li and Song 2023 is not in the collection and was not read. | Dropped from Verdict, Appendix and references; M06 now states why no design credit: design copied whole from the two cited sources, and the only supporting ablation sits on the unidentified protocol and contradicts Sec. 1.3 |
| 5 | accept | Sec. 3.1 states band-pass 0.5-40 Hz; a boxcar attenuates rather than removes beyond its first null. | M06 feature sentence |
| 6 | accept | Sec. 5.1 gives sliding windows with no stride. | "at least 20 ... if they do not overlap" |
| 7 | accept | As finding 1. | Reference notes for Wei, Tasin, Abdalla; standing.prior_best and today |
| 8 | accept | PMC11802819 is Radwan et al. 2025. | Both Thinking Out Loud audits: two records marked as merged versions; counts unchanged; Appendix notes the merge |
| 9 | accept | The target states a trial split (Sec. 5.1) as well as incompatible ones. | M12 table cell, Usual approach line, Appendix behind rule: "one partition tied to their results" |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
