# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 4.3: the spread is the SD across internal nodes, not a standard error. All 18 trained-baseline cells in Tables 1-2 are positive (0.40-5.17). | Verdict and M12: the "within one SD of zero" argument is dropped. The text now says pooled decoding may be above chance, but with no node counts neither the means nor the span and pruning differences can be tested. |
| 2 | accept | Sec. 7 derives "hierarchical representations" from the episodic-vs-flat contrast, which a chance test does not bear on. | M12 now says the missing test "leaves untested" the Sec. 7 coarse-vs-fine conclusion and the Sec. 1 abstraction gain. The episodic-vs-flat point is kept in the outrun section only. M12 keeps its section because it is a changed component (the paper's protocol) and the missing test bears on the paper's named conclusions. |
| 3 | accept in part | Spampinato, EEG2IMAGE, NICE-EEG and Singh 2024 were classified from their arXiv versions. NICE-EEG does test against chance: shuffled-pair experimental chance, p < 0.001 (Appendix A.1), contrary to the finding. The other three have no test. | Count is now 8 of 14 classified, 6 unclassified. M11 count is now 15 of 17. NICE-EEG is named as the best comparable work. Audits, slots, Appendix and extra.json updated. |
| 4 | accept | Appendix A: Experiment 4 (ltpFR2, used for the test splits) has no judgment task. | Verdict: the main confound is now the 25% class overlap. The task confound is scoped to training and Table 2 in the outrun bullet. |
| 5 | accept | NICE-EEG: subject-independent top-1 6.2%, top-5 21.4%, 200-way, chance 0.5%. | Verdict first sentence; verdict.json standing basis. |
| 6 | accept | Sec. 4.4; class-balanced queries (Eq. 1). | "a node mean of about 51.8% accuracy against 50% chance". |
| 7 | accept | — | The sentence was removed in the rework for finding 1. |
| 8 | accept | Sec. 3 is the authors' framing. | M11: "The authors count 75 test concepts against EEG-ImageNet's 5 WordNet groups". |
| 9 | accept | No hierarchy-sampled episodes found in the 14 classified prior studies. | M12: novelty stated with the Appendix count. The verdict stays behind because of the missing test. |
| 10 | accept | Appendix A gives the 4+8+4 structure for Experiments 1 and 3 only. | Outrun bullet: "in ltpFR Experiments 1 and 3". |
| 11 | accept | arXiv v1 title differs from the published title. | d'Ascoli reference note now gives the v1 title. |
| 12 | accept | — | linkedin.txt rewritten: confound scoped, no implied at-chance result, NICE-EEG anchor and 8 of 14 count. |
| 13 | accept | — | Usual cells now read "One label level; 17 classified (15)" and "Test against chance; 14 classified (8)". |

Accepted 12, accepted in part 1, rejected 0.
