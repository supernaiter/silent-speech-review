# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Correct: only two of the four earlier Lombard tests were read (Marxer 2018, Heracleous 2010); Petridis 2018 is a speaking-mode study. Heracleous 2013 and Huang and Chen 2001 have no open copy. The `ahead` verdict stays, on the stated basis: the two read hold no speakers out, the 2013 study used four and three speakers (Marxer 2018, Sec. 6.4), and the target tests 12 held-out speakers. The splits of 2001 and 2013 are recorded as open items. | Verdict; M04 section; Appendix; M04 audit verdict and tally; extra.json open_items |
| 2 | accepted | The 161 of 166 class is a keyword class and includes broadcast corpora (LRW, LRS). The design is now worded as "no Lombard or noise-produced speech named"; `matched` is set to null in slots.json, so the table shows no count in brackets. | M04 and M01 usual-approach lines; slots M01/M04; audits usual_approach_<slug>; Appendix |
| 3 | accepted | Petridis 2018 trains on one speech mode and tests held-out subjects on the others (notes p6). | M04 verdict sentence; slots M04 note |
| 4 | accepted | AVSRBench Sec. III: Auto-AVSR "is trained on 3,448 hours of AV data"; Sec. IV-C: "Results include the entire dataset". | verdict.json standing.today; notes s1, s3; Verdict; M04 state of the art |
| 5 | accepted | MLD-VC Table 1 gives an offline Lombard-Grid audio-visual value of 4.93 (CER 3.06), with a model trained on Lombard GRID (Sec. 3.4.3). The column is read as WER from the table layout. Added as [later], audio-visual, on another split. | M04 and M01 state-of-the-art lines; refs (huang2026when); notes s4, s5; audits |
| 6 | accepted | The gap below any spread is consistent with "correct estimate". The bullet now states the unreconciled contradiction with Marxer's significant gain (t = 3.97, p < 0.001; Sec. 6.3). | Claims-outrun bullet 2; notes p10 |
| 7 | accepted | WER on all words with held-out speakers vs keyword errors with seen speakers. Now worded as "points the same way, on different metrics and speaker splits". | Verdict; M01 section |
| 8 | accepted | No later search for share sweeps. The clause is replaced by the one later in-domain model, which trains on the mixed corpus without a sweep. | M01 state of the art |
| 9 | accepted | linkedin.txt written to match the triaged review, with the arXiv id. | linkedin.txt |
| 10 | accepted | Duplicate year removed. | Bibliographic line; refs container |
