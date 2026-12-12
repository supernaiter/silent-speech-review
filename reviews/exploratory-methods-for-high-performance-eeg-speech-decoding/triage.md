# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | A design that is new but shown once and not shown to help is standard under the writer rules. The authors' own caveat (Sec. V); the 2024 follow-up reports weak to moderate evidence; CIPHER 2026 Table 7 reports no significant TMS-condition effect (e.g. ERP bilabial p 0.530). | Verdict, M05 section, slots M05 (standard), extra.json verdicts |
| 2 | accept | CIPHER 2026 (arXiv:2604.02362) compares ERP and DDA pathways on OpenNeuro ds006104, this paradigm's released data: real-word WER ERP 0.671, DDA 0.688 under leave-one-subject-out (Abstract). | M06 state of the art, slots M06 sota cell, M06 audit state_of_the_art, Verdict; absence claim removed |
| 3 | accept | CIPHER flags TMS-target blocking; the dataset report states "One target was stimulated per run (counterbalanced across participants)". The Brain Sciences paper covers 2019 and 2021 cohorts. | M05 state of the art (two later tests), new claims-outrun item on run confound, M05 audit |
| 4 | accept in part | Sec. V states the individual models were tested "on the leave-out data from each channel separately"; on which trials the generalized model's channel was chosen is not stated. "Best of 61 channels" is removed as a fact and kept as a question. The undone conclusion is now anchored on "essentially perfect classification" (Sec. V). The argmax/best-condition bias is worded as an inference (marked). The evaluator's binomial figure is not adopted, since the per-cell trial counts and selection details are not fully stated. M12 stays behind. | Verdict, M12 section, slots M12 choice, Questions |
| 5 | accept | Sec. V: the generalized model selects "on 10 trials from each condition across channels and subjects". | M12 section: both selections described |
| 6 | accept | Yi et al. 2017: "two English vowels ([æ] and [u]) produced by two male native English speakers"; 0.729 is a one-against-all AUC. "Far lower figure" dropped. | Verdict, standing.prior_best, M12 section |
| 7 | accept | Li and Tao 2026 parse Study 2 of ds006104 and keep control trials only (Abstract): another task on this experiment's data. | slots M12 sota cell set to "–"; M12 state of the art and standing.today reworded |
| 8 | accept | Carvalho et al. 2024 evaluates DDA against public deep-learning methods on two imagined-speech datasets (Abstract); outside the heard-speech population. | M06 state of the art, cited as [later]; M06 audit read entry |

Counts: 7 accepted, 1 accepted in part, 0 rejected.
