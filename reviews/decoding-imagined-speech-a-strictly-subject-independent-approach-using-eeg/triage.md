# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Elwasify et al. 2026 §3.2: "ten-fold cross-validation is performed using sample-level grouping"; "subject leakage persists as subjects distribute across all folds" (notes c7, c8). The 43.39% removes window leakage only; 28.41% under leave-one-subject-out with calibration (c9). | M12 section sentence rewritten; linkedin.txt |
| 2 | accept | Elwasify et al. 2026 Dataset section: 25 participants, digits exclude IDs 2 and 18, ID 15 has 29 classes, 20 complete (c5, c6); the target re-indexes the digit directories (§II-C, t32, t6). | Verdict clause; "Subject identity" item; question 1; audits; open item in extra.json |
| 3 | accept | Target §II-D: Kumar pipeline only a 5-point moving average (t35); §II-E: 50 Hz notch and 0.5–60 Hz band-pass only in the spectral pipeline (t36, t37). | Verdict; M06 paragraph; slots M06 note; "What the field needs next" (M03 / M06) |
| 4 | accept in part | Jolly et al. 2019 (arXiv:1911.12152v1, §IV) confirmed: same dataset, "we reserve 25% of data for testing" (j1). Added as a prior read at the split passage and as a reference; not in the population because it has no record there. `matched` set to 2 for M12 and M06 to agree with "2 of 2". M06 usual approach kept as the population count, with the wider set of designs (random forest, GRU, transformer) stated in the text. | M12 and M06 usual-approach lines; slots; audits at_target_time; Appendix; refs |
| 5 | accept | Tripathi 2022 ranks bands for ten-item classes within each category (p2, p3). | M06 band-ranking sentence |
| 6 | accept | §II-C does not state which windows enter µ and σ. | "Strictly" item reworded to "unlabelled recordings for these statistics" |
| 7 | accept | Split of the 85.20% and ~97% results is unstated per the target (§I, t9). | verdict short; Verdict sentence 2 |
| 8 | accept | Table III: alpha alone 46.67% vs 49.03% full; authors name alpha and delta (§V). | linkedin.txt |
| 9 | accept | Elwasify §3.3: "20% of the subject's data" (c2); 20 complete participants (c6). | Verdict; M12 state of the art; standing.today |
