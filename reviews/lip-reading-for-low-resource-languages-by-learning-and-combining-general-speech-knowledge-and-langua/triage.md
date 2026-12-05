# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (critical) | applied | arXiv v2 Appendix B, Tables 14-17: 59.74 / 64.92 / 56.96 / 58.57% WER with a 3,448 h English encoder and a residual connection; 60.40 / 65.25 / 59.90 / 59.45% without LMDecoder (notes a1-a12) | Verdict, verdict.short and position, M03 section, M12 margins, Questions (59.74% question removed), version fields, verification_status |
| 2 (high) | applied | Published in-scope list of the M02 table excludes SimulLR; LiRA and Ma et al. 2022 added; AV-HuBERT excluded with reason; one design per study | M02 Usual approach (12 prior: 7 / 3 / 2), slots.json, Appendix M02 with both recall values, audit keys of this review |
| 3 (high) | applied | Ma et al. train ES/PT/FR also on CMU-MOSEAS (Tables S12, S14, S16); Italian test 309 videos, 0.5 h (S9.3) against 0.4 h (Table 1); 58.7% is the 864 h row | Verdict, M03 (Italian named as the like-for-like pair, 864 h row), M12 ("same tests" removed), Questions |
| 4 (high) | applied | Yeo et al. Tables 1, 3, 4 (152 h, 46 h human-labelled, 3,448 h; 60.40%); Kim et al. 2024 Sec. 3.3 and Table 7 (5,512 h, 4,545 h); ICASSP 2024 | M02 and M03 State of the art lines, audit SoA metrics |
| 5 (medium) | applied | Sec. 3.2 cites [19,20,22,52]; MVM Fig. 1 and MABM Sec. 1 method passages read | Verdict credits Sec. 3.2; M02 names two more cited memory designs and AKVSR as [concurrent] (Appendix); method-section read entries added |
| 6 (medium) | applied | Sec. 4.4: ASR Pre-train lacks both the memory and quantized speech units, decoder on MLS | M02 section wording |
| 7 (medium) | applied | Sec. 5.1 (1.7 points over AV-HuBERT; LRS2 video-text framing); App. A.1.1 (656 h of LRS2 and LRS3 audio-text) | Claims-outrun bullet 2 |
| 8 (medium) | applied | Sec. 4.4 and Sec. 4.2 disclose re-implementation and no LM; Table 3 78.31% vs Ma et al. Table S13 71.5% | Claims-outrun bullet 1 |
| 9 (medium) | applied | Per-study decisions recorded in the M12 table; Gimeno-Gomez and Martinez-Hinarejos 2022 added (bootstrap 95% intervals, Sec. 6.7) | M12 section (5 of 7, confirmed), slots.json, Appendix M12 |
| 10 (low) | applied | Spanish VSR fine-tuned from an English-pretrained model (IberSPEECH 2022, Sec. 6.4); [concurrent] count 8 from the published include set | M03 (4 of 7), Appendix M03, new reference |
| 11 (low) | applied | Sec. 4.2 (no external LM) | M07 table cell and note ("judged in M03") |
| 12 (low) | applied | arXiv v2 carries Appendices A and B | Version wording replaced in notes.json and the component review JSON; arXiv v2 URL and SHA-256 recorded |
| 13 (low) | applied | AAAI 2022 presentation | MVM first public 2022-02 in refs |
