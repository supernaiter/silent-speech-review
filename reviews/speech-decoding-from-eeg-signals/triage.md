# Triage: speech-decoding-from-eeg-signals

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target § IV.D: "the model achieves an impressive accuracy of around 97%" for objects; the earlier text cited only the 90% and 92% curves. | Verdict sentence 1 now gives all three curves (90%, 92%, 97%); standing re-set (see 2); notes t25 used. |
| 2 | accept | NetTraST has no open copy in the collection or on arXiv; its values come only from Elwasify et al. Sec. 2. Read priors (Tripathi 85.93-87.51%; Kumar and Scheme 85.1-90.1% via Tripathi Table IV) sit below the target's F1, NetTraST above, on another metric and split. | standing.at_publication = "no shared measure" with read priors and NetTraST as context; Verdict sentence 1, M06 State of the art and the M06 table cell name the random-window condition "as reported in" Elwasify et al.; short rewritten; verification_status updated. |
| 3 | accept | (66.9 + 68.5 + 65.7) / 3 = 67.03 (Tripathi Table IV; target Table I "Fine level: 67.03%"); fine level is within a category (target § II). | Verdict: "the mean of their three ten-class random-forest accuracies" (calc); notes t30. |
| 4 | accept | Tripathi Sec. III.A: "As in [11], the EEG signals were divided into 250 ms duration". | Verdict and M06 Usual approach credit the windows to Kumar and Scheme and the bands and delta finding to Tripathi; M06 table note. |
| 5 | accept in part | Trier's 49.03% is a coarse three-class task, so it no longer serves as the same-task state of the art. Elwasify Sec. 4: NetTraST "from random split evaluation (94.14% accuracy" to "GroupKFold cross-validation (43.39% accuracy". The LOSO 78.86% is not cited because its calibration shares test recordings (published Elwasify review). | M12 State of the art rewritten; M12 table cell "–"; notes l4, l5; M12 audit slug key state_of_the_art updated. |
| 6 | accept | 157 windows per recording, 3,611 per class; 689 correct digit-0 windows imply at least 19% tested. | M12 body: "roughly a fifth of the 157 per recording" (calc). |
| 7 | accept | Tripathi Table IV lists "CNN,GRU" and "CNN+LSTM+MV" without order. | M06 Usual approach and Appendix: "CNN and recurrent layers, as Tripathi's Table IV lists them"; audit design labels. |
| 8 | accept | Target § IV.A "outperforms the XGBoost classifier consistently in precision, recall, F1-score, and accuracy"; Table III gives macro F1 only; digits F1 0.92 vs the ~90% curve (§ IV.B). | New bullet in "Where the claims outrun the evidence"; question on which data Table III and Figs. 7-12 report; notes t29. |
| 9 | accept in part | The roles belong to published topic-table entries written for the Elwasify review (there Elwasify was the target); published keys are append-only. | Slug-keyed read_fulltext_speech-decoding-from-eeg-signals lists in both audits with the target as "target" and Elwasify as "sota"; published entries left unchanged. |

Accepted 7, in part 2, rejected 0.
