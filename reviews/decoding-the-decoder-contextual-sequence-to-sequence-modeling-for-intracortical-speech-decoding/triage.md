# Triage of the evaluation, 2026-12-11

| # | Decision | Evidence checked | Where applied |
|---|---|---|---|
| 1 | accept | Only in-house matched comparison (17.4 vs 14.8, Table 1) uses a GRU weaker than Li et al.'s 16.63 ± 0.19 (Table 6); 0 of 8 prior T12 decoders decode phonemes autoregressively (M06 audit). | Verdict; M06 verdict line rests on design; M06 table note; Makin et al. named as the same design on other signals. |
| 2 | accept | Li et al. mean ± SD table: "DCoND-L (Ours) 15.44± 0.46"; Table 1 gives 15.34. Margin 15.44 − 14.3 = 1.14, above 2 × 0.46 = 0.92. | Verdict; M06 state of the art; verdict.json standing (prior_best, basis), short, position; LinkedIn. |
| 3 | accept | Sec. 4: "even without MFCC supervision, indicating that the contextual decoding formulation itself is the primary driver of the gain". | Verdict now names the MFCC comparison and that the 14.8% model also uses NHS. |
| 4 | accept | MoDAl Sec. 4.2: "CTC pretraining followed by E2E LLM fine-tuning"; arXiv v1 22 Apr 2026. | M07 state of the art; refs first_public 2026-04; audit reasons. |
| 5 | accept | Li et al. is JNE 2025, BIT is ICLR 2026; the years used were first-public years. | Text and table cells now read "(arXiv 2024)", "(arXiv 2025)", "(arXiv 2026)". |
| 6 | accept | arxiv-2501.06326 Sec. 3: "The dataset provided by Willett et al . (2023) was employed"; Sec. 5: "teacher forcing impacted our pipeline, invalidating our results". Not among the audit candidates. | Added as excluded candidate to both audits (no valid decoding result; results withdrawn by the authors); named in the Appendix; reference added. Verdicts unchanged. |
| 7 | accept | Feghhi et al. Table 4 caption: "Ablation study results for the Time-Masked Causal Transformer"; 3-gram LM. Target is offline with LLM-assisted rescoring. | Verdict; M07 state of the art and text; M07 table cell; LinkedIn. |
| 8 | accept | Sec. 2.6 "Model selection was based on validation PER"; Sec. 2.1 describes only train and test. The body poses this as a question. | M12 cell and note; row limitations. |
| 9 | accept | Sec. 3.1 deltas 2.7/2.6 match +BART (14.5/26.0) against Linear DT (17.2/28.6), not the +MFCC+BART model (14.3/25.6); Table 4 "BART random init + No freezing 14.2 ± 0.2". | New bullet in "Where the claims outrun the evidence". |
| 10 | accept | BIT App. C Table 4 compares whole encoders; no included study isolates a day transform result. | M03 table cell "–"; M03 state-of-the-art line. |
| 11 | accept | Same as 2 and 7; link stays to the review page that will exist after publication. | linkedin.txt revised (1,236 characters). |

Count: 11 accepted, 0 accepted in part, 0 rejected.
