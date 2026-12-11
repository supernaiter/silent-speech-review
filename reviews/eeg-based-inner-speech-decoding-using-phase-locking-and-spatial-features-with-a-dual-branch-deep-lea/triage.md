# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Version 1 Eq. 3 averages over R time samples within each trial; the cross-trial average appears only in version 3. Version 1 still states a (trials, 2016, 1025) tensor with 1025 time samples, so its equation does not match its feature. | Verdict sentences 1 and 2; M06 paragraph; `short`; `standing` (paper, prior_best, basis); linkedin.txt |
| 2 | accept | Tasin et al. Sec. 2.7: models "are evaluated using 10-fold Cross-Validation (CV) after feature extraction and selection", with subject-specific selection. Fewer than 3 priors meet a fold-internal fitting condition. | M12 changed from behind to not reported (slots, extra, Verdict sentence 4, M12 section); M12 audit slug key `behind_rule` replaced by `verdict_basis`; Appendix line |
| 3 | accept | Tasin 81.13% (notes p4) and Wei 99.24% (p2) are prior four-word figures on Thinking Out Loud; the target's 51.52% gain is computed over 59.55%. | Verdict sentence 2; `standing.prior_best`; new clause in the relative-gains bullet |
| 4 | accept | The Van Dyck and Van Hulle preprint was posted 21 May 2026, more than six months after 7 November 2025. | Labelled [later] in text, table, reference note and refs JSON; window stated by date in Appendix, extra, plan and audits |
| 5 | accept | Qin et al. Table 3: EEG-SVM 17.8% and EEG-RF 19.5% on four numeric words, below 25% chance; Sec. 4 gives "5-fold cross-validation" with no participant grouping. | Verdict sentence 1; `standing.prior_best` and basis; notes q6, q7 |
| 6 | accept | Five participant-grouped folds are impossible for four participants. For ten participants the grouping is not stated. | Verdict sentence 5; M12 section; question on fold grouping |
| 7 | accept | Van Dyck Table 4 reports balanced accuracy. | Verdict, both State of the art lines, table cells, standing.today, audits |
| 8 | accept | bioRxiv v1 is an earlier version of the Sci Data descriptor; Wilson et al. 2023 is cited by the target (Table 5) and is a counted prior. | Reference note for the bioRxiv entry ("version 1 of the dataset descriptor"); Appendix names it as version 1 of [2]; Wilson et al. added as a reference |
| 9 | accept | Speaker setup, task, vocabulary and key result are stated in the paper. | `en` fields filled through fill_row `--en`; open_items rewritten as findings |
| 10 | accept | Version 1 text: "1025 denotes the time samples" beside a time-averaged Eq. 3 (notes v1e). | M06 paragraph; first question to the authors |

Counts: 10 accepted, 0 in part, 0 rejected. Standing unchanged (no shared measure), with a new basis.
