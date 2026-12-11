# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Jeong et al. 2022 is a competition review, not a decoder. Replaced with Panachakel and Ganesan 2021 (IEEE Access, doi:10.1109/ACCESS.2021.3116196), an imagined-speech EEG decoder that windows only its training trials: "data augmentation is performed only for the training data and not for the test data" (Fig. 2 caption). Three earlier decoders now meet the condition: Park and Lee 2023, Carvalho et al. 2024, Panachakel and Ganesan 2021. | M12 section, Appendix, refs.json, M12 audit read_fulltext and prior_tally, notes f5 (f4 removed), extra.json |
| 2 | applied | § 2 and Table 11 give only the numbers; the link to NetTraST's windowing is in § 3.2 Phase 5 and Strategy 1. The 10-class leads of about 2 points are within NetTraST's 3.53 re-run margin. | M06 State of the art, a clause in the M06 evidence, standing.basis, M06 audit metric, slots M06 sota |
| 3 | applied | Table 5 gives accuracy 97.90 beside balanced accuracy 97.91; notes t34 added. | Verdict, M06 |
| 4 | applied | The section headings are unnumbered; locations changed to "§ 3, Cross-validation strategies, Strategy n". | Verdict, M12, claims section, notes locations |
| 5 | applied | "source text" removed before the Appendix and replaced with "available text" in the Appendix. | M06 and M12 Usual approach, Appendix |
| 6 | applied | Algorithm 1 puts ICA and filtering (phases 1-4) before segmentation (phase 5), and only phase 6 is fitted on training data (notes t36). Scheme B windows are 62.5 ms (t35). Both are added as inferences marked <!--calc-->, and the ICA question is narrowed. | M06, M12, Questions |
| 7 | applied | The base model is pre-trained on the other subjects; only calibration uses the test recordings. Reworded. | M12 |
| 8 | applied | The target's Table 11 row for Kumar and Scheme repeats the numbers § 2 gives to Tripathi, so its design is unclassified. CNN-LSTM is now 2 of 6, still the most common design. | Appendix, M06 Usual approach, M06 audit prior_tally and usual_approach, slots M06 matched=2, extra.json |
| 9 | applied | Crossref: Pers. Ubiquit. Comput. 22(1), 185-199. | refs.json, .bib, References |
| 10 | applied | The target attributes the gain to "the proposed six-phase preprocessing pipeline combined with architectural design in bidirectional temporal processing" (notes t37). | linkedin.txt |

Counts: 10 applied, 0 applied in part, 0 rejected. Gates after the changes: check_review 0 FAIL / 0 WARN (body 6,976 characters); verify_quotes 47 found / 0 missing; audit_tally passes for both topics.
