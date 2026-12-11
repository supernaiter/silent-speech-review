# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Related work (ref 27): 30 training and 10 test speakers, 45.16% with 16 geometric features; 81.97/45.16 is 1.82, not "more than double". | M12 paragraph: inference removed; held-out range 36.8% to 45.16% and seen-speaker 91.2% given, "81.97% cannot be placed"; M01 State of the art qualified as the speaker-independent protocol; Verdict sentence 1; standing basis. |
| 2 | accept in part | Petridis et al. Sec. 6 reports Pei et al. 2013 at 91.2% (AVLetters2, subject-dependent); Ait Khayi et al. 2025 Table 1 gives 99.75% with no split stated. 91.2% added; 99.75% left out because its protocol is not stated. "controlled" replaced. | Verdict sentence 1, M01 State of the art ("under stated protocols"), standing basis. |
| 3 | accept | Different task and condition. | Table: M01 State of the art "–"; M12 "36.8%, English letters, held-out speakers (different condition)". |
| 4 | accept | Target: "1200 × 7 = 8400 video clips" against "six times its original size". | M01 Usual approach: "1,200 clips plus six augmented copies, 8,400 in total, which the paper calls six times" (§ Augmented dataset); M03 table cell. |
| 5 | accept | A random 75/25 clip split is stated, but not by repetition or speaker. | Appendix M12 wording; M12 audit note and candidate label. |
| 6 | accept | IEEE Access 2025-01-20 against 2026-06-14. | Verdict: "in 2025". |
| 7 | accept | Rule (c) reason was implicit. | M01 paragraph: new dataset built to the group's digits recipe, Arabic letters already done, not a new capability. |
| 8 | accept in part | "with a record" removed from the body. "pattern match" / "slot-filled" kept in the Appendix: they are the tier labels the Appendix must name. | M01 and M12 Usual approach lines. |
| 9 | accept | The paper does not say whether the augmented rows derive from the actual test clips. | M01 paragraph reworded to "include ... clips in every test average"; the leakage question stays in Questions. |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
