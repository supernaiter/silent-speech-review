# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SENSE MCD 10.44 / 9.928 / 10.44 (Table 1) against FE-Phoneme 10.18 ± 0.11 / 9.58 ± 0.16 / 10.29 ± 0.35 (Table II); worse on all three splits, beyond the interval on two; Mel-Corr level. | Verdict sentence 1; verdict.json standing (below the best) and short; linkedin.txt |
| 2 | accept | SENSE's FESDE rerun scores 19.14 / 18.70 / 19.87 Mel-Corr against 13.97 / 13.65 / 13.05 in FE-Phoneme Table II; SENSE MCD uses 25 coefficients with dynamic time warping (App. A.6). Scorer agreement not shown. | New claims bullet; standing basis; question to the authors |
| 3 | accept | Only the FE-Phoneme rerun scores below its published values; the FESDE rerun scores above. | Verdict sentence 2; short; linkedin.txt |
| 4 | accept | FE-Phoneme + loss 10.04 dB (Table 3) against FE-Phoneme published 9.58 dB without it (Table II); gains measured from reruns. M02 stays ahead by design. | M02 section; Verdict ("Tables 1-3"); next-steps item M02 |
| 5 | accept | BERTScore with vs without the loss: 0.1088 vs 0.0763 (Table 2), 0.096 vs 0.090 (Table A.8), +0.004 under null conditioning (Table A.7). | M02 section; Verdict sentence 5 now rests on near-floor absolute WER and BERTScore; linkedin.txt |
| 6 | accept | App. A.5: "evaluate the checkpoint at step 200,000, where validation performance plateaus"; validation split unnamed; released config validates on test lists. | Verdict sentence 5 no longer cites selection; claims bullet rewritten; M12 cell; M12 stays not_reported |
| 7 | accept | README describes the released protocol; Table 1 following it is an inference. | Claims bullet reworded conditionally |
| 8 | accept | Table 2 w/o GNN 10.11 dB against 9.93 full model, same training. | M06 section and Verdict |
| 9 | accept | Kapoor fine-tunes a model pretrained on outside EEG (Table 7.2). | M02 and M06 state-of-the-art cells |
| 10 | accept | Truncated note. | slots.json M11 |
| 11 | accept | The M02 audit is a new topic file of this review; tally written with audit_tally.py --write (the published M06 table untouched). | M02 audit |
