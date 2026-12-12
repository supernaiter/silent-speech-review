# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | HappyQuokka abstract (arXiv 2305.06806v1): within-subject gains "likely thanks to our use of the auxiliary global conditioner", 0.1895; SSM2Mel (arXiv 2501.10402, 2025-01, concurrent) Table II: HappyQuokka 0.185, SSM2Mel 0.208 on an 80/10/10 SparrKULee division; HFFN-ID (IJCAI 2026) Table 4: 0.211. ADT's test uses segments of training subjects. | Standing set to "below the best"; Verdict sentence 1-2; M06 State of the art; claims bullet on HappyQuokka; slots M06 sota and M03 note; verdict short/standing; extra and audit state_of_the_art; refs fan2025ssm2mel, huang2026hffnid |
| 2 | accepted in part | DECAF scores held-out stories of the challenge's public split; ADT's per-recording 80/10/10 split follows the same preparation, so DECAF is the closer match than HappyQuokka's official challenge test set (held-out stories test set, separate). The VLAAI comparison mixed labs, splits and windows: accepted. | VLAAI values restated as a range 0.130-0.161 across labs and splits, not run spread, worded as inference; standing "today" gives both 0.211 (subject identity) and 0.170 (none) |
| 3 | accepted | models/adt_env.py lines 8, 61, 66-67, experiments/adt_env.py:86: 7 + 2x4 = 15 earlier samples, about 234 ms; residual keeps the current sample. | M06 code paragraph |
| 4 | accepted | Ciccarelli's text gives the segment length, not its direction. | Usual approach: Ciccarelli stated as a fixed 26-sample segment; precedent boundary stated in one clause |
| 5 | accepted in part | The quoted phrase in Vanthornhout 2018 is "the post-stimulus integration-window length used to reconstruct the envelope", in the paper's own EEG decoder equation (the MEG sentence is a different one). | Quote made exact |
| 6 | accepted in part | The topic table labels linear designs only for decoders first public before 2022-03; a recount to 2024-04 is not available. | Appendix states why the denominator stops at 2022-03 |
| 7 | accepted | Renderer appends the matched count. | slots M06 field reworded |
| 8 | accepted | "full text" in JSON. | extra.json fixed_version |
