# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Yang et al. 2025 (Interspeech, prior), LRS3 433 h split following AV-HuBERT (Sec. 3.1), 0.56% clean (Table 1); the target's own normalisation is unstated too, so the scorer argument cannot exclude it. Not adopted: "same AV-HuBERT Large visual encoder", which the Yang text does not state. | standing.at_publication "below the best", prior_best, basis; Verdict sentence 1; short; claims-outrun item 1; LinkedIn |
| 2 | accept | AVUR-LLM 0.75% clean (Table 2) is above 0.71% and 0.56%; its noisy values use MUSAN babble | standing.today; Verdict sentence 1; M02 State of the art line; M02 slot sota cell |
| 3 | accept | Table V prints settings 1-3 as separate rows; setting 3 (7.16/2.34/1.11/0.73) beats every printed comparator and MMS-LLaMA frequency 5 (7.28/2.91/1.22/0.92) | M12 section removed; M12 verdict behind -> standard; slot choice and note; selection and margin points moved to claims-outrun; extra.json verdicts |
| 4 | accept | 0.71% (setting 1) and 7.16% (setting 3) came from different rows; 0.87% and 7.28% from different MMS-LLaMA variants | Verdict sentence 1 now compares setting 3 (7.16%, 0.73%) with MMS-LLaMA frequency 5 (7.28%, 0.92%), both called level |
| 5 | accept | The target cites [18] for OT linguistic distillation in ASR (Sec. I); DLAV-SE adds the visual stream and is the uncited one | Verdict sentence 2; M02 body; slot note; short ("an audio-visual precedent goes uncited"); LinkedIn |
| 6 | accept | The no-align row (Table V) and the α sweep (Table IV) exist; the terms are not separated | Verdict last sentence |
| 7 | accept | "label-matched" undefined | M02 paragraph reworded |
| 8 | accept | Table IV α = 0.3 (7.92/2.36/1.08/0.71) against setting 2 (7.96/2.26/1.07/0.76); λ held in Table IV unstated | Question on Table IV, marked as reviewer inference |
| 9 | accept | "three wiki ids" in cutoffs values | extra.json and both audits: "three entries" |
| 10 | accept | Follows from 1 and 3 | linkedin.txt rewritten (1,298 characters) |

Counts: 10 accepted, 0 in part, 0 rejected (finding 1's encoder remark not adopted).
