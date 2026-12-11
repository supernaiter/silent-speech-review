# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Review judges the MyoSound manuscript (pp. 161-175, p. 161 footer); dissertation reprints several papers with their own Table II/Sec. II-B. | Verdict scope sentence and DiffMV-ETS pointer; page numbers on locations; "manuscript" wording; extra.json reviewed_part |
| 2 | accept | 90 ms and 80 ms chunks describe the intracranial decoder (Sec. II-B); 74% WER is emg2speech's report. | Verdict prior names Stream-ETS only; M13 reworded with qualifier; verdict.json prior_best |
| 3 | accept | Latency is algorithmic, speed measured non-streaming (Sec. V-E); Stream-ETS is lower on latency. | "causal, streamable" wording, short, M13 state of the art line and table cell |
| 4 | accept | "the first multi-voice, low-latency sEMG-to-Speech model" (Sec. I, p. 162). | M13 section, slot note |
| 5 | accept | Audit splits 22 into 10 per-speaker and 12 single-speaker. | M03 usual approach, slots field, Appendix |
| 6 | accept in part | 8 of 28 labelled from citing text; tier kept as confirmed (labels assigned per study) with the split stated. | Appendix population line |
| 7 | accept | .848 is the retrained baseline on MyoSound (Table II). | M08 table cell |
| 8 | accept | .840 non-causal to .837 causal CS-O (Table II). | M13 section |
| 9 | accept | Table IV causal time-mask differences 3.9, 1.7, 1.8, 2.1. | Claims bullet 2; notes t62 |
| 10 | accept | VC trains on LibriTTS-R train-clean/train-other (Sec. V-C); unseen voices from LibriTTS-R test-clean (Sec. V-E). | Claims bullet 3, Verdict wording "in-corpus", next-step M08 |
| 11 | accept | Population differs from DiffMV-ETS review's 16 by added cited studies. | Appendix population line |
| 12 | accept | FiLM-only row lists the baseline encoder (Table II). | Questions |
| 13 | accept | Table name "Device and cost". | M13 heading |
| 14 | accept | "objective and subjective metrics" (Sec. V-E); no subjective result. | Claims bullet 4; notes t59 |

Counts: 13 accepted, 1 accepted in part, 0 rejected. Standing unchanged (first of its kind); headline wording now "causal, streamable".
