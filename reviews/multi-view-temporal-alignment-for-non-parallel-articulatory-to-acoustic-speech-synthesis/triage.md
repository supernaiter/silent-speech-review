# Triage: Multi-view Temporal Alignment for Non-parallel Articulatory-to-Acoustic Speech Synthesis

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 5.1 reads "outperforming the other similarity metrics and, even, the oracle system"; the quoted string was not in the paper. | Verdict: now quotes "outperforming ... even, the oracle system" (Sec. 5.1). |
| 2 | accepted | The 2026 value is ASR WER on synthesized silent EMG and the 2024 value is from a recognizer; neither matches the task, signal or metric. | M02 table cell and slots `sota` set to "–"; State-of-the-art line states that no result beyond 7.65 dB and its 2022 repeat exists and keeps the EMG line only as context, without figures; Benster figure removed; standing `today` and `basis` updated; Appendix label changed. |
| 3 | accepted in part | The sentence is at thesis line 3782 under the "Silent Speech Data" heading, which lies inside 6.3.1 (6.3.2 starts later), not in an unnumbered part of 6.3. | Location given as "Sec. 6.3.1, Silent Speech Data" in the text and in notes p1. |
| 4 | accepted | Gonzalez et al. 2016 (Sec. 4, Eq. 17) estimate a sensor mismatch function; Bocquelet et al. 2015 and 2016 estimate an articulatory-to-articulatory mapping. In all three the synthesizer stays trained on simultaneous data. | Verdict, M02 Usual approach, Appendix (B split into B1 target transfer 1 and B2 input calibration 3), slots note, extra.json, audit slug keys, notes p2-p4. |
| 5 | accepted | Gaddy and Klein refine the alignment with CCA and with "audio feature outputs from a partially trained model" (Sec. 1). | Verdict, Appendix concurrent line, notes p19. |
| 6 | accepted in part | The recognition sentence now keeps only the closest design (linear timing transfer, Wand 2009). Maier-Hein, Walliczek, Meltzner and Tran stay only in the Appendix line that already records them as earlier recognizers outside the synthesis population. | M02 section. |
| 7 | accepted in part | The gate counted 6,864 characters before triage (under the cap); after the edits the body is 6,914 characters. No further cut was needed. | None beyond findings 2 and 6. |
| 8 | accepted | The wording described the review's own sources. | extra.json and row `verification_status` reworded. |
| 9 | accepted | The DOI record gives pp. 2405-2409. | refs.json, .md, .bib. |
| 10 | accepted | The DOI and the review give Proc. IberSPEECH 2021. | linkedin.txt now reads "(IberSPEECH 2021; arXiv 2020)"; the transfer-design sentence was also aligned with finding 4. |

Counts: 7 accepted, 3 accepted in part, 0 rejected.
