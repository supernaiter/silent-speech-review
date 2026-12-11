# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Elvers et al., PMLR 276 (sha256 19b5c631...c818): "Submissions were scored automatically against the public leaderboard holdout set ... Final rankings were computed on an independent holdout set"; Table 1 "73% 2nd Standard ... BrainWatson"; reference list "MEGState ... Team: BrainWatson"; "neural2speech and BrainWatson converged on similar approaches". MEGConformer arXiv v1 Table 1: "These are preliminary results", MEGConformer 65.83%, Top-1 73.82%. | Verdict sentence 1; standing; short; M06 State of the art; 5.19-point sentence and "same five-seed voting" removed; Elvers et al. 2026 added as [later]; Appendix M04/M12 line |
| 2 | accept in part | Day-precision dates confirmed (LibriBrain 2 Jun, PNPL 11 Jun, POSSM 5 Jun 2025; target 19 Dec 2025). The reference builder labels by month, so option (b) was taken: by-month window stated in the Appendix; `at_publication` set to "no shared measure", `prior_best` null, matching the MEGConformer review. | verdict.json / <slug>.verdict.json standing; Appendix window line; extra.json verification_status.window |
| 3 | accept in part | POSSM Table 3: "S4D 35.99", "Mamba 32.19" PER on intracortical attempted speech. Under the by-month window it is [concurrent], so the prior count stays 2; it is now named in the M06 Usual approach paragraph and in the Appendix. | M06 section; Appendix M06; audit (timing concurrent, read_fulltext entry) |
| 4 | accept | The 23-record mixup screen is defined by the design, so it is not a design count over the augmentation population. | slots M03 n/matched null; table cell without count; Appendix states mixup as a mention screen with no design count; M03 audit usual_approach_<slug> tier set to pattern match |
| 5 | accept | Elvers p. 74: "well above the reference baseline (44%)"; MEGConformer v1 Table 1 Baseline 60.39%, Odyssey Table 1 6.10%; MEGState 34.82% is on the test split (Table 1). | Claims-outrun bullet 1 rewritten |
| 6 | accept | MEGConformer Sec. 6 gives 55.09 ± 1.77% without naming the set. | M06 section ("on a set it does not name", "similar"); slots M06 note |
| 7 | accept | Target Sec. 4: "selected the most probable label from predictions of five independently trained models". | "vote" wording replaced by "ensemble"; "the same" removed from standing |
| 8 | accept | 12.67 is on the leaderboard (55.74 to 68.41), 6.29 on the test split; Elvers Sec. 5 "+13 percentage points". | Claims-outrun bullet 4 |
| 9 | accept | 1,488,392 + 11,289 + 12,051 = 1,511,732 samples over 52.32 h, about 8 per second (calc). | M04 section |
| 10 | accept | Elvers Sec. 5: "The top two submissions addressed this with inverse-square-root or temperature-scaled class weighting in the loss function"; target Sec. 2.2 plain cross-entropy. | New question for the authors |
| 11 | accept | Target Sec. 1 cites Cortical-SSM for "continuous speech reconstruction from intracranial recordings"; the paper never says MEGState follows Cortical-SSM. | "follows Cortical-SSM" removed; miscitation added to claims-outrun |
| 12 | accept | MEBM Sec. 3: "peak decoding accuracy of up to 72% on the first half" of the "online test set". | Appendix M04/M12 line |
| 13 | accept | M06 seeds replaced with POSSM, DMF2Mel and SSM2Mel, all found (3 of 3). M03 seed is MultiDiffNet from the topic table, found (1 of 1). | M06 audit known_item_recall; M03 audit screen_<slug>.known_item_recall; Appendix |
| 14 | accept | The baseline shares the test protocol; unknown averaging limits comparison with other work. | Verdict sentence on M04 |
| 15 | accept | As findings 1, 6 and 7. | linkedin.txt rewritten |
| 16 | accept | Applying findings 1, 2, 5 and 6 aligns standing, final-holdout placement, baseline figures and the unnamed 55.09% split with the MEGConformer review. | As above |

Counts: 14 accepted, 2 accepted in part, 0 rejected.
