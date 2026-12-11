# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | DreamCatcher (arXiv 2306.10082v1, June 2023), Fig. 3: "the RSE takes in the fMRI neural response and generates a 1536-D GPT Embedding, the RevEmbedding Decoder ... takes the GPT Embedding and produces a caption"; NSD data (Sec. 4). This is the same route; the target changes only the inverter. | M06 changed from ahead to standard; Verdict, M06 section, slots note, `short`; DreamCatcher added to the population (trained inverter 1 of 16; text-only targets 5 of 16) and to the references. |
| 2 | accept | MindEye2 (arXiv 2403.11207v1) Table 2: METEOR 0.248 on NSD subject 1, COCO captions, Ferrante et al. scorer; Sec. 3: "test set (1,000 test samples)". Neuro-Vision to Language (arXiv 2404.19438v4) Table 1: METEOR 18.60, CIDEr 49.51, CLIP-S 65.49. | MindEye2 is now the strictly earlier METEOR anchor in the Verdict, `standing.prior_best`, the M05/M06 state-of-the-art lines and the claims-outrun bullet. Both papers were added to the population (16 prior studies) and the design counts were updated. The scorer dependence is recorded in verification_status. |
| 3 | accept | MindFormer v1 (2024-05-28) has no caption table; the table first appears in v2 (2024-10-06), inside the ±6-month window. | The MindFormer caption result is now labelled concurrent in the Verdict, the M06 section, the reference note, the audit timing and `standing.today`. The strictly earlier SPICE (12.5, MindSemantix) and CLIP-S (66.44) are stated as below the paper. |
| 4 | accept | UMBRAE Table 1 gives 66.44 for the single-subject model. | Verdict and `standing.prior_best` now use 66.44. |
| 5 | accept | BrainJanus Table 2 re-scores UMBRAE at BLEU-4 19.03 (UMBRAE itself reports 17.17). | The Verdict and `standing.today` now use the router's 21.92 on subject 1. BrainJanus stays only in the Appendix as a state-of-the-art read. |
| 6 | accept | v3 Sec. 2.4 gives an a-priori reason for the region choice; only v1 ties it to the test comparison. | Verdict now reads "in the first version that input set was chosen from the test comparison". |
| 7 | reject | The CCN 2024 paper text is not available from the conference site (a verification page is returned) and is not on arXiv, so its design cannot be labelled from its own text. | Not added. Listed as an open item in verification_status. |
| 8 | accept | The RidgeCV and upper-bound rows do not swap the route on a fixed encoder. | Reworded to "suggest that most of the gain comes from the nonlinear encoder; no row swaps the route on a fixed encoder". |
| 9 | accept | arXiv listing gives the v1 title; Crossref confirms 10.1038/s42256-025-01072-0 (Nature Machine Intelligence 7(8):1220-1234). | Target reference note and Doerig DOI added. |
| 10 | accept | Sec. 2.6 says only that the training-set mean replaces absent regions. | Reworded as a mean-filled input unlike any training sample, so attributions can reflect distribution shift. |

Counts: 9 accepted, 0 accepted in part, 1 rejected.
