# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | arXiv 2609.40359 (30 Sep 2026, [concurrent], same group) Sec. 2: full d'Ascoli decoder on LibriBrain100 subject 0 reaches 22.0% on synthetic overlap signals vs 22.3% on MEG; Table 8: SimpleB2T 1.23% of SUBTLEX-UK entropy (Full, one observation). The target (App. G) does not state whether its selection decoder encodes windows jointly, so the confound is stated conditionally; `ahead` kept since concurrent work cannot remove it. | Verdict; M12 State of the art (today); M07 text ("for this decoder", "one decoder"); new first bullet in claims-outrun; field-needs M07; new question; standing.today; short; linkedin |
| 2 | accept | Antonello's 13.9 bits is per fMRI volume within distractors (Sec. 3), a different unit from bits per intended word. | Verdict first sentence; M12 State of the art; standing.prior_best |
| 3 | accept | App. F.2: isolated rows use accuracy (P = 0.471, 0.940); App. F.5: CMU coverage only for 125k rows; Sec. 5.1: Tang reported with dataset, not retrained. | "Table 2 mixes estimation bases" bullet |
| 4 | accept | doi-10.1101-2025.04.24.25326368 is the preprint of pmc-12337102-sharedmotor (same title and authors). Merged. | M07 audit; M07 text, Appendix, slots (n 35, matched 20 after item 5); linkedin |
| 5 | accept | Zhang 2024 selects syllables; the inclusion rule covers word sets. Excluded from the population (frequency-ranked 3), still cited as the nearest coverage-motivated design. | M07 audit; M07 text; Appendix inclusion rule |
| 6 | accept | Boundary stated: the M07 population is brain decoders, the setting of the selection experiment; the absence claim rests on the all-signal search. | Appendix M07 inclusion rule |
| 7 | accept | Target Sec. 2 names Speier 2013 (frequency-weighted prior for P300 spellers); DOI 10.1371/journal.pone.0078432 resolves. | M12 Usual approach; refs |
| 8 | accept | Held-out accuracy = sum over chosen words of test frequency times accuracy = test coverage times frequency-weighted in-vocabulary accuracy. | Claims-outrun bullet 2 |
| 9 | accept | Mugler 2014 Results: "for a hypothetical BCI". | M12 Usual approach |
| 10 | accept | arXiv 2609.03231 Sec. 3 and arXiv 2609.40359 Table 8 also report OVMI. | Verdict; Appendix; refs |
| 11 | accept | Target now cited first, so it carries no [concurrent] label; LibriBrain100 and PNPL lists end in "et al."; Kunz second author "Abramovich Krasa, B."; d'Ascoli preprint title noted in refs.json. | refs.json; References |
| 12 | accept | Count changed to 35 and timing-shortcut bullet added. | linkedin.txt |

Counts: 12 findings; 11 accepted, 1 accepted in part, 0 rejected.
