# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sharma et al. 2019 score frame accuracy of a standalone visual detector (Table 1); the standing compares keyword accuracy behind a gate. The later population was screened by date, not ranked. | Verdict sentence 1; verdict.json standing.today set to "no later result on this measure", basis reworded; M06 and M12 State of the art lines drop "best" and "gap is open"; audit state_of_the_art_<slug> note says "example, not a ranked best" |
| 2 | accept | Sec. 3.2: around 90% audio-only, around 82% audio-visual at 50 dBA. | Verdict sentence 1 names the audio-only detector and "8 points worse" |
| 3 | accept | The abstract and Sec. 4 say "comparable with audio-only VAD, for a shopping mall background noise"; the 50 dBA loss is in Sec. 3.2 only. | Claims bullet 1; notes t26 |
| 4 | accept | The 65 dBA reading is contradicted by "around 75% ... for both" and withdrawn by the authors in Sec. 4. Label scoring would undo only the explanation of the 50 dBA loss. | Verdict sentence 4; M12 section keeps only the 50 dBA explanation |
| 5 | accept in part | Design labels added for the three cited works outside the collection from the descriptions in Navarathna et al. 2010 (Liu and Wang; Sodoyer et al.) and Sharma et al. 2019 (Almajai and Milner 2008, decision fusion). Their own scoring protocol is not established: Sharma et al.'s 97.66 / 74.68 is Sharma's re-run of the DCT2008 method on GRID, not Almajai and Milner's own evaluation. So the M12 denominator stays 7 labelled, and the Appendix now states why the 5 outside works are unlabelled. | M06 counts (13 prior, fusion 5, visual-only 5); Appendix M06 and M12; audits; notes x3, x4 |
| 6 | accept | Rivet et al. 2007 (Sec. 1) describe Iyengar and Neti 2001 as a lip-motion detector switching a recogniser's microphone; Navarathna et al. 2010 describe Libal et al. 2007 as real-time embedded visual speech activity detection. DOIs checked (10.1109/RATFG.2001.938917, pp. 101-105; 10.1109/MMSP.2007.4412866, pp. 255-258). Verdicts unchanged. | M06 Usual approach (2 live gates of 13); M13 cell "Mostly offline; earlier live gates"; Appendix (live runs 3 of 13); refs iyengar2001vision, libal2007embedded; notes x1, x2 |
| 7 | accept | The source text for Almajai and Milner 2009 (AVSP) and Rivet et al. 2007 (separation) is not in the collection. | The Appendix gives the label sources (6 of 8 checked in the paper text, 2 from recorded descriptions); the audits carry label_sources |
| 8 | accept | No count supports "simplest". Rivet et al. used one speaker (Abstract). | M06 paragraph; notes r3 |
| 9 | accept | Sec. 2 names "other speech-like noises close to the microphone"; Sec. 3.1 does not describe the content of the mall recording. | Verdict last sentence; claims bullet 2; notes t25 |
| 10 | accept | The values are stated in the Sec. 3.2 text; Fig. 7 gives per-speaker bars. | M12 Usual approach |
| 11 | accept | Process note in JSON. | extra.json and <slug>.json: verification_status.reading removed; open_items reworded |

Counts: 10 accepted, 1 accepted in part, 0 rejected. Standing unchanged: no shared measure; standing.today is now null-equivalent ("no later result on this measure").
