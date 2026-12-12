# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | arXiv:1911.11610 v1 is 2019-11-24, more than six months before the target's 2020-05-29 v1; the month-level window mislabelled it. | Verdict, M06, Appendix cutoff (day-level), refs.json first_public and note, reference label in md, refs and row JSON (label override after the reference build), verdict.json standing, audit cutoff, candidate timing and recount (12 prior, 8 [concurrent]) |
| 2 | applied | [1] Sec. I and Sec. VII: encoder initialized from a separately trained EEG-to-acoustic+articulatory regression network, and frozen layers of a separately trained recognizer feed the TCN on data set A; target Sec. 2 calls its generator "very similar". Only the adversarial objective is new, shown once, and it loses on 7 of 12 test sets. | M06 set to standard; Verdict, M06 section, slots (n 12, matched 10), `short`, audit design counts (10 of 12 (a); Brain2Char and [1] (b), [1] also (c)), extra.json |
| 3 | applied | [1] Sec. VII: 85.33% at 30 unique sentences on data set A (frozen variant); [1] Sec. IV: data set B was used earlier under a different split. | Standing anchor 85.33% / 84.9% "under the same random split"; verdict.json prior_best, basis, `short` |
| 4 | applied (relabel only) | Numbers confirmed by the evaluator; the comparator is no longer labelled [concurrent]. | M06 |
| 5 | applied | VAE Table 2: 74.48 and 78.15 at 120 and 150 against 79.00 and 84.62. | M06 State of the art |
| 6 | applied | Target Sec. 3 states the baseline was performed; values equal [1] Tables I-II. Worded as an inference and the authors' statement cited. | Verdict, claims bullet 1 |
| 7 | no change needed | Wording already conditional. | – |
| 8 | applied | No seeds or repeats reported; "one run" not stated by the paper. | Verdict, M12 slot, standing basis |
| 9 | applied | [1] Sec. VII says "roughly around 5 to 10 % increase in error rates"; now quoted. | Claims bullet 4 |
| 10 | applied | Overlap inferred from 30 repeated prompts and a split by recording. | Claims bullet 4, marked as inference |
| 11 | applied | Quoted in full from Sec. 7. | Claims bullet 1 |
| 12 | no change needed | Agrees with the population. | – |
| 13 | applied | Body cut to 6,621 characters by replacing text. | Whole body |
| 14 | no change needed | Format and citations confirmed. | – |
