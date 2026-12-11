# Triage, 2026-12-11

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | v1 Table 1 caption says "preliminary results in the public leaderboard". Elvers et al. Sec. 2 say "Final rankings were computed on an independent holdout set". | First Verdict sentence names both sets. Standing `task` and `paper` fields: the 88.90% speech score is marked "set not stated". New claims bullet on the unnamed holdout. |
| 2 | accept | Every LibriBrain score is [concurrent] or later. | `at_publication` is now "no shared measure". `prior_best` stays null. The basis names the [concurrent] organiser reference models (68.04% / 60.39%) and the public-leaderboard leader. |
| 3 | accept | Jayalath 2024 (arXiv:2406.04328v1) uses a SEANet-based encoder for speech detection and voicing. Gwilliams 2022 (PMC9633780) uses ridge B2B decoders. MEG-MASC uses StandardScaler plus LDA for voicing. All three are prior and inside the inclusion rule. | Population rebuilt: 77 records, 5 prior. M06: linear 4 of 5, SEANet 1, Conformer 0. M03: pooled-statistics z-score 5 of 5. Known-item recall is 7 of 9. Usual-approach lines and Appendix rewritten. |
| 4 | accept | Table 2 matches data, windows and seeds: 87.59±0.70 vs 79.67±0.50 for SEANet, W=0, p=0.002, ten seeds. No prior study uses a Conformer. | M06 is now `ahead` (design first made to work on this task, beating the prior design on a matched condition). The single participant is noted. The phoneme ranking is explicitly not credited to the Conformer. |
| 5 | accept | Odyssey Table 1 lists 10th place at 88.89%. | M06 state-of-the-art line. The "trails three entries" wording is removed. |
| 6 | accept | The MEGState 55.74 and 68.41 are both on the leaderboard set. The paper's 55.09 is on an unstated set. | M06 paragraph: "on different sets: 55.09 (set unstated)". |
| 7 | accept | Sec. 7.1.2 says "consistent with similar capacity". Conformer Small has 16 layers. | "the custom Conformer beats Conformer Small only by 44.29 to 44.09 (Table 3; p=0.844)". |
| 8 | accept | The spread of the ensemble is not reported. | Worded as an inference with <!--calc-->: "not shown to be stable". |
| 9 | accept | The PMLR page has citation_publication_date 2026/11/21. | `first_public` set to 2026-11-21, so the reference is labelled [later]. Appendix updated. The open item is removed. |
| 10 | accept | All 20 rows that had "?" mappings were checked. | claims.md rebuilt and every row remapped to its notes entries (new entries t92-t99, r10, j1-j3, g1-g2, mm1). |
| 11 | accept | Sec. 3 and Sec. 8 say the data are single-subject. | Row `en` fields filled through --en. |
| 12 | accept | Crossref confirms -18 for this paper. | notes.json target.version now uses 10.21437/Odyssey.2026-18. No -24 remains in any output. |

Counts: 12 accepted, 0 accepted in part, 0 rejected.
