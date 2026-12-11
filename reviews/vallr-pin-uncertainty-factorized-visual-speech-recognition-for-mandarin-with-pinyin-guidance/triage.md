# Triage of the evaluation (10 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Both texts carry the v1 stamp "27 May 2025" (arXiv API published 2025-05-27). They are prior at month granularity. SIFLip and TD3Net are 2025-06 and stay [concurrent] under the month window that the reference labels use. | Both studies re-dated in the M06/M07 audits. Population now 58 (46 prior). M06 40 of 46; M07 43 of 46 with no LLM stage, 1 LLM decoder (Liu et al.). Concurrent tags removed. Slots, extra and Appendix updated. |
| 2 | accept | Rule (b) is not met: the only matched prior is a challenge baseline, Table I does not separate the stages, and no spread is given. Target refs. 15 and 16 name ProGRes and Li et al. 2025. | M07 `ahead` now rests on design (rule a): no prior Mandarin lip reader rewrites an N-best list with an LLM; the closest, Liu et al., uses the LLM as the decoder. Li et al. 2025 named as the target's reference 16. "Best result on its split" removed from the slot reason. |
| 3 | accept | Tables III-IV split the stages only on the self-collected set. | Verdict now reads "most of the measured gain (1.74 of 3.11 points)" on the self-collected set, and adds that the stages are not separated on CNVSRC and CMLR. |
| 4 | accept | Ma et al. Table 3 rows (9.1±0.05 at 61 h; 8.0 best at 1,520 h). The Mandarin LM uses news2016zh (Suppl. S4). | Verdict gives both comparisons with their conditions. The M06 cell adds the pre-training and LM. "CMLR-only" is now worded as the row that the 9.10 baseline matches. |
| 5 | accept | Only the 2023 and 2024 baseline rows match the Valid values; Sec. III-A calls Dev "the official multi-speaker evaluation set". | The claims bullet uses "appears to report" (marked as own inference) and adds the Sec. III-A wording. `short` and the M11 cell now say "appears". |
| 6 | accept | arxiv-2408.02369 Table 1: 34.2955% T2 Eval with ROVER; best single-system T2.Dev 43.23%. | The winner's report is cited as prior. The Verdict and the standing basis add the 43.23% Dev figure. |
| 7 | accept in part | Luo et al. 2025 (DSP 160:105066, Crossref 2025-02) is not in the collection and no abstract is available, so its design cannot be classified. | Added to the prior population as a study with no source text and an unclassified design. Named in the Appendix as the same group's earlier decoder. Finding 2 is not revisited, because its design is unknown. |
| 8 | accept | ROVER is system combination, not language-model rescoring. | M07 sentence split into language-model rescoring and ROVER system combination. |
| 9 | accept | review-format.md asks for a section per incidental slot. | M11-M13 reclassified as table-only in extra.json and plan.json; their issues stay in "Where the claims outrun the evidence". |
| 10 | accept | Follows findings 1, 3, 4 and 5. | linkedin.txt rewritten. |

The sibling-review note on Ma et al. (cascade-free work dir) is out of scope here and was not edited.
