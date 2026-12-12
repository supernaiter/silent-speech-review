# Triage: learning-the-relative-dynamic-features-for-word-level-lipreading

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arxiv-2209.01383 Table 3: "Ours (w/o S.D., Scratch) 92.1" with word boundaries, video only; ICASSP 2022, within the window | Verdict sentence 1, M06 state of the art and closing verdict, claims bullet, needs-next item 1, Appendix ([concurrent] 10), short, standing basis, refs, audit |
| 2 | accept | arxiv-2104.05418 Table 1: "ResNet18 K-A V-240K 45.1 89.2" | M06 two-rate sentence |
| 3 | accept in part | CE-TSM moved out of prior_best; boundary use marked unstated. The TSM-SE module identity rests on a Springer abstract that could not be retrieved here, so it is not added | verdict.json standing, M06, LRW-1000 bullet |
| 4 | accept | arxiv-1811.01194 Sec. 6.3 stacks flow with the frame as a 3 x 112 x 112 input to one network | 5 of 41 / 36 of 41 in Verdict, M06, Appendix, slots, extra, audit |
| 5 | accept | SwinLip online 2025 | M06 state of the art |
| 6 | accept | Table 1 gives only convolution types; Sec. 4 reverses the sampling and capacity assignment | location changed to Sec. 2.1 / 2.4.1; new "Stream roles" bullet |
| 7 | accept | Tables 3-4 hold lower single-stream rows too | Verdict and Baselines bullet use the best row (84.14%, 4.26 points) |
| 8 | accept | the base of "about 8%" is not named; 80.66 and 80.34 both fit | Baselines bullet |
| 9 | accept | slots field duplicated the count | slots.json M06 field |
