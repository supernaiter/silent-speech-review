# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Maier-Hein et al. 2005 (doi-10.1109-asru.2005.1566521) Table 1: best three channels 95.5%, best single 81.2%, seven channels 97.3% (Abstract), 10 non-audible digits, 3 speakers, within session, thirty exemplars per word (Sec. 4); a member of the dated population. | Verdict sentence 1; verdict.json standing and short; M05 evidence; M12 usual approach; refs; notes m1-m4; audits |
| 2 | accept | Same task family, metric, per-user training and within-session testing; the class-count difference favours the target. | Verdict sentence 1 ("the paper's easier task does not explain the gap"); standing.basis |
| 3 | accept | Kurotaki et al. arXiv 2608.27048 Abstract: 97.2 ± 1.3% across three subjects, 30-word vocabulary. | Verdict; M05 State of the art; slots M05 sota; M05 audit suffixed state of the art |
| 4 | accept | Target Results: channel ranking attributed to "individual differences ... of the tester", then ABD and ZYG selected as control sources. | M12 section rewritten around the channel selection; patient claim moved to claims-outrun; M12 State of the art set to "–" |
| 5 | accept | Paper writes "the tester" throughout, once "testers"; no count. | "single described tester"; M12 usual approach; Question 1 |
| 6 | accept | Conclusion: "In the future ... great potential"; Introduction: "from a patient who has lost his/her voice". | Verdict last sentence; claims-outrun bullet crediting the Conclusion |
| 7 | accept in part | Abstract wording kept within the MEMS 2019 abstract; "abstract checked" removed from the Appendix; no claim beyond the abstract. | Appendix; Verdict says "2019 conference paper" |
| 8 | unverified | Kim et al. 2011 and Yeo et al. 2013 are not in the collection and could not be opened; the count stays bounded to the population ("in the population"). Would strengthen, not change, the standard verdict. | Verdict wording "in the population"; extra.json open_items |
| 9 | accept | The paper does not state whether Figs. 7a and 8a were scored online. | Verdict sentence removed; claims-outrun bullet; slots M08 note |
| 10 | accept in part | Process phrases removed; the 11-of-12 line dropped; recall now this review's own run (0.5, 2 of 4 deciding priors in the collection). The topic's original seed-run value 0.75 is kept, labelled as such, because the gate checks that the topic's stored recall is stated. | Appendix; M12 audit known_item_recall_<slug> |
| 11 | accept | M08 has no section; changed list now M05 only; position copied from the final Verdict. | extra.json, plan.json, verdict.json |

Accepted 8 (1, 2, 3, 4, 5, 6, 9, 11), accepted in part 2 (7, 10), unverified 1 (8), rejected 0.
