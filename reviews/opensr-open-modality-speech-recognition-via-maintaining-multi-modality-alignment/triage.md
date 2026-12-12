# Triage: OpenSR evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | RAVEn App. B Table 9: Large, 1,759 unlabelled + 223 labelled h, no LM, 23.2% LRS2 VSR; arXiv 2212.06246 first public 2022-12, inside the six-month window, so [concurrent]; standing stays "level with the best" against prior work | Verdict sentence 1; claims bullet 1; standing.basis and standing.today (USR 15.4% at the same budget, from USR 2.0 Table 8); Appendix standing line; new reference |
| 2 | accepted | Ma et al. Sec. 3.1: 641 h AVSpeech with machine-generated transcriptions; RAVEn Table 9 lists 818 labelled + 641 | claims bullet 1; standing.prior_best |
| 3 | accepted | u-HuBERT Table 12: Nfrz = 0 gives 39.90%; default freeze 30,000 updates; Table 2: 96.8% without pre-training modality dropout | M03 freezing paragraph ("5 to 9 points"); Verdict wording on 39.4% default schedule |
| 4 | accepted | AudioVSR 37.6% uses 433 h labelled LRS3 video; USR 2.0 uses 656 labelled h | M03 State of the art line rewritten; M03 table cell set to "–"; M12 cell gives hours and the matched USR 15.4% |
| 5 | accepted in part | Kim et al. 2302.08102 (Feb 2023, same group) is [concurrent] and now cited; "word-level" rejected: user-dependent padding is verified on sentence- (GRID) and word-level lip reading (Abstract) | M03 Cluster Prompt paragraph; Appendix; new reference; "with source text" removed from the body |
| 6 | accepted | 25.5% is Ma et al. 2022 | verdict short |
| 7 | accepted | 211 prior studies with source text plus u-HuBERT and Zhang et al. 2019 checked at the method level = 213; 123 without source text unclassified | M03 body uses 213 throughout; slots M03 212 of 213; audits' slug-keyed usual approach; Appendix |
| 8 | accepted | Sec. 4.6 names the LRS2 domain but no hours | claims bullet 3; question 1 |

Counts: 7 accepted, 1 accepted in part, 0 rejected.
