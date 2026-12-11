# Triage: audio-visual-speech-recognition-in-challenging-environments

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Huang, Potamianos and Neti 2003 (Sec. 4, Tables 1-2) retrain studio on 1,540 utterances with 101 states / 1.7k mixtures: visual-only 31.68% vs 29.46% here; car visual-only 56.81-72.95% across speeds at fixed data (Table 3). The data-size confound does not undo the car result. | M12 section removed; Verdict sentence 3 and `short` rewritten; one sentence on training size in M05; M12 next step credits the concurrent paper; M12 slot note |
| 2 | accept | Car corpus was recorded stationary and moving at 30/60 mph with an in-car microphone (Sec. 3); Table 3 crosses speed with video on original audio; SI and SA show small gains (Table 2). | Verdict sentence 4; M05 "not crossed" sentence removed; babble bullet reworded; M05 next step reworded; AVICAR state-of-the-art line rephrased |
| 3 | accept in part | Concurrent office reuse confirmed in Huang 2003 Abstract; CUAVE added to the population as a prior without source text, labelled movement within one setting (5 of 49); the 17 undetermined are named in the Verdict. Connected et al. ICME 2003 was not added (no source, results unchecked). | Verdict sentence 1; M05 Usual approach and evidence; Appendix counts; audit candidates and design_counts |
| 4 | accept in part | Navarathna 2011 relabelled as the closest later matched-task result, with conditions that differ (corpus, folds, metric, enhanced baseline); `standing.basis` gives these reasons. CENSREC-2-AV and RUSAVIC were not checked; noted in verification_status. M05 table cell set to "–" (not the same corpus or condition). | Verdict sentence 1; M05 State of the art; verdict.json standing; slots M05 sota |
| 5 | accept | Sec. 2.2: time dependence of the stream weight "is not our focus here"; Potamianos and Neti ICSLP 2000 in the population. | M06 next step |
| 6 | accept | Moot after finding 1: the M12 section is removed. | – |
| 7 | accept | Digit-string length is unknown (Sec. 4.1); the bound now states its assumption. | Claims bullet 2 |

Counts: 7 findings; 5 accepted, 2 accepted in part, 0 rejected.
