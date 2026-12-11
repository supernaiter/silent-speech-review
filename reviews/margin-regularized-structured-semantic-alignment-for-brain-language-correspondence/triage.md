# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | d'Ascoli Introduction: "up to 37% top-10 accuracy with a retrieval set of 250 words" (balanced, Methods, Accuracy); HDND Table A1 BrainAI Armeni 38.07, Table 2 token-micro 32.10. The paper's own rerun is not a prior result. Its scorer and split are unstated, so its numbers cannot be placed on the published scale. | Verdict sentences 1 and 3; standing set to "no shared measure", prior_best changed to d'Ascoli 37% (HDND rerun 38.07%); new "Comparability" bullet; question on the Armeni baseline |
| 2 | accept | HDND Table 2 token-micro: Schoff-R BrainAI 18.90, Armeni 32.10, both below balanced (24.67, 38.07). The stated direction of the balancing effect was wrong. The weak-baseline conclusion holds under either scorer. | M02 section sentence replaced; Verdict sentence 3; short; open_items; linkedin.txt; notes h7, h8, h10 |
| 3 | accept | HDND Sec. 4.3: "condition-level uncertainty is summarized across participants rather than across random initializations". This is not a paired spread. | Verdict, the claims bullet and standing.basis now say only that the lead is untested against run-to-run variation; notes h9 |
| 4 | accept in part | Feng et al. 2023 and Wang et al. 2024 meet the inclusion rule but have no source text in the collection, so their loss form is not checked. Both are counted in a population of 10 (8 with source text); the absence claim is bounded to the 8. | Verdict sentence 2, M02 Usual approach, Appendix, audit prior_time_tally_<slug>, extra.json |
| 5 | accept | The scorers differ and the result is concurrent. | slots M02 sota set to "–" |
| 6 | accept | The rendered cell doubled the count. | slots M02 field "Softmax contrastive" |
| 7 | accept | The metrics are reported; the split and runs are not. | slots M12 choice |
| 8 | accept | Sec. 3.1 says only "3-second word-level epochs". | Sentence-level bullet reworded as an inference with <!--calc--> |
| 9 | accept | Sec. 3.2 does not concede anything; the abstract is unrestricted. | Claims bullet reworded |
| 10 | accept | Process note in JSON. | extra.json verification_status.reading removed |
| 11 | accept | Follows from findings 1, 2 and 4. | linkedin.txt rewritten (1,293 characters) |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
