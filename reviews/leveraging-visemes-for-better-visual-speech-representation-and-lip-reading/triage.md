# Triage: Leveraging Visemes for Better Visual Speech Representation and Lip Reading

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The dataset paper adds a viseme-to-character model trained on "about 1 million utterances" of external text (arXiv 2301.10180, Sec. IV), and the target's Sec. IV-D says the decoder outputs visemes; the comparison is not matched. The standing category stays "new best" because the gate allows only the fixed categories; the basis now says it means lowest reported under unmatched conditions. | Verdict sentence 1; verdict.json standing.prior_best and basis; short; linkedin.txt |
| 2 | accept | 2301.10180 Table II: "Traditional [43]" row gives 76.32% greedy WER, the best greedy row; the margin becomes 2.64 to 6.13 points. | Verdict sentence 1; verdict.json; linkedin.txt; notes a5 |
| 3 | accept | (77.22-70.19)/77.22 = 9.1%; against 72.83% the reduction is 3.6%. | Verdict sentence 4 |
| 4 | accept | Sec. IV-E says only "we used the model proposed in [18]"; the untuned figure comes from a separate run in another paper. Worded as conditional; heading changed to "shrinks the gain". | Verdict sentence 3; claims-outrun first bullet; linkedin.txt |
| 5 | accept | The direction over character fine-tuning repeats in Tables I-III (four settings); the gain over the untuned encoder is 0.80-1.11 points in two settings, no repeated runs. | M02 section |
| 6 | accept in part | Kim et al., arXiv 2308.09311 (ICCV 2023, doi 10.1109/ICCV51070.2023.01409), is [concurrent] and transfers speech-unit knowledge from a high-resource language; added. The evaluator's author list is wrong (authors are Kim, Yeo, Choi, Ro). Dai et al. 2308.08488 trains on frame-level sub-word labels, not visemes; it is not added. | M02 section; Appendix; refs.json; notes k1; audit |
| 7 | accept | The 6.60% figure is VisG AV-HuBERT Large (Table 3, baseline AV-HuBERT Large 13.59%). The table cell now gives the target's 70.19% on Arman-AV; VisG stays in the prose with "Large". | slots.json M02 sota; State of the art line; audit metric; notes v2 |
| 8 | accept | Follows from 1, 2 and 4. | linkedin.txt |
| 9 | accept | Body kept at 6,909 characters after the additions by merging the run-spread bullet into the baseline bullet and shortening the other text. | Draft |
