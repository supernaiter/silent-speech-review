# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Both headline values are numerically worse than Branchformer v1 on the same test sets and scorer (24.8 vs 21.8; 59.5 vs 58.4, and 59.5 lies outside [57.4, 59.4]); interval overlap is not a test. | standing.at_publication "below the best" and basis; Verdict sentence 1; M03 gap sentence; short; linkedin.txt |
| 2 | accept | IberSPEECH 2022 Table 1 MST 36.4 averages 20 speakers' test subsets (Sec. 6.6); target 34.5 is on the full SD test set. | M03 paragraph; standing.prior_best |
| 3 | accept | arxiv-1704.08035 (Fernandez-Lopez and Sukno, continuous Spanish AV@CAR, about 23% words recognised, trained on Spanish data only) is the conference version of the VISIGRAPP 2017 chapter in the target's references. Added; prior counts now 6 fine-tuned / 6 Spanish-only / 3 self-supervised of 15; wording "joint most common". Verdict standard unchanged. | audit candidate and population; usual_approach; Verdict; M03 Usual approach; Appendix; slots n; extra.json; linkedin.txt |
| 4 | accept | LREC-COLING 2024 Table 3 reports end-to-end CTC/Attention on LIP-RTVE (89.0 ± 1.2 at 9 h); not cited by the target. | Claims bullet 1: "four earlier end-to-end papers" with [6] |
| 5 | accept | Branchformer Table II also lists Fernández-López 72.9 on VLRF; target Sec. 2 cites the about 72% end-to-end result. | Claims bullet 1 reworded, calc marker removed; Verdict adds the older 72% end-to-end system |
| 6 | accept | Buitrago Table 3 MixedVisual 68%, partition not stated, trained with synthetic video. | M03 State of the art; standing.today; audit year corrected to 2026 |
| 7 | accept | Sec. 6: augmentation "slightly hinders the learning"; deltas inside intervals. | Claims bullet credits the authors; keeps only that the headline reports the augmented model |
| 8 | accept | Sec. 6 full sentence "CTC stands as one of the fundamental factors of our VSR system"; non-convergence is an inference. | Verdict sentence; claims bullet worded as "more likely reflects incomplete convergence" |
| 9 | accept | M13 had verdict standard with usual-approach cell "–". | slots M13 field "Offline GPU training and inference" |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
