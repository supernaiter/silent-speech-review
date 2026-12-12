# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The target's Table 1 (8,780 / 880) matches the released Brain-to-Text '24 partition (MoDAl, Sec. 4: "8,780 training, 880 test, and 1,200 holdout sentences"). MoDAl Table 1 lists Feng et al. at 26.3 on the test partition and reports 21.6% end to end on it (5 seeds). Its footnote says Willett et al.'s online figures use other sentences. | Verdict sentence 1, M12 section, table M12 row, `short`, standing, Question 1, open items; MoDAl added as [later] |
| 2 | accept in part | Brain2Char reports a no-language-model condition (_NL) on a 1,900-word MOCHA-TIMIT task with repeated sentences. BrainLLM (arXiv 2311.09889, v1 2023-11, prior) feeds fMRI-decoded representations into an LLM. `ahead` is kept under (c), with the capability restricted to unseen attempted sentences. The boundary and the repetition (15 configurations, two speaking modes, one participant) are now stated. Brain2Char keeps its main label, with its no-LM condition footnoted. | Verdict, M06 section, M06 table note, Appendix counts and boundary, audit slug keys |
| 3 | accept | 8.8 / 26.2 = 34%. | M07 section |
| 4 | accept | The shared holdout (24.69% against 9.76%) is the only matched comparison at publication. | `short`, standing, Verdict sentence 1 |
| 5 | accept in part | There is no same-extractor n-gram run, so the cost of removing the external LM is not isolated. The holdout gap also mixes training differences. `behind` is not used because no matched evidence isolates the component. "Costs accuracy" is removed. | Verdict, M07 section, M07 table note |
| 6 | accept | The State of the art line is now a result on the same 880 sentences (MoDAl 21.6%, [later]). The section is rewritten around the missing same-sentence baseline and the selection of the best of 15 configurations on the test partition. `not_reported` is kept because seeds and validation selection are not stated. | M12 section and table row |
| 7 | accept | The LLM is frozen in the alignment stage (Sec. 3.4). With GRU-BPE, OPT-2.7B scores 34.4% against 34.7% for OPT-6.7B (Fig. 3 left). | M06 section |
| 8 | accept | Sec. 5 gives "over 40%" for GRU-BPE only. | Claims section |
| 9 | accept | Komeiji et al., ICASSP 2022, pp. 1311-1315, doi 10.1109/ICASSP43922.2022.9747443 (record checked). It is added as an included prior with no source text. Population becomes 11 prior; end-to-end without an external LM becomes 2. | Appendix, M06 usual approach, audit population and decisions |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
