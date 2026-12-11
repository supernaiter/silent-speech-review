# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 1 ticks word boundaries on both Bi-GRU rows (55.5 vs 55.7); Table 3 is cumulative after "+Word Boundary" (91.5 to 91.9 LRW, 55.4 to 55.7 LRW-1000). With boundaries the seven deltas are −0.27, +0.07, +0.05, +0.03, +0.2, +0.4, +0.3. | Verdict, M03 evidence, slots M03 note |
| 2 | accept | SyncVSR's ±0.1 is its LRW column without word boundaries ("93.2 ± 0.1 95.0 ± 0.0 58.2 ± 0.0"); the matched spread is TD3Net's 0.10/0.11 with boundaries, [concurrent]. Claim narrowed: with boundaries three of the four Sec. 4.2 comparisons fall inside or below the spread, and the +0.07 needs epochs retuned after the results; the conclusion rests on one Bi-GRU run and runs without boundaries. The M12 section is kept because the narrowed point still undoes "significantly" in Sec. 4.2. | Verdict, M03, M12 evidence, M12 audit (TD3Net read entry) |
| 3 | accept (option a) | SyncVSR (2024-06-18) is prior but trains with audio-token targets. The standing condition is now no audio in training: prior best 92.8% LRW [Ma 2022], 58.17% LRW-1000 [Li 2022]; today 92.8% LRW (unchanged in this condition), 60.72% LRW-1000 [InfoSyncNet, concurrent]. SyncVSR is stated separately as a different condition. | Verdict sentence 1-2, verdict.json standing, M06 audit lrw1000_hunt_<slug> |
| 4 | accept | The paper has no matched ResNet-18 run, so the comparison is missing. | verdict.json short |
| 5 | accept in part | Arakane and Saitoh (Algorithms 16(6):269, May 2023, doi:10.3390/a16060269) checked in the published article: Table 2 gives ViT + MS-TCN 79.9% and ViViT 72.4% on LRW. The evaluator's 83.8% is the ResNet-18 + ViT back-end row, not a ViT front end. Added as a prior decoder without a record; transformer front ends 2 of 63; windowed attention still 0. | M06 usual approach, Appendix, refs, M06 audit |
| 6 | accept | Burchi and Timofte pre-train the visual encoder on LRW and report sentence-level results; the same holds for arxiv-2407.06606 (front end initialised from LRW-trained weights). Both excluded: population 63 prior (54 with source text); 3D conv + ResNet 43 of 54; no video time masking 51 of 54; several masks per clip 0 of 54 (both multi-mask sources now outside the population); run spread 1 of 54. | M03, M06, M12 text, slots, Appendix, all three audits |
| 7 | accept in part | The target cites 3DCvT as ref. 46 (Sec. 2) and omits it from Table 4; this is added. The 57.5% value could not be checked against the 3DCvT article, so it is not stated. | Claims-outrun bullet 1 |
| 8 | accept | "with source text" removed from counts before the Appendix. | M06, M03, M12 usual-approach lines |
| 9 | accept | Labels relative to 2025-04-08 written under lrw1000_hunt_<slug> (published key unchanged): SyncVSR and Li 2022 prior; InfoSyncNet, TD3Net, SwinLip concurrent. | M06 audit |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
