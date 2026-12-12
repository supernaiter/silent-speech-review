# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv 2203.14593 abstract: "spectral feature driven f-LHUC transforms"; the target cites it as ref. 13. Feature-driven LHUC is earlier in audio ASR. | Verdict, M03 usual approach and verdict line (ahead recast as first demonstration for lip reading, rule c), Appendix, slots M03 note, refs (geng2022onthefly), notes g1, t26, linkedin |
| 2 | accepted | Table 1: full 87.91, partial 87.74/87.75, neither 87.73; the drops from the full model are 0.16-0.17 points. No run spread is cited, so the gap is "not shown to exceed run-to-run variation". | Claims bullet, Verdict (0.08 to 0.18 points), slots M12 now standard, linkedin |
| 3 | accepted | [5] is Kim, Kim and Ro (KAIST), arXiv 2022-08-09, 14 months before the target. | refs.json note |
| 4 | accepted | Prompt paper Table 4: Pad + Cat 155.75K per LRW-ID speaker; the 89.99% row is P+C. | M03 evidence paragraph; notes k7 |
| 5 | accepted | Table 4: 87.91 against 87.54 unadapted, so 0.37 of the 0.46-point lead predates adaptation. | Verdict sentence 1, standing.basis, short, linkedin |
| 6 | accepted | Kandala et al. Sec. 4: "around 25 minutes of new speaker data is required". Matched comparison: 6.99% against 7.3%; zero-data entries 7.8% and 9.1%. | Claims bullet 1; notes p4 |
| 7 | accepted in part | [10] is EMG, outside the population. It is removed from the Appendix read-prior list and kept in the body only as a cross-signal illustration. | Appendix |
| 8 | accepted | Prompt paper Table 9: speaker code 89.08% at 5 minutes, codes learned per speaker. | M03 usual approach; notes k6 |
| 9 | accepted | Duplicate count removed from the M03 field. M12 and M13 are set to standard, because no conclusion is shown undone and the cost follows from full fine-tuning. | slots.json |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
