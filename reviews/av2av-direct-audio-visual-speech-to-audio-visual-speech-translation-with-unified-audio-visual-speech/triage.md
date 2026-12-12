# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Target Sec. 4.3 initialises the translator from the group's A2A model and adds about 12,000 h of parallel speech; AV-TranSpeech Table 4 uses CoVoST distillation; the zero-shot design is u-HuBERT's (Abstract). No matched condition supports a result-based ahead. | M03 set to standard (text, slots, extra); SOTA line now the matched 10 h pair (39.8 vs 21.5) with the data confound named; table SOTA cell "–"; Verdict sentence 3 and short rewritten. |
| 2 | applied in part | MAVFlow (arXiv 2503.11026, ICCV 2025) Table 3: 26.97/31.33/23.43/24.97 vs AV2AV 26.57/31.27/23.24/24.51; Goncalves et al. (arXiv 2412.16530, ICASSP 2025) Table 3: En-Es 35.18 vs 35.13, abstract 9.2% lower LSE-D. Both checked in their arXiv HTML. TransFace not added: its text was not checked and, as the evaluator notes, it takes audio input and reports the reverse directions, so it changes no verdict. | standing.today filled; Verdict sentence 1 and M08 State of the art name both [later] works; both added to References; Appendix lists them. |
| 3 | applied | Target Sec. 4.2 (ASR following [11]); AV-TranSpeech Table 2 caption (beam 10); target Sec. 3.2 (12,000 h). | Verdict sentence 1. |
| 4 | applied | Target Suppl. Sec. 7: LRS3-T built by converting transcribed English text into target-language speech. | Synthetic-references bullet. |
| 5 | applied | Table 5 rows C2 and C4: LSE-C 8.14 vs 7.91, LSE-D 6.68 vs 6.65, FID 3.56 vs 3.18. | Renderer bullet. |
| 6 | applied | Target Sec. 2.1, refs. 15-19. | M08 usual-approach table cell. |
| 7 | applied | Target Table 1 is titled AV2A (speech output). | M08 SOTA cell labelled speech output, LRS3-T En-Es, 200 h. |
| 8 | applied | En-It 25.41-16.33=9.08; En-Pt 22.66-12.35=10.31 (Table 2). | Verdict sentence 4; Appendix wording changed to "also read in full". |

Counts: 7 applied, 1 applied in part, 0 rejected.
