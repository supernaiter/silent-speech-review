# Triage: LEAF (arXiv 2509.24302), evaluation of 2026-12-11

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | CBraMod arXiv 2412.07236v1 Appendix E.3, Table 9: 0.5373 ± 0.0108 balanced accuracy, all 15 participants pooled (6,000 trials), competition train/validation/test releases; CSBrain arXiv 2506.23075v1 Appendix D.5, Table 14: 0.6004, same protocol, first public 2025-06 (concurrent). | Verdict first sentence; standing (level with the best, prior_best CBraMod, today CSBrain); short; M12 usual approach; CBraMod and CSBrain added to refs and bib |
| 2 | accept | v2 Table III(d) CBraMod rerun 0.4280 (v1 0.4288) against CBraMod's own 0.5373; LaBraM rerun 0.4819 against 0.5060 in CBraMod Table 9. M12 recounted: 10 prior studies, 3 scored on the released test trials (competition entries, Rousis 2024, CBraMod), 1 pooled. | M12 section rebuilt around the rerun gap and test-trial difference; Appendix M12; audit appended keys; slots M12 |
| 3 | accept | Class-name text prototypes follow CLIP (cited by the target); instruction-aware Q-Former follows InstructBLIP; on covert speech the language path gives 0.5338 (v3 Table 7) and 0.20 in direct inference (Fig. 3). Precedents from any signal count, as for M03. | M06 verdict ahead -> standard; Verdict; M06 section; CLIP and InstructBLIP added to refs; audit outside-population labels |
| 4 | accept | CBraMod (2024-12, prior) fine-tunes a pretrained EEG checkpoint with a per-task head on BCIC2020-3 and is cited and rerun by the target. | Counts 3 of 3 in M06, M03, table and Appendix; audits (slug-suffixed keys); known-item recall recomputed |
| 5 | accept | v1 Table 11: "First 300 trials train ... (validation drawn from training set)"; test trials 301-350 in both versions. | M12 version sentence and question reworded |
| 6 | accept | v1 Table 3: OpenBMI-MI 0.8144, SEED 0.7011; v3 Table 7 MLP path: OpenBMI-MI 0.8134, SEED 0.7011, BCIC-Speech 0.5453. | Second bullet of "Where the claims outrun the evidence" names the identical values only |
| 7 | accept | Process phrase before the Appendix. | M06 section ("read in full" removed) |
| 8 | accept | Target was its own state of the art in the M03 cell; the pooled competition protocol has CSBrain 0.6004. | Slots M03 and M12 state-of-the-art cells (CSBrain, pooled, test trials); M06 cell "–"; M03 state-of-the-art line |
| 9 | accept | Lee et al. 2020 train per participant; the 4.94-point comparison mixed protocols. | Comparison removed; replaced by the pooled CBraMod comparison |
| 10 | accept in part | The gate counted 6,904 characters before triage (within the limit); the added material was offset by cuts. | Body 6,9xx characters after triage |

Also corrected while applying finding 1: the lead of LEAF over CBraMod is 0.80 points (0.5453 - 0.5373), not a larger figure.
Counts: 9 accepted, 1 accepted in part, 0 rejected.
