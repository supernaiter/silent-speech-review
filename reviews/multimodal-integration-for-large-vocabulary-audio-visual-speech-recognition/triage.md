# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Abdelaziz and Kolossa 2014, abstract: the 23.72% is against "the best baseline" (a reliability mapping); Table 1 average row: audio only 0.6339, MLP 0.9045, global fixed weights 0.9052; Sec. 5: MLP "approaches the results obtained using optimal fixed stream weights". | M06 evidence paragraph (both denominators, fixed-weight result); "close to" sentence removed; Verdict sentence 4; claims bullet 1; linkedin.txt. The target's ref. [9] (Abdelaziz 2015) is already among the 13 and is not cited separately. |
| 2 | applied | arXiv 2001.01656v1 is 6 Jan 2020, 204 days before the target's 28 Jul 2020; Table 1 LF-MMI TDNN A+V 5.93; Auto-AVSR Table 3 "TDNN [36] A+V ✗ 223 5.9"; 4-gram LM on LRS2 pre-train transcriptions (Sec. 4.1). | Day-exact window in audit and Appendix (93 prior, 8 concurrent, neural fusion 18); standing prior_best 5.93%; Verdict sentence 1; State of the art line; reference 2 relabelled prior. |
| 3 | applied | Target Sec. V-A/B: LRS2 training set only; Petridis 380 h (Auto-AVSR Table 3); Auto-AVSR 3,448 h; target audio-only 14.20% against 6.71% (Yu J. 2020). | Verdict sentence 1 and `short` name training data; audio-only clause added; "of 2020" replaced by "at publication". |
| 4 | applied | Sensors 2022 Table 7: RA 13.82 ***, ~All 13.75 ***, All 16.09 ns, None 16.00; significance against None. | Claims bullet 1 rewritten with all four values; "carry little on their own" removed. |
| 5 | applied | Table II clean column: CE 13.45, MSE 13.60, MMI 13.60, MM 14.46, AO 14.20. | Verdict sentence 1; M06 result paragraph; standing.paper. |
| 6 | applied in part | Abdelaziz 2014 ref. [5] is Garg et al. 2003 on frame-dependent reliability indicators; no source text, and the target does not cite it, so it is not added to the count. | "carries that design to large-vocabulary word recognition" replaced by "Applied to a DNN-HMM hybrid on LRS2"; Garg et al. named in the Appendix and audit as excluded from the count. |
| 7 | applied | Audit records 13.75% (Sensors 2022 Table 7, ambient noise only, same SNRs). | M06 State of the art line. |
| 8 | applied | Abstract sentence quoted in full; standing line now gives the years of each prior result. | Claims bullet 1; M06 State of the art line. |
