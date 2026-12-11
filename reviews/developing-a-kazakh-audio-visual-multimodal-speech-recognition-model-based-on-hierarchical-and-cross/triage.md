# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Zero-AVSR (arXiv 2503.06273, 2025-03) lists "Northwestern 56 Kazakh kaz 3.8" in its MARC table and reports no Kazakh score | Verdict s1-2, short, standing.basis, Appendix (Kazakh AVSR line), new reference |
| 2 | accept | CMFE (arXiv 2308.08488) Sec. II-C, Eq. 3: early-layer visual outputs "concatenated ... into a 512-dimension overall visual memory" for late fusion; DCIM-AVSR Sec. 1 fuses each visual layer. Recount: multi-level 7 of 235, memory 1 prior | M06 audit relabelled; M06 verdict changed from ahead to standard; Verdict, M06 section, table, Appendix, extra.json |
| 3 | accept | Table 4 AV-HuBERT row 49.1% WER; Sec. 2.5 gives no checkpoint or encoder | M03 section; M03 next experiment reworded to swap only the visual encoder |
| 4 | accept | [5] Sec. 5.2 "Multilingual pre-training surpasses English-only"; Multilingual RE 15.9 zh vs English-only 16.2 | Verdict ("outweighed"), M03 section, M03 audit note |
| 5 | accept in part | Population taken from a dated table ending 2025-04; not extended, boundary now stated | M03 body ("up to April 2025"), Verdict, Appendix |
| 6 | accept | Target CER 42.1 to 31.2 (25.9% relative) against MLCA-AVSR 27.3 to 24.1 (11.7%) | Claims bullet now CER on both sides, "about twice", worded as inference |
| 7 | accept | Sec. 4: "all comparative configurations were trained using the same data split and hyperparameters" | M06 result paragraph; verification_status |
| 8 | accept | Table 8 "31.2 +/−0.2" vs Table 4 31.2 ± 0.3 | Arithmetic bullet |
| 9 | accept | Target cited as its own state of the art | M12 sota cell set to "–" |
| 10 | accept | Sentence described the search, not the field, and was wrong after finding 2 | Sentence removed from M06 |
| 11 | accept | DOIs 10.1109/ICASSP49357.2023.10094585 and 10.1109/ICASSP.2019.8683898 resolve at doi.org | refs 5 and 7 updated (ICASSP venues), arXiv ids kept; Hu et al. stays prior by its 2018-10 arXiv date |
| 12 | accept | Causal "because" was an inference | Verdict now states the corpus is available only on request without causation |
| 13 | accept in part | Gate counted 6,870 before triage; after revisions body trimmed to 6,986 | Several sentences shortened |

Counts: 11 accepted, 2 accepted in part, 0 rejected. Standing unchanged (first of its kind), reworded to "first with a reported Kazakh result".
