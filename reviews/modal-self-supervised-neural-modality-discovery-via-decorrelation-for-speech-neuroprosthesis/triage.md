# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Table 2 row 1 (CE only, three encoders) 23.9% vs Feng 26.3% (Table 1); Table 8 ResCNN 25.0%, Dropchan 26.4%; Feng uses Llama 2 (Feng Sec. 3); batch 64 erases auxiliary-loss benefit (Sec. 4.3.1). M03 ahead now rests on design (rule a), not result. | Verdict; M03 section; slots M03 note |
| 2 | accepted | Sec. 4.2 "attributable to contrastive alignment with text in the MoDAl"; Table 2 row 1; Table 8. | Claims-outrun bullet; question on a one-encoder CE-only model |
| 3 | accepted | Neuro2Semantic (Interspeech 2025, arXiv 2506.00381, prior): "align neural data with a pre-trained text embedding space ... using a contrastive loss function". "Introduced" removed; the 0 of 8 count stays scoped to these recordings. | Verdict; M03 usual approach; Appendix; refs; M03 audit |
| 4 | accepted | Feghhi 2025 Table 1 "5.68 w/ Llama 3.1 8B"; BIT Table 1 "Feghhi et al. (2025) 7.98%". | Verdict; claims-outrun bullet; standing prior_best; LinkedIn |
| 5 | accepted | BIT Table 1 "BIT End-to-End + Ensemble 10.22%" (also in v1). | Verdict; standing today; LinkedIn |
| 6 | accepted | Willett et al. tested area 44 alone (chance WER). Wording changed to "kept in the final input". | Verdict; M05 section; slots M05 field; Appendix; M05 audit |
| 7 | accepted | MAS-BIT: one seed (App. A.4), encoders initialised from released BIT encoders (Sec. 3). | M03 state of the art; slot cells; standing today; audits |
| 8 | accepted | Input composition is in Sec. 4.3.2 "(area 6v+44 spike power vs. area 44 only)" and Sec. 4.4.3, not Table 3. | Claims-outrun bullet |
| 9 | accepted in part | Feghhi 2025 Sec. 3.3 tunes on the same labelled partition; the holdout is clean. The point that every ablation is reported only on that split stays. | Claims-outrun bullet; Verdict wording "tuning split"; slots M12 choice |
| 10 | accepted | BIT (2025-11) and Anand et al. (2025-10) are concurrent; moved from read_fulltext role prior to read_concurrent; read_prior now Feng, Willett, Neuro2Semantic. | M03 audit |
| 11 | accepted | ResCNN (Table 8) and Aero-1-Audio-1.5B vs Feng's Llama 2. Verdict stays standard. | slots M06 choice and note |
| 12 | accepted | Follows from 1-5. | linkedin.txt |
| 13 | accepted, not applied here | MoDAl v1 2026-04-22 is seven months before MAS-BIT v1; noted for a later pass on the MAS-BIT review. | extra.json verification_status |

Counts: 12 accepted, 1 accepted in part, 0 rejected (finding 13 is about the sister review).
