# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Défossez et al. Appendix A.7: Brennan word-level top-10 35.9% (words in train) and 9.7% (words absent); Table 1 test vocabulary 148; Sec. 2.5 "no identical sentences across splits". Not matched to the target (vocabulary, split, decoder differ), but a word-level measure exists. | Verdict sentence 1; verdict.json standing (prior_best, basis) and short; claims-outrun bullet on Sec. 4.2 "consistent with Meta's formulation"; notes d4-d6, t29 |
| 2 | accepted | Zhang et al. 2026 (arXiv 2605.24524) Table 24: Brennan EEG, 388 candidates, R@10 7.21% (Dense-TCNN) and 3.47% (exp-dilated) against 2.58% chance, "near-chance regime". | Verdict; M06 State of the art; standing.today; new reference; notes z1-z3; M06 and M12 audit read entries |
| 3 | accepted | Gaddy and Klein 2021 (arXiv 2106.01933) Sec. 2: "residual convolution blocks followed by a transformer with relative position embeddings"; the 2020 EMNLP model is an LSTM. | M06 Usual approach now cites Gaddy and Klein 2021; 2020 reference removed; notes t16, gk1; M06 audit read entry |
| 4 | accepted in part | Rule met (5 of 24, Jo et al. read); reason added. Recount of chance-level reporting among the 24 not done. | M12 verdict sentence |
| 5 | accepted | Rannaleet et al. 2026 (arXiv 2607.18345) abstract: synthetic EEG "significantly improves AAD performance" (p < .05); listening EEG, attention decoding. | M03 State of the art limited to prior work plus this [later] gain; "(2025 search)" removed; M03 audit decision and state_of_the_art key; new reference; notes r1 |
| 6 | accepted | The sentence is an inference, not arithmetic. | M03: "is unlikely to gain", calc marker removed |
| 7 | accepted | No chance-level WER is reported for a closed 84-sentence set. | M12 rewording ("consistent with memorized transcripts", "gives no evidence of signal") |
| 8 | accepted | Baseline 26.6-26.9% depending on tokenization; validation distribution not reported. | Verdict "matches, within a point"; short "matches"; standing basis; extra.json frequency_baseline |
| 9 | accepted | Process wording in verification_status. | extra.json open_items shortened to substance |
| 10 | accepted | Krishna et al. used acoustic ASR models, which shows the decoder design was not new, not the EMG origin. | M06 sentence reworded per the suggested fix |

Also changed for length: BrainECHO and the same group's [later] study dropped from the body (standing no longer cites them); one item under "What the field needs next" and one question removed.
