# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The 10.73 dB rerun is a reproduction offset that runs in the thesis's favour, not a run spread. SENSE Table 1 gives ±0.06 dB over five seeds for the same model on held-out sentences, and the 0.31 dB lead exceeds it. | Standing set to "new best" on reported numbers. The 0.55 dB argument is removed. Copied baseline, one reported run and the scoring doubt are kept as separate reservations (Verdict, M03, verdict.json basis). |
| 2 | accepted | 10.44 dB (SENSE) is worse than 9.87 dB. No later N400 held-out-sentence MCD below 9.87 is in the population. | Verdict "today", M03 State of the art, M03 table cell, verdict.json `today`. |
| 3 | accepted in part | Rule (b) applies to the LaBraM encoder: the matched split and metric, a lead beyond the known spread, repetition by the DoRA variant and by the unseen-both test set, and deciding priors read. SENSE Sec. 4 says extended training of this baseline gave "no further gains". The subject adversary stays standard; it is in the prose only, because M03 carries one verdict. | M03 is now ahead. The 225k-iteration argument is replaced by the SENSE statement. Read priors from the topic tables (Du-IN, Oneata et al., Wand and Schultz 2014) are cited in the Appendix, as the gate requires. |
| 4 | accepted | The thesis defines Mel-Corr as Pearson x100 (Sec. 6.4). The SENSE rerun gives 26.53. The ratios run from 1.6 (50.78/32.03) to 2.6 (83.48/32.03), not "doubling" everywhere. | Verdict now cites 1.6 to 2.6 times. The Sec. 8.2 sentence now rests on the split overlap and the 0.69 dB worsening on new sentences. M12 now says "uninterpretable" and adds the MCD doubt. |
| 5 | accepted | The thesis gives no test-set definition (search of the text) and says "around 15 subjects" (Sec. 6.1). | New claims-outrun bullet. The split question is folded into the first question for the authors. |
| 6 | accepted | FESDE retrains VLAAI ("The baseline model was trained for 68 epochs", Sec. 3.2). ICASSP 2025 trains FESDE for 100k iterations. SENSE is [concurrent]. | M12 Usual approach now covers the two prior N400 decoders. SENSE is moved to the State of the art line. |
| 7 | accepted | KBS 2023 (arXiv 2021-10); Neurocomputing 2025 (online 2024-11). | Appendix wording. |
| 8 | accepted | The arXiv comment for 2609.37601 reads "Accepted at NeurIPS 2026". The arXiv title of 2509.26301 has "Pretraining-Downstream". | refs.json, .bib, References. |
| 9 | rejected | Clayton et al. 2020 has a regression model that predicts vocoder features (Sec. 3, "Regression ... Vocoder Feats."), which is acoustic output inside the inclusion rule. | Appendix says why it stays. |
| 10 | accepted | The 15-of-17 count covers encoder initialisation only. | M03 table cell: "Encoder trained on the target corpus (15 of 17 prior); no subject adversary (17 of 17)", with no separate count column. |

Counts: 8 accepted, 1 accepted in part, 1 rejected.
