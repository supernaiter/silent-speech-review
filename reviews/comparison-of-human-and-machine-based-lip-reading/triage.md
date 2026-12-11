# Triage: comparison-of-human-and-machine-based-lip-reading

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 4 and Sec. 4.3.3: machine leads at phone (80.27 vs 31.6) and viseme (91.6 vs 35.4) level with briefly trained viewers; Sec. 3.3 four-class result is shape-only. The objection to the word task is a scoring mismatch, not a shape-only limit. | Verdict last sentence rewritten (letter lead significant only with shape-only displays; phone lead compares written words with a lexicon-free phone recognizer); verdict.json position |
| 2 | accept | Jain and Harte 2026 Table 3 / Sec. 6: Auto-AVSR-Large 0.65 WER vs humans 0.83 on 2,189 MaFI words; Shillingford Sec. 4: professionals on 153/274-clip subsets, whole-head crops, up to 10 viewings. | Verdict sentence 2; M12 State of the art; standing.today and basis; M12 audit state_of_the_art_<slug> and read_fulltext_<slug>; reference added |
| 3 | accept | Cox et al. 2008 Sec. 2-3: five subjects, 26 letters seven times, 1920x1080, 50 Hz, seven-fold leave-one-repetition-out, per-speaker AAMs. No shape-only arm, so 2 of 77 stands. | Verdict sentence 1; M06 usual approach; next-step bullet; Appendix read lists; reference added |
| 4 | accept | Movellan Sec. 4: 89.93% is six untrained normal-hearing adults; three trained hearing-impaired 95.49%, significantly better than the network. Benoit 1996 not available; "only" bounded to the 77 decoders. | Verdict sentence 2; M12 usual approach; standing.prior_best; verification_status |
| 5 | accept | Sec. 3.2: one repetition per letter and talker shown to viewers; Table 1 caption: machine mean over folds; Sec. 4.2: word-task viewers trained. | M12 table cell; M12 body sentence; question replaced |
| 6 | accept | Table 4: word accuracy 5% shape-only vs 3.75% full; level of p < 0.02 unstated. | Verdict; M06 body; claims bullet ("at most 5%"); question added to scoring bullet |
| 7 | accept in part | Verdict kept standard; reason now the familiarity confound (authors, Sec. 3.3) and the non-feature-matched appearance arm. "Used once" dropped. Ahead not given because Benoit 1996 may share the design and is open. | M12 verdict sentence |
| 8 | accept | Ma and Leijon Sec. 4: test set selected from the training data. | Line removed from M12 State of the art; condition stated in Appendix and audit note |
| 9 | accept | Cell reworded to "Matched comparisons favour appearance (2 of 2)"; slots matched_tier aligned to the audits' pattern-match tier. | slots.json M06, M12 |
| 10 | accept in part | The gate counts the body without the table (6,734 characters, within 2,500-7,000); body trimmed anyway. | Body |
