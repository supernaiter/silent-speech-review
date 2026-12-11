# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | VLAAI Methods: the output context restarts at each segment ("for the first sample of a segment ... no prior samples"); the paper's "as a rule" (§2) holds. Within-segment refinement is prior art; cross-window prior via forecaster and gate is new, gain not isolated. | Verdict, M06 usual approach and evidence, verdict.json, linkedin.txt |
| 2 | accept | configs/happyquoka_config.py:17 sets g_con False, as does DECAF's branch (two_branch_model_recursive.py:116). The conditioner does not bias the lead; it bears on the state-of-the-art claim. | Verdict, M12 paragraph, verdict.json short/position, slots M03 note, linkedin.txt |
| 3 | accept | §3.1 and Table 1 give no run count (notes t26). | M12 paragraph, slots M12 choice |
| 4 | accept | Puffay et al. 2023 review (Tables 2-3, Sec. 2) lists envelope-reconstruction networks absent from the collection; added de Taillez, Thornton 2022, Xu 2022a, Xu/Zhang 2022b, HappyQuokka as studies without source text (M06 now 16 prior: 14 direct, 1 within-segment feedback, 1 training-only use, 0 cross-window); classifiers and the denoiser named as excluded. M12 narrowed to the SparrKULee / challenge benchmark, boundary justified: 6 of 7 test unseen subjects; behind stands. | Audits, Appendix, M06/M12 sections, slots, Verdict |
| 5 | accept | Bollens preprint 2024-10, prior. | M12 paragraph |
| 6 | accept | 13% gain measured in the original setup. Reworded as a conditional inference. | M12 paragraph |
| 7 | accept | Oracle still bounds context quality; reworded to the 0.030 margin and train-test mismatch. | Claims outrun bullet 2 |
| 8 | accept | Block-causal with up to one window of latency, not sample-causal. | Verdict last sentence, claims outrun bullet 1 |
| 9 | accept | Repository and commit named in the Appendix; 5 s baseline test default (configs/baseline_config.py:35) added to the segment question. | Appendix, Questions |
| 10 | accept in part | 10 epochs with patience 3 (§3.1); VLAAI's own median 0.19 is a different statistic and split; added as a one-line caution, no standing change. | Claims outrun bullet 5 |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN (body 6,934), verify_quotes 55 found / 0 missing, audit_tally pass on both audits.
