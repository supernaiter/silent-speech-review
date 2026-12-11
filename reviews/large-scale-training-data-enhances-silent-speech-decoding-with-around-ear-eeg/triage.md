# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Abstracts of EarCommand (WER 10.02% on 32 word commands), ReHEarSSE (89.3% on 100 unseen words) and EarSSR (93% word recognition) checked. EarCommand is cited in HPSpeech and EarSSR in Dash. Unvoiced (SenSys 2024) has phrase-level recognition. | M05 population raised to 10 priors; usual approach restated as unimpaired users only (10 of 10), with bioelectric sensing in 2 of 10; ReHEarSSE added to the state of the art; standing basis rewritten; audit, refs and table updated |
| 2 | accept | Inoue 2025: "eight healthy participants and a patient", 95.3% and 54.5%. | First Verdict sentence now gives both figures, labelled as a different-sensor reference; standing prior_best updated |
| 3 | accept | Sec. 3.1.2 reports p < 0.05 for the patient (43.0 to 47.3); Sec. 3.5 reports 58.5 to 63.5 at p < 0.01 with N = 9. | Verdict sentence on heterogeneous data and `short` rewritten |
| 4 | accept | Fig. 3 uses paired tests; the 1.0-point Cross-Device step is untested. | CI comparison dropped; bullet renamed "Healthy heterogeneity step" |
| 5 | accept | Online test across three days (Sec. 3.6.1); 17 day-separated test subsets (Sec. 3.1.2). | M05 section names the repetition and states that the array is off the shelf |
| 6 | accept in part | Values match the abstracts; the MuteIt protocol is not given there. | Abstract-only priors moved from papers_read_fulltext to priors_from_abstracts in extra.json; verification_status lists them; protocol not added |
| 7 | accept | Sato 2024 scores against the 512 samples in its test set. | M03 state of the art reads "48% top-1 among 512 test samples, zero-shot"; M03 table cell marked as a different sensor |
| 8 | accept | AESSI Table 4 gives InoueNet 30.87%. | Verdict sentence 2 and standing.today |
| 9 | accept | The 70.1% came from a different sensor and more runs. | Contrast removed; sentence now says no compact per-user baseline is reported, "which suggests" |
| 10 | accept in part | Sec. 4.1 scaling claim. | Credited and judged in M03 (within-cEEGrid steps support it; the healthy heterogeneity step is a trend). Not quoted verbatim, because the gate blocks first-claim wording without an Appendix reference |
| 11 | accept | Table 1: cEEGrid-Extended = Core (including 136 patient runs) + 247 SS + 381 VS. | M03 section |
| 12 | accept | The PDF header reads UbiComp Companion '25 (doi 10.1145/3714394.3754429). | Reference venue, DOI and first-public date 2025-10 |

Totals: 10 accepted, 2 accepted in part, 0 rejected.
Gates: check_review 0 FAIL, 1 WARN (read budget: 11 papers); verify_quotes 76 found, 0 missing; audit_tally OK on both audits.
