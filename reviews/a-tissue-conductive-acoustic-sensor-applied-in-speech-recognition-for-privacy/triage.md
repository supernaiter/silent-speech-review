# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Keyword spotter shown once (one speaker, 42 utterances, penalty tuned on unnamed data, Sec. 4); same sentences in Interspeech 2005-149 Sec. 3 (checked). A novel component shown once is standard. The [concurrent] label is set by date and kept; the reference notes now say "earlier report (2005-09) of the experiments copied in the target", and the Appendix states the 2005-09 re-dating (prior 12, keyword spotting still 0). | Verdict, M06 section, slots M06, verdict short/position, extra.json, refs notes, M06 audit |
| 2 | accept | Office-noise live: 83.7 to 68.4 / 47 (18.3% / 43.8% relative); Lombard: 67.3 to 54.2 / 47.5 (19.5% / 29.4%). Equality holds at 50 dBA only. | Verdict, claims bullet |
| 3 | accept | Abstract limits robustness to simulated data (quote t47); Sec. 5 claims murmur is "less sensitive to environmental noises" (t46). M12 behind now anchored to Sec. 5; abstract caveat credited to the authors. | Verdict, M12 section, claims bullet, extra.json rule |
| 4 | accept | Air-microphone reference is 4 of 13, not the default; table field now "Noise tested (9 of 13); air-microphone reference in the same noise"; prose calls it the stronger practice. | slots M12, M12 section, extra.json |
| 5 | accept | Interspeech 2004 Sec. 2.1: 1800 NAM utterances for initial models, 710 adaptation, 24 test (p14). Standing basis rewritten; Nakajima 2004 93.3% added. | verdict.json standing.basis |
| 6 | accept | Superimposed test is office noise only; live office loss at 60 dBA is 36.7 points. | M12 section |
| 7 | accept | Sec. 3 states Lombard murmur resembles normal speech; credited to the authors and Takenae. | claims bullet |
| 8 | accept | Takenae value is a microphone gap at 70 dBA, not the target's task; cell set to "–", kept in prose. | slots M12, extra.json |
| 9 | accept | EURASIP 2007 Sec. 3.2 names a female speaker for live noise; question narrowed to the Lombard set and its 50-utterance MLLR models. | Questions |
| 10 | accept | Statement bounded: none of 11 body-conducted recognizers and neither of the 2 whisper recognizers. | M06 section |

Counts: 10 accepted, 0 in part, 0 rejected.
