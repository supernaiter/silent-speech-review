# Triage of the evaluation (18 findings)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Table 1: Conformer baseline 2.64% / 11.89% beats Shi et al. Table 3 row (d) 3.5% / 14.8%; the confound holds for the Transformer rows only | Verdict sentences 3-4, verdict short, M12 paragraph, slots M12 note |
| 2 | applied | Sec. 4.2 and the Table 1 caption state the comparator's LM rescoring and extra front-end data; Ma et al. Tables 3-4: LRS3 cell LRW 157 h + LRS3 v0.4 438 h, LRS2 cell LRW 157 h + LRS2 224 h; Sec. 4.1 gives 433 h for LRS3, the training partition is not named | Verdict last sentence, claims bullet 1, slots M03 and M07 notes, Questions |
| 3 | applied | Concatenation 85 of 124 and 0 contrastive uses of 124: the designs differ from the usual approach; "ahead" fails on one corpus without spread for the new parts | M06 and M02 closing sentences; Verdict credits the bottleneck (0 of 124) |
| 4 | applied | Table 4: CL added to WL 3.03 to 2.88 / 13.92 to 13.35 (Transformer), 2.13 to 2.04 / 9.53 to 8.97 (Conformer); Sec. 4.1 states only that hyper-parameters are tuned on validation | M02 paragraph, slots M02 note; pair choice moved to Questions |
| 5 | applied | 72 counts stated-SNR mentions; at least 114 give one value per condition | 13-components M12 row, Appendix M12, M12 audit design label |
| 6 | applied | Target Secs. 1-2 cite Lee et al. 2020, Goncalves and Busso 2022, Mercea et al. 2022 (audio-visual cross-attention) and Korbar et al. 2018, Morgado et al. 2021 (contrastive alignment) | M06 usual-approach line, Appendix M06 and M02, audit notes |
| 7 | applied | Target reference list: Hu et al. 2022a (arXiv:2203.14838) in the contrastive-alignment list; Zhang et al. 2022 shares five authors with Zhu et al. 2022; VATLM (arXiv:2211.11275) by co-author Zhu, 2022-11 | Appendix same-group line |
| 8 | applied as a note | The MLCA-AVSR review's novelty sentence and in-encoder tally omit GILA (2023-05, prior for MLCA); this review is unaffected | Hand-off for a separate correction |
| 9 | applied | Kim et al. Table 1: AV-HuBERT noisy pre-training 5.8% N-WER against 4.9% for their design (16% relative); 1.2% clean exists in the same table, so the clean value was removed | M06 state of the art, slots M02 and M06 sota cells |
| 10 | applied | Sec. 4.2 concedes the gap to self-supervised results (1.96% vs 1.2%, 3.10% vs 2.6%) | Compute bullet removed |
| 11 | applied | Of the 4 uses, only Sterpu 2020 stacks layers, and all are one-way | Verdict sentence 2, M06 usual approach |
| 12 | applied | Table 3: IR adds 6.0% and 5.7% clean, 15.90 to 15.06 N-WER (5.3%) | M06 paragraph |
| 13 | applied | 124 is an absence count over keyword matches | Slots M02 field and matched set to no count; Appendix M02 |
| 14 | applied | LRS3 v0.4 is speaker-independent (Ma et al., Table 3 caption); the open point is whether the 1,200 utterances were held out of training | Questions |
| 15 | applied | Duplicate chronology words removed from reference notes | refs.json |
| 16 | rejected | Optional; the body is at its length limit, and the review already names the correct source of the 5.8% cell | none |
| 17 | applied | Question log entries pointed to removed ids and gave code conditions that are not entries | notes.json questions rewritten; code statements removed |
| 18 | applied | Shi et al. Sec. 3.1: fine-tuning for 30K / 100K steps; GILA trains for 60K steps (App. A.5) | Questions |

Counts: 16 applied, 1 applied as a note for another review, 1 rejected.
