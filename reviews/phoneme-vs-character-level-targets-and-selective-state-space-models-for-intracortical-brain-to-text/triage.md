# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | BIT App. C, Table 4: T15 validation PER RNN 9.64%, BIT-TFS 8.87%, BIT-All 7.12% (prior, 2025-11). BIT-All's self-supervised pretraining may include unlabelled validation recordings (App. A.4), so the matched no-extra-data anchor is BIT-TFS 8.87%. | Verdict sentence 1; standing (prior_best, today, basis); "The baseline" bullet; M06 audit state of the art; linkedin.txt |
| 2 | accept | LightBeam Sec. 3.4.2 fine-tunes the LLM on training plus validation sentences; Table 3 "No NWP Fine-tuning" gives 7.26%. Anchor changed to 7.26%; ratio now 2.9 times. | Verdict; standing.today; M07/M08 state-of-the-art lines and cells; M07/M08 audits; linkedin.txt |
| 3 | accept in part | Transformers lead on validation PER (BIT Table 4) and on the hidden test with the same decoder (LightBeam Tables 1-2: 4.44% vs 5.77% public). The suggested "by more than 1 WER point" is right for public (1.33) but the private gap is 1.88; the text gives the public pair only. | M06 state-of-the-art line and cell |
| 4 | accept | Authors' own pair is 0.51 PER to 2.92 WER (Sec. 5), ratio about 5.7; selection could explain up to about 2 of the 5.09 points. Direction still holds. | Phonemes-versus-characters bullet |
| 5 | accept | Recomputed: Welch t = -2.01, df 6.5, p = 0.088. | Significance bullet names Welch's t-test |
| 6 | accept in part | Rule statement and the authors' stated reason (official baseline LM, Sec. 4.2) added; BIT's 5-gram plus OPT on T15 named and read (App. C). The review does not call it "the strongest" because its WER on the same condition is not compared. | M07 section; M07 audit read entries |
| 7 | accept | Ambiguous "its best system". | Verdict sentence 2 |
| 8 | accept | Willett 2024 and POSSM used T12 data. | linkedin.txt; M06 section notes T12 |
| 9 | accept | arXiv v1 dated 2026-07-29; window stated with exact dates; Khanday moved out of the M08 prior read entries. No label changes. | Appendix; M08 audit |
| 10 | accept | Khanday's 23.80% is greedy without LM; the target's 13.39% CER is after rescoring. | M08 state-of-the-art line |
| 11 | accept | Single participant (T15), attempted speech, official partitions (Sec. 2.2). | Row en fields via fill_row --en |

Counts: 9 accepted, 2 accepted in part, 0 rejected.
