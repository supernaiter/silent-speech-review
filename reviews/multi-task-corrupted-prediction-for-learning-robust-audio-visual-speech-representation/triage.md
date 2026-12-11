# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Thesis arXiv:2512.14083 Table 6.1 follows the target's Table 1(a) protocol and reports CAV-MoHAVE 4.9% and MoHAVE decoder alone 5.0% N-WER (681M decoder); CAV2vec repeated at 5.1% with 152M. | Verdict sentence 1; M03 State of the art; Table 14 paragraph (+0.1 point with the larger decoder); M03 table cell; Appendix state of the art; verdict.json standing.today/basis and short; audit state_of_the_art (with sota read entry); extra.json; linkedin.txt. M03 stays ahead (judged against prior work). |
| 2 | accept | MoHAVE (2025-02, [concurrent]) Sec. 5.3 reports 4.5% N-WER (LARGE); its noise is added to the audio (Sec. 5.1). | standing.basis; M03 State of the art. |
| 3 | accept | Table 14: AV-HuBERT and AV-data2vec uptrained on the same corrupted data both 5.8% (O/MS). | Verdict sentence 1; standing.prior_best names both. |
| 4 | accept | Table 14 rows without corrupted pre-training equal the Table 1 N-WERs (AV-data2vec 6.2/6.5/6.0), so the question is answered by the paper. | Question replaced by one on predictors and loss weights of the Table 14 baselines. |
| 5 | accept | Table 10: baseline lower in 8 cells ((a) park, river, cafe, metro; (b) station; (c) park, metro, station); Table 1(c) speech 5 dB AV-HuBERT 2.1 vs 2.3. | Both claims-outrun bullets. |
| 6 | accept | arXiv submission history: v1 2025-01-23, v2 2025-04-30. First-public anchor (2024-10) unchanged. | Appendix dating; reference 1 note; extra.json fixed_version. |
| 7 | accept | arXiv v1 (2025-01-23) Table 1(a) rows checked: identical to v2 (CAV2vec 5.1 N-WER etc.). | verification_status now states the fact. |
| 8 | accept | Whole-collection search (lip or audio-visual texts, before 2024-04, corruption wording within a sentence of self-supervised/pre-training): 3 matches, all decided, 0 designs; visual-only lip-reading pre-training stated as outside the population. | Audit fulltext_pattern, recall_sample, recall_sample_summary; Appendix. |

Counts: 8 accepted, 0 in part, 0 rejected. Gates after changes: check_review 0 FAIL, 0 WARN (body 6,975 characters); verify_quotes 54 found, 0 missing; audit_tally passes.
