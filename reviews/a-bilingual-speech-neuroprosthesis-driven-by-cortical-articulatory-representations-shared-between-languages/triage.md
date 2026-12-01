# Triage of the evaluation (18 findings)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Results, Fig. 3j (t40): P = 0.08 train English, P = 0.03 train Spanish; Fig. 3 legend gives the opposite assignment (t46); source-data medians 56.5/50.8 and 53.8/48.1 (c17) | Claims bullet 2 (drop of 5-6 points both ways, inference; authors' "compelling evidence" sentence quoted in full); new question on the legend/Results mismatch |
| 2 | applied | Fig. 1c source data medians 57.1 / 75.0 / 87.5 (c15); authors' "importance of language modelling" (t51) | M07 body rewritten; Verdict no longer says chance-level choice drives the result |
| 3 | applied | Fig. 3g fold accuracies are multiples of 1/104 (c18), about 1,040 trials, 99% CI 49.0-55.8 (t13) | Low-power claim and trial-count question removed; Verdict and row limitations reworded |
| 4 | applied | Zinonos Table 1 hours 1,333 vs 204 (p29), RE 32.8 and MH 49.6 (p30), Sec. 5.3 (p31) | M03 state of the art; equal-data comparison sentence; audit state_of_the_art (value 32.8) |
| 5 | applied | Inoue Sec. 3.4 single English speaker (p32) | M03 state of the art |
| 6 | applied | Gauvain 2004 Sec. 1 PPRLM (p33, p34); only lm_score_competition pattern hits are target versions | Verdict sentence on repetition (21 blocks, one participant, in-corpus phrases); Appendix boundary sentence; audit acoustic_boundary_check. Verdict stays standard |
| 7 | applied | Moses 2021 60.5% / 25.6% (p27); target 70.6% (t3), 104 classes (t30) | Verdict sentence 3 (both conditions) |
| 8 | applied | Afouras Table 2 caption chance 7% (p28); target chance 57.1% (c15) | M07 state of the art |
| 9 | applied | Methods, Classification (t12) | M07 body |
| 10 | applied | Fig. 4f row at 0.079 h (c19) | Claims bullet 4 (inference replaced by data) |
| 11 | applied | Results, P = 0.004 (t48) | Claims bullet 3 |
| 12 | applied | Plan and audit inclusion rules; Correia 2015 in ledger, Correia 2014 target ref. 68 | Appendix setting paragraph; inclusion rule names language classifiers |
| 13 | applied | slots/extra notes | matched_tier now "confirmed (curated design count, prior decoders)", matched 16 (M07) and 12 (M03) of 24; "matched set to null" clauses removed |
| 14 | applied | doi-10.1038-s41586-019-1119-1 in the wiki | Same group count 9 (Appendix, audits) |
| 15 | applied | t6, t50 | M07 body ("The authors report chance at the first word"); M07 next step credits authors' code-switching proposal |
| 16 | applied | t49 "Similar to our previous work 13" | Claims bullet 1 cites the target passage instead of [2] |
| 17 | applied | Crossref title differs from v1 | Reference note "(v1 title; later versions retitled)" |
| 18 | rejected | Study outside the wiki, not read; it is [concurrent] and cannot change prior counts | none |

Gates after triage: check_review 0 FAIL / 0 WARN (body 6,967 characters, 11 references); verify_quotes 101 found / 0 missing / 3 unchecked; audit_tally exit 0 for both audits.
