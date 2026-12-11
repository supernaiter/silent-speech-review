# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 2: lip video from scratch, speaker 006, 62.1 to 68.2 (6.1 points) is the largest degradation; sEMG 006 is 4.8. | Claims section, per-speaker bullet |
| 2 | accept | Table 2 sEMG adaptive 46.9 / 54.1 / 65.8 for speakers 001 / 002 / 005 against 2024 mono-speaker 0.372 / 0.395 / 0.409 CER (different recognizer and test). The epochs bullet now reads as an inference, with no calc marker. | Verdict sentence 1; standing.prior_best; claims bullet on epochs |
| 3 | accept | Both systems are scored on the same test utterances. Our comparison treats the bootstrap errors as independent, and the paper reports no paired test. | Verdict sentence 3; short; slots M03 note |
| 4 | accept | 3.2 / 60.8 = 5.3%. Nothing shrinks from scratch to the fully pretrained encoder under either figure. | Verdict sentence 4 |
| 5 | accept | Active speaker detection is not speech-content decoding. Perceived-speech decoders (LibriBrain phonemes and keywords, EEG speech perception; concurrent MEBM-Phoneme, auditory-evoked EEG benchmark, ECoG perception dataset, image-viewing EEG-to-text) are excluded because the target is a production study. Prior N is now 10 (static 3, difficulty-based 5, synthesis 2) and concurrent is 4. The design count stays 0 of 10. | Audit decisions and usual_approach; Usual approach line; Verdict; Appendix; extra.json; slots; MEBM-Phoneme reference removed |
| 6 | accept | Audit: 23 structured-record matches (22 unique studies; the two target records count once), 66 main-text-only, 1 from the reference list, 1 from a concurrent paper read for run spread = 91. | Appendix counts |
| 7 | accept | Gaddy and Klein 2021 (fixed phoneme loss weight 0.1) and the 2024 system (phone loss weight 0.5) weight every frame equally. | Usual approach line now opens with the task default |
| 8 | accept | No same-task comparator exists. | slots M03 sota set to "–"; State of the art line names the target as the only CER on this test (Appendix) |
| 9 | accept | These sentences contain no arithmetic of our own. | Markers removed from the State of the art line and the epochs bullet. Verdict sentence 1 keeps its marker because it converts the 2024 CER fractions to percent and gives a range. |
| 10 | accept | Cosmetic. | slots M03 field "(of 10 prior)" |
| 11 | accept in part | Per-speaker mean 2.7 verified. Weighting toward the three-session speakers follows from the session counts in Sec. 3. Body length forced dropping the "no subset" clause. | Claims bullet on 3.2 vs 3.6 |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
