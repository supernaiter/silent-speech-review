# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The paper itself offers LRW and LRW-1000 as shared measures (Abstract; Sec. V.B.2), so the standing belongs on them; a new private set is not a first demonstration. | verdict.json standing (level with the best, task LRW); first Verdict sentence leads with LRW / LRW-1000; short |
| 2 | accept | SwinLip Table 10: "SwinLip + Bi-GRU + WB (Ours) 59.41", no audio; SwinLip marks SyncVSR as trained with audio data. | Verdict, M06 State of the art, standing.today, M06 table cell, ref note for SyncVSR; SwinLip added |
| 3 | accept | The paper has no ablation of the 1D convolutions (Sec. V.C ablates resolution only); the claim of no gain was replaced by "no isolated effect", with the same-recipe comparison against Feng et al. | Verdict; M06 body |
| 4 | accept | The audit counts are main-text keyword mentions (upper bounds); SyncVSR Table 1 shows MS-TCN / DC-TCN back ends among strong systems. | slots M06 matched null and usual approach in words; M06 Usual approach; Appendix note; audit usual_approach key |
| 5 | accept in part | Training Strategies 90.4% (SyncVSR Table 1) added as [concurrent]. Koumparoulis and Potamianos is not in the collection and is not cited. CE-TSM kept as "as the paper lists it". | M06 State of the art; extra.json open item |
| 6 | accept | The headline uses the random division; the leave-one-subject-out test is a side experiment. Sec. III.A states 1,000 unique videos, so the leakage inference was firmed while still worded as an inference. | M12 verdict sentence; M12 body |
| 7 | accept | Lu and Li have a test set but no tuning set (Sec. 3.2). | M12 table cell |
| 8 | accept in part | Lip-Interact has no record in the collection; it is recorded as unclassified rather than added to the count. | Appendix M12; audit dated_population key |
| 9 | accept | The full sentence: "considering some of the codes are not open-sourced, we attempt to rebuild these codes". | M06 body; notes t17 |
| 10 | accept in part | The Table 8 Setup I per-subject mean is not given in the text; the comparison is kept and labelled as per-subject mean against pooled accuracy. | M12 body |
| 11 | accept | The result is below the prior on LRW-1000; "inflate" was dropped. | verdict short |

Counts: 8 accepted, 3 accepted in part, 0 rejected.
