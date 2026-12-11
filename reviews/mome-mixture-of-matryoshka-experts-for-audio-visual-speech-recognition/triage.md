# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | (4,2) is a compressed pair (target Sec. 4.1, Table 5: 560 tokens for a 23-s input, about 24 tokens/s); MMS-LLaMA uses "only 3.5 tokens per second" (its Abstract) and a 3B LLM for its 433-h 0.9% row (its Table 1). | Verdict sentence 1; M03 State of the art (single-rate prior ahead on tokens, calc-marked); M03 table cell; verdict.json basis and short; linkedin.txt |
| 2 | accept | The end-to-end regex matches architecture wording and related work; it is not a training-design count. | M03 usual approach reworded to LoRA on a frozen LLM; slots M03 matched/n null, field changed; Appendix labels 252 as wording, not a design count; audit usual_approach design text |
| 3 | accept | Target Sec. 2.1 cites expert mixtures for parameter-efficient fine-tuning of frozen backbones [13, 54, 55, 56]; [55] is by its first author. | M03 usual approach: novelty bounded to AVSR use and one router across token rates; ahead rests on matched result (rule b); audit target_reference_check |
| 4 | accept | At LRS2 (16,5) MSS has 9.0%, worse than MS 8.9%; MS is weakest in three of four cells; Table 2 also has Llama-AVSR. | Claims bullet on noise |
| 5 | accept | Llama-AVSR's 25.3% uses Llama 3.1-8B and a LoRA-tuned encoder (its Table II, "LLM + enc"); Fig. 3's LLM is unstated. | Claims bullet on VSR reworded; notes p21, p22 |
| 6 | accept | Table 1 uses Llama 3.2-1B and 3.2-3B, Table 6 Llama 3.1-8B. | Verdict and M03 verdict line: three LLM sizes |
| 7 | accept | LRS3 (16,2): MSS 3.2% is the best Llama-MTSK value (Table 1). | Claims bullet on FFN |
| 8 | accept | Fixed-rate Llama-AVSR is also beaten; for external systems the paper claims only "competitive WER results" (Sec. 4.2). | Verdict sentence 4 |
| 9 | accept | "appended" and "published rule" are process wording. | Appendix M06 entry |
| 10 | accept | LinkedIn inherited finding 1 and asserted provenance of the Table 8 WER column. | linkedin.txt |

Accepted 10, in part 0, rejected 0.
