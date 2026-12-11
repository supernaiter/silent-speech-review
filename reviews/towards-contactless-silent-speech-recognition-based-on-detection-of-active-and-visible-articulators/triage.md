# Triage: Towards Contactless Silent Speech Recognition (IR-UWB radar)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | WiHear Sec. 5.1: "exploit MIMO beamforming techniques to locate and focus on the mouth" (authors' TMC copy). One of 3 priors isolates the articulator spatially; none gates the nearest echo in range. | M06 Usual approach, M06 verdict (WiHear named as closest prior, range gating vs beam), Appendix M06 counts (range-gated 0 of 3; spatial 1 of 3; whole-response 2 of 3), slots M06 field and note, M06 audit usual_approach and verdict keys. `ahead` kept under the narrowed design. |
| 2 | accept | Lee et al. 2023 Table 2: short-template CLEAN + MD-DTW, upper radar, 51.59 / 42.68 / 43.15 / 61.46 against FERASEC + DNN-HMM 86.47 / 81.59 / 88.95 / 96.88; Sec. V-D "only 51.59%". | M06 State of the art (now the 43.15 vs 88.95 pair; 91.1% kept as single-participant), M06 verdict (88% on 10 digits, 45.8 points behind on 25 words), Verdict clause "held on 10 digits only", slots M06 sota and note, M06 audit state_of_the_art key, notes s12, s13. |
| 3 | accept | Lee 2023: 25 words, leave-one-out over 20 repetitions; Sec. IV reimplementation 88% on the 10-word task. | Verdict first sentence and standing.today give the larger task and the 88% reproduction. |
| 4 | accept | Wagner 2022: "our results currently apply to vocalized recordings"; Amini Digehsara 2022 records radar and audio together, mode not stated. | M05 State of the art ("on vocalized words"), M05 closing sentence ("mode not stated"); notes s14, s15. |
| 5 | accept | Holzrichter 2009 (isca-holzrichter09-radar): signatures "under silent speech conditions", no recognizer. | M05 verdict clause with citation; reference added; Appendix M05 line; M05 audit read entry (passage). |
| 6 | accept | "label-matched" undefined; 61.4% is the authors' own baseline, not prior work. | M06 verdict reworded as the authors' own comparison. |
| 7 | accept | Target Sec. 4: EMA 80-97% on 25 words; NAM 93.5% on 24 utterances. | Claims bullet on comparison; notes t34, t35. |

Counts: 7 accepted, 0 accepted in part, 0 rejected. Standing unchanged (first of its kind); today's figure now carries its conditions.
