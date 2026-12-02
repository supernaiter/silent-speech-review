# Triage of evaluator findings

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | eval_decoding.py:65-69 (beam search), 80-86 (forward plus argmax), 152 (--tf switch); model_sentiment.py:132-133 is the only sentiment path; notes e1-e3, k2 text revised | M12 body; audit M12 read_fulltext; extra.json open_items; question for the authors |
| 2 | applied | v3 footnote 1 (t12); Jo et al. footnote (j5) | Verdict sentence 2 cites p. 1 and [@jo2025evaluating]; M12 body opens with the authors' note |
| 3 | applied | Willett Results: sentences "the RNN was never trained on" (new note h2) | M12 body (2 of 23); M08 refutation; Appendix M12 |
| 4 | applied, partly | Sec. 4.1 splits within each task (t5); SemKey Appendix C on cross-task overlap (new note s7). Yin et al.'s leakage rates refer to their own split categories, none identical to the target's per-task sentence split, so they are not cited | Verdict strength clause removed; M12 body qualified (inference); new question for the authors |
| 5 | applied | b5 (Brain2Char 4-gram LM), c4, h1 | M06 usual approach; slot field; audit usual_approach design |
| 6 | applied | Phones counted as sub-word output like characters; Herff (dictionary) and Makin kept closed with that reason | M08 usual approach "no majority" (closed 10 of 23, characters or phones 12); slot field and note; audit; Appendix |
| 7 | applied | audit n_confirmed 2/1/3 of the usual-design counts | slots matched_tier names the screen and the read count; audit tier_detail; Appendix "(screened; n read)" |
| 8 | applied | Brain2Word is a closed concept classifier steering GPT-2 (w1, w2) | M12 body names Makin, Krishna 2019, Krishna 2020; audit behind rule and Appendix use 3 |
| 9 | applied | Suppes 1999 abstract: recognition of 24 or 48 sentences (new note p1) | Included as prior 23; all counts and Appendix updated |
| 10 | applied | Krishna 2019 in CTC and attention | Appendix M06; audit design label |
| 11 | applied | SemKey Table 2 (s8: 22.00/11.90 standard; SemKey 8.98), caption (s10), [41] = target (s9). The baseline row cites [41, 5, 26], so it is described as built on the target's design, not as the target alone | M06 and M12 state of the art; audit metric |
| 12 | applied | Jo et al. Table 5 split counts (j9), footnote random input (j8) | Verdict sentence 3 |
| 13 | applied | Table 6 row t19 and Table 7 neutral share t27 | Sentiment bullet |
| 14 | applied | Table 5 holds entity matching scores | M08 body |
| 15 | applied | Brain2Word outputs 180 concepts (w1) | Verdict last sentence cites [@sun2020brain2char; @willett2021high]; M08 describes Brain2Word as steering |
| 16 | applied | s3 | M08 state of the art and table cell name content recall and conditions |
| 17 | applied | Volume 16 is 2026 | refs year 2026 |
| 18 | applied | — | Reference 1 note |
| 19 | applied | — | extra.json open_items rewritten as data |
| 20 | applied | Appendix B states gaze synchronization | Claims bullet |
| 21 | applied | — | mk_verdict.py removes the double period |

Accepted 21 (finding 4 in part), rejected 0. Verdicts unchanged: M06 standard, M08 standard, M12 behind.
