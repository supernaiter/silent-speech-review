# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Diener 2015 Sec. 3.1: baseline selects units by minimal mean cosine distance in an exhaustive codebook search; it also changes frame size, LDA labels, MCD definition and unit settings. The 5.75 to 5.38 dB change is therefore not a scoring spread of one method. | Verdict, M06 section (0.37 dB argument removed; lead now judged on one run each, 20 and 13 utterances, settings chosen on them), verdict.json short and standing.basis, M13 slot note, What the field needs next, audit state_of_the_art metric |
| 2 | accepted in part | Dissertation Sec. 4.2.3, Table 4.2: six sessions including the target's four, 10% development split; DTW-MCD for audible EMG. Wording fixed. The dissertation stays the cited source because it is the text read; the TASLP article is not added. | Verdict, M06 State of the art, standing.today, audit broader metric, notes l2 |
| 3 | accepted | Kaburagi and Honda 1998 Sec. 4: synthesis with and without phoneme categorization, categorized speech preferred in 84% of stimuli. The novelty is narrowed to cost-plus-Viterbi unit selection, and the phone-constraint benefit is stated as open. | Verdict, M06 Usual approach and evidence, Appendix breakdown, audit counts and read_fulltext, notes p7 |
| 4 | accepted | Table 1: Spk1-Array has 10 evaluation utterances. | slots.json M12 choice (10-20) |
| 5 | accepted | Ref. 2 values come from the target's Sec. 4.5. | Verdict first sentence, standing.prior_best |
| 6 | accepted | 6.03 is the TD20 point of the stacking sweep (Sec. 4.5, Fig. 4). | Settings bullet |
| 7 | accepted | Paper Sec. 2: two male speakers, four sessions, session-dependent, audible. | extra.json open_items emptied; en fields set through fill_row --en |
| 8 | accepted | Crossref: Felps 2010 pp. 1990-1993; Kaburagi 1998 "paper 0425". | refs.json, References, .bib |
| 9 | accepted | Duplicate count in the table cell. | slots.json M06 field |
