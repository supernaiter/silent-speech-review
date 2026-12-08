# Evaluation findings: decisions

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Sec. 3.3: "audio-only targets perform best (See supplemental materials)"; Sec. 5.5 gives the ambiguity reason; AV2vec tests only audio-visual teacher variants (Sec. 4.4). | M02 body credits the authors; "disagree" removed from Needs next; new question on the supplement; notes t96, t97. |
| 2 | applied | Second "433h 1280s 5e-4 BASE" row sits above the Large rows; Sec. 5.6 says smaller rates than 5e-4 help the Large model, implying a Large 5e-4 run with no labelled row. | Row-gap argument dropped from Verdict, M12, verdict.json and slots; M12 now says the row is probably mislabelled (inference); question reworded; notes t101. |
| 3 | applied | data2vec (target ref [7], Baevski, Hsu, Auli et al., ICML 2022, first public 2022-02) is the objective's source; AV-HuBERT, Robust AV-HuBERT, u-HuBERT share Hsu. | Verdict and M03 name data2vec as same-group prior and the audio-visual boundary; Appendix states it; notes t100, t102. |
| 4 | applied | arxiv-2202.07428 (2022-02) pre-trains an audio-visual fusion transformer contrastively before ASR/VSR/AVSR fine-tuning. | M03 prior 9 (contrastive 4); usual approach now contrastive 4 of 9; cell, slots, audit, extra, Appendix updated; reference added. |
| 5 | applied | AV-HuBERT, Robust AV-HuBERT and u-HuBERT have the same structure as the [concurrent] RAVEn/AV2vec entries. | M02 prior 13 (shared-encoder pre-training 3); inclusion rule names that design; cell 6 of 13. |
| 6 | applied | Base gain grows 13% to 18% with unlabelled data (Table 1); Sec. 5.1 "begin to diminish" is about size and data generally. | M03 sentence rewritten; attribution removed. |
| 7 | applied | USR 2.0 Table 5 counts encoder, decoder and feature extractors; target 325M is encoder size. | 503M/325M contrast replaced by "an encoder of the same depth and width". |
| 8 | partly applied | USR 2.0 fixes seed 42 (App. A.5); three seeds only for Table 13; Huge trained on LRS2+LRS3 labelled; "no LM" unsupported. SynthVSR 16.9% uses synthetic video, a different data condition, so 17.6% stays with its conditions named. | M12 SOTA line, cell and audit metric qualified; "no LM" removed. |
| 9 | applied | AV2vec teacher consumes clean audio and video; noise added to student audio; its AV-HuBERT lip baseline 47.1 against 51.8. | "same target design" removed from verdict.json and slots; M03 adds noise and baseline conditions; notes c12-c14. |
| 10 | applied | BRAVEn rows sit under "Large, LRS3+Vox2" marked not shared-parameter. | Verdict and M03 state 1,759 h and separate per-modality models; "or LM" removed. |
| 11 | applied | Tie is at 1,759 h unlabelled; at 433 h unlabelled AV-data2vec leads. | Verdict condition completed. |
| 12 | applied | Abstract sentence quoted with its qualifier. | Verdict quotes "under all settings with the same amount of data and model size". |
| 13 | applied | Large uses the same update schedules; A-data2vec drops modality dropout (Sec. 5.4). | M02 says "for AV-data2vec" and "drops modality dropout"; the Fig. 3 "all"/"almost all" line was cut for length (notes t99 kept). |
| 14 | partly applied | RAVEn's own 2.7 makes the Large 30 h ASR result a tie. The 33.1 copy-error origin is an inference left out. | Claims bullet 2 adds the tie. |
| 15 | applied | Robust AV-HuBERT and AV-HuBERT report no spread; only u-HuBERT does. | "below u-HuBERT's practice"; Appendix names both same-group priors without spread. |
| 16 | applied | VATLM arXiv 2022-11 is [concurrent]. | Labelled [concurrent] in claims section. |
| 17 | applied | DOI 10.1109/ICASSP40776.2020.9054253, pp. 2143-2147 (also target ref [27]). | refs.json, References, bib. |
| 18 | applied | Process wording. | "2 by title" removed; matched_tier uses the standard label; extra.json open items rephrased; audit tiers "term search, screened". |
| 19 | applied | AV2vec ablation uses an audio-visual teacher. | Condition added to the M03 ablation clause; Needs next rewritten. |
