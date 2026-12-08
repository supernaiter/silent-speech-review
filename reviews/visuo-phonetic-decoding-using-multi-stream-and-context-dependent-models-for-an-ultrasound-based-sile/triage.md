# Triage of the evaluation (2026-12-08)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Jou 2006 (Sec. 2.3), Jou 2007 and Wand 2007 (Sec. 3) state context-independent models; Wrench and Richmond 2000 and Uraga and Hain 2006 tie triphones with decision trees on articulatory data. Context-dependent 4 of 14 (all confirmed), context-independent or word units 10. Verdict stays standard, now because tied triphones on articulatory data and EMG are prior. | Verdict, M06 section, table, Appendix, slots, extra, verdict.json, appended audit keys; refs Wrench 2000, Uraga 2006, Jou 2006 added |
| 2 | applied | Table 1 A vs C: S -1,180, I -910, D +1,488; §4 says "fewer substitution and insertion errors but more deletion errors". | Verdict, M06 fusion paragraph, claims-outrun bullet 3 |
| 3 | applied | Tier wording: "keyword matches" in prose and JSON; "pattern match" kept only as the rendered matched_tier; Verdict counts tier-labelled; open item reworded; extra key renamed string_match_unique. | md, slots, extra, audit keys |
| 4 | applied | Table 1 compares multi-stream with feature fusion (A-C, B-D); the missing comparison is the best single stream. | Verdict |
| 5 | applied | Table 1 caption defines Δ as a 95% confidence interval; unconstrained multi-stream 57.7+1.0 vs 59.5-1.0 overlap; CD gains clear it. | claims-outrun bullet 1, M06 paragraph, M12 note |
| 6 | partly applied | Dropped "6 points higher"; added monophone targets for Tóth 2018; Hueber 2012 described with its quote ("the context-dependent HMMs, trained for the baseline technique"), another speaker, 10 sessions, no LM. The "same multi-stream recipe" wording not adopted: not in our notes. | M06 state of the art, audit key, slots |
| 7 | applied | Wand and Schultz 2009 already tree-clusters; Wand 2009 adds bundled features. | M06 paragraph |
| 8 | applied | §2.3 (32 found optimal on validation) and §3 (4 found optimal). | M06 paragraph |
| 9 | applied | Target §1 "similar to that used in [6]" = Interspeech 2008-527. | Verdict, refs |
| 10 | applied | Concatenation 23 vs multi-stream 21 (mention counts); [concurrent] bin 6 studies, 3 multi-stream. | Verdict, M06 fusion usual approach, Appendix, audit key |
| 11 | applied | Dean 2007 concerns audio and video streams. | M06 fusion paragraph ("(inference)", "with another front end") |
| 12 | applied | 2008: (20,15,15) coefficients. | M05 table cell |
| 13 | applied | Year 2009 used throughout; process word removed. | extra, audit verdict key |
| 14 | applied | M06 matched 10 of 14 (pattern match tier), M12 matched 2 of 2 (confirmed). | slots.json |
| 15 | applied | §2.3 answers it. | Question 4 deleted |
| 16 | applied | Process note. | Appendix |

Also: the M12 audit was rebased on the current components table (keeps the silent-vs-vocalized appended keys); only slug-suffixed keys and one read entry added.
