# Triage: generalizable-real-time-neural-decoding-with-hybrid-state-space-models

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Willett 2023 Table 1: "125,000-word, improved LM + proximal test set 17.0 (15.7, 18.3)" PER; the legend defines the proximal test set. | Verdict sentence 1 (17.0% offline, 2.8 points behind) and sentence 3 (4.74 points); verdict.json short, prior_best, basis; Question 2 |
| 2 | accept | The abstract states "In all of these tasks ... comparable to state-of-the-art Transformers, at a fraction of the inference cost"; for speech Sec. 3.3 runs no Transformer and App. B.5/C.3 give no timing. | Verdict: scope sentence added; overreach re-anchored on the abstract (5.41 points to BIT); "generalizable" bullet and CPU-timing bullet removed; linkedin.txt |
| 3 | accept | Table 2 PCA-KNN (SS) 81.36±7.53; Willett 2021 Results: kNN offline 94.1% (95% CI 92.6-95.8). | Claims section, cross-species bullet; reference added |
| 4 | accept | App. C.3: baselines batch 64, lr 0.02, fixed schedules; POSSM's schedule swept by cross-validation. | First claims bullet; M12 row |
| 5 | accept | Lessons Sec. 2: "The best performing deep SSM matched the CTC loss and phoneme error rate of the baseline GRU". | M06 section |
| 6 | accept | BIT Table 3 both-feature 17.26% equals BIT-TFS in Table 4; worded as an inference. | M06 section |
| 7 | accept in part | ED Fig. 5c legend confirms that combining features beats either alone; plot-read values (about 17% vs 30% WER) not used, since only the legend is in text. | Two-feature bullet in the claims section |
| 8 | accept | Crossref: 10.52202/085713-1725, NeurIPS 38, pp. 57572-57599, same seven authors. | refs.json, bib, References |
| 9 | accept | Benchmark encoder papers report PER before the language model. | M08 row usual approach |
| 10 | accept | v1 Table 3 caption has no seed or SD statement; v1 S.3.3 reports "the final trained model". | M06 section "(v2, Tables 3, 7)"; M12 row |
| 11 | accept | Follows from 1 and 2; both-feature lead is 1.94 points; the speech backbone is a GRU. | linkedin.txt rewritten |

Totals: 10 accepted, 1 accepted in part, 0 rejected.
