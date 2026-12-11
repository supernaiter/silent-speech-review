# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | AV-HuBERT (arXiv 2201.02184, target ref. 1) App. E.1, Table E.1 (purity and NMI against forced-aligned phones; AV clusters NMI 44.2% against audio 39.7%) and App. E.3, Fig. E.1 (per layer). A cluster-score keyword search over all main texts (PNMI, purity, normalised mutual information) gave 26 hits, 2 in visual speech; AV-HuBERT added as a prior and the other hits excluded. | Audit (candidates, synonym search, population, read entries); notes p10-p12; refs; Verdict; M06; claims-outrun bullet; Appendix |
| 2 | accept | u-HuBERT App. B.3: "we report PNMI of layerwise clusters per modality". Layer-wise comparison is now 3 of 11; novelty restated as the trained viseme probe only (0 of 11); u-HuBERT is the closest prior in the standing. | Verdict; M06; verdict.json standing.prior_best and basis; slots M06; extra.json; linkedin.txt |
| 3 | accept | u-HuBERT Table 1 is cluster quality (PNMI), not purity; the conclusion drawn from it is an inference, so the calc marker was removed and the wording made inferential. | M12 State of the art; refs note; notes p7, p8 |
| 4 | accept | None of the four (Peymanfard 2023, Arman-AV, u-HuBERT, Zhang 2025) is in the target's reference list; one consistent set of four is named, plus AV-HuBERT, which it cites. | Verdict; M06; verdict short |
| 5 | accept | §V-B gains for ER and K hold under either reading; the missing audio-only probe undoes only the refinement mechanism (§VI). | Verdict; M12 |
| 6 | accept | Neither Wang et al. nor u-HuBERT reports viseme probe accuracy on a fine-tuned AVSR model. | slots M06 and M12 sota set to "–" |
| 7 | accept | Zhang et al. Figs. 5-6 show layers 0, 4, 8, 12. | M06 |
| 8 | accept | Full §I clause quoted. | Verdict |
| 9 | accept in part | LRS3 test identities are disjoint from trainval, so the speaker-exclusion half is dropped; the question about the early-stopping split is kept and asks about speaker overlap with probe training data. | Questions |
| 10 | accept | Process wording removed. | extra.json verification_status |
| 11 | accept | linkedin.txt rewritten to the corrected novelty and prior count, with the review link. | linkedin.txt |
