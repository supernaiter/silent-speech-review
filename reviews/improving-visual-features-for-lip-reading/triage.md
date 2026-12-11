# Triage: Improving Visual Features for Lip-reading

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Almajai et al. 2016 accepted manuscript, Sec. 2: "a viseme accuracy of 46% and a word accuracy of 14% for the automatic system" on the same corpus (cites Lan et al. ICASSP 2012; condition not given). "No matched successor / no later viseme accuracy" removed. | Verdict s1; M06 State of the art; verdict.json standing.today; notes a4 |
| 2 | applied | Almajai 2016 Sec. 3: same corpus, 12 held-out-speaker folds, "The fMLLR is also applied to the features of the test speaker"; Sec. 4: phonemes beat visemes; mean word accuracy only in Fig. 4. Cited directly as [later]; condition stated; table cell set to "–". | Verdict s2; M06 State of the art; slots M06 sota; refs (almajai2016improved); audit state_of_the_art metric; notes a1-a3 |
| 3 | applied | JSALT Table 3.2: noise 61.37% WER; "All of the AAM feature variants performed worse than the random noise features". "Ignores" and "field is split" removed. | Verdict s3; M06 second paragraph; claims section first bullet; Appendix; notes p10, p11 |
| 4 | applied | Target Sec. 4.2 "In [2], a new visual feature, named Hi-LDA, was introduced"; Sec. 4.1 credits per-speaker z-scores to [9]. | Verdict s2; M06 first paragraph; notes t45 |
| 5 | applied | Target Sec. 4.2 and Fig. 6 describe LDA only; no MLLT in the target. | M06 first paragraph; Verdict s2 now says LDA |
| 6 | applied in part | The target does not say how the DCT region is located; wording changed to "at most use a tracker to place the region (the paper does not say)". The point that AAM takes its shape directly from a per-speaker tracker stands (Sec. 3.1). | Claims section first bullet |
| 7 | applied | Lan 2009 Sec. 3: DCT features "supplied with the GRID dataset, which were computed from static bounding boxes". | Verdict s3; M06 second paragraph; notes p12 |
| 8 | applied | Target Sec. 4.1 states the known-speaker assumption. | Verdict s4 |
| 9 | applied | Appendix labels these as mention counts. | M06 Usual approach ("mention", "upper bounds") |
| 10 | applied | DCT 39 of 83 is the commonest design. | slots M06 field/matched; audit usual_approach n=39; Appendix |
| 11 | applied | Target is 2010; IBM 2001 is a design on another corpus and metric. | M06 State of the art |
| 12 | applied | Fig. 11 caption: ±1 standard error bars. | Claims section first bullet; notes t46 |
| 13 | applied | Sec. 6 reads "almost a good as"; quotation marks removed, paraphrased. | Claims section, separation bullet |
| 14 | applied | Fig. 14 has an occurrence axis; wording changed to no count of viewers or videos. | Claims section, deletions bullet |

Format note: the body was trimmed to stay within 7,000 characters; the multi-speaker caveat bullet, which restated an author caveat (Sec. 5), was dropped.
