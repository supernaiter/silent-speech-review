# Triage: alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | arxiv-1805.02934 uses the same 12 tracked RMAV speakers ("tracked to maintain comparability with earlier work", Sec. 3.1), the same 8+3 re-estimation recipe and 10 folds (Sec. 3.2), and reports 26.67-41.53% word correctness (Sec. 4.3). Its ground truth is "a viseme transcription" (Sec. 3.2) and no network is stated, and the figure conflicts with the same authors' 0.03-0.06 for viseme classifiers with a word network (target Table 9) and 4.74-8.04% (CSL 2018 Table 12). Not taken as a matched prior: standing kept at level with the best; the figure and the conflict are now named. | Verdict sentence 2; standing.prior_best and basis; Questions; refs (bear2017good); M08 topic table read entry; verification_status |
| 2 | accept | The Appendix itself called the M03 items one experiment and four M08 items one sweep. | M03 now 1 of 242, M08 2 of 242 (the thesis and 2017 summary that re-report the ICASSP 2016 experiment counted with it); slots matched 1 and 2; audits; Appendix; extra.json |
| 3 | accept | Sec. 1 calls the article an extended version; the 2016 design was first shown then. | Verdict sentence 1; M03 verdict paragraph; slots note |
| 4 | accept | Fig. 9 caption; 2016 Sec. 5 "one is phoneme classification where we measure phoneme correctness"; Table 9 effect 0.02. The 2016 Table 1 statement concerns classifier units, so it is no longer cited for this point. | Verdict sentence 4 worded as a fit of the figures; first bullet of the claims section |
| 5 | accept | 2016 Sec. 4.1: correctness "always measured by the units of the classifier". | Second bullet of the claims section |
| 6 | accept | Target Sec. 6: "Table 6 shows the word correctness, Cw" against a caption reading phoneme correctness. | First bullet of the claims section |
| 7 | accept | Sec. 4.3 "to prevent mixing the training and test data" against Secs. 4.1-4.2. | Third bullet rewritten, inference marker removed |
| 8 | accept | Sec. 4.1 step 3 "more than 11 iterations and the HMM's overfit". | M03 paragraph |
| 9 | accept | Thangthai and Harvey 2017 Table 1 cites Almajai et al. 2016, a speaker-independent SAT and DNN result. | Verdict sentence 2 ("speaker-independent", "listed by"); refs note; standing |
| 10 | accept | The 2000 workshop was the JHU CLSP summer workshop. | refs.json title of the Neti et al. report |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
