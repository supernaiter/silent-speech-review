# Triage of the evaluation

16 findings: 14 accepted, 2 partly accepted, 0 rejected.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | M06 audit: ELM 2, kernel ELM 1; Qureshi used a sigmoid ELM (Alsaleh 2019, Ch. 3, Sec. 3.5). | verdict.json short and position, row summary, Verdict sentence 2 |
| 2 | accepted | Min 2016 Results: ELM, ELM-L and ELM-R "much better than those of SVM-R, which are approximately the chance level of 50%" (notes c25). | M06 paragraph on the RBF-kernel SVM; verdict position |
| 3 | accepted | Van Dyck 2026 Supplementary Table 4, Nieto 2022 row: oracle minus nested -1.0 to +4.0 points (notes c28); oracle picks one configuration per subject; target reports one setting per algorithm (§3, notes t66). | M12 paragraph; Verdict no longer ties the oracle to 47.92%; verdict position |
| 4 | accepted | §3: settings chosen by tenfold CV and "We selected the best average cross-validated accuracy for each algorithm"; scoring and tuning folds coincide on that wording. | Verdict, M12 paragraph (marked inference), slots M03 note |
| 5 | partly accepted | Jahangiri is prior (online 2018-12) and a ranking result with one class per run. Labelled prior, condition and online date added in text and table; Reference keeps the issue year 2019 with the online month in the text. No later subset-against-whole-head comparison was read, so the line stays on the prior. The M06 sentence on 96.4% was removed. | M05 State of the art line, slots M05 sota, M06 State of the art |
| 6 | accepted | Nguyen 2017 Sec. 1: Wang 2013 used 30 and 15 Broca-Wernicke channels, "No specific effect on the classification accuracy was reported" (notes c27). | M05 Usual approach |
| 7 | accepted | §4 "marginal penalty" (notes t33); §4 "We achieved consistent results with the other research using ELM" (notes t65). | M05 paragraph, M06 Usual approach |
| 8 | accepted | Alsaleh 2019 Ch. 3: sigmoid ELM; words go, back, left, right, stop (notes c15, c26). | M06 Usual approach |
| 9 | partly accepted | "fulltext" removed from matched_tier. The renderer labels any count-bearing tier as "pattern match", so matched and n stay null for M05, M06 and M12 and the counts were removed from the table field text; counts with denominators remain in the body, the notes and the Appendix. | slots.json M05, M06, M12 |
| 10 | accepted | Counts sum to 23 in each topic. | Body now states "N of 23 (k unclassified)" for M05, M06, M12 and the Verdict |
| 11 | accepted | M12 audit lists Suppes 1997, Deng 2010, Yoshimura 2016, Nguyen 2017, Sereshkeh 2018. | Appendix M12 line names all five |
| 12 | accepted | The five priors are classified on the chance reference only. | M12 verdict sentence |
| 13 | accepted (no text change) | Table 1 is four-class with balanced classes; the formula holds. The optional addition was left out for length. | none |
| 14 | accepted | Abstract maxima 49.77% (S4, Table 1) and 85.57% (S1, Table 3) (notes t67). | Claims-outrun bullet 2 |
| 15 | accepted | Appendix parentheticals and "each decided at the term" removed; "folders" replaced by "records" in the Appendix, plan and audit term-search fields. | Appendix, plan.json, M06 audit |
| 16 | accepted | Van Dyck metric is balanced accuracy; no decoder above chance (Supplementary Table 4). | slots M06 sota |

Gates after triage: check_review 0 FAIL, 1 WARN (read budget from reused published tables); verify_quotes 82 found, 0 missing; audit_tally exit 0 on all three audits. Body 6,999 characters.
