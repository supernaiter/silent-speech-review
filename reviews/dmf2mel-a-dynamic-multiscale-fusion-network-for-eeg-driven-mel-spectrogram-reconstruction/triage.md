# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | 0.048 minus Table 1 baselines 0.0355 / 0.038 / 0.041 gives 0.0125 / 0.01 / 0.007; Sec. 6.1 mislabels margins as scores. | Verdict, M12 section, M12 slot note, first question removed; one minor line under claims outrun |
| 2 | accept | ConvConcatNet arXiv v1 Table 2 fold means 0.058 single / 0.063 ensembled on unseen subjects and stimuli; cross-attention WaveNet 0.0651 on participants 27-42 (Abstract, Sec. 3.1). | Verdict first sentence, standing.prior_best |
| 3 | accept | HFFN-ID Table 1 repeats SSM2Mel Table I; DMF2Mel 0.063 has no stated source and matches no DMF2Mel value. | Standing.today, Verdict, M06/M12 state-of-the-art lines and cells set to "–", "reverses the order" dropped, third next-step reworded |
| 4 | accept | Table 3 is configuration sensitivity, not run spread; Sec. 6.1 / Fig. 3 per-subject test (0.077 vs 0.064, p < 0.01) exists. | "does not hold" changed to "is not established"; Table 3 argument replaced by no seeds or repeated runs; per-subject test credited with its limits |
| 5 | accept | SSM2Mel Table I VLAAI 0.050, HappyQuokka 0.052; Table II HappyQuokka 0.185, SSM2Mel 0.208 equal DMF2Mel Table 1 values. Worded as unclear provenance, not as fact. | M12 section, Verdict, question for the authors |
| 6 | accept | Fig. 3 caption "subjects 1–85" for held-out stories, which hold 70 subjects (Sec. 5.1). | Claims outrun list |
| 7 | accept | train.py: one test folder, checkpoint every 10 epochs. | M12 section wording |
| 8 | accept | ConvConcatNet Sec. 2.2 "a sample spatial attention layer"; HappyQuokka Sec. 2.2 self-attention and 1D convolutions (both arXiv v1, read). | Count 2 to 4 of 13 in Verdict, M06, Appendix, audit slug-suffixed tally |
| 9 | accept | HappyQuokka one-hot subject identity (Sec. 2.3). | Verdict, M03 slot |
| 10 | accept in part | Label kept under the month rule, consistent with the SSM2Mel review. | M06 names SSM2Mel's first-public date (3 Jan 2025) |
| 11 | accept | Body was over the limit after earlier edits. | Body now 6,994 characters |
| 12 | accept | Ablation split unstated. | M03 slot note |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
