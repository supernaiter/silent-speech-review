# Triage: improvement-to-a-nam-captured-whisper-to-speech-system

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Meenakshi and Ghosh 2018 (Sec. 4, Fig. 6A) define percentage change between predicted and original pitch from whisper, log-scale plot only; the Speech Prosody 2008 paper gives F0 error only as Fig. 3, so 10.90% first appears in the target's own table | Verdict sentence 1; M06 State of the art; standing (no shared measure, prior_best null, today = Meenakshi 2018 not like-for-like); refs, M06 audit state of the art |
| 2 | accept | Speech Prosody 2008 (2008-05-06) is within 6 months of 2008-09 | Removed from prior in both audits; M06 now 1 of 7 F0-predicting prior; M06 ahead by design only; Appendix rule rewritten |
| 3 | accept | Sec. 5.1 names no microphone for the Japanese corpus | M05 table cell, slots.json |
| 4 | accept | Ouisper (ultrasound + lips) and Engwall 2005 (EMA + optical) are multi-sensor | M05 usual approach 5 of 7, Appendix, slots (n 7, matched 5), extra.json |
| 5 | accept | Audit gave 4 / 1 unclassified, not 5 | M06 usual approach recounted (4 / 1 / 2 of 7 after findings 2 and 10) |
| 6 | accept | Table 2: LDA below PCA by 0.11-0.36 points at frame interval 1; mixed signs at interval 5 | Verdict sentence 3 (calc), authors' 9.17/9.15 credited |
| 7 | accept | 2008 version: "~100 ms to ~350 ms" | Verdict sentence 2, M06 text ("largest window"), table cell 350-450 ms |
| 8 | accept | No development set is described | Verdict sentence 4 reworded |
| 9 | accept | Journal Sec. 4: "This section is described in more details in Tran et al. (2008)." | M06 section credits the authors; "May 2008" |
| 10 | accept | Denby and Stone 2004 (ICASSP, doi:10.1109/ICASSP.2004.1326078) fits the inclusion rule; no source text in the collection | Added as prior, single sensor, F0 unclassified; counts updated (79 candidates, 7 prior) |
| 11 | accept | Sec. 4.1 and 5.1 name the speakers | Row en.speaker, en.mode, en.session |
| 12 | accept | 7,345 is the M06 topic-table total | Moved to the M06 Appendix entry |

Counts: 12 accepted, 0 in part, 0 rejected.
