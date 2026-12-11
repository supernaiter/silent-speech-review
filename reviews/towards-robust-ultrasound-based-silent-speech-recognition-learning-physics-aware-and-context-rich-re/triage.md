# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LipNet (arXiv 1611.01599) Abstract and Sec. 3.2: spatiotemporal convolution, Bi-GRU and CTC | M06 section and Verdict rest `standard` on LipNet, added as reference; read entry added to the M06 audit |
| 2 | accept in part | (a)-(c) confirmed: reversal holds for ST-GRU and ST-LSTM too; Xu et al. 2024 gap 0.67 points; Fig. 3 uses the "six most frequent utterances", Fig. 2 a repeated multi-word prompt. (d) confirmed for Ribeiro et al. 2019 (Sec. 1.2); a per-speaker fold design for Xu et al. 2024 is not stated in its text ("Similar to [11]"), so only Ribeiro et al. is named | M12 section, Verdict last sentence, M12 table cell, question on prompt overlap |
| 3 | accept | Table 1: ST-Transformer 84.03% overlap, 92.50% unseen | M12 section |
| 4 | accept | Table 2 marks ST-GRU unaugmented; Sec. 3.3 "same experimental settings" | "Unmatched baselines" bullet |
| 5 | accept | Appendix labels: Kimura 2020/2022 time masks, Xu 2024 crop and flip; Xu 2017 has no source text | M03 usual-approach line |
| 6 | accept in part | Ibrahimov et al. noise is sinusoidal (Fig. 4); additive Gaussian noise has no precedent among the 25 recognizers. Tupper and Gagné 2025 is not in the collection, so it is not cited; the statement is bounded to the Appendix population | M03 section, slots note, M03 audit note |
| 7 | accept | Ibrahimov et al. is a synthesis design comparison | M03 State of the art line |
| 8 | accept in part | Fig. 2 prompt "rap chap gap hap" is multi-word; Sec. 3.1 calls the data "Type-A word-level"; cell now says word prompts, some multi-word | M01 cell |
| 9 | accept | Guo et al. 2025, TASLP, doi 10.1109/TASLPRO.2025.3646808, first public 2025-12-22 (prior); no source text available | Verdict bounded to "31 examined (Appendix)"; M06 and M03 audits; Appendix counts |
| 10 | accept | 5.97/15.95 and 85.85-85.18 are the reviewer's arithmetic | `<!--calc-->` markers added |
| 11 | accept | Kele Xu is the first author of Xu et al. 2024 | refs.json note for [2] |
| 12 | accept | notes t1, t11-t13, t27 | row `en` fields (task, vocabulary, speaker, mode, key_result, limitations) |
| 13 | accept | Sec. 4.3: "Additional case studies are provided in the supplementary material." | "One sample" bullet; notes t34 |

Counts: 10 accepted, 3 accepted in part, 0 rejected. Standing unchanged: no shared measure.
