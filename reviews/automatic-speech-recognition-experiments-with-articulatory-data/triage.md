# Triage

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wrench and Richmond 2000 Sec. 2.2: 57 flat-start monophones, interleaved test groups (1, 6, 11 ...), bigram on all 460 sentences; Sec. 7: 2% gain = 6% error reduction, so acoustic error near 33% (Fig. 1 axis 57-66%). The target states only five equal subsets. | Verdict sentences 1-2; M06 evidence paragraph rewritten as gap to own acoustic baseline (10-12 points then, 0.1 now), with the front-end credited by inference across papers; "a cut of about a third" removed; standing.prior_best and basis; slots M06 note; short. |
| 2 | accept | Table 3: Art57 29.9 vs 30.0 PER; Table 7: Art57 27.7 vs 28.0 WER, no acoustic energy. | Verdict: "by more than 0.1 point"; claims bullet gives 0.1 PER and 0.3 WER; slots M05 note. |
| 3 | accept in part | Target Sec. 2 and 4.4 name reference 5 as comparator and say it applies PCA to EMA; no source text in the collection and no figure in the target. Not read. | Reference 5 included as a prior PCA-front-end recognizer (7 prior instead of 6, PCA 3 of 7); Appendix says 55% is the best prior figure on record; audit candidate updated. |
| 4 | accept | Wang 2015 Table 2 (five coils) and Sec. 3.2 (all sensors better, figure only); 19.7% uses MFCC. | State-of-the-art line, table cell and audit state_of_the_art now 35.20% EMA-only five coils, all-coil value lower in a figure; 19.7% marked as another condition; 1.0-point comparison removed; standing.today. |
| 5 | accept | Kim 2017 Sec. 2: seven American English speakers, 132 phrases, Wave EMA with four sensors; DCCA with MFCC as second view; authors call 33.9% "close" to MFCC. | M06 limits paragraph reworded as an inference naming corpus and training view; next-steps M03 item no longer cites it. |
| 6 | accept | Frankel 2000 Sec. 4: 59% from adding zero crossing rate and the voiced/unvoiced decision. | "zero-crossing and voicing cues". |
| 7 | accept | Body was 6,799 by the gate count, close to the cap. | Body trimmed to 6,700 after edits. |

Counts: 6 accepted, 1 accepted in part, 0 rejected.
