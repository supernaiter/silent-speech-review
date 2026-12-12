# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Van Dyck 2026 Table 2: 18.3 is the largest of 16 oracle differences (others mostly 0.9-5.2); the same paper reports "Hyperparameter optimization yields limited and inconsistent gains". The 18.3-point argument does not apply to LightGBM vs untuned baselines at 75-90%. | M12 section removed; M12 standard (31 of 38 priors name no selection data); Verdict, short, claims bullet on unstated selection data and baseline settings |
| 2 | accept | Rule (b) needs a prior value: Wang 2013 on the same recordings; gains 5.24/4.15/8.32 points exceed the paper's own 2.67-point run spread (Table 2 vs Table 5, B4). | M06 section and Verdict rebuilt on the gain over Wang 2013; Tables 3-5 used only to locate the gain |
| 3 | accept | Van Dyck uses other datasets, nested CV and different epochs; no later result on these recordings. | M06 and M12 State-of-the-art cells set to "–"; M06 line labels the benchmark as context |
| 4 | accept in part | Table 2 rows B5, B6 confirm two subjects below 2013 on both character-vs-rest tasks; absence statement added to the Appendix. Same-group link rejected: the shared name of a co-author and Wang 2013's first author is not confirmed by affiliations in the target. | Verdict first sentence; Appendix population paragraph; verdict.json standing |
| 5 | accept | Table 2 vs Table 3: 7 of 8 subjects differ; max difference 2.67 points (Table 2 vs Table 5, B4). | Claims bullet replaced; spread used in M06; means labelled by table |
| 6 | accept | The paper states the baselines use the extracted features; folds and repeats not stated. | "on the same features (folds not stated)" |
| 7 | accept | B5 left vs one margin 0.33 points; range 0.33-14.15 points over the best baseline (own calculation; the evaluator's 15.9 not reproduced). | M06 text |
| 8 | accept | 4.90 matches neither 4.15 nor 4.99%; Conclusions 87.28% vs Table 2 87.37%. | Claims bullet |
| 9 | accept | Rest segment count not stated; bound restated as 135-200 samples, 6-10 leaves. | Claims bullet |
| 10 | accept | Online 2022-06-26; issue 17(2), 2023. | Header line |
| 11 | accept | Access wording removed. | extra.json and row verification_status |
| 12 | accept | Design counts exist: M06 47 of 54, M12 31 of 38 (upper bound). | slots.json matched and n |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
