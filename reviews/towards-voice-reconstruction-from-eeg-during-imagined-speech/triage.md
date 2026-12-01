# Triage of the evaluation (16 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | proc_multicsp.m:142,160 keeps nComps*2 filters per class; numcsp = 4 gives 13 x 8 = 104, matching §Architectures | Claims bullet removed; notes k3 corrected |
| 2 | applied | train.py:272,328 scores CER against config labels with '|' (e.g. STOP|); recomputed: single trained-word outputs 60-180%, mean of 12 outputs 100% (inference) | Verdict, claims bullet 2, verdict.json, open_items; notes k10 |
| 3 | applied | Clayton 2020 chance levels are for classification only; the 13 priors are 11 intracranial and 2 scalp EEG (Clayton, Krishna 2019), neither with a reconstruction null | M12 audit null count 10 -> 9; M12 section, Verdict, Appendix, slots; notes p23. Verdict stays behind (3 read intracranial priors, null independent of sensor) |
| 4 | applied | M02 is signal-independent; neural populations need a null because input may carry no speech | Appendix preamble justification |
| 5 | applied | Xiong 2025 Abstract: 13 participants, four Chinese words, 91.23% listener accuracy | M06 State of the art, slots, refs, M06 audit read_fulltext; notes x1-x3 |
| 6 | applied | Kim 2025 §IV-A: phoneme accuracy for overt speech | M12 State of the art and M11/M12 table cells |
| 7 | applied | train.py computes both CTC loss and CER with model_STT; Table 2 w/o CTC RMSE 0.387 vs 0.175 | M02 paragraph reworded; notes k9 location |
| 8 | applied | EEG-Transformer §III-A 35.07%, 13 classes, 9 subjects; Lee 2022 pseudo-online | M12 baseline sentence; refs; notes e1, p22 |
| 9 | applied | vector_embedding.m:9 draws one 60/20/20 split, consistent with the text | Claims bullet 4 rewritten as no cross-validation |
| 10 | rejected | The 2026 M02 row measures a silent-voiced alignment loss, not an auxiliary unit loss, and its passage was not read for this review; the Gaddy ablation is the best evidence on the design. M03 [concurrent]/[later] works are given as unscreened counts in the Appendix | none |
| 11 | applied | reading made factual; open_items limited to items the paper does not give; Appendix "Read (cited passages)" | extra.json, Appendix |
| 12 | applied | 4.04 / 68.26 = 5.9% | M03 section |
| 13 | applied | arXiv 1908.05743 is the adversarial prior | M06 and M12 sections, refs |
| 14 | applied (partly) | silent reference is "" in config.json; question narrowed | Questions |
| 15 | no action | | |
| 16 | applied | source reads "with much lower CER than chance level" | Claims bullet 2 |
