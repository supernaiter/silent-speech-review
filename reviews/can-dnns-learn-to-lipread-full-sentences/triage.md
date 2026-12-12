# Triage: can-dnns-learn-to-lipread-full-sentences

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Thangthai et al. model "13 viseme or 38 phoneme units" (Abstract) and print the Neti map (Table 1), which differs from the target's 12-class map (Table 2). Their test set is 1,736 utterances (Sec. 4.1). The target removes SA sentences (Sec. 3.1). | standing.basis and task, Verdict sentence 1, M06 evidence paragraph, slots M02/M06, extra.json verdict_basis and open items, new question for the authors |
| 2 | accepted in part | The qualifier now sits in sentence 1. The corpus baseline of 34.54% is credited through Thangthai et al. Sec. 4.1; no new reference was added for the corpus paper, which has no source text in the collection. | Verdict sentence 1; M12 usual approach |
| 3 | accepted | WLAS Sec. 8: "This monotonicity could be incorporated as a soft or hard constraint"; the target credits this (Sec. 4). | M06 design paragraph; Appendix absence check bounded to the searched phrases; audit recall_check decision |
| 4 | accepted | WLAS already used an attention encoder-decoder; the additions give 61.58 vs 61.52 and 61.18 vs 61.52 (Table 1). Once the padding citations are removed, ahead has no gate-valid basis, so M06 is changed to standard. | M06 verdict in slots, audit, extra.json; Verdict sentence 2 |
| 5 | accepted | References that were cited only in the Appendix were removed (18 entries). Sanabria et al. and Thangthai and Harvey are kept because the M06 usual approach uses them; Chang et al. is kept for finding 6. "Read in full" became "read at the matching passage". | Appendix; refs.json; extra.json |
| 6 | accepted | arxiv-2302.10915 Abstract: "a new state-of-the-art of 12.8% WER". | M06 state of the art |
| 7 | accepted | 35 - 31.59 = 3.41 (target Sec. 4). | M12 usual approach |
| 8 | accepted | Sterpu and Harte 2017 Sec. 3.1: "the subset of 56 speakers". | slots M01/M03; question 1 |
| 9 | accepted | Sterpu et al. 2020 Sec. IV-D places the "misleading" statement in the speaker-independent scenario. | M12 state of the art |
| 10 | accepted | verdict.json position and the row's expert_take_long were regenerated from the final Verdict text, and both verdict files are identical. | verdict.json, <slug>.verdict.json, <slug>.json |
| 11 | accepted | The gate counts the table. The body is now 6,994 characters. | whole body |
| 12 | accepted | linkedin.txt now carries the qualified standing and the standard verdict. | linkedin.txt |
