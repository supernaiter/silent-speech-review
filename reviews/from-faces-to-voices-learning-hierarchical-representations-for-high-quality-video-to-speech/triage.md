# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The no-hierarchy variant keeps the face cues, targets and guidance (Table 4); V2SFlow Table IV: rectified flow to DDIM 3.780 to 3.596 UTMOS, 28.5% to 28.9% WER. | M06 evidence rewritten; the decoder-attribution inference removed; M06 ahead rests on design (0 of 38 prior systems), with the system-level lead stated as not decoder-specific; Verdict, slots note |
| 2 | accept | V2SFlow Table I 28.5% (voice from video); HiCoDiT Table 1 29.41%. V2SFlow's recognizer is its ref. [40], not stated as Whisper, so the line says "its own recognizer". | M02 State of the art; slots M02 sota |
| 3 | accept in part | The counts are mention counts in the main text, as the Appendix states. | slots matched set to null for M02/M05/M06 (no count in the table); the body keeps "name" wording; Appendix unchanged |
| 4 | accept | §5.1 is the subjective evaluation; on LRS2 the target's WER is 0.16 points lower. | The claims bullet now quotes the Abstract: true for MOS and UTMOS, not for LRS3 WER, 0.16 points on LRS2 |
| 5 | accept | (40.115-39.013)/39.013 = 2.8%; face-identity removal gives 40.751. | Verdict and M05: 2.8%; 40.751 added |
| 6 | accept | HiCoDiT Table 1: 29.41% against 30.37%. | Verdict first sentence; standing.today |
| 7 | accept | w/o Prosody removes the stage and mapper; V2SFlow w/o cp removes only the pitch input. | M02 evidence |
| 8 | accept | LipVoicer uses its own recognizer; SLD-L2S Table 1 AUTO-AVSR: 20.62% against 27.73%. | Claims bullet |
| 9 | accept | No lexicon or language model. | M07 row: None, not applicable |
| 10 | accept in part | The header keeps "Kim, J.-H."; the reference renderer abbreviates given names at spaces only, so reference 1 shows "Kim, J."; the .bib carries the full given names. | Header unchanged |
| 11 | accept | The diffusion list also includes RobustL2S. | "3 diffusion, among them [2] and [7]" |
