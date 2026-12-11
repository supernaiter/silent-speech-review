# Triage of the independent evaluation

Counts: 9 accepted, 1 accepted in part, 0 rejected.

| # | Decision | Evidence checked | Where applied |
|---|---|---|---|
| 1 | accept | arXiv 2502.04834 v1 is 2025-02-07; the target's v1 is 2025-08-25, so the gap is 6 months 18 days, which is prior by the day. Table III has the 86.48% / 12.23 M FasterNet partial-TCN row. Sec. IV proposes removing pooling. | The Verdict and M06 call it prior; M06 names 86.48% at 12.23 M; the pooling bullet cites it as the authors' own suggestion. The ref note says prior and links our review page. The Appendix uses a day window, and its prior population is 80 (9, 70, 3 and 0 of 80 recounted). Audits, notes and verification_status are updated. The month-based [concurrent] tag that build_refs prints is explained in the Appendix. |
| 2 | accept | The first author's thesis (Univ. of Ioannina 2025, Ch. 3 = PRL 2024 paper) gives the following. Table 3.2: 88.4% at 13.8 M (N=4) and 87.4% at 7.4 M (N=8) on LRW, no word boundaries. Table 3.4: N=4 timed at 31.0 ms GPU and 1375 ms CPU. | Verdict sentence 2 and short now say it trails 88.4% at 13.8 M and leads only on compute (2.0 vs 10.64 GFLOPs). M06 says 0.3 points at matched size. M13's State of the art now has the 2024 timing. The thesis was added as a reference, along with notes h1-h4, standing.prior_best, the M13 audit state_of_the_art and the read entry. |
| 3 | accept | Table 2 compares six blocks, all inside the plain 4-stage TCN. | Verdict reworded to "tested only inside a plain TCN, never against a multi-scale or dense one". |
| 4 | accept | 85.3% is the original Martinez 2020 recipe. Ma 2022 gives pooled DC-TCN 90.4% without boundaries. Target Table 3 has unpooled R18 + Star-V at 90.0%. | The 2.4-point argument is gone. The pooling bullet now reads 90.0% vs 90.4%, which is 0.4 below (calc). |
| 5 | accept | §5.3 is scoped "in this comparison" and "some of the larger models". | The bullet now quotes both scoped phrases. |
| 6 | accept | SwinLip Table 7: "ResNet18 (Baseline) 9.2 (10.67)" is with DC-TCN. | M13 now says "10.67 for ResNet-18 with DC-TCN". |
| 7 | accept | LipGen Table I: 92.8% with generated data, word-boundary use not stated, comparison rows are with-boundary values. | A LipGen exclusion clause was added to standing.basis (JSON only). |
| 8 | accept | Crossref 10.32604/cmc.2026.078089 gives volume 0, issue 0, pages 1-10. | Volume and issue dropped; pages 1-10 kept. |
| 9 | accept in part | The 0.5 belongs to the topic table's earlier population. check_review warns when that table recall goes unstated, so it cannot be deleted. | The line is reworded to put this review's 1.0 first, with 0.5 labelled as the earlier general lip-reading population. |
| 10 | accept | Thesis Table 3.4 timing is prior. | The M13 cell is now "GPU and CPU runtimes of 2024 compact models" [thesis]. TD3Net stays in the prose as [concurrent]. |

Standing after triage: below the best at publication and today. The paper gets 88.1%, against 90.67% for SwinLip and 90.4% for Ma 2022 under the same conditions.

Gates: check_review 0 FAIL, 1 WARN (read budget, 13 read). verify_quotes 51 found, 0 missing. audit_tally ok for M06 and M13. Body is 6,895 characters.
