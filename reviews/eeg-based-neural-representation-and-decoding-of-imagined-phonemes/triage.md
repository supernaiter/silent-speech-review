# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Min et al. Table 2: S2's 99.30% is /i/ vs mute; S3-S5's best pairs are against mute; the best vowel pairs are 86.47 (S1), 99.02 (S2) and 70.38 (S3), all /a/ vs /i/ | Verdict sentence 1, M04 State of the art, slots M04 sota, standing.prior_best, short, audit state_of_the_art, linkedin |
| 2 | accept in part | Yoshimura et al. 2016 confirmed in source: 82.5% ("Group" prior) for 2-class, 10 participants, 32 g.LADYbird active sensors on a g.USBamp, fMRI hierarchical prior. Added as a prior read and cited in the standing. DaSalla et al. 2009 is confirmed by its DOI record but has no source text in the collection; it is named in the Appendix, and its accuracy is not cited | Verdict, standing, refs.json, notes y1-y4, audit read_fulltext, Appendix |
| 3 | accept | Recomputed: SE = 6.59/sqrt(10) = 2.08; t = 2.03, 1.55, 1.07 for null means of 56, 57 and 58% | M12 paragraph (t = 1.1-2.0, p = 0.07-0.31, marked as own calculation); Verdict narrowed to the group-average claim; the BH-corrected 30% is kept as the result that holds |
| 4 | accept | Yoshimura "Bestcond" is the mean of per-participant best accuracies over activation conditions (Results); Min lists per-subject top pairs from the same folds | M12 Usual approach; Appendix design line (1 of 25 for any analysis choice); "over class pairs" kept explicit |
| 5 | accept | Bhadra et al. use syllables, online, five days; not the same task and condition | slots M12 sota set to "–"; text names Bhadra as the closest design that removes the selection; notes b4 supports 15 participants |
| 6 | accept | § II.A gives 10 trials per session and 6-10 sessions; § II.B gives 200 µV rejection; Min et al. used a 64-channel HydroCel net with features from 60 channels | M12 trial wording ("at most", before amplitude rejection); M04 "60 of 64 channels"; notes p8, t27 |
| 7 | accept | The Appendix supports only the absence of per-participant pair ranking in concurrent or later work | Verdict sentence 1 reworded to match standing.today |
| 8 | accept in part | DaSalla et al. 2009 has no record in the collection, so its design cannot be checked here; it is named next to Coretto et al. as absent and not counted. Denominators stay at 25 | Appendix; audit prior_tally |

Gates after triage: check_review 0 FAIL / 0 WARN (body 6,914 characters); verify_quotes 43 found, 0 missing; audit_tally 0 FAIL.
