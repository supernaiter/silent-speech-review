# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Petridis et al. 2017 Table 2 gives 78.6% (CUAVE, 18 held-out subjects) and lists visemic AAM + HMM at 83.0% (6-fold cross-validation); 68.0% is the best only for the 13-speaker digit protocol of Petridis et al. 2018. | Verdict sentence 1; M01 state-of-the-art line and cell; standing.prior_best; M12 (traditional baseline) |
| 2 | accept in part | Both arms share the split (Sec. 3.2, Fig. 7), so the split does not bias the attention comparison; the 2.1-point spread comes from another protocol. Behind kept, now resting on held-out speakers with validation or tuning data (8 of 20, counted per study; validation or tuning data stated in 14 of 20, repeated runs in 2 of 20). "Undoes" changed to "left unsupported", and the run-spread point is worded as an inference. The missing-baseline point is kept. | M12 section, Verdict, slots M12, audit design_counts |
| 3 | accept in part | The published topic table word-lipreading-phonetic-auxiliary-targets lists "Learning to lip read words by watching videos" (2018-02) and "Lip reading in profile" (2017) as prior word-level decoders; both are added, labelled from that table, without source text. Recall now 5 of 9 against two topic tables. The exclusion of Afouras et al. 2018 (LRW used only for pre-training) is now stated. Saitoh 2016, Lee 2016 and Fung and Mak 2018 are not in the collection or in any published topic table, and their protocols could not be confirmed from a source, so they are not added. | Audit candidates and counts (20 prior); M06/M12/M01 counts; Appendix |
| 4 | accept in part | Noda et al. 2014 (Sec. 6.3) is a CNN lip reader on a six-speaker corpus of the authors' group with a closed-speaker test. The window start is now justified in the Appendix, and Noda 2014 is named as an earlier private-corpus deep recognizer outside it; the window is unchanged. | Appendix; refs (noda2014lipreading); audit counts note |
| 5 | accept | Chung et al. 2017 Table 8: the 23.8% LRW row is "WAS (ours)". | M06, Verdict, audit, refs note |
| 6 | accept | Parekh et al. Sec. 4.1 attribute the VGGNet + LSTM design to Garg et al.'s 2016 report (their ref. 4). | Verdict, M06 |
| 7 | accept | Target ref. 4 is Thanda and Venkatesan 2017 (audio-visual, deep); refs. 3 and 9-12 are traditional recognizers. Thanda 2017 is decided in the audit (excluded: audio-visual, no visual-only closed-set result). | M12, Appendix, audit inclusion rule and candidates |
| 8 | accept | Different corpus and language; the review states there is no shared measure. | M06 state of the art (gap clause removed); M06 cell set to "–"; standing.today reworded |
| 9 | accept | The Abstract sentence is now quoted in full and in its original case. | M12 |
| 10 | accept | The renderer appends the counts. | slots.json field strings |
| 11 | accept | The table names M01 "Training-time action". | M01 heading |

Totals: 8 accepted, 3 accepted in part, 0 rejected.
