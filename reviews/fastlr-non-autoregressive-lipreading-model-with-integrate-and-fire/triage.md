# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The authors credit integrate-and-fire to Dong and Xu (Sec. 1) and cite length-predicting NAT (Sec. 1). Earlier parallel CTC lip readers (FC-15 64.8%, TM-CTC 65.0%) beat FastLR's 73.2% without rescoring. A transferred component needs a lead by result or a first demonstration, and neither holds. | M06 changed from ahead to standard in the Verdict, the M06 section, slots.json, extra.json, short and linkedin.txt. "New to lip reading" kept with the Appendix count. |
| 2 | accepted | arXiv 2605.28456 Sec. 4.2 names USR 2.0 Huge and Dream-7B; 223 h is LRS2 fine-tuning. | M06 state-of-the-art cell; notes s6, s7 |
| 3 | accepted | Only 50.4 is arithmetic. The attribution now rests on 24.7% (Yeo) vs 61.7% (Table 4). | M06 State of the art line |
| 4 | accepted | No source compares the cost of LM beam search with NPD. | M07: "cheaper" changed to "obvious" |
| 5 | accepted | Eq. 2 is the length-bias scaling; the authors call rescoring common practice (Sec. 3.4). | M07 verdict paragraph; note t38 |
| 6 | accepted | arXiv 1611.05358 Sec. 5.4: WAS is fine-tuned on GRID after BBC training. | M06 GRID sentence; note p13 |
| 7 | accepted | 1806.06053 timing is per batch of 100; the explicit statement is in 1809.02108. | Claims bullet on latency now cites the TPAMI paper |
| 8 | accepted | Yeo et al. rerank by confidence, length and iteration scores, with no AR teacher. | linkedin.txt |

Counts: 8 accepted, 0 in part, 0 rejected. Standing unchanged: below the best (67.2% vs 48.3% prior; 12.6% today).
