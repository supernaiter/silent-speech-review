# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Target has no arXiv version (Sensors only); the post text also carried "random 80%". | linkedin.txt deleted |
| 2 | accepted | Target never states 47,082 or the pool's composition; only the sums 37,666 + 9,416 = 45,839 + 1,243 match (Sec. 3.2, Sec. 4). | Verdict sentence 1 now reads "by our arithmetic ... folds total 37,666 + 9,416 = 47,082"; verdict.json position and standing.basis |
| 3 | accepted | Sec. 4 says "80% of all sentences ... k-Fold cross validation ... a different set of 9416 samples"; how folds were drawn is not stated. | "random" removed from Verdict, short, standing.paper, M12 section, M11 row, verification_status.test_overlap; 994 estimate made conditional; authors' question now asks how folds were drawn |
| 4 | accepted | Sec. 4 describes Situation 2 only as the earlier system with the converter substituted; the scored sentences are not named. | M12 section: "if it is scored on those 1,243 test sentences ..." |
| 5 | accepted | Row named the official test split as usual approach while giving standard. | M11 row: choice "LRS2 and LRS3 subtitles; five-fold sentence split (see M12)", field "Corpus subtitles"; split issue carried by M12 (behind) |
| 6 | accepted | USR 2.0 has no unit stage; the converter-step matched value is 18.0% (arXiv:2012.07528 Table 4). | M06 SOTA cell "18.0% WER, known visemes [9]"; "(Table 8)" placed right after the USR 2.0 citation |
| 7 | accepted | GPT is pre-trained on external text, only not on LRS2. | Verdict: "a search that sees no LRS2 text" |
| 8 | accepted | arXiv:2110.07603 (v1 2021-10-14, [concurrent]) Table 1: "Ours LRS2, LRS3, MV-LRS †, TEDxext 2,676 22.6 30.7". | M12 state-of-the-art line, standing.basis, refs.json, notes p16, M12 audit read entry, Appendix |
| 9 | accepted | arXiv API: 2012.07528 v1 published 2020-11-28. | refs.json first_public and note 2020-11; M06 audit decision first_public 2020-11 |
| 10 | accepted | The 24 include audio-visual ANN/HMM and CHMM systems; the count is a word-stage design count. | "visual or audio-visual decoders" in M06 usual approach, Appendix and audit inclusion rule |

Counts: 10 accepted, 0 in part, 0 rejected.
