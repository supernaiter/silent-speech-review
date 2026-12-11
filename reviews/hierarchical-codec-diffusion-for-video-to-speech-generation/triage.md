# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Faces-to-Voices Sec. 4.1 follows the split of [5, 6, 52] (SVTS); V2SFlow Sec. III-A adopts the SVTS unseen split. Same split, different recognizer. | Verdict sentence 1; verdict.json prior_best, today, basis; notes f6, v2 |
| 2 | accept | Faces-to-Voices Table 2: "Ours 1000 ... 30.37", "DiffV2S [5] 1000 ... 41.07", ground truth 2.29, all equal to the target's LRS3 rows; DiffV2S Table 1 reports 39.2% (LRS3). The three-scorings spread sentence was wrong (two values share Whisper Medium). | M12 section rebuilt on copied rows, lower UTMOS and LRS2 reversal; question added; verdict.json basis; audit M12 note |
| 3 | accept | Target Sec. 5.1 uses AV-HuBERT-Large without naming the checkpoint; AV-HuBERT Sec. 4.1 pretrains on LRS3 (433 h) and VoxCeleb2. Worded as the released encoders. | Verdict; short; standing.task; M01 note; M05 next step; question; linkedin |
| 4 | accept in part | DEmoFace arXiv v1 read (Fig. 2, Sec. 4.3): identity and emotion enter every level through AdaLN, levels added by curriculum; no per-level cue split. The level-split novelty stands; DEmoFace added as same-group, text-input prior. | Verdict; M06; Appendix codec screen; audit M06 population and reads; refs |
| 5 | accept | 4.031 - 3.84 = 0.19 against the 10-step row. | M06 State of the art |
| 6 | accept | Metis Sec. 4.2: target prefix in training, SeedTTS speech at test. | M06; Appendix; notes m3, m4; audit population |
| 7 | accept | Target Sec. 5.2: 20 participants, 30 samples; A/B pairing not described. | Claims bullet; questions |
| 8 | accept in part | AlignDiT is a text, video and reference-audio generator (its abstract); whether WYS fed it text is not stated in WYS. LipVoicer added. Grouping changed; AlignDiT described by its design. | Verdict; M12 State of the art; audit M12; notes a1 |
| 9 | accept | Full Sec. 2 sentence now quoted. | Claims bullet 1 |
| 10 | accept | Target FTV row is the 1000-step output; 10-step output is within about a point. | Claims bullet on efficiency |
| 11 | accept | ImaginTalk uses its own lip aligner; shared: Poster2, ArcFace, GE2E. | slots M05 note |
| 12 | accept | AlignDiT: ACM MM 2025, pp. 10758-10767, doi 10.1145/3746027.3754577; V2SFlow doi 10.1109/ICASSP49660.2025.10889780 (both resolved). | refs.json, .bib, References |
| 13 | accept in part | Labelled count (2 earlier codec generators from video) put in the M06 Usual approach line; the M12 State of the art cell now names the protocol. Table `matched` stays null: the audits hold keyword counts only, and keyword counts are not shown as design counts. | M06 Usual approach; slots M12 sota |
| 14 | accept (no change) | Consistency noted; chronology labels agree. | none |
| 15 | accept | linkedin.txt rewritten per findings 2, 3 and 8. | linkedin.txt |
