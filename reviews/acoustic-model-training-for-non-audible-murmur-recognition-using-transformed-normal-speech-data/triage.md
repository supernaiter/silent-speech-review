# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Thesis Fig. 19 shows a fourth bar, SAT with factorized transforms plus MAP update, at about 71.2% on the same 41-speaker test; thesis Sec. 5.4 and 6.4 describe it; the ICASSP paper omits it. The thesis (2011-02-02) stays the first-public version for dating, so the standing uses 71.2% with the ICASSP 70.6% beside it. | Verdict sentence 1; verdict.json standing and short; M03 State of the art; new claims bullet "Best variant omitted"; Appendix dating line; ref 1 note; notes t26 |
| 2 | accept | Strict rules require repetition; one test set, no per-speaker results or second corpus. | M03 verdict sentence |
| 3 | accept | Jou 2004 Sec. 3.5 runs FSA-SAT on the regressed data; Sec. 3.3 retrains on low-pass filtered Broadcast News. What is new narrowed to the mapping being the SAT transform itself, estimated without parallel data. | Verdict; M03 Usual approach and evidence; audit prior_design |
| 4 | accept | Re-read Fig. 5: half-widths about 0.8 points. | M03 section; notes t3; verification_status |
| 5 | accept | Crossref: doi 10.1109/TASL.2009.2037398 created 2009-12-01 (early access), print 2010-08; prior. Added to the prior population as normal-speech initial model then adaptation (design as the target describes it): 20 of 22. | Appendix; M03 counts; slots.json M03 (matched 20, n 22); audit dated_counts and usual_approach |
| 6 | accept | 130 candidate entries are first public after 2011-08; none reports multi-speaker murmur dictation. Count added to the audit and Appendix and referenced; standing.today filled. | Verdict; M03 State of the art; Appendix; verdict.json |
| 7 | accept in part | The gate counted 6,826 characters (under the cap); after finding 1 added text, the body was trimmed to 6,916. | Throughout |
| 8 | accept | Dropped "appended"; reference 7 note no longer starts with "Later". | Appendix; refs.json |
