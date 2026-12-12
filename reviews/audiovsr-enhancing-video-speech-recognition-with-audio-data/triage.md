# Triage: AudioVSR evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | BRAVEn arXiv 2404.02098v1 Table 1: 433 labelled h, 26.6 (1,326 unlabelled, no ST), 23.6 (2,649), 20.9 (2,649, ST, no LM), 20.1 (with LM); first public 2024-04, prior. | Verdict sentence 1, `short`, `standing` (task, prior_best, today, basis), refs (haliassos2024braven), notes p28, synthetic audit SOTA metric, Appendix read list |
| 2 | applied | Target Table 2: "Opensr ✓ ✓ ✓ 6.3", "Our Method ✓ ✓ ✓ 5.4". | Verdict sentence 2 and last sentence narrowed to lip-reading and cross-language claims; claims bullet; standing basis |
| 3 | applied | Table 1 header "Authentic data (hrs) Sythetic data (hrs)": trains on LRS3 video plus rendered LRS2 video; Table 2 row trains on audio only. Real conflict Table 2 39.8 vs Table 5 Exp. I 25.0; OpenSR full-shot 25.0 (OpenSR Table 2). | Claims bullet rewritten; M03 OpenSR comparison notes extra labelled LRS3 video; M12 cell |
| 4 | applied | arXiv 2401.09802 Sec. 4.1: nine languages "(En, Es, It, Fr, Pt, De, Ru, Ar, El)"; first public 2024-01. | Multilingual audit (slug keys): 13 of 23, Arabic 5; M03 text; Appendix |
| 5 | applied | Zinonos et al. is absent from the target's reference list; it tests language relatedness. | Verdict last sentence cites Zinonos et al. directly |
| 6 | applied | Sec. 4.3: "As shown in Tab. 1, our approach achieves performance on par with (Shi et al., 2022)". | Claims bullet |
| 7 | applied | Fig. 2 caption: ratios 10, 30, 50, 70%, four samplings each; improvement in all four only at 50%. | M03 text |
| 8 | applied | u-HuBERT Table 15 gives mean ± standard deviation over five fine-tuning runs. | M03 text, notes p9 |
| 9 | applied | 21.5% uses no generated video. | M03 State of the art line and table cell (16.9% at 3,068 h with LM; 28.4% at 438 h without LM) |
| 10 | applied | Target does not state Table 4 pre-training data; Sec. 4.4 gives over 1,700 h. | M03 text worded as conditional |

Counts: 10 findings, 10 applied, 0 in part, 0 rejected.
