# Triage: Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs

Evaluation of 2026-12-10, 23 findings. Result: 21 applied, 2 applied in part, 0 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| F1 | applied | Target §4.3 gives dropout 0.30/0.15 (t15, t136); arXiv 1710.11201 §2.1.2 gives 0.4/0.2 (c18, c18b). The architecture is the same and the values match to two decimals. | Verdict s3; Questions 1; verification_status |
| F2 | applied | 1710.11201 v1 is dated 30 Oct 2017 and the target v1 3 Nov 2018, so the gap is about twelve months. | Verdict s1 ("a year earlier"); verdict.json position and standing.basis; row.json |
| F3 | applied | Table 7: frame removal 2.08 is worse than none 2.04, as the authors state in §7.1.2 (t137). | M07 evidence paragraph |
| F4 | applied | Footnote 2 caveat (t138); the tuned weight applies only to late fusion (§5.2, t19). | Verdict s5 limited to 3D input and boundary indicators |
| F5 | applied | Fig. 5 has a 25 dB clean point (t139), and §9 gives 27%/39% (t134). The implied ~99.2% is marked <!--calc--> and assumes the 1.38% base; the boundary condition is stated. | M06 State of the art; verification_status; row limitations |
| F6 | applied | It is a mention count over the raw 155 keyword matches. | Moved to the Appendix and labelled as a mention count before exclusions |
| F7 | applied | [2] Table 2 has N1/N2 but no BN-only row; V14 12.15 = N4 12.15 on 350 words (c19). | M06 evidence |
| F8 | applied | [2] is the Oct 2017 preprint (ICASSP 2018); [5] is the Interspeech 2017 paper. | slots notes for M06/M07; short; standing.prior_best; refs note |
| F9 | applied | SyncVSR uses audio-token targets (c13). Ma 2022: 92.8 single, 93.4 ensemble with boundaries (c20, read). | Table cells for M06/M07; M06 State of the art; standing.today; 98.76 cell removed from the table |
| F10 | applied | claims.md rebuilt and every row mapped by hand to notes ids or audit fields; [2] Table 3 (c2) is cited on rows 1, 3 and 25. | claims.md |
| F11 | applied | All three 3D-ResNet priors come from the authors' group. | M06 Usual approach prose; table field "tied with VGG-M" |
| F12 | applied | The concession is in §7.2 (t64). | M06 evidence |
| F13 | applied | — | "AV3" throughout |
| F14 | applied | §5.2 (t18, t18b): the boundary indicator is also dropped. | M06 evidence; M03 table cell |
| F15 | applied | WLAS [7] is audio-visual but reports visual-only results on LRW. | "Only [4] reports audio-visual LRW results" |
| F16 | applied | Khan is not an author of [2]. | Verdict s1, short, standing |
| F17 | applied | V5/V6 have no boundary input. | "(without boundaries)" added |
| F18 | applied | — | extra.json verification_status; M07 audit design_counts note; Chung 2018 decision reason |
| F19 | applied | M03 and M12 have no section. | extra.json incidental = []; plan.json table_only |
| F20 | applied | — | M06 recall seeds without the target: 2 of 2 |
| F21 | applied | Table 9 sits in Sec. 5.1.3. | M06 audit read_fulltext loc |
| F22 | partly | SyncVSR pair now given in the Verdict, with only the 1.8-point gain in M07; duplication point stated once in the Verdict plus one question; old Claims bullet 1 removed. Body 6,471 characters, slightly above the 6,300 aim. | Whole body |
| F23 | partly | 1809.00496 (LRS3 dataset) and Afouras 2018 (LRS2, LRW only for pre-training) were re-decided as exclude; Tao & Busso binned as date unresolved (2018). The 6 priors are unchanged; concurrent included 9 → 7, excluded 65 → 67. | M07 audit dated_population; Appendix counts |
