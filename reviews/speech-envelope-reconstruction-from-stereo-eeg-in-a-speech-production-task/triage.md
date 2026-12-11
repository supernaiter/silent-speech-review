# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Chakrabarti 2015 Table 6 (Sec. 6.2.1): speech power r 0.36, 0.59, 0.68, 0.44, 0.32, 0.49, 0.44, 0.55 with the "exact same feature selection and linear regression technique" on gamma sub-bands at -200 to 0 ms. Sec. 3.3 also shows silence was removed before modelling, with a random 70/30 split, so the protocol differs from the target's. | Verdict; M06 section; standing.basis; notes p23 corrected, p31-p34 added; ref note; M06 audit note; extra.json anchor |
| 2 | accept | Roussel 2020 Sec. 2.1.4: CH2 (depth) did perception only. Verwoert 2022 and Kohler 2021 report no contamination; Verwoert 2025 reports none in 15 participants. Overlap between the Maastricht cohorts is possible, so the review states "all three studies" and gives no participant total. | M12 section rewritten around speech/silence timing; Verdict last sentence; named conclusion changed; notes p35-p37 |
| 3 | accept | Target Sec. II-E.1: "one correlation value for each trial", so the unit is per sentence, as in Anumanchipalli. | Verdict sentence 1; standing.basis; open_items; notes t25 |
| 4 | accept | The comparison mixed a spectral-bin mean with envelope medians. | Claims-outrun bullet rewritten (Verwoert 2022, all 10 participants above chance; Angrick 2021) |
| 5 | accept | The Angrick 2021 EMBC text is in the collection ("read aloud 100 short utterances"; no contamination or silent terms). Shigemi 2023 and Ben Ticha 2024 are not in the target's 34 references. | M12 counts 8/6/14/2 of 28; Verdict, M12 section, table, slots (n 28, matched 14), audit and extra.json design counts; labels corrected |
| 6 | accept | Verwoert 2025 is excluded as a non-decoder. | M12 state of the art and table cell changed to Verwoert 2022 (decoder, test negative); audit SOTA moved, read_fulltext role updated |
| 7 | accept | Inference, not arithmetic. | Sentence deleted |
| 8 | accept | Sec. II-B gives a 4 s response time. | M12 section and Question 1 reworded |
| 9 | accept | Chakrabarti 2015 Sec. 3.3 removes silence before modelling. | M12 section |
| 10 | accept | Process wording in JSON and reference note. | open_items rewritten; reference 11 note rewritten |
| 11 | accept | Follows findings 1, 2 and 5. | linkedin.txt rewritten |
| 12 | accept in part | The renderer needs the tier label. | Appendix states that the M12 table counts are design counts over 28 classifiable decoders, not the 618 keyword matches; audit note added |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
