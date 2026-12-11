# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv API: USR 2411.02256v1 published 2024-11-04, more than six months before the preprint (2025-05-08); target Table 2 lists USR at 1,759 h, 22.3% without and 21.5% with LM. | Window set by day; USR relabelled prior in text, references and audits; standing changed to "level with the best" (21.6% vs USR 22.3%, 0.7 points with more hours and labels); prior_best USR 22.3%; clear leads stated at 438 h (31.1% vs 34.3% and 33.3%). |
| 2 | accepted | USR sums per-modality losses (USR Sec. 5; target Table 2 marks it multi-task). | Prior one-model designs 5 of 442 (summed losses 1); usual approach 437 of 442; "None sums per-task losses" removed; M03 text and slots updated; ahead rests on 438 and 661 h. |
| 3 | accepted | Full Sec. 2.3 sentence checked in the target text; the abstract sentence is the one Makino et al. and Fast Conformer contradict. | Claims bullet now targets the abstract sentence, quotes the Sec. 2.3 concession in full and tests "surpasses all prior approaches" against USR. |
| 4 | accepted | UASR-LLM Sec. 1 and LRS3 table: 20.9% with 1,759 labelled hours. | State of the art, Verdict, standing "today", audits and slots use 20.9% (0.7 points ahead of MultiAVSR's 21.6%). |
| 5 | accepted | Llama-AVSR VSR rows use an AV-HuBERT video encoder (its Table, "Llama-AVSR A V-HuBERT V 48 1756 24.0"). | Appendix and M12 audit: excluded as an LLM decoder. |
| 6 | accepted | Target Table 2: USR 46.4 (LM) / 46.8, dagger = measured by the authors. | WildVSR comparison now against USR's 46.4%, measured by the authors. |
| 7 | accepted | arXiv API: Omni-AVSR 2511.07253v1 published 2025-11-10, after the window end. | Moved to [later]; concurrent one-model designs 2, later 2; 2511.22443 (2025-11-27) also later; Whispering wearables (ICMI, 4 Nov 2024) moved to prior. |
| 8 | accepted | Target Sec. 2.2 cites Makino et al. as supervised learning on over 90 thousand proprietary hours. | Claims bullet: "cites Makino et al. as a large-data supervised system (Sec. 2.2, Table 2) without noting this". |
| 9 | accepted | M12 cell cited a result outside the 3,000-hour class. | M12 State of the art cell set to "–". |
| 10 | accepted | SyncVSR Table 3 caption gives a seed deviation for its own runs; the target reports no repeated runs. | Spread sentence rewritten: SyncVSR's deviation stated as its own, target has no repeated runs; 438 and 661 h gaps over four times that deviation, 0.7-point USR gap not. |

Counts: 10 findings, 10 accepted, 0 in part, 0 rejected.
