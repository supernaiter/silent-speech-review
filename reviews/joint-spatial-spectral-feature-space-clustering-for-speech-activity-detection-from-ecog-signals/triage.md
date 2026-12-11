# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Leuthardt 2011, Methods: "Cursor velocity was updated every 40 ms and based on spectral estimates acquired over the previous 280 ms"; scored by target hits, not speech timing. | Verdict, M06 heading and text, `short`, `standing.task` and `prior_best`, M06 slot field and note, M06 audit boundary and inclusion rule, Appendix boundary description. M06 stays ahead under the narrowed first demonstration. |
| 2 | accept | Pei 2011 (pmc-3772685-vowelcons), Methods: per-channel MRMR ranking and "the best (35 or 40 ...) features at each location"; placement relative to folds not stated; cited by the target. | M12 audit population (5 prior; slug keys and one appended candidate), M12 usual approach and verdict sentence, Appendix, slots (n 5, matched 2), extra.json, refs.json (DOI 10.1088/1741-2560/8/4/046028), M06 features sentence. |
| 3 | accept in part | Stuart 2022 §II.D "purposefully left unlabeled" and §V.C "effectively the highest bar for each participant" confirmed. The optional 98.2% same-group ICARCV value was not checked against its source and is not added. | Verdict sentence 1, M06 state of the art, `standing.today`. |
| 4 | accept | Table II column M2: 4 Hz 94.28 against 8 Hz 93.88. | Verdict last sentence; claims-outrun bullet. |
| 5 | accept | §II defines T as fused neighbouring probabilities and L as smoothing; §IV.A explains L = 2, T = 1 the other way round. | New claims-outrun bullet. |
| 6 | accept | Fig. 5 caption: "high (168-208 Hz)"; §IV.B: 168-216 Hz. | Claims-outrun bullet now cites both; verification_status. |
| 7 | accept | The denominator at the target's time is 1 prior detector. | M06 verdict sentence. |
| 8 | accept | §III.D: SVM best of five classifiers (95.25% against MLP 92.90%); the accuracy definition is the paper's own. | Verdict sentence 3; M12 text; M12 slot note. |
| 9 | accept | The cell compared a different scorer. | M06 state-of-the-art cell now says "both classes scored (not the target's metric)". |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
