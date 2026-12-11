# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Ma et al. Suppl. S5: LM trained on "CMLR and news2016zh, with a total of 153 million characters"; SIFLip Sec. 4.1.3: MFA aligns audio with text, video and text used in training. | verdict.json / .verdict.json standing.basis and prior_best; Verdict sentence 1 ("CMLR as the only audio-visual training data"); claims-outrun bullet 1 |
| 2 | accept | Ma et al. Table 3: "Ours LRW+LRS2+LRS3+AVSpeech CMLR 1 520 8.1±0.05 8.0". | M06 State of the art line; standing.prior_best; 9.1% kept as the matched anchor |
| 3 | accept | VALLR-Pin v2 (29 Dec 2025) holds the 7.89% row, four weeks before MA-LipNet v1. | Verdict sentence 1; M06 State of the art ("LLM"); standing.today |
| 4 | accept | arXiv 2603.21808 is v1 23 Mar 2026, inside the [concurrent] window; year-only 2026 records had no month. | M06 audit periods recounted: 5 [concurrent], 4 [later], 11 date unresolved; Appendix updated |
| 5 | accept in part | LinProVSR Table 3: 0.99% GRID ([concurrent]); JEP-KD table: 14.26% with JEP-KD. CFLip not added: no source text in the collection and the body is near the length cap. | Claims-outrun bullet 1; LinProVSR added to references |
| 6 | accept | 3D-FPA Table II: best row 3D-FPA(F2) 0.14178 WER, 20% relative reduction from 0.17741. | M06 evidence paragraph, with the calculation marker |
| 7 | accept | Sec. 4.4: "Applying beam search further reduces the error rate", with a separate w/o-beam row. | Beam-search bullet |
| 8 | accept | doi:10.1109/OJSP.2024.3496819 resolves to IEEE document 10750407. | refs.json, .bib, .refs.json |
| 9 | accept | Same as findings 1-2. | linkedin.txt |

Counts: 8 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN (body 6,901 characters), verify_quotes 60 found / 0 missing, audit_tally passes.
