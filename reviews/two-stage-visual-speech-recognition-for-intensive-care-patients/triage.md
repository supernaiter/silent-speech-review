# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LinProVSR, AAAI-26 (later): "it reaches a 0.99% WER, a 1.49% reduction from CALLip" (Table 3); the speaker condition is not named | Verdict sentence 1, standing.today, M12 audit (slug key and read entry), new reference |
| 2 | accept | LipSound picks 255 random sentences per speaker (Sec. 4.1); the target uses a random 10% of videos (Methods); neither reports a spread | M06 comparison sentence; verdict wording changed to "no better than it on GRID"; M06 slot note |
| 3 | accept | LipSound2 Table VI: "LipSound2 1.9 7.3 ..." and "LipSound2 + LM 1.5 6.4"; Jasper recognizer pre-trained on LibriSpeech (Sec. IV) | M06 State of the art; M06 table cell |
| 4 | accept | Section text gives the overlapped-speaker design as the majority | M12 slots field and usual set to "No held-out-speaker test: 13 of 25", matched 13, n 25 |
| 5 | accept | Table 1: "View angles Near frontal × 2"; 4.8 videos per speaker and sentence, about 2.4 takes × 2 views (inference) | M12 paragraph, marked as calculation; new question |
| 6 | accept | Methods: "based on the total dataset's corpus" | The question was replaced with "WER with a word list built from training videos only" |
| 7 | accept | The split composition is inferred, not stated | Verdict now says "almost certainly measures" |
| 8 | accept in part | Ma, Petridis and Pantic (arXiv 2202.13084, prior): a lip-reading app for speech-impaired people "currently being trialled in UK NHS hospitals" (Discussion). That passage does not name intensive care; the ICU use of SRAVI is reported only in a 2026 paper, so it is not cited as prior | Claims-outrun bullet "Firsts"; M01 slot note; no separate M01 section (length cap) |
| 9 | accept | The audit basis labels show chao16 (audio-visual separation), arxiv-1805.12371 (word classification on a five-speaker subset) and arxiv-2003.03983 (no split stated) | Excluded under the slug-suffixed decisions; recounted 12 of 25 (13 without a held-out-speaker test); Verdict, M12 section, Appendix, extra.json |

Totals: 8 accepted, 1 accepted in part, 0 rejected. Standing unchanged (below the best); only the "today" text changed.
