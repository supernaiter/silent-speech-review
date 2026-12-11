# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Li et al. 2019 is an earlier, non-comparable event lip reader (Sec. III.B: 38.26% DVS-only on re-recorded GRID). The standing label must be one of the fixed labels, so "first of its kind" stays, now scoped to the new benchmark and live speakers. | verdict.json standing: prior_best filled with the non-comparable Li et al. result; basis rewritten |
| 2 | accept in part | EventLip's full paper is closed; the value is the abstract's overall DVS-Lip accuracy. Wording now says so and names TVTA's 77.49% as the next value; pages 8263-8272 added. Split and input stay as stated in the abstract only. | Verdict sentence 1; M05 and M06 state-of-the-art lines; refs.json |
| 3 | accept | Fig. 5: MSTP 71.86% vs high-rate branch 70.65% at 90 bins = 1.21 points. | Verdict; M06 evidence paragraph |
| 4 | accept | Sec. 4.1 names only training and test data; Fig. 5 reports test accuracy per bin. Wording changed to "no validation split is described ... in effect selected on the test speakers". | Verdict; M06 evidence paragraph |
| 5 | accept | Reason for standard now stated: design case rests on one earlier event lip reader and SlowFast; no prior DVS-Lip value or run spread for a result case. | M06 verdict sentence |
| 6 | accept | Verdict already grants the live-speaker corpus claim; bullet aligned. | Claims-outrun bullet 1 |
| 7 | accept | Li et al.: "The original 25fps frame rate is preserved." | M05 evidence paragraph |
| 8 | accept | Kanamaru et al. and LIPSFUS added to the M05 decisions (slug-suffixed key), giving 8 later decoders in both topics. | M05 audit decisions; Appendix M05; extra.json design_counts |
| 9 | accept | Yu et al., ICONIP 2022 (doi:10.1007/978-981-99-1645-0_46), presented 2022-11, proceedings online 2023-04: within the window, labelled concurrent, outside the collection. Does not affect the M05 verdict, which is judged on prior work. | M05 audit concurrent_outside_collection key; Appendix M05 |
| 10 | accept | n set to null where matched is null (M05, M06). | slots.json |
| 11 | accept | Usual approach at the target's time is 1 of 1 earlier event lip reader (Li et al., 40 ms bins). | M06 table cell and usual-approach line |
| 12 | accept | Accuracy is not an evaluation-protocol result. | M12 sota cell set to "–" |
| 13 | accept | Script names and process wording removed from verification_status. | extra.json |
