# Triage: A Diffusion Network Approach to Visual Speech Recognition (evaluation 2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | applied | Makkook 2007 Table 5.7 lists Movellan 1995 as "Delta features/HMMs [ 53] 89.93%"; the evaluator's check of Gray et al. 1997 (HMM, Fig. 1 caption) and of its description of Bregler and Konig 1994 as a TDNN accepted. Relabelled: HMM 13, non-recurrent 6, not stated 4; absence now "0 of the 21 with a known decoder". Movellan 1995 also counted as leave-one-speaker-out (5 of 7) via its listing with the same experiment. | Verdict; M06 usual approach; Appendix; slots M06 (matched 13) and M12 (matched 5); both audits (slug keys); notes m5 |
| 2 (major) | applied | Luettin Table 1, Double row (inner and outer contour, Model 2 = 10 shape and 20 profile modes, Sec. 6) gives 81.25% for shape, matching the target's inner and outer contour; shape-only lead is four utterances against 81.25%, three against the quoted 82.3%. Scale-feature mismatch noted (target footnote 2). | Verdict; M12 text; slots M12 note; Questions; notes t24, t25, l8 |
| 3 | applied | The M06 reason was results-based. Now: transferred design (authors' refs 10-11), continuous-state stochastic linear system already an acoustic recogniser (Digalakis et al. 1993, DOI checked), shown on one corpus. | Verdict; M06 text; slots note; refs (digalakis1993ml); M06 audit note |
| 4 | applied | 9 vs 8 errors in 96 = 11.1% relative. | M06 text |
| 5 | applied | Vanegas Figs. 3-4: 94.8% is the best of block sizes and training iterations on the same folds; gap three utterances. | Verdict; M06 state of the art; M12 text; standing prior_best and basis; audit SOTA metric; notes v6 |
| 6 | applied | M12 cell now names the protocol state, not an accuracy. | slots M12 sota |
| 7 | applied | "by pattern match" replaced by "keyword matches". | Appendix |
| 8 | applied | Makkook ref [56] is Movellan, Mineiro and Williams, NIPS 13. | Verdict; Appendix; notes m6 |
| 9 | applied | Body trimmed to 6,816 characters (claims-outrun item on the thesis attribution folded into Questions; a question and clauses cut). | whole body |

Accepted 9, in part 0, rejected 0.
