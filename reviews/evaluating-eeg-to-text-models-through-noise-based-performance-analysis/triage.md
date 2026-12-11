# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Introduction: "we extend this noise baseline methodology to systematically evaluate mainstream EEG-to-text models", crediting Yang et al. (MEG); arXiv v1 has the same attribution. The overreach is calling the method novel while not citing the earlier no-brain-signal controls. | Verdict sentence 4; M12 paragraph ("as the authors state (Introduction)"); claims bullet "Priority"; notes t35 |
| 2 | accept in part | Tang et al. (bioRxiv 2022-09, prior; journal version pmc-11304553-fmri-semrec, Methods): the null model "randomly assigns a likelihood to each continuation", with no brain data. This is a language-model-only null, not a noise input, so it is counted under a broader design: no-brain-signal control, 2 of 36 (Makin, Tang). The ahead pairing count stays at 0, because Tang has no teacher-forced arm. | Usual approach line; Appendix counts; M12 verdict paragraph; M07 next-step item; audit prior_time_tally, read_fulltext, ahead_rule; reference added; notes xt1 |
| 3 | accept | The wording is narrowed to text decoders. Hollenstein et al. 2021 is classification, which is outside the multi-word population, so it is not counted. | Verdict sentence 1 |
| 4 | accept | arXiv 2603.03312 Table 3 has one pooled row, PRIORMODEL(W/O TF), with 2.04% on both real EEG and noise. | Verdict sentence 3 |
| 5 | accept | BART on the second task set: 41.2/11.6 = 3.6, which does reach threefold. | Verdict sentence 4 |
| 6 | accept | Methods: "SR v1.0 + NR v1.0 + TSR v1.0 and SR v1.0 + NR v1.0 + NR v2.0". | Claims bullet "Split" |
| 7 | accept | Wording clarified. | Appendix ("merged as versions 36") |
| 8 | accept | Content recall differs from BLEU-1 as a measure, and the input and split also differ. | Verdict sentence 1; verdict.json standing.today and basis |
