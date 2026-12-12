# Triage: investigations-on-end-to-end-audiovisual-fusion

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Gergen et al. 2016 (Sec. 4, Table 3): GRID, speaker-dependent 51 word HMMs, NOISEX babble 0-15 dB, turbo decoding 88.43% fixed and 92.81% dynamic weights at 0 dB; Abdelaziz and Kolossa 2014 (Sec. 5, Table 1) same corpus and noise. Connected-sentence decoding at 0-15 dB versus pre-segmented words at -5 to 5 dB, so "no shared measure" stands with a corrected reason. | Verdict sentence 1; standing.basis; short rewritten; Gergen 2016 and Abdelaziz 2014 added as references and read priors |
| 2 | accept in part | Gergen 2016 Table 1 confirms the weight ratio 4.00 (clean) to 0.06 (0 dB babble). The design claim still holds: none of the 92 earlier recognizers measures reliance post hoc inside a jointly trained network (Appendix), and the topic table files such measurements under M06. `ahead` kept, with the earlier stream-weight evidence, the informal WLAS observation and an explicit justification added. | Verdict sentence 3; M06 section paragraph on the known effect and the verdict line; slots note |
| 3 | accept in part | Table 4 all-level audio 1.87, 1.89, 1.88, 2.05; video 5.37, 5.54*, 5.65*, 6.27*; Sec. 5 "acoustic saliencies, however, behave differently". The speculative confidence explanation was not added. | Verdict sentence 4; Adaptation bullet |
| 4 | accept | Table 3 caption marks significant gains with *; clean rows unmarked; Sec. 6 does not say whether clean was tested. | Verdict; Clean-audio bullet |
| 5 | accept | Paired tests across speakers can be significant below the between-speaker SD. | Clean-audio bullet reworded |
| 6 | accept | 2020 Sec. 4: "Intermediate fusion (figure 2a) is our baseline from [3]". | Verdict; standing.today |
| 7 | accept | Babble experiments of Petridis 2017 are in Sec. 5.2. | M06 section |
| 8 | accept | Target Sec. 4.2: "confirming the related observation in ref. [14]". | M06 section |
| 9 | accept | Wand and Schmidhuber 2020 Table 1 already compares fixed-weight late fusion on this split. | What the field needs next (M03 item narrowed) |
| 10 | accept | 2020 Table 1 is clean-audio training; babble never used for training (2020 Sec. 5). | M06 State of the art line; slots M06 sota cell |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
