# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Raugas et al. 2010 Abstract: "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task", which sits inside the review's own dated population. The conference version is not a matched comparison. | `standing` set to "below the best", with Raugas 2010 as prior_best and Jin 2020 as the sensor-matched point; Verdict sentence 1; `short`; linkedin.txt |
| 2 | accepted in part | Tang et al. (arXiv:2311.15683), Supplementary Table 1 row [4]: "76.7% 0.1G 1 6 Strain Sensor"; supplementary ref. 4 is Jin et al. 2020 (doi:10.1002/admt.202000262, published 2020-07-06). Added as a prior outside the collection. The main denominators stay at the 20 studies in the collection, because Jin 2020's speaker count is not resolved. Extended counts are given in the Appendix (17 of 22 test two or more speakers; 5 of 22 use a neural network). | Claims bullet 1; Appendix; audits (slug-suffixed keys); refs |
| 3 | accepted | The citation string of reference 2 in the JSON carried "[concurrent]"; FLEPS 2021-06-20 is 194 days before the target. | Label stripped from the citation, timing set to null |
| 4 | accepted | Sec. 2.2: "All recordings were made on one subject during one sitting". | `en` fields task, vocabulary, speaker, session and key_result filled; mode stays "Not stated" |
| 5 | accepted | The sentence contained no arithmetic. | Rewritten as a position with its Sec. 4 basis; marker removed |
| 6 | accepted | Sec. 4: "developing a dataset of spoken words and movements". | Production-mode bullet |
| 7 | accepted | Maier-Hein et al. 2005 test a new session, not repositioning alone. | Verdict: "a new session with re-placed electrodes" |
| 8 | accepted | The JSON value was an access note. | verification_status.conference_version rewritten |
