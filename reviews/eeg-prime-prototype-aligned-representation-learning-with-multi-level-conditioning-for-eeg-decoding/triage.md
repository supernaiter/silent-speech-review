# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LEAF arXiv v1 (2025-09-29, titled ELASTIQ) gives BCIC-Speech 0.5453 / 0.4317 and trains on the first 300 trials, testing on the rest; v2 trains on 1–250 with 251–300 as validation. The prior anchor and the standing still hold. | Verdict ("in 2025-09 on the same test trials"); M06 state of the art; M12 usual approach (v1 and v2 splits); refs.json note for LEAF; standing task and basis; notes p11 |
| 2 | accept | The open items were process notes. Item 1 is resolved by #1, and item 2 stays only as a question for the authors. | extra.json verification_status (open items removed) |
| 3 | accept in part | My recount gives 240 of 256 baseline means identical and 3 of 256 spreads; the bullet is widened accordingly. Rejected part: §IV-B(b) does say "all baseline models were re-trained or fine-tuned", so the attribution stays, with its exact location. | Claims-outrun bullet 2; notes c1 and t84; LinkedIn |
| 4 | accept | The wording is now "first instruction-tunes across datasets (end to end) before per-dataset fine-tuning". It refers to the order of LEAF's stages, not to priority. | M03 usual approach |
| 5 | accept | NeuroTTT Table 1 gives 0.5898 with per-participant competition splits. "On the released test trials" is dropped from the 82.6% figure, which is now cited as the competition's best entry. | M12 state of the art; next-step M12; NeuroTTT ref note; notes p12, s2; M12 audit (read entry) |
| 6 | accept | Sec. IV-A ("All datasets use a cross-subject protocol, with 20%") conflicts with the CT rows of Table I. Sec. IV-C(a) says "all parameters updated jointly" and then that the encoder is frozen. | New claims-outrun bullet; notes t82, t83 |
| 7 | accept | Appendix wording changed. | Appendix, M12 topic |
| 8 | accept | The arXiv listing title is "Bridging Pretraining-Downstream". | refs.json, .bib |

Counts: 7 accepted, 1 accepted in part, 0 rejected. To stay within 7,000 characters, the §I bullet and the LEAF-citation question were removed; the Verdict and the M06 section still cover the uncited LEAF.
