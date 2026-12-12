# Triage: lipreading-with-3d-2d-cnn-blstm-hmm-and-word-ctc-models

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LinProVSR Table 3: "LinProVSR 23.34 0.99" (GRID, 250 test sentences per speaker, not LipNet's 255-per-speaker draw) | Verdict sentence 1; verdict.json `today`; M08 table cell; M08 audit state_of_the_art key for this review; notes s4 |
| 2 | accept | STFC (ICCV 2019, first public 2019-10, concurrent) Table 3: "Ours 1.3 16.3 51.7 60.1"; GRID split not stated | Verdict sentence 1; verdict.json `prior_best`; Appendix; refs; notes c3 |
| 3 | accept | Kandala et al. Table 1: "UBMP H 7.3 4.20" (best adaptation), baseline 8.6 | M08 section; notes c4 |
| 4 | accept (bullet dropped) | Thanda 2016 Sec. 4: "100 dimensional DCT features are extracted from the ROI." The target's description is incomplete, not wrong | "Own prior work" bullet removed; M06 usual approach now says "bottleneck features computed from DCT" |
| 5 | accept | Thanda 2016 Sec. 6.1 / Fig. 3: bottleneck features help convergence; no hybrid WER comparison | M06 support sentence reworded |
| 6 | accept | Table 4 rows 25.5→8.9, 8.6→5.3, 29.7→16.4: gain real, 53% matches neither GRID row (65%, 38%) | Verdict sentence 5 |
| 7 | accept | Table 3 gives Grid seen, Grid unseen and In-En unseen; one run each | M08 verdict sentence |
| 8 | accept | Target reference [1] (arXiv 1701.02477, same group, DCT DNN-HMM, baseline "same as in [1]"); not in the collection | Population 11 in text, Appendix, slots, audits (`cited_outside_collection_*` key, not a candidate row) and extra.json; refs |
| 9 | reject | The reference entry gives the volume year 2022; the [later] label is correct either way. Labels stay consistent with the reference list | none |

Counts: 8 accepted (1 by removal), 0 in part, 1 rejected.
