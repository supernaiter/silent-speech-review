# Triage of the independent evaluation (2026-11-30)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Radar headset (hold-out remounted session), SFCW radar (88.87% inter-session), FMCW radar (session 1 train, session 2 test), Gaddy 2022 thesis (target ref [10]) checked; also Raugas 2010, Salomons 2023, Diener 2018 (described in a ledger thesis), Zhou 2025 LBLM (pooled unlabeled pretraining, held-out sessions), IR-UWB radar 2025 found. Decision recorded for each of the 41 M03 candidates. Population 26 prior decoders; own-user 24 of 26; non-invasive offline 16 of 17 | Verdict, M03, M12, Appendix, slots.json (M03 26/24, M12 17/16), both audits |
| 2 | applied | SFCW Abstract: 88.87% inter-session, 50 words, two speakers | M03 state of the art; chance 2% vs 4% named |
| 3 | applied | Target Sec. 2.2 describes MindSpeak as date-separated holdout plus real-time prototype; full text not openly available | M12 closing paragraph narrowed to the Appendix population; Appendix; verification_status |
| 4 | applied | Departure from usual design, standard because priors exist | Verdict, slot notes, verdict.json, row position_in_field |
| 5 | applied | M06 audit: HMM 30 of 54, sentence-as-class 1 (all-years mentions) | M06 usual approach, slots.json M06 field |
| 6 | applied | Sec. 5.2: "We do not claim that any individual branch is particularly important." | M06 |
| 7 | applied | Sec. 5.3 concedes task and adaptation mismatch only | Claims bullet 2 |
| 8 | applied | Sec. 3.9: 34 sessions for P003, 40 for P018, 41 otherwise | M03 usual approach |
| 9 | applied (modified) | SilentSpeller Sec. 7.5: text entry accuracy (1 - TER) 87%; Sec. 7.1: HMM recognizer with word bigram over the test phrases | M12 usual approach |
| 10 | applied | Sec. 3.11: live model trained on all history incl. LODO session, seed 42 | Verdict, verdict.json short, row fields |
| 11 | applied | Sec. 3.5: MCRP draws on masked reconstruction and data2vec self-distillation | M03 |
| 12 | applied | Target ref [35], Xu et al., BSPC 113 (Crossref created 2025-10), cited in Sec. 2.2 | Appendix same group |
| 13 | applied | Wording | Appendix |
| 14 | applied | Duplicate listening-studies sentence removed, text tightened | Body 6,969 characters |
