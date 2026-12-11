# Triage: emg-based-silent-speech-recognition (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Raugas 2010 abstract: "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task", mouthed condition only (Sec. 2), 11 sensors, SVM. Shafiq 2024's 85.9% one-channel ablation is confirmed (text line 522) but was not added: the study records four channels and the body is at its length limit. | Verdict sentence 1, M06 evidence paragraph, standing (prior_best, basis), short ("2-13 times"), refs.json (raugas2010), M06 audit read_fulltext, Appendix |
| 2 | accept | Kang 2025 and Satterlee 2025 use an Intan RHD2216 chip; only Putra 2021 uses an Arduino Uno. | Verdict sentence 2 |
| 3 | accept | The publisher page gives Publish Date 2026-05-12 (retrieved 2026-12-11). First public is set to 2026-05; the review scripts apply the window at month resolution (prior = before 2025-11). | Appendix, audits (cutoff), population, refs target first_public, notes t30, verification_status |
| 4 | accept, with a consequence | At month resolution, Kurotaki (preprint 2025-11-07) falls inside the six-month window of 2026-05, so the whole study is [concurrent], not just the journal version. It was removed from the prior population (37 -> 36; several channels 33 -> 32; deep networks 9 -> 8; test trials from the training recordings 21 -> 20) and from the standing at publication. It is kept as the state of the art today. | Verdict, M05/M06/M12 sections, slots (n, matched), audits, extra.json, refs note, Appendix |
| 5 | accept | Crossref: IEEE Access 8 pp. 195046-195061 (doi:10.1109/access.2020.3033788); IEEE Sens. J. 19(15) 6452-6459 (doi:10.1109/jsen.2019.2908702); TNSRE 28(2) 453-460 (doi:10.1109/tnsre.2020.2965179); Trends Biotechnol. 38(3) 264-279 (doi:10.1016/j.tibtech.2019.09.001). | Claims outrun, item 3; notes t26-t29; verification_status |
| 6 | accept | Putra Sec. 3.2: "Every word spoken will be standardized". | M12 paragraph rewritten ("five spoken items ... cannot support"); notes p8 |
| 7 | accept | Table 1 per-class accuracies average 94.46%, against 94.2% overall (calc). | Verdict sentence 3; M12 Table 1 sentence |
| 8 | accept | Kang 2025 Table 6 trains a feature SVM (80.83%). | M06 usual approach, Appendix M06, audit note, extra.json |

Counts: 7 accepted (one with the knock-on relabelling of Kurotaki et al.), 1 accepted in part, 0 rejected. Gates after the fixes: check_review 0 FAIL / 0 WARN (body 6,979 characters); verify_quotes 56 found / 0 missing; audit_tally exits 0 on all three audits. The standing stays "below the best". The prior anchors are now Raugas 2010 at 95.13% and Tang 2025 at 96%, and today's anchor is the [concurrent] Kurotaki et al. at 97.2%.
