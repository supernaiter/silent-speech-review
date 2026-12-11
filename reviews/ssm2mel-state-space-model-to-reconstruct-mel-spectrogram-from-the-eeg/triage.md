# Triage: SSM2Mel review (evaluation of 2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | rejected | Windows are month-level across all reviews, and build_refs labels by month (2025-07 vs 2025-01 = 6 months gives [concurrent]). The published sibling review with the same target month uses "[concurrent] 2024-07 to 2025-07". DMF2Mel's v1 date (10 Jul 2025) is now stated in the Appendix and the ref note. Either label leaves it non-prior, so no verdict changes. | Appendix window; refs.json note; extra.json open_items |
| 2 | applied | ConvConcatNet Table 2 means match Table I to three decimals, but the target names no source. HappyQuokka v1 reports envelope only (0.1895 within, 0.0976 held-out), so 0.052 has no counterpart there. The seen-subject reading is now stated as an inference from the one-hot ID (Sec. II-B) and the DMF2Mel held-out-stories rerun. | Verdict; M12 section and heading; slots M12 choice; verdict.short; standing; Questions |
| 3 | applied | DMF2Mel held-out subjects are 15 subjects on training stimuli; the challenge test is 20 subjects on new stimuli. The "level with" comparison was removed, and the difference is now stated in the Appendix. | M12 section; standing.basis; Appendix M12 |
| 4 | applied | M12 is now counted on all 12 prior studies: 6 with an unseen-subject result, 4 with none found, 2 unclassified. The "mel or MFCC" restriction was dropped. The text now says that seen-subject testing was accepted (HappyQuokka) and that the deficit is the missing unseen-subject score. | Verdict; M12 section; slots M12; audit M12; extra.json |
| 5 | applied | Ran a source-text search (Mamba, selective state space, state-space model, S4, S6, SSM) over the collection's EEG/MEG papers: 264 matches. Among prior members, only FESDE (S4 layers) and Ciccarelli (state-space smoothing) match. The HappyQuokka and ConvConcatNet texts have 0 matches. Known-item recall is 4/4. Stored under slug-suffixed keys. | Audit M06; Appendix M06 |
| 6 | applied | The 0.063 is the mean of four 130-model fold ensembles, not one 520-model ensemble. | Verdict; standing.prior_best |
| 7 | applied | HFFN-ID calls it "running time" (Sec. 4.3, Table 2), not training time. | M06 section; slots M13 note; notes h1/h5 |
| 8 | applied | The 2/3 + 1/3 weighting is DMF2Mel's own Eq. 19, not the challenge's. | M12 state of the art; Appendix; audit metric |
| 9 | applied | The Verdict no longer compares all-Mamba with VLAAI. It now gives the Table IV internal comparison (0.051 / 0.057 / 0.069). | Verdict; M06 section |
| 10 | applied | Sea-Wave (Van Dyck et al., ICASSP 2023), cited by DMF2Mel, is included as prior: WaveNet backbone, held-out-subject result reported in DMF2Mel Table 1. Denominators are now 12. Verdicts are unchanged. | Audits; Appendix; slots M06/M12 |
| 11 | applied | DMF2Mel keeps ESM (w/o ESM 0.069, Table 2). It is now the M03 state of the art with both splits named. | M03 section; slots M03 sota |
| 12 | applied | "(no audit)" was removed. | Appendix M03 |

Counts: 11 applied, 1 rejected, 0 unverified.
