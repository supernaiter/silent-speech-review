# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The review itself shows that the result is not a working one (Tables 3, 4), so "first of its kind" overstated it. | standing.at_publication changed to "no shared measure"; first Verdict sentence, short, standing basis and the priority-claim bullet reworded |
| 2 | accepted | CAGNNF reports BLEU of unstated order. Its Methods describe masked EEG-token pretraining on ChineseEEG and testing on "the remaining sentences" after 100 calibration sentences. The ratio compared different metrics. | M06 state-of-the-art paragraph rewritten; ratio and causal clause removed; notes c4 and c5 added |
| 3 | accepted | MAD arXiv v1 Table 2 has Noise rows (3.87 vs 10.44 BLEU-1) and an RS row. Wang et al. 2023 Sec. 3.3 tests on a held-out session (s2). | Counts changed to 6 sentence-disjoint, 5 with a control, 4 with both: Verdict, M12 usual approach, Appendix, slots M12 (6), audit tally and behind rule |
| 4 | accepted | Sec. 3.4 wording | Verdict now says "the test sentences are the training sentences, read by another person"; behind sentence names Jo et al. and MAD |
| 5 | accepted | Sec. 1.2, Fig. 1 and Abstract against Secs. 3.3-3.4 | M03 slots note made specific; claims bullet now ties to M03 |
| 6 | accepted | SemKey is ZuCo with content recall; CAGNNF uses another protocol | State-of-the-art cells for M06 and M12 set to "–"; both works stay in the prose |
| 7 | accepted | NeuSpeech Sec. 2.3: "We freeze parameters in the decoder and only train the encoder." (n3) | M06 count changed to 8 of 8 (slots, audit, Appendix, Verdict) |
| 8 | accepted | Sec. 3.3: \|V\| = 250002 (t40) | M06 closing sentence reworded |
| 9 | accepted | (a) 0.0036/0.0638 = 5.6%; (b) Table 2 caption pairs epoch-6 and epoch-49 rows; (c) exact quote; (d) Table 3; (e) Table 4 shows seven rows; (f) Abstract | All six wording fixes applied |
| 10 | accepted in part | CCSUMSP is named only as a baseline rerun by CAGNNF; its own ChineseEEG experiments were not established. | "the only later one" changed to "the best later result"; CCSUMSP recorded as an open item in extra.json |
| 11 | accepted | BigData proceedings title; arXiv v1 title of Jo et al. | refs.json: ref 4 title set to the proceedings title with the arXiv title in the note; ref 10 note gives the arXiv title |
| 12 | rejected | check_review counts 6,845 characters after the edits, within the 7,000 cap | none |
