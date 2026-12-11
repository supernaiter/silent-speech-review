# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SIFLip Sec. 4.1.1 follows LipFormer's division; LipFormer Table II overlap test "Test 11 20418", divided "by following [11]" (CSSMCM); target Table 2 test 20,418. SIFLip 20.55 is the like-for-like prior. GRID 0.79 stays described without a matched claim, since the target does not name its GRID split. | Verdict standing sentence; M02 and M12 State of the art; table cells; verdict.json standing and short; M02 and M12 audits (slug keys); notes c24, c25 |
| 2 | accept | Ma et al. LRS2 = pre-training set 96,318 utterances (195 h) plus training set 45,839 (28 h); target Table 2 uses 45,839; Ma et al. decode with an external-text English language model (Sec. S5). | Verdict; standing basis; M11 cell; questions; notes t33, c27-c29 |
| 3 | accept in part | BPO-AVSR (arXiv 2412.19005, AAAI 2025) builds rejected transcripts by homophone substitution (Sec. 3.1); prior and cross-signal, so M02 changes from ahead to standard. The evaluator's reading of its Table 2 as a confusable-against-random control is not right: its rule-based row also uses a homophone dictionary (Sec. 5.3), so the review describes it as a comparison of two ways of building homophone negatives. SIFLip's frame-level vs the target's utterance-level contrast added. | M02 section, Verdict, slots M02, extra verdicts, M02 audit (cross-signal precedent, read entry), Appendix, refs (BPO-AVSR, DOI 10.1609/aaai.v39i24.34741) |
| 4 | accept | Prajwal Table 2: "+ Beam LM rescoring 29.8", "+ Test-time augmentation 28.9". | M12 section; note c26 |
| 5 | accept | 9.1 uses audio-feature auxiliary targets, excluded by the target's own rule; 10.7 is video-only. | M12 State of the art and table cell (now SIFLip 20.55; Ma 10.7 named with its language model) |
| 6 | accept | Ma et al. Table 3 lists "CTCH [9] - CMLR 61 - 22.0". | M12 section; standing prior_best; M12 audit slug key |
| 7 | accept | SyncVSR bins pairs by grapheme edit distance (Sec. 3); Kim et al. is the deciding prior. | M12 section; Verdict cites Kim et al. only |
| 8 | accept | NestLipGNN: "Published: 08 May 2026". | M02 section ("two months"); refs first_public; M02 audit |
| 9 | accept | Renderer appends the count; field strings now carry no count. | slots M02, M12 |
| 10 | accept | Published key kept; target_first_public_<slug> = 2026-03 added. | M12 audit |
| 11 | accept | Recast as plain facts. | extra.json verification_status |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
