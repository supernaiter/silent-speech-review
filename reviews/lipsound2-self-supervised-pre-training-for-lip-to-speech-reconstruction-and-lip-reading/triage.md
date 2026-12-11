# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv 2307.16584, Table VI (GRID 33 speakers, unseen): AV2A-MelSpec-S + modality dropout (GT audio) 1.45 / 0.342. arXiv 2305.14359, Table 2: Proposed Speech* ESTOI 0.373, PESQ 1.437 with reference speech based voice control, 15/8/10 split (Sec. 3). LipSound2's ESTOI is not the highest today. | Verdict sentence 1; M03 State of the art; slots M03 sota; verdict.json standing.today; extra.json and M03 audit state_of_the_art; two references added |
| 2 | accepted | arXiv 2306.15464, Table VII re-scores the 2021 system at 1.37 / 0.568 / 0.289. | Verdict sentence 1; standing.prior_best; M03 evidence |
| 3 | accepted | The PESQ variant is unstated. ESTOI rows copied by the target (0.227, 0.198) equal the re-scored values in arXiv 2306.15464 Table VII. The test split has 10 unseen subjects, and no repeated runs are reported. | M03 evidence now rests on ESTOI (0.363 against 0.289), names 10 unseen test speakers with one run each, and calls the PESQ lead self-scored; standing.basis |
| 4 | accepted | Target Sec. II-C reviews audio-visual self-supervision for retrieval and synchronization ([23], [68]). | M03 section: boundary clause stating that ahead holds within video-to-speech |
| 5 | accepted | Lip2Wav reports WER via the Google speech-to-text API; Mira et al. use a GRID pre-trained recognizer (Sec. VII). In the audit, the 290 dated prior studies exclude the 52 date-unresolved and 6 undated ones. | M06 Usual approach reworded (fine-tuning on generated speech is the distinguishing design); Appendix states that the 58 are not among the 290; M06 audit note |
| 6 | accepted | Ma et al. 2022, Table 3: 8.1% mean CER with LRW+LRS2+LRS3+AVSpeech. | M06 State of the art; slots M06 sota; extra.json |
| 7 | accepted | Process wording in verification_status. | extra.json and <slug>.json verification_status.open[0] |

Counts: 7 accepted, 0 accepted in part, 0 rejected.
