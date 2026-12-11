# Triage: brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Hmamouche et al., arXiv 2409.19710v1 (2024-09), Sec. 4.3.1: Schaefer 200-ROI time series via NiftiLabelsMasker into a transformer encoder; Sec. 3.1: frozen Llama-2 7B. Prior and the same input design; task is produced conversational text, outside the population boundary. | M06 verdict ahead -> standard (Verdict, M06 section, slots, extra, row, short); precedent named and cited; Appendix boundary names it; added to M06 audit read_fulltext and outside_population_precedent |
| 2 | accept | Brain2Word "Unsupervised pretraining" and Table 1 (+ Pretraining 0.8637 vs 0.8464); arXiv 2312.10987 Sec. 3 ("encoder is first pre-trained with a brain signal reconstruction task") | M03 usual approach 0 of 13 -> 2 of 13; table cell, Appendix, extra.json, M03 audit slug keys; Brain2Word contrast added; recall recomputed with both as seeds (6 of 6 in the candidate population) |
| 3 | accept | Table 3 shows no significant differences with warm-up; Table 1 shows the PCA arms at or below the brain-free controls | Resolved with #1: M06 standard; margin analysis kept as the main finding |
| 4 | accept in part | Basis sentence corrected (UniCoRN and PredFT use a no-prompt, multi-TR protocol). Random split of neighbouring TRs (BrainLLM Suppl. B.1) and floors 0.0953 vs 0.1154 (Suppl. Table 14; Table 1) added to the first Verdict sentence and the standing. at_publication kept as "below the best", with the caveat stated | Verdict sentence 1; verdict.json standing basis and today |
| 5 | accept in part | Hmamouche added as an outside-population precedent. UniCoRN is not in the collection; it is named in the Appendix as not counted, and its pre-training is credited through the included rerun (arXiv 2312.10987). The concurrent fMRI-LM caption decoder is outside the population and was not added | Appendix M06 and M03 |
| 6 | accept | The audit labels for Wehbe 2014 and arXiv 2403.11771 describe whole-brain voxels | Category renamed to voxel-level input 8 (selected subset 6, whole brain 2): M06 section, table, Appendix, audit |
| 7 | accept | The BrainLLM cell is system-level, on another split and decoder | M06 SOTA cell -> "–"; prose states the condition |
| 8 | accept | Quote truncated | Full clause quoted in the claims section |
| 9 | accept | "values from arXiv v6" is a process note | Removed from the ref note; body cut to 6,866 characters |
| 10 | accept | The short line hid the protocol mismatch | short rewritten (183 characters) |
