# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Re-synchronization paper Table II: "CA 54.61 65.03 92.02", caption "Ground truth target finger is used as the hand position" (97-sentence CA corpus). | M06 State of the art; standing.today; notes r1, r2 |
| 2 | accept in part | The 2024 Table IV is labelled CER; Papadimitriou & Potamianos 2025 report 16.23% PER on the British set (98 sentences, 5-fold, Sec. 3-4); Wang et al. 2021 give 71.4% accuracy (80/10/10). The best later figure (16.23%) replaces 33.0% in the Verdict, State of the art and standing; the 2021 figure is not cited because it is superseded; the corpus identity of the 2024 paper is left open in verification_status. | Verdict, M06, standing, refs (new reference), audit state_of_the_art key |
| 3 | accept | The M12 cell stated the opposite of the note. | slots M12 choice, field and note |
| 4 | accept | Sec. 3 reports fitting on "all" vowels and "the dataset"; refitting per split is not stated, so test-set use is an inference. The turning points set by inspection were added. | Verdict, short, claims-outrun first item, Questions |
| 5 | accept | The scoring unit of the multi-Gaussian is not stated (Sec. 4). | claims-outrun second item; Questions; notes u5 |
| 6 | accept | Concurrent paper Sec. VI-C: 1.67-point gain with automatic hand positions (the 4.6 points need annotated positions); forced alignment is in Sec. 2.1. | Verdict last sentence; notes r3 |
| 7 | accept | Repetition stated (two classifiers, 100 splits, one cuer); novelty reworded as an audio-driven lag model with a separate diphthong term; kinematic segmentation [Aboutabit 2006] noted. | Verdict; M06 section |
| 8 | accept | One denominator used (9 priors, 7 classified); Caplier et al. 2004 added as an unclassified French prior; 171 vs 165 explained. | slots M06; audit; Appendix |
| 9 | accept | "keyword check" removed before the Appendix. | M06 section |
| 10 | accept | "gates" entry, hash and process wording removed from verification_status. | extra.json, <slug>.json |
| 11 | accept in part | No French multi-Gaussian figure with predicted segments is given in the target; standing.basis now notes that the French LSTM nearly reaches its ceiling (61.91% vs 62.26%) while the British classifiers do not. | verdict.json standing.basis |

Counts: 9 accepted, 2 accepted in part, 0 rejected.
