# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Hofe 2010 Table 3: 98.7% (SensorDex) on 57 voiced words, one speaker, glued magnets; stronger than Wang 2014 on vocabulary and accuracy. Voiced, marker-based results are not the target's condition. | M05 State of the art names Hofe 2010 as strongest marker-based result and Wang 2014 as the 12-class multi-speaker figure; table `sota` set to "–"; refs note on Wang corrected; audit state_of_the_art set to Hofe 2010. |
| 2 | accept | Raugas 2010 abstract: "mean accuracy of 95.13% over a set of nine speakers" on 65 words, mouthed condition only (Sec. 2), session-dependent. | Verdict sentence 1, `standing` (prior_best, basis), new reference, notes r1/r2, Appendix. |
| 3 | accept | The 25,000-fold attenuation is in Sec. 4.1.1 (Sec. 4.1.3 is Data Acquisition). | M05 section. |
| 4 | accept | Sec. 4.1.1 "All experiments were conducted inside a magnetically shielded room"; Sec. 4.1.4 necklace task "performed in ambient conditions (i.e., without magnetic shielding)". | "First proof of concept" bullet, Verdict, new question; notes t80/t81. |
| 5 | accept | Wang 2014 Sec. 2.2.2 normalizes each speaker's data with that speaker's own centroid, scale and rotation. | Generalization bullet ("no labelled target-speaker data, after per-speaker normalization of coil positions"), next-step item reworded; notes p10. |
| 6 | accept | Wu 2024 abstract: "11-word, multi-speaker voiced EMG classifiers"; target Sec. 1 calls it user-dependent. | Necklace bullet; notes p11. |
| 7 | accept | Crossref title "Towards EMG-to-Speech with Necklace Form Factor", pages 402-406. | refs.json, .bib, References. |
| 8 | reject | Sec. 4.2.4: "sensor selection was conducted independently within each training fold, and classification performance was evaluated on the corresponding held-out fold." The authors already state in-fold selection. | Kept, now with "selection made inside the training folds (Sec. 4.2.4)"; notes t83. |
| 9 | accept | Sec. 4.2.4: RidgeClassifier "selected for further analysis with hyperparameter tuning with nested cross-validation". | Headphone-lead bullet credits nested tuning. |
| 10 | accept | Sec. 4.1.5: "All participants are employees of Sonera"; necklace users are two males aged 29 and 33. | Headphone-lead bullet; question narrowed; notes t82. |
| 11 | accept | The standing task is the shared silent closed-vocabulary measure; with finding 2 the result is below the best. | `standing.at_publication` "below the best"; task names the closed-vocabulary measure; basis keeps "first of its kind" for the sensing class. |
| 12 | accept | Process wording in JSON. | `verification_status` reworded; Appendix phrase replaced. |
| 13 | accept | The question addressed a third-party protocol. | Question replaced with the matched-comparison question. |

Counts: 12 accepted, 0 accepted in part, 1 rejected.
