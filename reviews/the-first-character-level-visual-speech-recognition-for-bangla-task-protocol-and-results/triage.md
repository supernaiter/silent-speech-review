# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Karim et al. Table 5 (Scratch 17.13; best 45.83) and Sec. 3.2 (90/30/30 speaker-disjoint split) checked; the review's own comparability argument makes these top-1 values comparable with 21.85% exact match | Verdict sentence 1; verdict.json standing (at_publication "no shared measure", today rewritten); short; M08 State of the art |
| 2 | accept (option b) | BND thesis (IUT, September 2025) retrieved: Sec. 3.1 "50% unseen speakers in validation and test sets", LipNet with a classification head (Sec. 3.2.1), 46.2% test accuracy (Sec. 4.3.4); two-unit error precedent Cho and Yoon 2024 | M12 verdict ahead -> standard in text, slots, extra; M12 section rewritten |
| 3 | accept | Target Sec. 3: "every label used at test time also occurs in training"; Sec. 3: decoder may emit off-list strings | Verdict last sentence credits the authors; claims bullet 2 reworded (exact match stricter than top-1) |
| 4 | accept in part | BND thesis read and added (closed list, held-out speakers). BRAC "Silent voice" thesis (hdl 10361/22768) repository page blocked; added as a closed-list 20-word classifier by its record, counted among the 6 by published description | Audits (candidates, usual approach 7 of 8, 8 of 8), Appendix, slots, extra |
| 5 | accept | LipBengal Sec. 4.6 states only speaker-wise loading before a 60/20/20 partition | "speaker separation not stated" in Verdict, standing, audit SOTA metric |
| 6 | accept | Rule: SOTA cell only for the same task and condition | M08 cell now the concurrent LipBengal top-1 labelled [concurrent], closed word head; M12 cell "–"; target removed from M12 State of the art line |
| 7 | accept | Six of eight studies counted by published descriptions | matched_tier "confirmed (2 read in full; 6 by published descriptions)"; Appendix wording |
| 8 | accept | Process wording in verification_status and Appendix | "all decided", "no source text in the collection" and the inference sentence removed |
| 9 | accept | Sec. 7 states the run report gives the parameter count | Question replaced by the same-split classifier question |
| 10 | accept | LipBengal online 25 Dec 2024, issue Feb 2025 | "online December 2024" once in M08; 2025 in Appendix and reference |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL 0 WARN; verify_quotes 50 found 0 missing; audit_tally OK on both audits.
