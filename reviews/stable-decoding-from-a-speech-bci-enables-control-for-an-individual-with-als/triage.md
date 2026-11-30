# Triage, round 1 (independent evaluation, 16 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Moses 2021 Discussion: "decoding performance was maintained or improved by the accumulation of large quantities of training data over time without daily recalibration"; no frozen model in the main text | Verdict; M03 usual approach and evidence; Appendix M03; audit M03 |
| 2 | applied | Wandelt Results: "The classifier was retrained after each run of the online task, adding the newly recorded data." | M03 usual approach (5 of 8); table; Appendix; audit M03 |
| 3 | applied | Moses 2021 Results: "968 detected attempts were spurious", "191 attempts were not detected"; Metzger 2022 main text reports no detection errors (grep) | M12 usual approach (2 of 8); table; Appendix; audit M12 |
| 4 | applied | Ouyang Methods: months 7–11 model "tested on the remaining period (months 12–25)"; Results: months 1–6 model "relatively stable", 55.67% over 554 days | M03 state of the art; table; audit M03 |
| 5 | applied | Target §3: "long-term stability of ECoG implants in both humans [3, 20, 33, 34, 35]"; refs 3, 17, 18, 33 checked on Crossref | Appendix (named, not counted); Where (Framing); M03 evidence |
| 6 | applied | ahead rule needs repetition across seeds, subjects or datasets | Verdict sentence 2 |
| 7 | applied | Card Abstract: "on the first day of system use and following 30 minutes of collection" | M03 state of the art |
| 8 | applied | Leinders Abstract: "When applied to night data, daytime decoders caused ..."; "over a period of ± 1.5 years" | M12 state of the art |
| 9 | applied | Target does not state whether accuracy is scored after the rule; functional control (rule disabled) 86.49% | M12 evidence (inference); Questions |
| 10 | applied | Target §2.5: used days 236–313, 85.18%, no linear trend | Where (Mimed speech) |
| 11 | applied | Ouyang: one participant, two training windows, offline | Where (Stability) |
| 12 | partly applied | Version of record confirmed on Crossref (10.1186/s12984-026-02119-y, 2026-11-14); its numbers not compared, so the read preprint stays the main entry | Reference note |
| 13 | applied | Moses 2021 Fig. 1 and Willett 2023 cue each trial, not each word | M04 usual approach; Appendix; slots |
| 14 | applied | Target §2.5: "three enter commands in a row" | Table M09 and M12 labels |
| 15 | applied | Moses 2021 accumulation across months; 81-week analysis post hoc | M03 usual approach |
| 16 | applied | Target §2.5 "simulated real‐life settings in laboratory", §4 "one of the first steps" | Where (Home use) |
| process | applied (claim clarified) | known-item recall comes from seeds among the ledger-pattern candidates; no full-text pattern or recall sample was run | Appendix wording; audits (known_item_recall_basis) |
