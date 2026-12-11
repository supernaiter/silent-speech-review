# Triage: Imagined Speech detection with EEG and Deep Learning Models

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Thesis records its own English commands with 64 channels; Coretto is Spanish, 15 subjects; Lee 5-fold, Gasparini nested, thesis 90/10 with inner 10-fold. Mahapatra 2022 (96.49%, Table 2-3) is not in the collection and its protocol is not given in the thesis table, so it is named, not ranked. Van Dyck abstract: "Pairwise target discrimination with balanced accuracy". | Verdict sentence 1; standing set to "no shared measure"; prior_best/today/basis rewritten; M12 state of the art says pairwise balanced accuracy |
| 2 | accept | One patient; the three pipelines reuse the same 63 trials; result at chance (p about 0.155); Sec. 5.6 states the transfer failed. | M03 verdict standard in slots, verdict.json, extra.json; prose keeps the design novelty with Appendix reference |
| 3 | accept in part | Sec. 3.6.3 confirms 10-fold tuning inside the 90% part, now credited; the one-split contrast is dropped. The ranking data for window and electrodes are not stated (Sec. 4.2.1), so "behind" is not established; changed to not reported. The circularity (selection score cited as hypothesis support) holds whichever data were used. | M12 section rewritten; verdict not_reported; slots M12 choice/field/note |
| 4 | accept | Ko 2025 patient-trained four-class; Shah 2024 different data; Lee 2021 different data; Van Dyck pairwise. | State-of-the-art cells for M03, M05, M06, M12 set to "–"; prose lines keep conditions |
| 5 | accept | 75.2 - 35 = 40.2; 71.2 - 35 = 36.2. | M05 sentence gives both gaps |
| 6 | accept | Neither sentence is arithmetic; Sec. 4.2.3 describes group-level matrices; per-participant split from Sec. 3.6.3. | M12 split sentence worded as inference with Sec. 3.6.3; paradigm bullet reworded with Sec. 3.4.3, markers removed |
| 7 | accept | M03 audit: most of the 71 are reviews, datasets or healthy-only decoders. | M03 usual approach: "among 71 candidate studies screened" |
| 8 | accept | Sec. 5.6 (not 5.4) states that neurotypical-trained models failed to decode imagined speech in the participant with FA (notes t48). | M03 paragraph cites Sec. 4.2.6 against Sec. 5.6 |
| 9 | accept | Ko 2025: "employed a four-class Korean-language task" (notes k3). | M03 state of the art adds four Korean classes, chance 25% |
