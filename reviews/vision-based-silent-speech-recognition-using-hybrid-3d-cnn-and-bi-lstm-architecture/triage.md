# Triage: vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Khatiwada et al., JOEIS 4(1) 187-198 (accepted 2025-07-12, online 2025-07-21), Abstract: "average WER of 0.1706 and an average CER of 0.0712 on 50 unseen test videos"; Sec. 2.2: two training speakers, one further male test speaker; Sec. 2.4.1: two BiLSTM layers, categorical cross-entropy, 50 epochs. Target references [1]-[8] do not include it. Same pair as the target's 17.06%/7.12% (Abstract, Sec. IV.B). | Verdict sentence 1; standing.at_publication changed to "no shared measure", standing.paper/basis; short rewritten; M06 ablation sentence; M12 section; new Provenance bullet; first question; next-steps item; Khatiwada added to refs ([concurrent], with link to its review) and to both audits' read entries; extra.json open item. |
| 2 | accept | arxiv-2310.05058 Table 6: 3.59% with 5 minutes of adaptation data on LipNet's held-out speakers (lower than the 4.17%/3.80% of arxiv-2302.08102 and 4.65% of arxiv-2208.04498 cited by the evaluator). | "lowest ... without data from the test speakers" in Verdict, M12 and standing.today; M12 state of the art and slot cell add 3.59% [Luo et al. 2023]; Appendix state of the art. |
| 3 | accept | 17.06% is numerically higher than 5.059% and 11.4%. | Verdict sentence 2 now "worse than", conditional ("Taken at face value"). |
| 4 | accept | Labels per study for 38 prior GRID decoders (2016-01 to 2024-12 labels shared with the Khatiwada review; Cherif 2024 and Metipatil 2025 added, both without an unseen-speaker test; LipSound excluded as synthesis): unseen-speaker result 17, all on four or more held-out speakers, 13 on speakers 1, 2, 20, 22. | M12 usual approach, Verdict, slots (n 38, matched 17), M12 audit decisions/usual_approach keys, Appendix. |
| 5 | accept in part | LipSound (isca-qu19) synthesises mel-spectrograms and then runs an audio recogniser, outside the synthesis exclusion; removed (M06: 14 of 33, other designs 19, population 34). Word-level and audio-visual GRID decoders kept and the Appendix rule now says so instead of narrowing the denominator. | M06 audit, Appendix, Verdict, slots, extra. |
| 6 | accept | 17.06/38.5 = 0.443. | Arithmetic bullet; HMM question reworded to how the baseline was built; M12 slot note. |
| 7 | accept | The item described how the source was read. | extra.json open_items replaced (Khatiwada identity; unnamed test speakers). |
| 8 | accept | Follows from finding 1. | "What the field needs next": traceable result first, then matched split. |

Counts: 7 accepted, 1 accepted in part, 0 rejected.
