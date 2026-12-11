# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Zhang et al. 2026 split by stimulus identity (Sec. 3.2), and its Table 3 has the Défossez-type "Exp-dilated (L = 5)" reference at 41.9 ± 0.9 on the same 1,464-candidate pool (notes l1e, l1f). | Verdict sentence 1; M03 State of the art; slots M03 sota set to "–"; verdict.json standing.today/basis; audit state_of_the_art metric relabelled; ref [3] note; linkedin.txt |
| 2 | accept in part | Target Sec. 2 cites Liang et al. 2024 (notes t44). The open-access article was read: it is motor-imagery domain adaptation with MMD, discriminative and entropy penalties, with no per-subject weights (notes p13), so it is not a counterexample. The population stays speech and language decoding, the field of this review; the boundary is now stated in the Appendix and the Verdict is narrowed to "for speech and language decoding". No exhaustive hunt over non-language EEG decoders, because the collection holds speech and language work; `ahead` kept on that stated boundary. | Verdict sentence 2; M03 evidence paragraph (Liang named); Appendix boundary note; refs (liang2024adaptive); audit deciding_priors_note |
| 3 | accept | Table 3: EEGNex LoRA has 10,980 active parameters against 64,740 for EEGNeX SuLoRA, and scores 53.60% on IV-2a; Sec. 7.4 says the control tests an "artifact of having a certain number of trainable parameters per subject" (notes t37, t38, t21b). | First claims bullet rewritten; Verdict last sentence; linkedin.txt |
| 4 | accept | Rank 8 at 40.32 vs the published 41.3 is 0.98 points lower (Table 1; Défossez Table A.1). | Verdict sentence 2 (half only); M03 parameter paragraph; linkedin.txt |
| 5 | accept | Table 7 EEGNeX IV-2a values have mean 59.36 and population SD 14.42, the Table 3 entry (notes t40). | Second claims bullet cites Table 7; question reduced to per-subject SuLoRA values |
| 6 | accept | Sec. 9: "leveraging this for true zero-shot generalization to new subjects remains future work" (notes t41). | Third claims bullet |
| 7 | accept | Sec. 7.1 rule α = 3r (notes t42); under it Table 1 gives 39.04, 40.32, 40.68, 41.44, 41.94, two above 41.3 (notes t43). | M12 evidence paragraph; question on rank choice |
| 8 | accept | Stopping on the test set is kept as an open question; the heading now states only the documented selection. | M12 heading |
| 9 | accept | Version history is not an overreach; it stays in reference [1]. | Last claims bullet |
| 10 | accept | As findings 1, 3 and 4. | linkedin.txt |

Totals: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN (body 6,965 characters); verify_quotes 71 found, 0 missing; audit_tally passes.
