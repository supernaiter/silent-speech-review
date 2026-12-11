# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Radwan et al. 2025, Sec. 2.3: "deep learning-based feature extraction methods using conformers and variational autoencoders"; results table lists a Conformer / TripletLoss extractor on Thinking Out Loud. | Verdict s2; M06 Usual approach and closing paragraph; M06 audit (self-attention 1); Appendix; slots M06 note; extra.json |
| 2 | accept in part | Abdalla et al. report 90.23 ± 10.61% per participant with 5-fold CV on Thinking Out Loud, but only in a later version: v1 (2025-11-07) has no Thinking Out Loud result; v3 (2026-10-05) does. Both dates are concurrent. Tasin 81.13% is already cited as the best prior. | M06 State of the art; slots M06 sota; M06 audit state_of_the_art and read_fulltext; extra.json; new reference with the version noted |
| 3 | accept in part | The standing `today` now gives the best reported per-participant result (90.23%, concurrent) together with the nested benchmark. The comparison with the unseen-participant test is reworded. For the M12 cell, the nested protocol is kept as the protocol state of the art (it is an evaluation slot) and labelled as such. | Verdict s1; verdict.json standing.today; M12 State of the art; slots M12 sota |
| 4 | accept | The paper never defines a sample; the inference is now conditional on no summing over repeated passes. | M12 body |
| 5 | accept | Sec. 4 does report a held-out-participant test ("around 25%"). The rule now rests on 3 trial-level priors (Gasparini, Lopez-Bernal, Tasin; best read: Tasin). Radwan's held-out split is counted separately. | Verdict s3; M12 Usual approach and verdict sentence; slots matched 3; M12 audit; Appendix behind rule |
| 6 | accept in part | Wei Table 6: SD 0.95 (individual), 0.27 (all subjects); the figures are the best of the IMF and kernel searches (Tables 4-5). The standing is now level per participant and below pooled. `at_publication` stays "below the best" on the pooled comparison (3.24 points against SD 0.27). | Verdict s1; verdict.json short, standing |
| 7 | accept in part | The target's own references [6], [18]-[20] are EEG transformers, and its LSTM/BLSTM repeat Gasparini et al. Added as one clause. The point about the voting design being stock is not added, for space. | M06 body |
| 8 | accept | 34 keyword-match records (23 unique) plus 86 main-text-only records = 120 records. | Appendix |
| 9 | accept | Exact window 2025-10-07 to 2026-10-07; no labels change. | Appendix; extra.json window; audits |

Counts: 6 accepted, 3 accepted in part, 0 rejected.
