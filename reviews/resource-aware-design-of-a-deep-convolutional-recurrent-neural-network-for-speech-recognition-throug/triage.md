| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Segment classification with reference boundaries has a prior (Potamianos and Neti 2000, "toy problem"), and fewer than three earlier sequence-decoding TCD-TIMIT recognisers are in the collection, so a `behind` audit cannot meet the rule; the Usual-approach cell was corrected instead (option b). | slots.json M12 field and note |
| 2 | accepted | Harte and Gillen 2015 has no source text in the collection; the target calls the visual baseline HMM-based "classification" (Sec. 4) and gives its reason for skipping decoding (Sec. 3). The baseline-protocol point is now worded as an inference and both statements are credited. | Verdict; claims-outrun bullet; verdict.json short and standing; linkedin.txt |
| 3 | accepted | Abdelaziz and Kolossa 2014 weight coupled-HMM stream likelihoods with scalar exponents from hand-designed reliability measures, with the MLP trained on oracle weights. The M06 reason now says the idea predates the paper and that the verdict is standard because the gain is shown once without matched noise training. | Verdict; M06 section; slots note |
| 4 | accepted | Talaat and Hassan 2025 is a 10-word MIRACL-VC1 task. The M13 cell is now "–", and the text uses Ryumin et al. 2023 (an AVSR recogniser timed on a mobile i7, Abstract) plus SwinLip GPU timing. | slots M13 sota; M13 section; audit state_of_the_art key; refs |
| 5 | accepted | Whisper-Flamingo Table 3 lists LP Conformer at 1.9 with no audio-only value. | M06 State of the art line; Appendix; audit |
| 6 | accepted | The zero FLOP count comes from keyword matches; the tier is relabelled, the uncovered synonyms are listed, and the target's reference 21 is credited. | M13 section; Appendix; slots tier; audit tier |
| 7 | accepted | 0.49 is the 40 dB difference against concatenation (Table 3); the Fig. 6 value of 76.16 is noted. | M06 section |
| 8 | accepted | Two of the four Table 3 systems are single-stream. | M13 section |
| 9 | accepted | Sec. 4 processes the midpoint frames of all intervals; no-insertion is now marked as an inference. | claims-outrun bullet |
| 10 | accepted | Rephrased as "described as retrained". | M06 section |
| 11 | accepted | The unsupported clause was dropped from the Verdict and from standing.basis. | Verdict; verdict.json |
| 12 | accepted in part | Process wording was removed from the Appendix and JSON tiers. [17] SwinLip and [16] Ryumin stay because the M13 `ahead` gate requires every prior read in the published topic table to be cited; both are now used in the M13 State of the art line, not listed as padding. Talaat 2025 was removed. | Appendix; refs |
