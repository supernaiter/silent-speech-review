# Triage: Scalable Frameworks for Real-World Audio-Visual Speech Recognition (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | UADF Sec. 5 late-fuses AV-HuBERT with a separate lip-reading model (read). Only two prior studies carried a decision-fusion label, while keyword matches for decision fusion are far more numerous, so a count would be too low. The label was removed from the inclusion rule instead of being given a number. | M07 usual approach now credits UADF's token-level fusion of separate recognisers; the absence is reworded as no LLM given the text hypotheses of separate recognisers; Appendix and audit inclusion rule; plan |
| 2 | accept | Sec. 6.2.2 names Llama-3.2-3B only in the GER bullet; the DualHyp integration bullet names the CAV-MoHAVE and BRAVEn-large heads and no LLM. | M07 state of the art; claims bullet made conditional; new question for the authors; notes n10, n13, n15 and new n21; audit metric |
| 3 | accept | DualHyp arXiv v1 15 Oct 2025 is Chapter 5. | M07 section now says the credit is shared with the [concurrent] DualHyp paper |
| 4 | accept | slots n=245, matched=242 | slots `field` now reads "242 of 245" |
| 5 | accept | The reference note "[concurrent]" duplicated the automatic label | refs.json note changed to "Chapter 5 of the target." |
| 6 | accept | The verification_status entries described how the checks were done | extra.json verification_status now states results only |
| 7 | accept | Table 6.1: MoHAVE and CAV-MoHAVE both use 325M+681M; only CAV2vec has a 152M decoder | linkedin.txt reworded; DualHyp priority added |
| 8 | accept in part | LipGER arXiv 2406.04432 v1 dated 6 Jun 2024 → first_public 2024-06. No dated public version of CAV2vec before 2025-01 was found; the prior label is unaffected either way | refs.json (LipGER) |

Counts: 6 accepted, 2 accepted in part, 0 rejected.
