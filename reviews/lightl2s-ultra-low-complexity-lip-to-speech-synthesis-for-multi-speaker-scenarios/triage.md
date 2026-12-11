# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | That none of the 40 priors states an operation count shows only that no budget was reported. The positive basis is Table 1: the three earlier systems measured on the same footing need 14.62, 29.55 and 32.34 GMacs. The evaluator's "four" includes NaturalL2S (34.23), which is [concurrent] (arXiv 2025-02). The authors' "first attempt" wording (§1) is now credited to them. Parameter counts and run times do not place any prior under 1 GMac. | Verdict sentences 1-2 ("shown under"); M13 body and verdict line; audit M13 deciding-priors note; standing basis; linkedin.txt |
| 2 | accept | The 43.4-point gap used LipVoicer's own scorer. Under Auto-AVSR the gap is 64.8 - 20.62 = 44.2 points, 3.1 times. | M06 State of the art |
| 3 | accept | 20.62% is LipVoicer (2023) re-scored in the SLD-L2S Table 1; SLD-L2S's own system scores 30.22%. | M13 and M06 State of the art; M06 table cell |
| 4 | accept in part | LipVoicer Sec. 4 computes the face embedding with ResNet-18 and also runs a lip reader at inference. That face encoder is an auxiliary input under the inclusion rule, so LipVoicer keeps the mobile lip-encoder label; the Appendix and audit now say why. | M06 body; Appendix M06; audit note |
| 5 | accept | Added why the Zipformer, 0 of 40, does not earn ahead: it is an off-the-shelf ASR encoder whose evidence is one ablation row with no spread. | M06 body |
| 6 | accept | FastLTS Abstract: "which shows equivalent performance to 3D-CNN-based counterparts"; its speedup comes from non-autoregressive decoding. | M06 body; reference note |
| 7 | accept | FastLTS Sec. 5.5: "We use the Chemistry Lectures speaker ... to do the comparison". | M13 body; audit note |
| 8 | accept in part | The asterisk and the §4.1 attribution are now credited to the authors, and the finding targets the §4.2 MOS sentence. DiffV2S has a video-derived embedding [9] and NaturalL2S none [10] ([concurrent], same group); both are now cited. Rejected: "ground-truth SECS 0.71". The Table 1 ground-truth row "3.59 0.71 – 7.63 –" gives WER 0.71 and no SECS, and SLD-L2S also lists ground-truth WER 0.71. | Claims-outrun bullet 1; references |
| 9 | accept | SLD-L2S arXiv v1 is 2026-02, inside the six-month window. | Audit M06 state_of_the_art timing; audit M13 concurrent_reports |
| 10 | accept | SLD-L2S source text: "Copyright © 2026, Association for the Advancement of Artificial Intelligence". | Reference 4 container |
| 11 | accept | Process note removed. | Reference 1 note |
| 12 | accept in part | LipAdapter Table 1 reports 21.2% against LipVoicer's 21.4% under LipVoicer's scorer. Recorded in standing.today; not added to the body, to stay within the length limit. | verdict.json standing |

Also removed to stay under 7,000 characters: the LSE-C ceiling bullet and the separate "first attempt" bullet (its content moved into M13).
Counts: 7 accepted, 5 accepted in part, 0 rejected outright (one sub-point of 8 rejected).
