# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Rose & Siohan 2022 Sec. 2.3 "A mAP score of 95.8% was obtained on this set where 27.7% of the frames correspond to overlapping speech"; conclusion claims end-to-end diarization potential (notes p13, p14). | Verdict sentence 1 narrowed to "first to emit utterance start and end tokens with face tags from one model and score them"; M08 count adds frame-level per-face activity 1 of 9; audit fulltext_step relabelled; standing basis, short and linkedin updated; M08 stays ahead on the narrow design point. |
| 2 | accept | NPU-ASLP (arXiv 2303.06341) abstract and Sec. 2.4: AVDR task, "segmented by a speaker diarization (SD) model ... transcribed by our ASR or A V-ASR models", cpCER 28.13% / 31.21% (notes p15, p16). | Added as prior to the population (9 prior, 101 candidates); M08 and M06 counts recomputed (cascade 1 of 9; separation per target talker 6 of 9); State of the art line now "cascades since MISP 2022, continued in MISP 2025 [concurrent]"; new reference. |
| 3 | accept | Follow-up Table 1: target method 25.8/28.8/3.2, extension 25.4/27.9/3.6 (two utterances); 33.5/38.3/5.6 vs 33.4/37.9/5.4 (three). | Verdict, M08 State of the art, M08 table cell and verdict.json today now say VWER falls but VTER rises, so this method keeps the best timing result; three-utterance figures in standing.today. |
| 4 | accept | Follow-up Sec. 5: "We expanded the simulated training and evaluation datasets from the conventional study" (note l12). | standing.today and reference note say "same split procedure with expanded data". |
| 5 | accept | Follow-up Sec. 4.4 offers onset order as "a possible reason"; the cascade's 2.8% VTER shows assignment is not trivial. | Verdict and linkedin: "onset order can largely identify the speaker, as the follow-up suggests"; Claims bullet 3 credits the follow-up. |
| 6 | accept | Table 1: 0.8 (tag front, two talkers), 1.1 (tag end), 1.4 (three talkers). | Verdict, Claims bullet 1, short, M12 note now "0.8 to 1.4 points". |
| 7 | accept | Both sentences are inferences, not arithmetic. | Markers removed; frozen-face sentence reworded with "probably". |
| 8 | accept | HumanOmni-Speaker Sec. 1 argues shortcut learning; no measured inflation on these mixtures (note l13). | Reworded to "later work argues that visual shortcuts let models bypass audio-visual binding". |
| 9 | accept in part | M06 cell was a design note; M07 had no usual approach. | M06 State of the art cell set to "–"; M07 set to not applicable (no external model; a cross-study count was not built). |

Counts: 8 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL 0 WARN (body 6,927), verify_quotes 62/62, audit_tally ok on both topics.
