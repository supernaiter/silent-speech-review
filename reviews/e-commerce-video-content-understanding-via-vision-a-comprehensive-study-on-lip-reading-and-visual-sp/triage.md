# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | USR (arXiv 2411.02256, target ref. 24): "USR surpasses Auto-AVSR on VSR (21.5% vs. 23.5%)" (Sec. 5.1); LRS2 "USR 223 1,759 ✓ ✓ 15.4" (Table 6). Both are below the target, and Table 4 omits them. | Verdict sentence 2; M12 count is now 4 of 8 earlier studies confirmed at source below 25.1%; Appendix; standing.prior_best; new reference (USR). |
| 2 | accept | LP Conformer Sec. 4: "No external LM was used." | M07 State of the art line, slots M07 cell, extra.json, M07 audit slug key. |
| 3 | accept in part | arXiv v1 of USR 2.0 is 2026-02 (concurrent). The OpenReview submission's numbers were not compared with the arXiv version. The dating rule is stated in the Appendix, and the open item is recorded in verification_status. | Appendix dating line; extra.json verification_status. |
| 4 | accept | The behind rule concerns the comparison protocol. The reason now names Auto-AVSR, Ma et al. and SyncVSR, which quote earlier values as reported, against four of the target's seven earlier rows that are misquoted or mislabelled. | M12 verdict sentence; slots M12 sota "–" and note. |
| 5 | accept in part | Conformer-VSR (arXiv 2102.06657) reports 37.9% on LRS2 (Table 3) and 43.3% on LRS3 (Sec. 4), against 32.4% and 34.1% in the target's Table 4. The LipNet clause was left out to stay within the length limit; LipNet reports GRID only. | M12 sentence; new reference (Ma et al. 2021); Verdict count of misquoted rows. |
| 6 | accept | The pre-training data are not named (Sec. 1.2, Table 8), so "less video" is not established. | M06 evidence sentence. |
| 7 | accept | Sec. 3.6.3 stage 3 fine-tunes on clips filtered for e-commerce transcripts; the sentence is reworded as an inference. | M07 evidence. |
| 8 | accept | The recipe is reported; only the pre-training data are missing. | slots M03 choice cell. |
| 9 | accept | The duplicate label came from the reference note. | refs.json note for USR 2.0 emptied. |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
