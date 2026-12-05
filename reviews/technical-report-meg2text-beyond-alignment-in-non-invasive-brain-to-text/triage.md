# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | PNPL 2026 Table 1 gives 73.23% BAcc@10 and 25.60% BAcc@1 for the d'Ascoli reference on the Subject 0 competition test split; LibriBrain100 Appendix E.1, Fig. 14 gives 0.739 for that decoder on Subject 0 | M06 State of the art rewritten with conditions and the joint-window link to M12; "highest reported today", "best earlier value" and the Sherlock-gap inference removed; M06 table row and topic state of the art changed |
| 2 | applied | Table 4: training-prior log adjustment 60.56% with 0.0% on the six zero-hit words; cross-fitted offsets 56.43%; only in-sample offsets reach 64.31%; Sec. 7 on checkpoint mismatch | "mostly class bias" and "minimal explanation" removed; M06 body reports the tested corrections; claims bullet and M06 next-step reworded and credited to Sec. 7 |
| 3 | applied | MAD (arXiv:2406.01512) is co-authored by both target authors and compares against Gaussian-noise inputs (Sec. 4.3) | "three" used in Verdict, M12 and Appendix; MAD cited and read |
| 4 | applied | The four prior retrieval decoders on naturalistic listening MEG (Defossez 2023, Wang 2023, d'Ascoli 2024, MEG-XL 2026) score by similarity | Sub-count added to M06 Usual approach, Verdict and Appendix; verdict stays standard (common in the broad setting, new within its line, shown once) |
| 5 | applied | Top-1 −0.21 and +4.00 [+1.02, +5.72] come from the checkpoint-B comparison (Sec. 5.2, Table 3) | M06 body attributes both to that comparison with the authors' Sec. 7 caveat |
| 6 | applied | Sec. 7 states test-mean selection; validation means are given for few variants | Selection bullet opens with the authors' statement, compares 66.39% with 64.03%, calls 64.23% vs 64.22% a tie |
| 7 | applied | The deciding design is the no-brain control, 7 of 39 | M12 table cell and slot note show the control count |
| 8 | applied | 15 + 13 + 9 + 2 = 39 | M06 Usual approach names the 2 match/mismatch designs |
| 9 | applied | Timing-shortcut paper Sec. 3: isolated real MEG 9.5%; control run on d'Ascoli decoder variants | M12 State of the art adds 9.5% and names the decoder |
| 10 | applied | Window rule | Wording removed with finding 1 |
| 11 | applied | Process narration in published fields | Appendix, M06 text, design-count tiers and the appended screen note reworded to tier and counts only; earlier reviews' published keys left unchanged |
| 12 | applied | Published tally keys must stay as on the main branch | Topic-table tally restored exactly; this review's tally kept under its slug-suffixed key |
| 13 | applied | Task, vocabulary, participant, session, mode and key result are stated in Secs. 1, 3, 4, 5.1, 7 | Row fields filled from the notes |
| 14 | applied | Sec. 7 cites the timing-shortcut work and calls for unseen-participant tests and notes omitted training-fitted offsets | Verdict says the paper concedes timing cues (Sec. 7); two next-step items credited to the authors |
| 15 | applied | "language-model fusion" is in the Abstract; 0.14 in Sec. 5.1 | Verdict gives both locations |
| 16 | applied | Lead misattributed the gain; the 22 include category and sentence classes; the control used a related decoder | LinkedIn text rewritten (not published) |
| 17 | applied | v1 date and title are known from the arXiv listing, not from the v2 text | Source and retrieval date recorded in the review JSON metadata; reference note says so |

Applied 17, rejected 0.
