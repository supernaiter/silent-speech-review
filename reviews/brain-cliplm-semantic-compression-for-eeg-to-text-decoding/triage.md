# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv v1 (2604.16370v1, sha256 694a1173...f805) checked: Sec. 2.1 describes 12 ZuCo 1.0 readers, a 128-channel BioSemi recording, 48 electrodes, 318/40 sentence split; Sec. 2.5 five-fold cross-validation; Sec. 3.1 stage-1 Top-5 42.5% at 100 words and 51.2/31.8/19.4% at 50/200/500; Sec. 3.2 a pool of 200 sentences with the same 67.55/85.00% values; Table 1 chance 0.5% and the 28.4% row labelled Wang and Ji; Sec. 3.4 permutation test, 13.2% permuted Top-5. | Verdict sentences 1 and 5; M06 stage-1 paragraph (factor-of-2.7 sentence dropped); new v1/v3 and permutation bullets; Questions 2-3 replaced; M03 slot note; standing in verdict.json; extra.json fixed_version; notes v1a-v1j. |
| 2 | accept | Table 2: CoT only 52.3% without retrieval; 52.3 - 28.4 = 23.9. | Verdict sentence 4; linkedin.txt. |
| 3 | accept | ETER Table 2 and abstract: recall@5 up to 55.55% (Task 3, at least 7 keyword sets); 37.5% is Task 1 with at least 5. | Verdict, M06 state of the art, standing prior_best, M06 audit state_of_the_art, ETER reference note, linkedin.txt. The BLEU-1 standing clause was dropped from the Verdict. |
| 4 | accept | GLIM (arXiv 2505.17099, 2025-05) frames decoding as summarizing core meaning on ZuCo; BELT (2309.12056), BELT-2 (2409.00121), SEE and C-SCL are full-sentence reading-EEG decoders. None decodes a keyword set; ETER stays the only prior with that target. | Prior population 10 -> 15 (full sentence 14 of 15; seq2seq 11, LLM 3, retrieval output 1, RAG 0); Appendix, slots matched, audits (outside-collection list, usual approach, design counts), GLIM cited in Verdict and M06. |
| 5 | accept in part | Jo et al. (prior, 2024-05) Table 2: 11.6 BLEU-1 free-running, 11.8 on random input, against the 17.0 the target reprints. Added as a clause; the two reviews now agree. | Table 3 bullet in claims-outrun; reference added. |
| 6 | accept | The 30-participant benchmark pools are 400, 300 and 349 (Sec. 3.4); TSR (407) belongs to the 12-participant set. Chance 1.25-1.67%. | Verdict, chance bullet, verdict.json, linkedin.txt. |
| 7 | accept | Neither cell is on the same task and condition. | M06 and M07 state-of-the-art cells set to "–"; comparisons kept in the text. |
| 8 | accept | SemKey decodes sentiment, topic, length and surprisal, with no content words. | M06 concurrent sentence, Appendix, reference note, notes c5. |
| 9 | accept | The DOI resolves to "EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer". | Reference 6 title; the arXiv title is kept in the note. |
| 10 | accept | Sec. 3.4 states chance is computed from pool size but gives no value; v1 Table 1 gives 0.5%. | Chance bullet. |
| 11 | accept | M07 design is reported (Sec. 3.3.2) and appears in 0 of 15 earlier studies; the library overlap is a confound, not a missing report. M02 is now backed by a body sentence (Sec. 3.2, vocabulary source). | M07 verdict ahead (design; deciding prior El Gedawy et al. read, ETER read for M06); M02 sentence in M06 section; extra.json verdicts. |
| 12 | reject (outside this review) | Concerns the BLEU Trap work directory, which this triage does not edit; the date 2026-03 is correct here. | Reported to the coordinator. |
| 13 | accept | Same corrections as 2, 3 and 6. | linkedin.txt rewritten. |
