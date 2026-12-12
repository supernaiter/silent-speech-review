# Triage: development-of-novel-lip-reading-recognition-algorithm

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Suh et al. 2004 Sec. 3 and 3.2: the network is trained on the database of all 10 subjects, and the test set is the subset from two of them (notes p8, p15) | Verdict, M06 evidence paragraph, verdict.json standing.prior_best |
| 2 | accepted | Target §II.C: TP requires the correct vowel (t45); substitutions count as FP only (t19) | "TPR is inflated" bullet rewritten |
| 3 | accepted | Target §IV credits Ibrahim et al. 2012 with lip height, width, area, perimeter and ratio (t41, t42) | M06: the "additions" clause is replaced by "all five parameters appear in work the paper cites" |
| 4 | accepted | Audit decision for isca-mori98b_icslp: no visual-only vowel result, so it fails the inclusion rule; moved to the excluded recognizers | Audit (9 included, 35 excluded recognizers), Verdict, M06, table (6 of 9), Appendix, extra.json |
| 5 | accepted | Target §II.B "Close your mouth to initialize!" (t43); the five parameters are named in §II.A | M03 table cell, note "template origin", Verdict wording "source (speakers, utterances)" |
| 6 | accepted | Table 1 caption "in three conditions" (t44); totals 3109; TP+FN 2369 > 2285 vowel frames | Contradiction bullet; the Verdict links it to the 80.70% |
| 7 | accepted | KUCHIMOJI Sec. 5.1: vowels separated by closed-lip states (s6) | M06 State of the art |
| 8 | accepted | No design credit while the origin of the vectors is unstated (§II.A) | M06 evidence paragraph |
| 9 | accepted | Process wording in verification_status | extra.json verification_status reworded |
| 10 | accepted | Body was 6,998 characters | Trimmed to 6,742: removed the "English vowel" bullet, the M01 next step and one question; shortened other sentences |
