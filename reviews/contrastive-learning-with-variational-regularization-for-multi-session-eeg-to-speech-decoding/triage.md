# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. II: "in [19] applied this framework to the dataset, pooling all sessions"; [19] is the authors' SpREAD dataset report, not openly available and not quantified in the target. Standing kept at "no shared measure" with the corrected reason; "or with this measure" dropped. | Verdict sentence 1; M02 and M12 State of the art lines; Appendix; verdict.json standing.basis and short; audit state_of_the_art and target_references; linkedin.txt |
| 2 | accept | Notes t84; no field norm for a CER floor among the read priors, so not_reported stays. | slots M12 choice |
| 3 | accept | Sec. IV-A: all three recordings of a text share a split; 432 / 3 = 144 texts; the significance of the CER gain is now credited (Sec. IV-C, Sec. V) before the dependence point. Retraining clause removed. | M12 section |
| 4 | accept | Notes t84: number of runs not reported, not one. | Verdict, M02 verdict paragraph, slots M02 note, linkedin.txt |
| 5 | accept | CER counts insertions (Sec. IV-C); an empty transcript scores 1.0. | Verdict sentence 1; standing.basis |
| 6 | accept | Renderer appends the count. | slots M02 field |
| 7 | accept | SDN-Net and CL-SSTER were read at their abstracts; the other four at the training-loss passage. | Appendix |
| 8 | accept | Crossref: SSM2Mel ICASSP 2025 10.1109/ICASSP49660.2025.10888785; SDN-Net BIBM 2024 10.1109/BIBM62325.2024.10821973 (third author Lei Xie, first public 2024-12); Mizuno et al. APSIPA ASC 2024 10.1109/APSIPAASC63619.2025.10848702. | refs.json; audit SD25 date |
| 9 | accept | Sec. I: "trial-to-trial latency jitter", responses cancel when averaged. | Claims-outrun bullet 3 |
| 10 | accept | Output is unintelligible because of the CER level. | verdict short |

Counts: 10 accepted, 0 in part, 0 rejected.
