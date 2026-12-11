# Triage: Decoding the Multimodal Mind (arXiv 2505.10356)

Evaluator: a language model separate from the writer. 11 findings: 10 accepted, 1 accepted in part, 0 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv v2 (2025-08-10) Table 1 already reports soft / hard / similarity merge at 21.92 / 20.71 / 63.88 with Qwen2.5-Omni 7B. v1 is below UMBRAE-S1 on BLEU-4 and CIDEr and below cross-subject UMBRAE (19.03 / 61.06, UMBRAE Table 1). | Verdict sentences 1-2; standing set to "below the best", stated for both training settings; v2 added to reference 1 and notes (v9) |
| 2 | accepted | OneLLM Sec. 3.1: "we propose a dynamic modality router R to control each expert's contribution" over image-text pretrained projection experts. It is trained on NSD fMRI-caption pairs, and router types (constant, sparse, soft) are ablated in Table 6d. | M06 verdict changed from ahead to standard. OneLLM is cited and named as the closest prior, and reclassified in the audit (router over shared experts, 1 of 14). The missing constant-router control is noted. |
| 3 | accepted in part | MindEye2, Neuro-Vision to Language, MindSemantix and MindGPT are prior NSD captioners outside the collection; their arXiv abstracts confirm a one-feature-space design. Their caption scores were not added: they do not affect the router count. | Audit population 14 (one feature space 9); Usual approach and Appendix |
| 4 | accepted | BrainJanus App. A: 4 test subjects (1, 2, 5, 7), training across 8 subjects. | State-of-the-art line, gap worded as approximate; audit and slot cell |
| 5 | accepted | MindLLM Table 1 is subject-agnostic ("does not have any subject-specific layers"). | Claims section, MindLLM sentence |
| 6 | accepted | Only the UMBRAE row was matched to its source here (UMBRAE Table 1). | Wording narrowed to "baselines matching their source papers (UMBRAE, Table 1)" |
| 7 | accepted | Table 5 marks no auxiliary image or audio for SMN4Lang and ZuCo2. | MEG/EEG bullet reworded; question kept |
| 8 | accepted | Similarity merge shifts by 1.04-1.07 and 2.03-2.07. App. D says "by a clear margin in terms of n-gram overlap (BLEU)", while Table 7 BLEU-4 is higher for hard select for every subject (21.33 vs 21.04 on S1). | Verdict "two of the three routers"; contradiction added to the claims section (notes t48). Whether Table 7 is new in v3 was not checked and is not stated. |
| 9 | accepted | v1 Table 1 has no linear baseline. | "Stays at 8.62" removed; the decoder change and the router are now said to be unseparated |
| 10 | accepted | The arXiv comments field for 2502.15786 reads "Forty-Second International Conference on Machine Learning (ICML 2025)". | refs.json venue, bib |
| 11 | accepted | Follows from finding 1. | verdict.short |

Also: the BrainLLM Pereira comparison was dropped to keep the body under 7,000 characters, so that reference was removed.
