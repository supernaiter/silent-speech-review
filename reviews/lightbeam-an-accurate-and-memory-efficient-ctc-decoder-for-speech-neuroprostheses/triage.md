# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Jayalath et al. 2025 (arXiv 2505.13446, first public 2025-05, prior) adds Llama 3.2-1B scores inside a word-level beam search (Sec. 3, Eq. 4) on non-invasive recordings with a closed vocabulary. The Table 3 ablation compares LightBeam with itself, so it cannot ground `ahead` against prior work. | M07 verdict now rests on rule (c), a first demonstration for open-vocabulary phoneme CTC decoding from implants. Jayalath and Hori are named as the closest priors, and Jayalath was read and added to the audit. The narrower boundary is stated with its reason in the Appendix and the audit. The ablation is kept as supporting evidence. Verdict sentence, slot note and LinkedIn updated. |
| 2 | accept in part | BrainWhisperer (arXiv 2603.13321) states "4th place out of 466 teams in the Brain-to-Text '25 Kaggle challenge". No primary source for the leaderboard WERs was reachable (Kaggle leaderboard not retrievable; the sponsor article is not a primary source). | Verdict sentence 1, the standing `today`/`basis` and the first claims bullet now say the earlier '25 Kaggle leaderboard is not compared. No leaderboard WER is stated; the open item is logged in verification_status. |
| 3 | accept | Lessons (arXiv 2412.17227, Sec. 5): "we followed the baseline method using 5-gram + OPT [3]", where [3] is Willett 2023. Target Sec. 3.3 says the same. | Willett 2023 relabelled. Counts are now 7 / 1 / 1 / 0 of 9 in the text, table (`matched` 7), audit and Appendix. |
| 4 | accept | The 0.22 SEM in Feghhi 2025 Table 1 is from a single model at 8.18%, not from merged ensembles. | Bullet rewritten without "a tie" and without the 0.22 comparison. |
| 5 | accept | Table 3 (validation) and Table 1 (test) have different starting points. | Verdict now gives relative values (10.8% and 12.4% against 3.5% to 8.6%), marked as the reviewer's calculation. LinkedIn updated. |
| 6 | accept | Sec. 1 attributes the memory saving to "replace the large 5-gram LM with a relatively small 4-gram LM"; App. E.2 motivates the lexicon table by CPU-GPU synchronization. | M06 paragraph rewritten. |
| 7 | accept | FlexCTC reports no Brain-to-Text result. | M06 table cell set to "–". The State of the art line now names the benchmark WFST search (9.71%, 322.9 GB, Table 1), with FlexCTC kept as the design source. |
| 8 | accept | BIT Sec. 5.1 gives 24.69% for Feng et al.'s end-to-end entry. 60/11.6 = 5.2. | Counterexample clause added to M13 (notes c4, audit). The ratio now reads "5 to 6 times". |
| 9 | accept | Sec. 4.3 gives 1.2 s; Table A5 gives 15 frames of 80 ms. | Changed to "1 to 1.2 s". |
| 10 | accept | App. H defines RTF and reports RTF<1; it does not describe replay. | Reworded: RTF is measured on recorded test trials, with no online use (App. H). |
| 11 | accept in part | The Appendix wording was process-like. | Commit, decision and labelling notes removed; counts now read "keyword matches". The "slot-filled" tier label stays because the gate requires a tier label. Body is 6,767 characters by the gate's count. |
| 12 | accept | Follows from findings 1, 2 and 5. | linkedin.txt rewritten. |

Counts: 12 findings; 10 accepted, 2 accepted in part, 0 rejected.
