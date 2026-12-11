# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Confirmed: parallel heads reach 24.46% main-head CER in the target's Table 3 (2.62 of 3.41 points); SBL (arxiv-2005.03846) trains its decoder on "the bidirectional context including both the previous and future time steps"; Gloeckle et al. (arXiv 2404.19737), Whisper-Medusa (2409.15869) and Speech-LLaMA MTP (2409.08148) predate the target (abstract pages). M06 stays ahead, recast as the first transfer to lip reading of an existing design (rule: a component first made to work for this task), with the cascade's own 0.79-point edge stated. Not downgraded, because no earlier lip reader trains future-token heads. | Verdict; M06 Usual approach and evidence; slots M06 note; Appendix M06 (absence bounded to lip readers); refs; M06 audit cross_signal_prior and SBL read entry |
| 2 | accept | The 0.90-point budget range is a hyperparameter sweep, not run noise. Recount: only three of six budgets (23.00, 22.79, 22.98) beat 23.34; Top-5 gives 23.53, so the evaluator's "four" is wrong. | Verdict spread clause dropped; claims bullet now states test-set selection with three of six |
| 3 | accept | JEP-KD Table I: 19.92 and 14.26; CT-MIR-Net 21.45 as listed by JEP-KD; CTCH 22.0 was already in the list: seven systems | Verdict ("at least seven"); claims bullet adds JEP-KD; Appendix M12 list; M12 audit dated counts |
| 4 | accept | 23.67 is the MTP + loss row; heads alone give 2.86 and the decayed weights 0.55; main-head decoding is inferred from Table 3 equalling Table 2; credited the authors' "supplementary supervision" (§4.5) | M06 second paragraph |
| 5 | accept | No sweep of the threshold or α; 23.67 matches Table 2 | Claims bullet rewritten |
| 6 | accept | SIFLip Table 1: GRID seen 0.79 | Claims bullet; standing.prior_best |
| 7 | accept | MA-LipNet removed from the first Verdict sentence; kept in the omitted list | Verdict |
| 8 | accept | "classified from" replaced | Appendix |

Counts: 7 accepted, 1 accepted in part, 0 rejected.
