# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | LinProVSR Table 3 lists "CFLip(2025) 26.20 1.01" in the GRID WER column, next to LipFormer 1.45 and GUSLip 1.93. The DOI 10.1109/TCSS.2025.3586845 is a 2025 early-access record, so CFLip is prior. CFLip's own text is outside the collection, so its value is cited through LinProVSR Table 3 with that label rather than at its own matching passage. The LinProVSR 0.99 is now placed "in the same table". | Verdict; short; standing.prior_best and basis; M12 state-of-the-art line, behind sentence and table cell; Appendix outside-collection line; refs li2025cflip; notes s4–s6; extra.json |
| 2 | accept | Lan et al. 2009 (isca-lan09_avsp) runs on GRID and concatenates AAM appearance parameters with shape parameters built from landmark coordinates (Sec. 2). It is now included as prior, fused. The GUSLip abstract describes "two branches corresponding to the visual features and facial landmarks". It is outside the collection, so it is listed there and not in the count. The count is now 3 of 47 prior (42 none, 1 geometric only, 1 unclassified). | Verdict; M06 usual approach and note; slots M06; Appendix population, decisions and design labels; audits (slug keys only); refs lan2009comparing and li2024guslip |
| 3 | accept | LipFormer decodes with a cascaded seq2seq module (Sec. IV). Wu et al. use 3D convolution, a landmark stream and hybrid CTC/attention (Sec. 1, Sec. 2.1). | M06: Wu et al. alone contradicts the novelty claim; LipFormer is described with seq2seq decoding |
| 4 | accept | options.py batch_size 40; model.py Conv3d(3, 32 …) with 32/64/96 filters; README 128 x 64. The paper gives grayscale 46×140, 128/256/75 filters and batch 8 (Sec. 4.1, Table 2). | Claims bullet rewritten; "at the paper's reported precision" added to the Verdict; notes c8–c10 and t29 |
| 5 | accept | LipNet Table 2: Baseline-NoLM 2.0/5.6 and LipNet 1.9/4.8. The README lists 2.0/5.6 as "Overlapped speakers (Original)". | M12 comparison-rows sentence |
| 6 | accept | Ma et al. report 2.3% for the audio-only and audio-visual models and 43.3% for visual-only (Sec. 4). The target's Table 4 footnote reads "Evaluated on LRS2 and LRS3 only". | M12 comparison-rows sentence; notes t30 |
| 7 | accept | SIFLip Table 1 labels both GRID columns CER. | M12 table cell and the 73% sentence now carry "labelled CER" |
| 8 | accept | Sec. 5.2 does not define ±. | CI sentence now conditional |
| 9 | accept | The splits differ: LipFormer 24,408/8,415, release 16,767/7,187, paper 1,000/202/240. | Verdict wording; standing.basis states that the comparison is at protocol level |
| 10 | accept | Both topics share the population. | Recall reported as 0.8 for both; the M12 line notes that the topic table's seed set gives 1.0 |
| 11 | accept | The audit gives no population count for the condition. | M12 behind sentence: "At least three of the 47 … read", with CFLip lowest |
