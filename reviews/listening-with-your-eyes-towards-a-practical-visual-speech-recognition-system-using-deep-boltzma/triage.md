# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The target lists the 67.8% row of its earlier system in Table 4 without stating its protocol (Sec. 4.1 describes only its own 125-speaker three-fold split); the review also questions that protocol. | Verdict sentence 1, M06 State of the art, verdict.json `standing` (prior_best, today, basis), `short`, en.key_result; standing stays "level with the best". |
| 2 | accepted | Sui et al. 2017 Table 5 planar rows DCT + mRMR 52.21%, DCT + CMI 51.14%, LBP-TOP + MMI 52.46% match target Table 4 rows 52.2%, 51.1%, 52.5%; all six match. | Claims section, bullet 2 (six rows listed, "unless this is chance" dropped); notes t27-t29, s8-s10. |
| 3 | accepted | CHAVF 69.18% is the Hybrid row of 2017 Table 5 and combines planar and stereo information (Abstract); the best planar-only row is LBP-TOP + mRMR + LDA 57.24%. | Verdict sentence 1, M02 State of the art, audits and extra.json state-of-the-art metric; notes s11, s12. |
| 4 | accepted in part | Huang and Kingsbury 2013, Srivastava and Salakhutdinov 2014 and Sui et al. ICASSP 2015 are cited decoders without source text in the collection and are now in the population, labelled from the target's own description; Srivastava and Salakhutdinov 2012 is excluded (image and text). The evaluator's M02 count of 121 of 124 is a miscount: with three additions the counts are 122 of 125 (video alone), with Srivastava 2014 undetermined. M06: 118 of 125, seven neural learners, four into HMMs. | Both audits (decisions, design counts, usual approach), slots, extra.json, M02 and M06 Usual approach lines, Appendix; notes t31, t32. Verdicts unchanged. |
| 5 | accepted | The design is rare (1 prior study), so "standard" read as "usual" is misleading in prose; the verdict code stays standard (no matched-result gain, not a first demonstration). | Verdict sentence 2 ("is not new ... in 2011"). |
| 6 | accepted | Table 3: 59.9% (DBM feature), 64.4% (LDA), 69.1% (DCT + LDA); the whole 9.2 points come from the two later stages. | M06 paragraph, with calc marker. |
| 7 | accepted | Barker and Berthommier extend marker-based work; the review's earliest case is video-based. | Verdict last sentence ("video-based estimation of speech acoustics since 1999"). |
| 8 | accepted | The target does not mention sessions; Sui et al. 2017 Sec. 4.1.1 says 14 of 162 speakers attended both sessions. | en.session in the row and JSON. |
| 9 | accepted | Ngiam et al. Table 1 caption: error bars are ± 2 s.d. over random initialization. | M02 paragraph; claim row 8 maps p4. |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
