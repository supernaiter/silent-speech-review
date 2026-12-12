# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Hegde et al. 2023 (arxiv-2403.01087, Table 1): TCD-TIMIT STOI 0.61 on recorded references, first public 2023-10 ([later]); SLTS recorded-reference 0.606 in Table 2. | Verdict sentence 1; M12 State of the art; standing (paper, today, basis); short; refs (hegde2023towards); M12 audit state_of_the_art and read entry. |
| 2 | applied | Table 2 vanilla 0.703 vs Table 5 0.757 (GRID-4S), 0.606 vs 0.661 (TCD-TIMIT-LS); Tables 5-7 re-time with DSM offsets (§5.6), not the frontend. | Verdict sentence 2; M12 evidence re-based on SLTS's own re-timing gain; TCD lead stated as 0.022; chemistry stated as meaningful only after re-timing; standing basis. |
| 3 | applied in part | Gaddy and Klein 2021 (arxiv-2106.01933, §2.3) run DTW between prediction and target inside the loss for silent EMG, and compute the loss on co-recorded vocalized pairs "without any dynamic time warping". DTW inside the loss is therefore earlier; offset correction of co-recorded pairs is in no earlier decoder of any signal. The ahead verdict is kept, limited to video-to-speech, with that boundary stated. | M02 section rewritten; Verdict sentence 3; short says "video-to-speech"; Appendix boundary sentence; M02 audit inclusion rule, note, read entry; refs (gaddy2021improved). |
| 4 | applied | GRID-4S w-WER 15.33 to 12.83 (Table 2), 16% relative. | Verdict and M02 now separate k-WER 41% on GRID-4S (w-WER 16%) from w-WER 24-25%. |
| 5 | applied | §5.6 caveat on dl and eh; Table 7. | M12 evidence. |
| 6 | applied | Row contradicted body. | M11 note "Departure; assessed under M12." |
| 7 | applied | Janke Ch. 6: "it would be unfair to compare the MCDs ..." | M12 evidence and Verdict sentence 5. |
| 8 | applied | ICCV main table has no Offset-R2 columns. | Bibliographic line states arXiv v1 numbering; claims item adds that the ICCV version drops the check. |
| 9 | applied | Body now 6,829 characters by the gate's count. | Trims across Verdict, M02, M12, claims, questions. |

Counts: 8 applied, 1 applied in part, 0 rejected.
