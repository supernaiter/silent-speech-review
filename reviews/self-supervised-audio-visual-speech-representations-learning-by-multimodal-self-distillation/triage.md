# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | u-HuBERT Table 15 is a Large model pre-trained on LRS3+VoxCeleb2, fine-tuning variance only, so it cannot carry an "ahead on result" verdict for a Base model with 30 h. Kept `ahead` under the design rule: 0 of 10 prior in-scope studies use a momentum teacher (audit decisions), the deciding priors were read, and the teacher ablation supports it (Table 2). The lip-reading margin is now stated as one run per cell. | Verdict sentence 2; M03 evidence and verdict paragraphs; M03 table note; verdict.json/position; u-HuBERT reference removed |
| 2 | accepted | AV-HuBERT Large reaches 44.8% at 433 h unlabelled and 30 h labelled (arxiv-2201.02184 Table 1); VATLM's 48.0% is listed in USR Table 4. | Verdict sentence 1 ("best Base-size result"); M03 concurrent sentence; standing basis; notes p10, s4 |
| 3 | accepted in part | USR 2.0 reports 36.2% (Table 2), so 36.0% still stands. Added to `standing.basis` only, because of the body-length cap. | verdict.json standing.basis |
| 4 | accepted | Table 1: face input gains at 0 dB and below; lip input at 30 h ties at -10 dB and is worse at every other SNR. | M03 evidence sentence |
| 5 | accepted | Table 1: AV2vec-MLM 26.8 vs 28.0 (-10 dB, 30 h), 23.4 vs 25.0 (433 h); ASR 5.6 vs 6.1. | Claims bullet rewritten; Verdict no longer calls it the strongest overreach |
| 6 | accepted | Sec. 4.2 says 5-6 times; Sec. 4.1 says the baseline starts from the released 4th-iteration checkpoint. | Training-cost bullet |
| 7 | rejected | By the gate's own count the body was 6,881 characters (allowed up to 7,000). After the other edits it is 6,947. | – |
| 8 | accepted | The 10 include a cued-speech study and visual-input studies with audio-derived targets. | Verdict; M03 Usual approach |
| 9 | accepted in part | The gate requires every prior read in the shared topic table to be cited when a slot is `ahead`, so Du-IN stays cited. It is now labelled as an intracranial study outside the population. LiRA, Afouras and Perfect Match are folded into the "read at the matching passage" list. | Appendix |
