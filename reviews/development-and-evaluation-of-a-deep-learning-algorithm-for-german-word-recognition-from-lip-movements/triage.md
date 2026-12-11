# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Krone et al. 1997 (25 German letter-word classes, one speaker, 69.63% visual-only test, Sec. 6.2), Talle and Wichert 1999 (same letter-words), Duchnowski et al. 1994 (German alphabet spelling, visual-only up to 72%) and Meier et al. 1997 (German spelling, speaker-independent tests over 7 speakers) checked in their source texts. A phrase search ("German alphabet", "German speakers" and similar) also found Shdaifat and Grigat 2005 (100 German city names, 10 speakers, speaker-dependent, 41% video-only, Sec. 3), so the prior count is 7, not 6. | M11 audit (candidates, counts, usual approach, read entries); Verdict; M11 section; table M11; Appendix; verdict.json standing.prior_best and basis; short; linkedin.txt |
| 2 | accept | With the corrected priors, the new element is German word classification from web video with held-out speakers; Momeni et al. 2020 (web video) and Meier et al. 1997 (speaker-independent tests) rule out a first demonstration. | M11 section, closing paragraph |
| 3 | accept | arXiv 2505.13784 Table I: GLipsR 45.20 for "MTL: M & GLipsR & LRW"; 41.47 is the GLips-only baseline. | M11 State of the art; Verdict; standing.today; M11 audit state_of_the_art |
| 4 | accept | arXiv 2205.14295 Table 1: LRS3 face 34.6 vs lip 40.3 WER (433 h, lip-derived targets). First public 2022-05, so it is [concurrent], not [later]. The 172-decoder count is labelled "before 2019-09" and the Appendix says the later interval is not classified beyond the deciding prior. | M05 State of the art; table M05 field; Appendix; M05 audit slug keys |
| 5 | accept | Sec. 3: face-crop training accuracy rising linearly to 69.69% at 5000 epochs, lip crop saturated at 98.62%. | M05 section |
| 6 | accept in part | Tables 1 and 2 sum to 38,361, not 38,391; no Dataset B test count; the Abstract range 69-72% omits LAB 73.47%. The "wirklich" point is not added: Sec. 4 discusses Dataset A, where the word has 159 clips (4%, Table 2). | New bullet under "Where the claims outrun the evidence" |
| 7 | accept in part | Clips are cut at Vosk timestamps from the audio (Sec. 2.1) despite the aim of audio-free input (Sec. 1); padding by repeating the last frame (Sec. 2.2) can encode word duration (marked as the reviewer's inference). M04 added to "What the field needs next". The clinical-use clause was not added, to keep the body within length. | Claims-outrun bullet; What the field needs next; table M04 |
| 8 | accept | Text now says "LRW (ACCV 2016)", matching the reference. | M02 section |
| 9 | accept | LinkedIn rewritten: English comparison as "tasks with hundreds of classes or full sentences"; earlier German work updated. | linkedin.txt |
| 10 | accept in part | Table M06 now says a small 3D CNN (8-32 kernels, Sec. 2.3), smaller than word-level front ends of its time; verdict unchanged, no section. | slots M06 |
| 11 | accept | Plan file written. | <slug>.plan.json |

Counts: 11 findings; 7 accepted, 4 accepted in part, 0 rejected.
