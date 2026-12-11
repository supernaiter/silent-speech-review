# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The full §VI sentence ends "to be effectively used by dysarthria patients in a professional environment". La Quatra et al., arXiv:2505.20163 (first public 2025-05-26), combines speech recognizers with LLM-based generative error correction for dysarthric speech (abstract). VALLR reconstructs words from phonemes, and Innocente et al. use vocabulary matching (Table 5). | Verdict; verdict.json position; M07 section; refs (laquatra2025ger); notes t38, p33; Appendix |
| 2 | accept in part | SIFLip Sec. 4.1.1 names WER as the metric, and its column header reads CER. Jeon et al.'s 1.011% WER on seen speakers is added as the comparator whose metric is clear. The finer claim about the column's baseline rows is not repeated. | Verdict; M12 section; M12 table cell; standing |
| 3 | accept | Jeon et al. was online on 2021-12-23. | M12 section (2021); refs note |
| 4 | accept | The VALLR text gives "a WER of 23.9%", while Table 5 gives 33.9. | M07 section (notes p31) |
| 5 | accept | MONA LISA: 7.3% on validation and 12.2% on test, from an ensemble of 10 against the best single model at 20.6%. | M07 section |
| 6 | accept | Conditions added to the cell: LipType on its own lighting-session data (seen speakers); VALLR on LRS3. | M07 table cell |
| 7 | accept | §VI says only that the model "can be pretrained and tested" on dysarthric patients. | Claims section; M04 note |
| 8 | accept | (6152+64)/6323 = 98.31%. | M12 section (calc) |
| 9 | accept | arxiv-2406.00901, Table V, reports GRID audio-visual WER with and without +CE spell correction (2024-06), so it is added. Three included works correct an audio recognizer's hypotheses. The count is now 10 of 10, and "to VALLR" is replaced. | M07 audit, slots, extra.json, Verdict, M07 section, Appendix |
| 10 | accept | Removed the gates field from verification_status. | extra.json, <slug>.json |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
