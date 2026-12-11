# Triage: stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accept | Gasparini Sec. 4.1: 118-142 test plus 357-428 training multiclass trials per subject (475-570), above the target's 180-240 inner-speech trials per participant; the published Gasparini review says the set pools conditions. | Verdict sentence 1; claims bullet 1; standing.prior_best; refs note; notes g5; extra.json. Gasparini stays the closest evaluation design for M12. |
| 2 | accept | Released notebook output `(1756, 1756) (480, 1756)`. | M12 section: 480 trials; notes t32. Expected maximum stays near 32%. |
| 3 | accept | Sec. 2.3 states test-accuracy selection; the release covers only the held-out-participant run. | Verdict sentence 1; standing.paper. |
| 4 | accept | The full clause includes "perfectly to unseen data" and goes on to claim robustness. | M12 section quotes it in full and notes the robustness claim. |
| 5 | accept | The Verdict's four ([3],[4],[10],[11]) differ from the count's four ([3],[4],[14],[16]). | Verdict now gives 4 of 8 classified decoders on these recordings; the rule-of-three works stay in the M12 section and Appendix. |
| 6 | accept | 4 of 8 classified is not a majority. | M12 table cell and M12 Usual approach: "4 of 8 classified", other 4 one split or none stated. |
| 7 | accept | Sec. 2.3 says only that each model is trained and its metrics reported; the number of runs is not stated. | M06: "Sec. 2.3 reports one fit per competing model"; M12: "the network's 0.29 (Table 2), with no repeated runs reported". |
| 8 | accept | The SOTA cell should give the best result with its condition. | M06 cell: 90.23%, 5-fold [later]; nested CV 23.0-25.2% [later]. |
| 9 | accept | Sec. 3.3 concedes only that practicality cannot be stated with certainty. | Claims bullet 3 reworded. |
| 10 | accept | Process-flavoured note; Sun 2024 had no locator. | Reference note for Karakas reworded; Appendix wording changed; Sun 2024 added (doi:10.54254/2755-2721/42/20230786). |
| 11 | accept | Sec. 3.2.1 and Table 3: the 32% is the best of seven preprocessing variants on the same test trials. | M12 section clause; notes t33. |

Counts: 11 accepted, 0 in part, 0 rejected. Standing unchanged: no shared measure.
