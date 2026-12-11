# Triage: Brain2voice 2.0 evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | v2 PDF (posted 2026-11-13) checked: App. A.5 re-scores the 2025 output on the same platform at 37.5% and gives 6.66% vs 33.07% for 23 shared transcribers; v2 Table 1 adds 2025 baseline rows (Whisper 51.82% vs 8.04%; video 37.50% vs 2.11%); App. A.1 states tuning on the validation set; Tables A6 (leave-one-out) and A7 (single-head Lite, 7.40%) added. Standing stays on v1 numbers. | Verdict sentence 2; M06 evidence and verdict; claims bullet 1; tuning bullet removed; field-needs and Questions narrowed; reference 1 note; notes t53-t59 |
| 2 | applied | v1 Sec. 3.4.5: held-out trials are "benchmark and video sets"; Table 1 error-free shares 78.89% = 71/90, 74.44% = 67/90, 89.47% = 34/38; 2025 paper transcribed 90 evaluation trials plus 38 video trials. The benchmark is the same 90 trials. | Verdict; claims bullet 1; verdict.json standing.paper and prior_best; Question 1 reduced to session timing; notes t51-t52 |
| 3 | applied | Table A3 row 1 lacks GAN, SW, SSL and new targets; later steps overlap row 1. Credit moved to the base causal decoder and training; repetition named (benchmark and video sets; listeners and Whisper, v2 Table 1). Data confound kept. | Verdict sentence 3; M06 verdict sentence; short |
| 4 | applied | Table cell implied credit to heads. | slots M06 choice "Causal Transformer core; extra heads", note |
| 5 | applied | Metzger 2023 text: median WERs 8.20% (50-phrase), 28.2%, 54.4% (1,024-word). | M06 State of the art |
| 6 | applied in part | check_review counted 6,888 (under cap); raw markdown count was above 7,000. Body trimmed; now 6,718 by the gate and 6,943 raw. | Throughout |
| 7 | rejected | arXiv lists "Shreeram Suresh Chandra"; the family name is not marked, and the published review of that paper cites "Chandra, S. S."; kept for consistency. | none |
| 8 | applied | v2 Table 2 baseline row: 3.1 ± 0.54 dB. | Acoustic-similarity bullet |
