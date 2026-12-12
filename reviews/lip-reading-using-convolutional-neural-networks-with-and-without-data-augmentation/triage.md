# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Ngiam et al. learn every deep autoencoder "with all available unlabeled audio and video data" (Sec. 4.2) and credit "additional unlabeled audio and video data" (Sec. 4.3); Yang et al. and Tian and Ji list it as cross-modality. Option (b) applied: no audio anywhere in training. | Verdict sentence 1; M06 State of the art (65.13% anchor, gaps 11.68 and 10.51); M06 evidence; M03 State of the art; verdict.json standing.prior_best / basis / short; audit standing and state_of_the_art condition; notes p1, p1e, p1f |
| 2 | accepted | Augmentation is a paired comparison at fixed settings; 6 of 9 pairs favour it, mean +4.57 points over the eight pairs without the failed run; what limits it is one run per cell and the update confound, not test-set selection. | Verdict sentences 4-5; M03 evidence (new mean-gain sentence); M12 verdict line; claims-outrun bullet 1 (credits the authors' "increases the success rate generally") |
| 3 | accepted | "behind rule" clause was process narration. | M06 evidence: clause deleted |
| 4 | accepted | Feng et al. 57.70% (target Table II) and Zhao and Barnard 58.85% (listed in Ngiam Table 1a) are also above 54.62%; Ngiam moves to the audio-in-training set. Count given against the 20 earlier studies; Zhao is outside the population (no record, not cited by the target) and is named as listed by Ngiam. | M06 evidence; Verdict ("at least three"); Appendix M06 design labels; audit design_counts (no audio 3, audio in feature learning 3); slots M06 note; extra.json |
| 5 | accepted | Table II, p. 200: CNN & LSTM [18] 57.70% is above all three of the paper's rows. | Claims-outrun bullet 3 |
| 6 | accepted | Petridis 2019 s.d. 2.0-2.1 on this split for end-to-end networks is the closer yardstick. | M03 evidence (2.31-point gain = about one s.d.) |
| 7 | accepted | "with a record" removed before the Appendix (kept only in the Appendix population description). | M06, M03, M12 Usual approach lines; verdict.json position |
| 8 | accepted in part | Slug kept unchanged on the coordinator's instruction; real title already used everywhere visible; the bib filename follows the slug. Reference 5 (Saitoh) note dropped. notes.json title_aliases kept (internal record of the alias, not published text). | refs.json saitoh2016concatenated note removed |
| 9 | accepted | Bakry Table 4: 7 subspace sizes x 4 kernels = 28 settings, best cell 65.13%; Petridis 2019 Table 3 lists the 2013 original at 65.3%. | M06 State of the art; standing.prior_best; notes p3c, c1e |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
