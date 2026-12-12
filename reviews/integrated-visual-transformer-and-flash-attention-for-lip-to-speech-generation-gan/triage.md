# Triage: integrated-visual-transformer-and-flash-attention-for-lip-to-speech-generation-gan

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The CN-CVS corpus paper (ICASSP 2023, doi:10.1109/ICASSP49357.2023.10095796) could not be obtained. Its title frames it for visual-to-speech synthesis, but whether it trains a synthesizer is open. It is now counted as an unclassified prior work. | M01 Usual approach; Appendix population (35 prior works, 33 classified); M01 and M06 audits; extra.json population and verification_status |
| 2 | accept | Both Table 4 rows are one run each, so run spread is a second possible source of the gap. | Verdict sentence 3; first claims-outrun item |
| 3 | accept | Kefalas Table IV row "End-to-end WGAN (2022) [20]" is Mira et al.'s system. The footnote marks the Lip2Wav row as Google API. | Mira et al. added as ref; Verdict; M06 State of the art; slots M06 sota; M06 audit state_of_the_art metric; Appendix note |
| 4 | accept | The target names no GRID speakers or split. VCA-GAN Sec. 4.3.2 gives 5.83% under its own ASR. | Verdict sentence 1 ("split unstated, presumably VCA-GAN's four speakers"); M06 State of the art; verdict.json standing task and prior_best; extra.json standing |
| 5 | accept | The banned words were in the slot notes. | slots.json M07 and M08 notes |
| 6 | accept in part | The source read here (VCA-GAN Sec. 4.1) gives 33 speakers. No text read here gives 34 talkers. | Claims-outrun item now reads "VCA-GAN uses its 33 speakers" |
| 7 | accept | Yadav et al. is outside the 54 merged systems. | Appendix population sentence; "33 classified" in body and Appendix; audits |
| 8 | accept | The target places Swin both over local features (Attention mechanisms) and over image patches (Implementation details). | Verdict sentence 2 ("read as self-attention over the clip's local features") |
| 9 | accept | The Ablation experiment text gives 52.17%; Table 4 gives 52.71%. | M06 paragraph "(text: 52.17%)" |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
