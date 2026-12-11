# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Wang 2021 Sec. 3.2 splits data, not sentences; the target measures an 8-point shuffling gain (Table 1). Shuffled 77.1% vs 79% is inside the 4% interval. | Verdict sentence 1, standing (now "level with the best"), short, linkedin.txt |
| 2 | accepted | arXiv 2106.14016 Table 4: LM column "Ours 20.37", Te counts insertions (Sec. 4.2); random 80/20 split, five groups. 79.6% accuracy. Prior (2021-06). | Verdict, M06 State of the art, standing.prior_best, references (DOI 10.21437/Interspeech.2021-440), notes g1-g3, audit SOTA row |
| 3 | accepted | EcoCued uses 35 phonemes and a sentence-disjoint split; JLF3 25.8 = 100 − 74.2 copied. | Verdict, standing.today, M06 and M12 State of the art; M06 table cell now gives the random-split 79.6%; M12 cell "–" |
| 4 | accepted | Sankar 2023 Sec. 4: the 70.7% "cannot be used in practice since the ground truth is not known at decoding time"; 58.5% with GPT rescoring. | M07 State of the art, slots M07 sota, notes s8-s10 |
| 5 | accepted in part | The UAHCI system is British English and known only from its authors' 2025 description. Verdict now rests on the marker-coordinate precedent and the missing isolation; UAHCI kept as a further known prior excluded from the count. | Verdict, M06 body, Appendix, audit counts_at_target_time |
| 6 | accepted | Aboutabit and Heracleous priors use contour or marker parameters. | Verdict sentence 3 |
| 7 | accepted in part | Wang quote replaced by a full clause; SOTA row now carries its conditions. Role "later" is not an allowed role value, so the 2025 paper keeps role "prior" with timing "later" and a note. | audit read_fulltext and state_of_the_art (slug-suffixed keys) |
| 8 | accepted | arXiv 2001.00854 Sec. VI: each sentence and its repetition go to one side; correctness only. | standing.basis, M12 Usual approach, Appendix, references |
| 9 | accepted | Target Sec. 3.4 concedes "significantly worse" than [13]; abstract claims use 70.88% on relabelled references. | Verdict last sentence, Claims bullet 1 |
| 10 | accepted | Heracleous 2009 is isolated words; continuous word decoding is new here. | M07 body, Verdict |
| 11 | accepted in part | The gate counts the table; body trimmed to 6,920 characters. | M06, M07, M12 bodies, Questions |
| 12 | accepted | Process note removed; unresolved items reworded. | extra.json verification_status |

Counts: 9 accepted, 3 accepted in part, 0 rejected.
