# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Target Table III: F2 5.84, M2 5.40 dB (3D-CNN+BiLSTM); Csapó 2020 Table 2: f2 4.40, m2 4.51 dB; the target itself makes this comparison (Sec. IV). Recipes differ (Csapó excludes the 0th coefficient, target recipe unstated). | standing at_publication "below the best"; first Verdict sentence on the shared speakers; short; linkedin |
| 2 | accepted | Mel target with WaveGlow and F0 inside the mel spectrum is Csapó et al. 2020 for ultrasound (abstract), a prior of the same group; the MRI demonstration has no pitch measure and higher MCD than the earlier envelope system. Gaddy & Klein 2020 (October 2020) is [concurrent] by the ±6-month window, so it is not used as a prior. | M08 verdict standard in slots, extra, Verdict and M08 section; short |
| 3 | accepted in part | MRI2Speech (arXiv 2412.18836v1, read at Sec. I, Sec. III, Table I): 15.18-15.25% WER on USC-TIMIT, speakers pooled, text route; added as today's best intelligibility and classified. Otani et al. 2026 (Acoust. Sci. Tech.) classified from its abstract (mel spectrum + HiFi-GAN). Otani et al. ICASSP 2025 (F0 estimation) not accessible; stays unclassified. | standing today; M08 State of the art; Appendix counts (5 later classified, 10 unclassified); audit; refs |
| 4 | accepted | ICAISC 2020 chapter first online 7 Oct 2020, more than six months before the target's 23 Apr 2021. Month-level labelling would mark it [concurrent], so the citation was replaced by the target's own statement (Sec. III). | M06 Usual approach; reference removed |
| 5 | accepted | Sec. IV: "negligible" refers to MAE; for MCD "the difference is minimal". | Verdict sentence 3 |
| 6 | accepted | 4.02 dB is the mean over f1, f2, m1, m2 (Csapó Table 2). | standing prior_best now gives only F2 and M2 |
| 7 | accepted | Otani 2023 Sec. 4.5 states narrowband PESQ, Sec. 4.2.2 enhanced references; target states neither variant nor split type. | M08 State of the art; slots M08 cell |
| 8 | accepted | Sec. II-A: speaker-dependent models for four speakers. | row en fields (task, speaker, session, mode, key_result, limitations) |
| 9 | accepted | Wording about holdings in verification_status. | extra.json verification_status |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
