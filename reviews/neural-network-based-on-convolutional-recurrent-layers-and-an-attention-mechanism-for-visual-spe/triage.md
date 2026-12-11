# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Petridis Sec. 5.1: 3 train / 1 validation / 1 test speaker; Cox Sec. 3: one speaker held out per fold, best classifier settings, no validation speaker; Hu et al. 2016 (CVF PDF) Sec. 4.1 "letters spoken by four people are for training and the rest one is for testing", Sec. 4.3 initialisation from MDAE; Petridis Table 4 lists earlier methods only in the Max column. | Verdict sentence 2; M06 evidence paragraph (Petridis alone on the identical split; Cox and Hu with four training speakers, Hu's audio-visual initialisation; Frisky as listed; maximum column); verdict.json and slug.verdict.json standing.basis; Appendix label "1 of 12 on the identical split, 3 under looser protocols"; audit design labels and design_counts. M06 stays behind. |
| 2 | accept | Cox Sec. 3 gives 0.21 for the best settings; Table 2 held-out column averages 0.083; 8.0 appears in neither. | Verdict sentence 3 rewritten to give both figures; verdict.json position updated; short unchanged. |
| 3 | accept | Hu et al. 2016 read from the CVF open-access PDF (Sec. 4.1, 4.3, Table 2); Frisky 2015 remains second-hand. | Notes h1-h3; audit read_fulltext; Appendix "Read" list; Frisky labelled "as listed by Petridis et al."; verification_status. |
| 4 | accept | Hu et al. 2016 Table 2 lists "AAM [2]" at 15.2 on AVLetters2; their [2] is Bear, Cox and Harvey 2015, which trains on one speaker and reports correctness. | Appendix sentence on Bear et al. 2015; audit candidate label. |
| 5 | accept | A scan with the spaced spelling adds six records (arXiv 1611.01599, ACCESS 2020.3036865, ACCESS 2021.3107946, AAAI 33019211, ai6090222, ISPRS 2021-85) and one version (ijai-2024-turkish, merged with w4400733400-turkish24); all name the corpus only in surveys, overviews or related work. | Audit fulltext_pattern, candidates (34 in the collection, 24 excluded), counts; Appendix pattern and totals. Included counts unchanged. |
| 6 | accept | Chung et al. use encoder-decoder attention for character decoding; the target uses intra-attention pooling for one label (Eqs. 6-10, its ref. [5]). | Verdict sentence 2; M06 Usual approach. |

Counts: 6 accepted, 0 accepted in part, 0 rejected.
