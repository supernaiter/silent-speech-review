# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | SVTS (Sec. 2.1) has a 3D convolutional stem feeding a conformer for video-to-speech; within ultrasound-to-speech 0 of 39 holds. `ahead` kept as the first working transfer to ultrasound (lead over the recurrent variant on all five sessions and TaL80), with SVTS cited and the ultrasound boundary justified. | Verdict; M06 section; Appendix M06; audit M06 cross_signal_prior; refs |
| 2 | accept | Zheng 2023 Sec. 4.3 reports 4.110% WER on natural vocalized recordings. Count now 5 of 6. | Verdict; M12; Appendix; slots M12; audit candidate and dated_counts |
| 3 | accept | Table 1: 3D-CNN gives 100.00/98.47/100.00/98.67/99.28 (overall 99.26), identical to Conformer-U2S on every day. Three of six baselines collapse; the re-implementation point is reworded as a possible shared-pipeline problem; question added. | Verdict; M12; Questions; verdict.short |
| 4 | accept | Per-day margins over the skip variant: smallest 0.65 points (Day 3); TaL80 1.59 points; one run each. | M06 section |
| 5 | accept | Named the undone conclusion: the Sec. 1 claim that 16% and 31% WER demonstrate natural sounding, intelligible speech. | M12 section |
| 6 | accept | TaL 2021 Table 6: tongue-only TaL80 56.5% on a different split. | Verdict; standing basis |
| 7 | accept in part | Zheng et al., ACM MM 2024 (doi:10.1145/3664647.3680770) added as a prior without source text (denominator 39). Its recognizer scoring was not checked against a source, so it is left unclassified. | Appendix; audit M06 candidates; M12 dated_counts |
| 8 | accept | Crossref: ICASSP 2023, doi:10.1109/ICASSP49357.2023.10096920. | refs.json |
| 9 | accept | Crossref: pp. 157-162. | refs.json |
| 10 | accept | Note shortened to "Target. Proceedings paper." | refs.json |
| 11 | accept | "12-point difference" changed to "the difference". | verdict.json standing.basis |
| 12 | accept | Reworded to "more precedent than 'relatively little attention' suggests". | Claims section |
| 13 | accept | Mandarin study: "three 1D convolution layers" over the frame sequence; recount to 14 of 34. | M06 usual approach; Appendix; slots; audit |

Counts: 11 accepted, 2 accepted in part, 0 rejected.
