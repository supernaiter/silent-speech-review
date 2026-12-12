# Triage: Lip Localization and Viseme Classification for Visual Speech Recognition

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Watanabe and Kohda, Table 4: proposed combined network <2-A>+<5-A> tests at 94% (X) and 80% (Y); 91/76 was mapping <2-B> | Verdict, verdict.json standing.prior_best and position, linkedin.txt, audit note, notes w6 |
| 2 | accepted | Target Sec. 3.1 cites [31] for localisation, Sec. 3.2 [29] for tracking, Sec. 4.2.2 [30] for classification; the audit record crediting [30] with the dark area was not supported by the target | M06 section; audit cited_decisions for [29]-[31]; notes t35 |
| 3 | accepted in part | The target's Sec. 2.2 names only Petajan's geometric parameters; the mouth-area item came from a 2007 thesis description, not the target. Text keeps Wojdel as the precedent; the audit record now states its source | audit cited_decisions [1]/[25] |
| 4 | accepted | Wojdel Table 1 compares geometric only with combined teeth and cavity features | Verdict, linkedin.txt |
| 5 | accepted | 26 geometric vs 27 appearance only of 53 | M06 Usual approach ("split about evenly") |
| 6 | accepted | Train/test equality and the 41-of-42 count depend on unstated speaker and token conditions | Claims section items; Questions |
| 7 | accepted | Sec. 5.1 and Fig. 22 compare with SIMI MatchiX (NCC) in example frames | Verdict |
| 8 | accepted | Eqs. 11-15, Fig. 21: template distances scored by per-feature, per-syllable networks | M06 section |
| 9 | accepted | Sec. 6: "the totality of the French language visemes"; teeth and tongue features proposed by the authors | What the field needs next (M08); M06 section credits the authors' proposal |
| 10 | accepted | Aboutabit Sec. 3: CV sequences extracted from sentences by acoustic labelling | Verdict, verdict.json standing.today, notes a7 |
| 11 | accepted | Body trimmed to 6,816 characters | Verdict, M06, claims, questions |
