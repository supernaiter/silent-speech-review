# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Jeon et al. (Sensors 2022, online 2021-12) report 1.011% WER on overlapped and 5.059% on unseen speakers with Model-E, using LipNet's splits (speakers 1, 2, 20, 22 held out; 3,971 videos; 255 per speaker). Margam et al. 2019 report 1.3% / 8.6% on the same splits. Both are prior. Margam was missing from the M12 population, so a GRID text scan of 2016-2024 studies added four decoders: Margam, Chao 2016, Efficient-GhostNet 2023 and IJDM 2024. M12 is now 30 of 33. | Verdict sentence 1, standing (prior_best, today), M06 State of the art, M06 table cell, M12 State of the art, both audits' slug state_of_the_art, extra.json, refs (Margam added; Ai & Fang and Luo dropped as no longer cited) |
| 2 | accept | 16.341 / 14.779 belong to Jeon's LipNet baseline row; the proposed network gets 5.059 / 1.011. Neither 76.6 nor 23.4 appears in the source. | Related-work bullet; notes c12/c13 corrected |
| 3 | accept | 1.011 / 0.33 ≈ 3.1 | Verdict sentence 2 (calc) |
| 4 | accept | The KD 88.5% / 36.4 M row is in the Sec. 4.2 prose, not in Table 1; Table 1 has MS-TCN at 87.2. | M12 section; Verdict sentence 4; notes t26 |
| 5 | accept | The exact source phrase is "clean audio-visual data that includes minimal background noise". | Noise-resilience bullet; notes t17 |
| 6 | accept in part | Cherif's cover page says "Conference Paper · November 2024"; OSF dates the posting 2025-04-11. The date basis is now stated, and [concurrent] still holds. Shilaskar & Iramani 2024 is not added: there is no source text, and M13 stays standard either way. | M06 section; Cherif ref note; notes c21 |
| 7 | accept | SIFLip's GRID columns are headed CER but its text names WER (Sec. 4.1.1). Its unseen 6.23 is above Jeon's 5.059. | M06 State of the art and table cell now say the unseen best remains 5.059 |

Counts: 6 accepted, 1 accepted in part, 0 rejected.
