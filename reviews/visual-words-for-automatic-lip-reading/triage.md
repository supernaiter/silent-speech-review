# Triage: visual-words-for-automatic-lip-reading

Evaluation: visual-words-for-automatic-lip-reading.eval.md (8 findings: 1 major, 7 minor). Result: 7 accepted, 1 accepted in part, 0 rejected.

1. Major, M07 caveat and non-comparable priors: **accept.** Sec. 8.3 does say the one rule "was used for simulation reasons only"; the caveat-free statements are in the Sec. 6.9 summary (and Sec. 8.4 item 2). The 7 fixed-constraint systems in the population are connected or continuous decoders (GRID grammar, 1050-word bigram, lattice grammar), so they do not show that isolated-word lip readers usually avoid test-label constraints. M07 is now standard (headline system uses the closed vocabulary alone, like 27 of 44); slots, extra.json verdicts and verdict.json/position updated. The oracle critique moved to "Where the claims outrun the evidence", crediting Sec. 8.3 and pointing to Sec. 6.9. Notes t46, t47 added.
2. Minor, session effect across distance measures: **accept.** Table 6.7 is WKNN/DTW/interpolation; the matched within-session value is 66% (Table 6.5, WKNN DTW). Verdict, claims bullet and linkedin.txt now say 66% against 45% with the same matcher; 25 speakers noted (Female_06 omitted). 45/66 = 0.68<!--calc-->, so "a third" holds. Notes t49, t50 added.
3. Minor, word-boundary condition: **accept.** SyncVSR Table 1 gives 95.0 ± 0.0 with word boundaries; added to the M08 state-of-the-art line, slot sota cells and verdict.json standing.today.
4. Minor, 52.82% vs 52.41%: **accept.** Table 6.8 average row confirms DTW with the rule is 52.41%; added to the inconsistency bullet. Note t48 added.
5. Minor, question already answered: **accept.** Sec. 5.1.2 says the 10 subjects are a random sample from the in-house database, all of whose subjects are test subjects. Replaced with the suggested question on recomputing weights without the held-out speaker.
6. Minor, M06 count wording: **accept.** Now "HMMs or HMM hybrids (34 plain HMMs)"; slot field updated.
7. Minor, Yu et al. 2006 wording: **accept.** Now "nearest-group-centre rule"; note p1b added (Sec. 5 of Yu et al.).
8. Minor, "pattern match" in the Appendix: **accept in part.** Two occurrences replaced with "keyword matches". One is kept as the tier label of the keyword-run count ("612 unique studies, pattern match"), because the Appendix must name the count tier (slot filled / pattern match) and the gate fails without it.

Gates after fixes: check_review 0 FAIL, 1 WARN (read budget); verify_quotes 60 found, 0 missing, 1 unchecked; audit_tally (no --write) runs clean on both audits. Body 7,000 characters. claims.md and compact.md rebuilt.
