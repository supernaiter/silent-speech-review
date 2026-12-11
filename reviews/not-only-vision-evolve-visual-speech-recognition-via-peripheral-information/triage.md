# Triage: Not Only Vision (evaluation 2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | UASR-LLM Table II gives 21.4% at 1,759 h / 433 h without side text ([concurrent]); the review cited it but set 21.5% as today's best for M07/M12. | M07 state-of-the-art line (prior best 21.5%, today 21.4%, gaps 0.53 / 0.63); M07 and M12 table cells; `short`; Verdict first sentence; linkedin.txt |
| 2 | accept | Supp. Sec. 9.1: shared-word accuracy gain "only contributes 0.7% to the total 1.9% error rate reduction"; Table 12 is the early Llama 2 setup. | M07 evidence paragraph rewritten ("Not all of the gain is word copying"), early setup named; notes s10 |
| 3 | accept | VALLR arXiv 2025-03 is prior; 18.7% on the LRS3 test from 30 labelled hours, no unlabelled video (VALLR Table 2). | M07 state-of-the-art line; `standing.basis` as unmatched prior |
| 4 | accept in part | Octavius, LLaVA-MoLE (arXiv 2401.16160) and SAML (arXiv 2406.19706) confirmed on arXiv. Added LLaVA-MoLE and SAML with HydraLoRA as origins; Verdict narrows the claim to "within lip reading"; router gain marked as shown once. The 152 undated studies were already in the Appendix and are now named as excluded; Octavius not added, to stay within the length limit. | M03 usual-approach paragraph; Verdict; Appendix M03 line; refs |
| 5 | accept | Supp. Table 12 does not give the denominator of the 8.1% overlap. | Rewritten as "content-word overlap is 8.1%" |
| 6 | accept | Table 2: 22.03% is design (e), 24.92% is design (b); (e) without side text gives 25.03%. | New bullet in "Where the claims outrun the evidence"; linkedin.txt |
| 7 | accept | Sec. 4.3 says [14, 15, 39] use "self-training on much more data"; Table 1 lists USR [15] at 1,759 / 433 h. | Added to the Table 1 bullet; notes t31 |
| 8 | reject | The gate counts 6,708 characters before triage (the table is excluded); after triage the body is 6,979 characters, 0 FAIL. Sentences were still shortened. | – |
