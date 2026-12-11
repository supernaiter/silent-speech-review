# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Table 2 lists VATLM Large 1,759 h / 30 h at 31.6%; USR Table 4 lists AV-data2vec at 30.8% (concurrent); Base rows favour RAVEn. The result lead beyond run spread holds only for Large / 433 h. | M06 rebased on rule (a), by design; the 30 h sentence was replaced; Verdict sentences 2-3, slots M06/M12 notes and extra.json were updated |
| 2 | accept | Lip2Wav Sec. 5 and Tables 2-3: off-the-shelf recogniser transcribes synthesised speech (GRID 14.08%, TCD-TIMIT 31.26%). LipSound2 Sec. I names CMLR. | Absence sentence narrowed to mapping into the latent space; Lip2Wav added as a deciding prior (reference, audit read, Appendix boundary); LipSound2 scope corrected |
| 3 | accept | Table 5 fold 01: Base 433 h 71.2 vs 78.2, Base 1,759 h 58.1 vs 61.2, Large 433 h 77.3 vs 78.1, Large 1,759 h 48.1 vs 47.5. | Verdict last sentence restricted to the best model; the bullet gives the Base 1,759 h pair and the fold margins |
| 4 | accept | USR Sec. 3 uses pseudo-labels; Whisperer Sec. 1 says 680k h weakly labelled audio and Sec. 4.2 says the encoder is fine-tuned for two epochs. | Verdict "today" clause, State of the art line, standing.today and M06 sota cell |
| 5 | accept in part | The condition is made explicit (Large encoder, decoder stage limited to 433 h LRS3, no pseudo-labelled VoxCeleb2, no LM). "New best" is kept within that condition; 24.4% with self-training stays in the sentence. | Verdict sentence 1; standing.task and basis |
| 6 | accept | RAVEn arXiv v1 (2022-12-12) Tables 1-2 give 33.1 / 28.2 / 24.9 (downloaded and checked); v2 posted 2023-04-04. | Claims bullet rewritten; question removed; verification_status settled |
| 7 | accept | Ma et al. Table 2 LRS3 SDs 0.2-0.5 over ten runs. | "six times" dropped; spread stated as 0.2-0.5 |
| 8 | accept | Sec. 3.1 names 53k h unlabelled pre-training; Sec. 4 names only the fairseq repository. | Verdict and claims bullet reworded |
| 9 | accept | Crossref gives pp. 2456-2464 for Sheng et al. | Pages added; Appendix wording changed |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
