# Triage of the independent evaluation (2026-12-02)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | notes.json had been replaced by a 54-entry target-only file; regenerated from make_notes.py (78 entries, no model field); verify_quotes 72 found, 0 missing | notes.json, claims.md |
| F2 | applied | Pei 2011 Sec. 2: "features at each location to a Naive Bayes classifier"; "accuracies ... for the best location" | M12 Usual approach |
| F3 | applied | Brumberg 2011 Abstract: 38 phonemes, chance 1/38 or 2.6%; Willett 39 phonemes | M06 State of the art |
| F4 | applied | Target Discussion cites ref. 22 for the tongue-height main effect; Brumberg Results: ANOVA main effects on classification | Verdict; M12 sentence removed; verdict.json position |
| F5 | applied | Target Results: "consistent across different neuronal subpopulations (Fig. 3b and Supplementary Fig. S4)" | M12 evidence |
| F6 | applied | Target Results concession quoted exactly; Discussion inference stated as a motor-control role | Claims outrun, second bullet |
| F7 | applied | M03 note now points to M12; M05 confound location changed to § Methods | slots.json M03; M05 text |
| F8 | applied | Guenther 2009, Kellis 2010, Brumberg 2011 single participant; Guenther and Brumberg same participant | M12 verdict sentence |
| F9 | applied | Whole-wiki full-text pattern run (256 folder hits; 4 prior studies, none a depth-microwire decoder outside motor cortex); recorded as fulltext_tally in the M05 audit | Appendix M05; M05 audit |
| F10 | applied | Sixfold CV test folds are disjoint; training data are shared | M12 evidence |
| F11 | applied | Wandelt Introduction: "six words and two pseudowords" | M12 State of the art |
| F12 | applied | Abstract: "could be applied" | Verdict last sentence |
| F13 | applied | Slug-keyed known-item recall (4 of 4, seeds listed) added to the three audits; Blakely 2008 named through Brumberg 2011's description, counts unchanged | audits; Appendix |
| F14 | applied | Methods: units from different sessions treated as different | M12 Usual approach |
| F15 | rejected | Carry-over from the previous utterance depends on unreported utterance timing; the blocked-drift point already stands; no space under the length limit | – |
| F16 | applied | 49 speech-related units are in Results; the "ah" bullet was removed (F18) | M05 evidence |
| F17 | applied | Chinese candidate title translated in the three audits; reader model field removed | audits; notes.json |
| F18 | applied | Labels bullet and M05 method restatement cut; body 6,995 characters | draft |

Applied 17, rejected 1, unverified 0. Verdicts unchanged (M05 standard, M06 standard, M12 behind).
