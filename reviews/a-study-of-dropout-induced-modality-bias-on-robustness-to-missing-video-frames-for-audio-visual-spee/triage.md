# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 3 is one corpus (MISP2022, oracle segmentation) with one run per row and baselines of unstated initialisation (Sec. 7.3). AV3 already beats them on complete input (Table 1). The two-corpus system lead is not M03 evidence. AV2vec has the design. | M03 set to standard in the Verdict, the M03 section, slots.json, extra.json, the row and the table |
| 2 | accept | Table 1 is MISP2022 with the 17% of naturally missing segments removed (Sec. 6). There is no MISP2021 score for AV0. | Verdict sentence reworded as an inference (calc marker); short says "likely carried"; LinkedIn updated |
| 3 | accept | The body compares against the concurrent MLCA-AVSR at 29.13%. The paper reports no run spread. | standing.basis |
| 4 | accept | "(rule b)" is a process label. | Removed with the rewritten verdict sentence |
| 5 | accept in part | The reference labeller dates at month resolution, so ids from September 2024 are [concurrent] in References. The day-based window in the audit conflicted with that. The audit window is now stated as month resolution (prior before 2023-09, concurrent 2023-09 to 2024-09). Prior counts are unchanged; no September 2024 study has the design. | Audit window_<slug>, extra.json cutoff, Appendix wording |
| 6 | accept | The CVPR record lists seven authors without Jiefeng Ma. | Header line and ref 1 now use the CVPR authors; the arXiv v1 addition is noted |
| 7 | accept in part | With M03 no longer ahead, there is no deciding-prior claim against the AV-HuBERT recipe. AV-HuBERT's modality dropout stays cited from its Sec. 3. | Deciding-prior sentence removed |
| 8 | accept | Process notes in open_items. | Removed; only the paper gap is kept |
| 9 | accept | ICME 2023 Sec. III-B3: "our proposed ROVER system also gives a good CER of 25.96%." | Verdict sentence 1, standing.prior_best, notes p13, LinkedIn |
