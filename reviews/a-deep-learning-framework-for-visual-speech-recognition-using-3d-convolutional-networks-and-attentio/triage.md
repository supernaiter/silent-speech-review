# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Luo et al. 2023 Table 6 and Sec. 4: 3.59% WER with about 5 minutes of adaptation (9.59% unadapted); prompt tuning 3.8%; user-dependent padding 5.67% with 5 min. The target uses no adaptation, so the standing stays "no shared measure", but "best earlier" needed the no-adaptation qualifier. | Verdict sentence 1; M06 and M12 State of the art; slots M06/M12 sota; verdict.json standing (prior_best, today), short; both audits' state_of_the_art condition; new reference Luo et al. |
| 2 | accept | The "no attention" group includes HMM, frame-wise LSTM and other non-3D-CNN systems. | M06 Usual approach reworded; audit usual_approach design |
| 3 | accept | arxiv-2204.01265 uses GRID only for lip-to-speech synthesis (STOI/ESTOI/PESQ); kolossa10 GRID figure is audio-only; asee names no corpus; LipSound and LipSound2 attend only in a video-to-speech stage; 1906.12170 is not cited by the target. Population 45 -> 42; attention in recognizer 14 -> 12, video-to-speech-stage attention 2, none 28. Verdict standard unchanged. | Verdict, M06 section, table, slots n/matched, audit decisions and tally keys, extra.json, Appendix |
| 4 | accept | Local copies of both topic tables re-taken from origin/main; only this review's slug-suffixed keys, its read_fulltext entries and its used_by slug appended. | both audits |
| 5 | accept | No population count for the shared-split condition; reworded to "strongest earlier GRID decoders" and the Appendix states how the behind rule is met. | M12 Usual approach, slots M12 field, Appendix, audit usual_approach_<slug> |
| 6 | accept | LCANet: 3D-CNN, highway, Bi-GRU, cascaded attention-CTC decoder. | Verdict sentence 2 |
| 7 | accept | Added why the module is standard rather than behind. | M06 section |
| 8 | accept | Quotes completed or paraphrased ("primarily due to decoding errors only"; WLAS paraphrased). | M06 section; claims list |
| 9 | accept | Sec. 6.4 demo output "A cat" is also outside GRID vocabulary; wording now says the text describing Fig. 6.2. | claims list |
| 10 | accept | Target [11] gives Sensors vol. 21, no. 24, p. 8360; actual 22(1), 72. LCANet DOI 10.1109/FG.2018.00088 added. | claims list; refs.json notes |

Counts: 10 accepted, 0 in part, 0 rejected.
