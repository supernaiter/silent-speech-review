# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Metzger et al. 2023 Methods: "We used a CTC loss function during training to enable the RNN to learn mappings ... without alignment"; Willett et al. 2021 figure legend: "These templates are used to initialize the hidden Markov models (HMMs) for sentence labeling." Target Introduction contrasts itself with CTC. The detector-level novelty holds; the HMM labels in Willett et al. are set before RNN training. Sun et al. 2020 and Willett et al. 2023 were not added (same CTC point, already made through Metzger et al. 2023). | Verdict ("ahead only for detectors"); M02 paragraph; Appendix boundary priors; M02 audit boundary_priors and read_fulltext; refs; slots M02 note; verdict standing basis |
| 2 | accept | The audit classifies 12 of 24 prior detectors. | Verdict; verdict.json standing.prior_best |
| 3 | accept | Gaddy and Klein 2020/2021 and Lee et al. 2023 align to a separately voiced production of the same text. | Verdict; M02 paragraph |
| 4 | accept | Target § Evaluation on unperturbed data gives 95.1%/95.2% against oracle 95.0%/95.1% for P3 in the text. | M02 paragraph; claims-outrun bullet; Questions; verification_status.figure_values |
| 5 | accept | Abstract "<1% absolute decrease"; Simulation A "<1% absolute change" for all DTW-based procedures; Discussion "nearly oracle level performance". | Verdict (attributed to the authors); M02 paragraph (plain DTW also within 1% under jitter); verdict.json standing.paper |
| 6 | accept | Angrick et al. 2024 title "Real-time detection of spoken speech"; error measured "with respect to the actual spoken speech". | Verdict; M02 State of the art; slots M02 sota; notes p8; M02 audit state_of_the_art |
| 7 | accept | Stuart et al. 2022 label cue windows (Sec. II.D); target scores against annotated audio. | slots M06 sota set to "–"; M06 State of the art line says no matched result |
| 8 | accept | Overt cued syllables; P3 result in text. | en fields via fill_row (mode, task, key_result, limitations, speaker, session) |

Counts: 7 accepted, 1 accepted in part, 0 rejected.
