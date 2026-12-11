# Triage: Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Jahangiri and Sepulveda 2019, Discussion: the same protocol recorded with mixed randomised trials gave "A grand average classification accuracy of 85%", and the raw EEG of the four blocks is "virtually identical" | Verdict ("leaves the headline untested"; "rests on comparisons across protocols"); M12 state of the art (85% mixed order, 34.29% hybrid); M12 evidence (Porbadnigk via Nguyen, 96.4% vs 85%); M12 table cell; M12 audit state_of_the_art and deciding priors; notes j4-j6 |
| 2 | accept | Audit labels Panachakel and Ganesan 2021 as reusing the Nguyen et al. 2018 recordings | Verdict, M12 usual approach, Appendix: 4 of 7 distinct recording designs; slots M12 n=7, matched=4; audit usual_approach and prior_tally |
| 3 | accept | 68.9% is the thesis value; 70.45% is the 2019 article as the target cites it (Sec. 1, 4.2) | M05 state of the art |
| 4 | accept | The block-drift sentence is an inference, not arithmetic; 19 other trials x 0.8 = 15.2 | M12 evidence: "could produce", calc marker removed; "about 15 trials" |
| 5 | accept | p = 0.12 and 0.45 (Sec. 3); alpha 1e-4 hybrid vs 0.4 EEG for imagined speech (Sec. 2.8) | M05 evidence: "gains nothing", p values and regularization; notes t46, t48 |
| 6 | accept | "relies on binary classification" is in Sec. 4.5; 85.66% is BD2 only | Claims section, Sarmiento bullet |
| 7 | accept | Four vs three classes | M05 evidence: "(chance 25% and 33%)" |
| 8 | accept | Class order is the M12 design | M05 usual cell; M12 state-of-the-art cell set to the 85% mixed-order figure |
| 9 | accept in part | The gate counts the rendered body at 6,901 characters after the edits; prose trimmed while adding the corrections | Verdict, M05, M06, M12, claims, next steps, questions shortened |
| 10 | accept | open_items carried collection-level wording | extra.json verification_status.open_items rewritten as paper-level facts; figure note dropped |
| 11 | accept | Review ties gamma to muscle only; count is 4 of 7 recording designs | linkedin.txt rewritten |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
