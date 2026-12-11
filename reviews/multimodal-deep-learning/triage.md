# Triage: Multimodal Deep Learning (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 5: "Yuhas et al. (1989) trained a neural network to predict the auditory signal given the visual input", fused with noisy audio at test. de Sa (1994) has no readable copy, so it is not named. | M02 usual approach names Yuhas 1989 (cited by the target, outside the population); "nearest" dropped; design stated narrowly; verdict ahead by result and by the narrower design; Appendix notes Yuhas excluded from the count; new reference. |
| 2 | accept | CorrRNN Sec. 4.2, Mesbah Sec. 4.3 and Petridis Table 3 all describe the same AVLetters split: two repetitions train, the third tests, all speakers. | "no speaker list" clause and the AVLetters question removed; M11 next-step item replaced with repeated runs (M12). |
| 3 | accept | Target Sec. 4.2: "were trained with all available unlabeled audio and video data"; AVLetters has no raw audio. | First Verdict sentence, standing basis, short, M02 paragraph. |
| 4 | accept | Crossref 10.1109/CVPR.2017.538: CVPR 2017, pp. 5066-5074. | refs.json, bib, JSON. |
| 5 | accept | Crossref 10.1109/TNNLS.2019.2945992: IEEE TNNLS 31(9), 3711-3720, 2020. | refs.json (arXiv id and 2017 first-public date kept). |
| 6 | accept in part | Petridis 2019 Table 3 lists LBP-TOP 58.9 under the standard protocol; cited as a second listing. Zhao's own 62.8% headline cannot be checked against its text here, so it is not stated; recorded in verification_status. | Verdict, M02, ref note, standing. |
| 7 | accept | Duchnowski 1994 uses its own spelled-letter data and enters only as a cited decoder. | M06 usual approach. |
| 8 | accept | Table 1b: 68.7% ± 1.8%. | Claims-outrun item reworded to run-count point with both spreads. |
| 9 | accept | Petridis 2019 Sec. 4: CUAVE "is not a standard evaluation protocol"; odd/even used by few works. | Verdict last sentence; M11 note. |
| 10 | accept | Rule (a) would allow ahead by design; the review keeps standard because the component alone does not beat the prior best. | One sentence in M06 crediting the contribution under M02. |
| 11 | accept in part | 7,345 is the M06 component fill and 31 the M02 fill; 7,388 in slots is the scanned population. | Appendix wording "Component recorded for ... studies"; figures unchanged. |
| 12 | accept | Earlier fused systems train both streams. | M02 usual approach: "second input stream, in training and at test". |
| 13 | reject | The gate measures 6,987 characters with the table, under the 7,000 cap. | None needed beyond the trims above. |
