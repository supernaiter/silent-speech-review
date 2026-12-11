# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Target refs. 84-89 include Yu, Li and Deng 2011 (calibration of ASR confidence measures) and NLP/ASR calibration work; none is a brain-signal decoder, and none is in the collection. The ahead verdict stands as a first demonstration (rule c) in brain-signal speech and text decoding, not "by design in any signal". | Verdict sentence 2; M12 State of the art and verdict line; Appendix M12; verdict.json basis; refs (Yu 2011 added) |
| 2 | accept | Feghhi et al. 2025 (arXiv 2507.02800, Table 1): 5.68% with fine-tuned Llama 3.1 8B, N = 1; first public 2025-07 (prior). B2T '24 Sec. 5.2 reports 5.77%. | Verdict sentence 1; standing.today; refs (Feghhi 2025 added) |
| 3 | accept | Feghhi 2025 has a fine-tuned LLM stage (Table 1) and LLM rescoring in its 5-gram setup (Sec. 4.1); the count is 5 of 6. | Verdict; M07 section; slots M07 matched 5; M07 audit slug-suffixed keys; Appendix M07 |
| 4 | accept | The target analyses the n-gram first pass that feeds rescorers; the authors set LLM rescoring aside for its cost (Sec. 4.2). "Rescoring overrides" was unsupported. | M07 verdict changed to standard; sentence removed; point moved to "Where the claims outrun the evidence"; Sec. 4.2 credited |
| 5 | accept | AUPR 0.426 vs 0.469 and Fig. 6B degradation favour cross-entropy; authors call the PER gap "slightly lower" (Sec. 3.3); the 0.025/0.051 values are not labelled frame-level in the text. | Verdict sentence 3; M06 section ("frame" dropped; AUPR and Fig. 6B added) |
| 6 | accept | Eq. 14 sums |accuracy - confidence| over bins without weighting; Eq. 15 defines mean accuracy as a sum over bins; the bin count B is not given (Sec. 2.7). | New bullet in "Where the claims outrun the evidence"; question added |
| 7 | accept | Sec. 3.1 says "Fig. 3B for T12, Fig. 3C for T15"; the Fig. 3 caption assigns B to T15 and C to T12. | Question added |
| 8 | accept | "with source text" is a scope qualifier. | Verdict, M12 usual approach, verdict.json basis now say "examined" |
| 9 | accept in part | The gate measured 6,875 characters before triage; after the changes the body is 6,852 characters. | Trimmed throughout |
| 10 | accept | 5.01% is not a training-objective comparison on calibration. | M06 table cell "–"; State of the art line rewritten |
| 11 | reject | The review limits "first" to measuring calibration; it does not credit the paper with using confidence for gating, so no change is needed. | – |
| 12 | accept | LinkedIn text inconsistent with the body. | linkedin.txt rewritten |
| 13 | accept | Sec. 2.1 gives participants and recording days (19 and 45); the M12 audit state of the art was a keyword false positive. | en fields filled; M12 audit tally state of the art set to null with a note on the candidates |
