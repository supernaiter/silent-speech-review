# Triage: Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Khanday et al. 2026 Table 3 and Sec. 3.1: within-subject best 30.2% (EEGConformer). Adeika and Osuagwu 2026 (arXiv 2610.20954) Table 3: within-subject held-out block 0.3147, held-out subject 0.2063. Both are concurrent. | Verdict first sentence ("new best as reported", proviso on test-time statistics, three concurrent studies, within-subject 30.2% and 31.47%). standing.today and standing.basis. New reference adeika2026cross. M12 state of the art. Notes c1d and c3. |
| 2 | accept | Full text of Selcuk and Boulgouris 2025 read on IOP: graph Fourier features from time-varying correlation graphs feed a BiLSTM; attention sits "at the end of the last LSTM layer"; no adjacency enters attention logits. Included in the population as a prior: 4 prior studies, 0 with connectivity-biased attention. `ahead` (a) stands. | M06 usual approach, Verdict ("none of the 4"), Appendix prior designs, slots M06 (of 4), audit usual_approach and inclusion rule keys for this slug, notes s2 and s3. |
| 3 | accept | Ref. [27] of the target (ICASSP 2026, concurrent) shares the graph-biased attention idea; the increment is not isolated. | Verdict clause; the duplicate sentence in M06 removed. |
| 4 | accept in part | Boundary kept; justification added (held-out-subject scalp-EEG classification is the matched condition). | Appendix M06 inclusion rule; audit note. |
| 5 | accept | The 6 decoders without identity removal fall outside the stated rule. Denominator is now 7 of 10; the 6 are listed as excluded keyword matches. The standard verdict is unchanged. | Verdict, M03 usual approach, Appendix M03 rule and prior designs, slots M03, audit prior_time_tally and usual_approach for this slug, extra.json. |
| 6 | accept | Sec. 2.3.2 defines the mean prior from the training split, which holds no trial of the held-out subject; Table 1 and Sec. 3.3 show rho = 0.2 in use. The rewrite gives the readings (training-subject average, or transductive mean over test trials). The mean prior is now prioritised over the embedding. | M12 section, needs-next item, Verdict last sentence. |
| 7 | accept | Conditions added: five words, leave-one-subject-out, 15 subjects, BCI Competition 2020, 2025, same authors, prior best. | M12 state of the art line and slots cell. |
| 8 | accept | Crossref gives Cengiz Selcuk as first author. CAT-Net venue not added: the AAAI listing was not confirmed. | refs.json and bib. |
| 9 | accept | Process notes removed. | verification_status.open_items dropped; Appendix "Outside this collection" and "at its abstract" removed. |
| 10 | accept | Body trimmed to 6,915 characters; second outrun bullet folded into Questions. | `short` replaced with the suggested wording. |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
