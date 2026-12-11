# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Whisper-Flamingo Table 3 (arXiv:2406.10082) has "Fine-tuned w/ noise, Beam 1 ... 1.0 / 0.86"; AVGER trains on a 1:1 noisy/clean mix (p. 6). Llama-AVSR (arXiv:2409.12319, 2024-09, [concurrent]) reports 0.95% / 0.77% (Table 1, Sec. 4). | Verdict sentence 1; verdict.json standing (below the best), short; Appendix standing line; new reference Llama-AVSR; notes w9, la1, la2, t33; audit read entries; linkedin.txt |
| 2 | accept | LipGER Table 1: LRS3 test-real, Auto-AVSR first pass 1.2, LipGER 1.1. | M07 State of the art line; notes l3 |
| 3 | accept | Summed Table 1 noisy WER: AV-HuBERT 51.2, AVGER 47.0, UADF 39.7; cuts 8.2% and 22.5%. | Verdict sentence 4; linkedin.txt |
| 4 | accept | M2S-AVSR Table III: 0.65% only with synthesized multi-view data, 0.68% on real data. | Verdict sentence 1; linkedin.txt |
| 5 | accept in part | The 270 h + 1 h figures fit the 408 h pretraining and 30 h training-validation sets (p. 5), so a wording slip is likelier; the N-best mismatch stays. The question to the authors stays. | Verdict last sentence; first claims-outrun bullet; short no longer names test clips; notes t32 |
| 6 | accept | GER column (33.6/13.6/4.4/2.3/1.31) is not in UADF Table 6. | linkedin.txt |
| 7 | accept | Metrics (p. 6): "a higher WERR signifies a greater improvement relative to the GER approach"; Table 1 WERR is relative to AV-HuBERT (1.45 to 1.10 gives 24.1). Against GER the clean gain is 16.0%. | New claims-outrun bullet; Verdict sentence 4; notes t31 |
| 8 | accept | M03 and M06 have no section; reclassified as incidental (table only). M12 set to not reported: whether the copied columns share the authors' noisy files is not stated. | extra.json changed/incidental; slots M12 |
