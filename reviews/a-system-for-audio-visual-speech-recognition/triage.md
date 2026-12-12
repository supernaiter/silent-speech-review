# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Fig. 7 bar lengths: DCT GP is shorter than the Bezier-parameter bar; DCT IP and DCT LiC are longer. | Verdict sentence 3 rewritten (intensity profile above shape, gradient profile below); slots M06 note; verdict position |
| 2 | accepted | Luettin 1996 Table 1: single model intensity 82.29 against shape 83.33, double model 89.58 against 81.25; Vogt 1997 Sec. 4.3 arms include or skip the profile alongside contour data; Matthews 1998 AAM is combined shape and grey level; Movellan 1999 Sec. 5 reuses the Luettin intensity features. | Usual approach rewritten (combined arm ahead in 5 of 5, appearance alone against shape alone once and split, Movellan reuse); contour-guided count 5 changed to 4 plus one reuse in the Verdict, Appendix and audit; "3 of 5" removed |
| 3 | accepted in part | The default front end is stated as mouth-box pixel transforms, backed by the paper's own Sec. 1 and Potamianos and Neti 2003; no design count is given because only keyword mention counts exist for that design. | Usual approach first sentence; slots M06 field |
| 4 | accepted | JHU 2000 report Table 3.2: DCT 58.14 against AAM 64.00 % WER (noise features 61.37); Lan 2009 Fig. 6a: appearance 0.62 against 2D DCT 0.40. | New sentence in the M06 section; reference added; audit dct_vs_contour_guided |
| 5 | accepted in part | Matthews 1998 Table 2: AAM 41.9 and MSA 44.6 % correct on AVLetters (ten talkers, third utterance tested). Added as a labelled, not like-for-like context clause; standing stays "no shared measure". The chance-level comparison was not added, to keep the clause short. | Verdict sentence 1; verdict.json standing basis |
| 6 | accepted | Daou et al. 2024, Sec. 5 / Table 7: landmarks 65.45, visual 83.45, fused 85.85 % on LRW-AR (100 words, 36 speakers). | State of the art line; reference added; audit state_of_the_art under the slug key |
| 7 | accepted | Sec. 3.2.2 prints the best visual-only value of 41%. | Third bullet of the claims section |
| 8 | accepted | The paper header and the DOI record give R.-R. Grigat. | refs.json, bib |
| 9 | accepted | The wording described the search, not the field. | Verdict sentence 1: "no later study reports results on that corpus" |
| 10 | accepted in part | The body is kept under 7,000 characters by shortening table notes, merging the repeated-words bullet into the M03 next step, and dropping one question; the evaluator's figure of 6,995 differs from the gate's earlier 6,625. | Whole body (now 6,831) |

Counts: 7 accepted, 3 accepted in part, 0 rejected.
