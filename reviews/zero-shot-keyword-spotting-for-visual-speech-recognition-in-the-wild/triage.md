# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Kalantari et al. 2015 Sec. 1 names Liu et al. 2004, Liu et al. 2014 (ICRA) and Liu et al. 2014 (ICPR) as audio-visual spotters whose search terms were fixed before search. Momeni et al. 2020 Sec. 2 names Wu et al. 2016, Ding et al. 2018 and Yao et al. 2019 as fixed-keyword spotters. DOIs checked. | These studies added to the population as studies without source text: prior 6 (fixed keyword set 4); Ding [concurrent]; Yao [later]. Usual approach for M06 is now "fixed keyword set, 4 of 6" and M02 counts are now out of 6. Updated: table cells, Appendix, audits, extra.json, known-item recall note (seeds limited to the collection; 7 spotters outside it are named). |
| 2 | accept | Prajwal et al. Sec. 4.1 builds its queries from all test-transcript words with np >= 3 and removes no training words. | Transpotter removed from the Verdict and from standing.today. The M06 State-of-the-art line now says it is not a zero-shot result. The M06 item in "What the field needs next" is revised. |
| 3 | accept | Rules count precedents from any signal; Audhkhasi et al. 2017 is an audio precedent. Table 1 gives 6.46% against 32.09% EER for the utterance-level version, on the same protocol. | M06 `ahead` now rests on design (frame-level fusion, Sec. 2) and on the matched result (Table 1). "First visual demonstration" is kept as a secondary point. The Appendix states why the boundary is visual. |
| 4 | accept | Kalantari et al. report a visual-only operating point (Sec. 4, Figs. 3-4); their terms are drawn from words in the test data (Sec. 4.2). The target's abstract says the setting "has received no attention". | New bullet under "Where the claims outrun the evidence". |
| 5 | accept | Table 2: Joint-G2G Top-1 is 31.16% against 34.14%; the 34.14% tie is between G2P-only and Joint-G2P. | Verdict and M02 section corrected (3-point Top-1 gain; joint training adds nothing over a separate decoder). M02 stays standard. |
| 6 | accept | Momeni et al. Sec. 4 defines R@N and requires location-correct matches. | Verdict now says "R@1" on the later protocol. |
| 7 | accept | The 0.2-0.4 spreads are checkpoint standard deviations of KWS-Net, not of the target. | Sentence reworded as a conditional inference with calc marker. |
| 8 | accept | Sec. 3.2 says "(estimated)" boundaries. Queries exclude training-set words (Sec. 5.1, 4.1). | Removed as the strongest overreach (replaced by the recognition-baseline point). The localisation bullet is reworded as an inference and "annotated" dropped. |
| 9 | accept | The pretrain set is a training set (Sec. 4.1), and queries exclude training-set words (Sec. 5.1). | Question narrowed to LRW words absent from LRS2 transcripts. The front-end clause is removed from the M11 item. |
| 10 | reject | The review applies the ±6-month window at month level, as do all published reviews and the reference builder. 2019-01 is within six months of 2018-07. | Kumar et al. stays [concurrent]. Its reference note states the month-level window. |
| 11 | accept | open_items were process notes. | verification_status.open_items restated as gaps in the papers (figure-only values). |
| 12 | accept | Body was at the cap. | Trimmed to 6,708 characters. |

Counts: 11 accepted, 0 accepted in part, 1 rejected.
