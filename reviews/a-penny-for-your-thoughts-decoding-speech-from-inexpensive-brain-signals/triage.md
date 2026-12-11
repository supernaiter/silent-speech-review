# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The 2.9 is the spread of Défossez's top-10 segment measure (Table 2: SD over three initializations; Table 3: SEM over 3 runs). The Brennan spreads in Table 3 run from 0.2 (non-residual GLU conv row, 6.0 ± 0.2) to 4.4, not from 0.7 as the evaluator wrote. The paper gives no spread for its own measure. "Behind" now rests on chance reporting (10 of 21, best work read: Défossez). The missing spread is given as the reason the Sec. 8 conclusion fails. | Verdict; M12 section; slots M12 note; verdict.short; linkedin.txt; notes d10-d12 |
| 2 | accept | Sec. 6: Accuracy Vocab = 100 − WER Vocab, so "+0.15% WER improvement" is a 0.15-point change in WER Vocab. In the README, 6.13% = 1.87/30.51, which matches Table 2; 0.29% and 1.28% differ from 0.49% and 1.47%. | Claims item rewritten; notes t29 |
| 3 | accept | Chen Sec. 7.2 reports a classifier skewed to frequent words; it did not test a membership score. The link is now marked as the reviewer's inference. | Claims item 1; notes c2 |
| 4 | accept in part | Sec. 7 does list clamp and subject-specific layers as improvements; the wording now says they are not claimed in the abstract or Sec. 8. Rejected: the reading of Défossez Sec. 3.4 as showing that a subject embedding beats the subject layer. The sentence compares with the embedding of their earlier encoding work [21] and is ambiguous. | Verdict; linkedin.txt; notes t28 |
| 5 | accept | BrainECHO (arXiv 2410.14971 v1, 2024-10-19; Findings of ACL 2025, DOI verified) decodes text from the Brennan EEG data (BLEU) and pools subjects with no participant parameters described. It is added without a record in the collection, so the denominators become 21. The standing is unchanged. | M03 section; Appendix; slots; audit (added_without_record); refs |
| 6 | accept | The M03 verdict is now tied to the 0.45-point one-run gain. An absence claim about per-listener spatial maps was not added, because the Appendix does not screen for it. | M03 section |
| 7 | accept | The counts now add up to 21: 10 + 5 + 4 + 1 single-participant + 1 unresolved. | M03 Usual approach |
| 8 | accept | prior_best now holds only the Défossez value; Chen (word top-10, validation set) and BrainECHO (BLEU) moved to basis. | verdict.json and the slug verdict copy |
| 9 | accept | claims.md rebuilt and every row mapped to its notes entries with quote and location. The only "?" left are in the authors' questions. | claims.md |
| 10 | accept | LinkedIn post corrected for findings 1 and 4. | linkedin.txt |

Totals: 8 accepted, 2 accepted in part, 0 rejected.
