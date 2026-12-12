# Triage: A Silent Password Recognition Framework Based on Lip Analysis

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Wang and Liew assign each test sequence to the most likely enrolled speaker (Sec. 3.2-3.3); no threshold, impostor or EER. | Verdict, M12 usual approach ("4 of 5 classifiable", exception named), Appendix labels, slots M12, M12 audit, extra.json, notes w1/w4 |
| 2 | accepted in part | Liu and Cheung, SilentKey and LipPass are closed access (the archived copy of Liu and Cheung is unreachable). Rabaneda is now labelled by the same rule as Liu and Cheung (equal error rate reported by the target, Sec. II). The Appendix states that behind rests on Hassanat and Dean, read in full, plus two works described by equal error rate; Hassanat, the best comparable work, was read. | Appendix M12, M12 audit, slots (n 5, matched 4), M12 verdict line |
| 3 | accepted | AuthNet Table 3: accuracy 0.980 and EER 0.023 on MIRACL-VC1. | Verdict, M04 and M12 state of the art, standing today, Appendix, M12 audit state_of_the_art, notes a4/a5 |
| 4 | accepted | Sec. X gives Liu and Cheung's 90.22% and 95.94%, a verification rate. | "The comparison" bullet; standing basis |
| 5 | accepted | Mean of the five per-N gains is 2.26 points. | Verdict and M06 verdict now give 1.3 at N=10 and 2.3 on average |
| 6 | accepted | Sec. IV Layer 1 "moving lip without voice"; Sec. IX "Arabic silent passwords"; Hassanat's silence is by design. | Production-mode bullet, slots M01 note; "silent" replaced by "visual" for earlier systems in Verdict and standing |
| 7 | accepted | Hassanat matches the client's own visual password; the target's lips carry content only. | M04 verdict rewritten; "is the design of" removed |
| 8 | accepted | Sec. VIII: "achieved better accuracy in authenticating users"; no accept/reject result in Sec. IX. | M12 verdict; notes t35 |
| 9 | accepted | Transfer to an onlooker's camera is the reviewer's inference. | Shoulder-surfing bullet reworded with inference marker |
| 10 | accepted | Seeds were found by the same scan. | Appendix line renamed "consistency check"; M06 audit known_item_recall replaced by a note; extra.json value null |
| 11 | accepted | arXiv author "Mukesh B R"; Crossref pages 15873-15874. | refs.json, .bib, references |
| 12 | accepted | IEEE Access article, not arXiv. | linkedin.txt deleted |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
