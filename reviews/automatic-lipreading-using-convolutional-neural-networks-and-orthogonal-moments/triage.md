# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Pei et al. 2013 (CVF open-access PDF) Table 4: "RFMAfusion 91.8" on AVLetters2; Table 2 subject-dependent; Sec. 5: 60% of trajectories train, the rest test. 91.2% was Petridis et al.'s secondhand figure. 98.65 - 91.8 = 6.85. | Verdict sentence 1; M06 State of the art (91.8%, 60/40, 6.9 points); verdict.json standing; refs note; notes n1, n2; audit read_fulltext (Pei, prior) and slug-suffixed labels; verification_status updated |
| 2 | accept | Hu et al. 2018 Sec. 4.2 and Table 5: 75.87% on one held-out speaker, video input at test after audio-visual training. | Verdict sentence 1 names both held-out anchors; standing.task now "video only in training and test"; standing.prior_best adds 75.87% |
| 3 | accept | Frisky 2015 is known only from its row in Petridis Table 4. Pei's split is now confirmed from its own text. Cox 2008 Sec. 3 reports speaker-dependent, multi-speaker and held-out modes. | Verdict and M12 Usual approach: 10 of 11 state their split, 7 seen-speaker and 4 held-out, Cox both; slots M12 matched 10; audit slug-suffixed design_counts and labels; Appendix |
| 4 | accept in part | The target's reference list cites Hilder et al. 2009 ([8]) and Cox 2008 ([10]), but not Pei, Frisky or Hu 2016. The population wording and known-item recall (2 of 2) are corrected. The "cited by the target" note on Pei is a published key belonging to the Makar 2026 review, where it is true, so it is left unchanged (append-only). | Appendix population sentence and recall; audit known_item_recall_<slug> |
| 5 | accept | Hu 2016 and now Pei were read. | Appendix "Read" list |
| 6 | accept | The 780 clips and 10 speakers come from HCNN Sec. 4.1, not the target's Sec. 5.1. | M12 section now cites the HCNN reference |
| 7 | accept | Target reference [9] is Matthews et al. 2002 (IEEE TPAMI), and AVLetters2 dates from 2008. | M12 section clause; notes t21 |
| 8 | accept in part | Target Fig. 2 caption gives fully connected layers of 300 and 240 neurons, and HCNN Sec. 4.3 gives "two layers with 300 and 240 neurons". HCNN pads by repeating the last frame and the target by repeating the first, so the wording says "repeating a frame". Standard is kept. | M06 Usual approach; M06 verdict sentence and Appendix state that novelty is judged against moment front ends on any corpus; notes t20, m7, m8 |
| 9 | accept | The target's split is unknown, so the cell must give both anchors. | slots M06 sota: "91.8% seen speakers; 36.8% held-out" |

Counts: 7 accepted, 2 accepted in part, 0 rejected. The robustness bullet and part of the compute bullet were shortened to keep the body under 7,000 characters. linkedin.txt is updated to 91.8% and 10 of 11.
