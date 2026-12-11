# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | BP-GPT (arXiv 2405.07840, 2024-05) aligns an fMRI prompt to a text prompt with a contrastive loss (Fig. 2 caption) and decodes it with GPT-2 trained to rebuild text from that prompt (Sec. 3.1); GPT-2 fine-tuning is optional (Sec. 3.2). It is a prior inside the population. | M07 changed to standard; new design bin (1 of 15) and generator bin 7 of 15 in the audit, Appendix, slots and extra.json; Verdict, M07 section, short and linkedin.txt rewritten; BP-GPT read and cited. |
| 2 | accepted | Table 1 ablation rows are in-domain only; Sec. 3.3 / Fig. 2B have no ablation. | M07 section: "On the in-domain folds ...; the held-out-story test (Sec. 3.3) has no ablation." |
| 3 | accepted | Sec. 4 states the alignment phase is crucial; Table 1 corrector-only row 0.100 / 0.035; its input is not stated. | Claims bullet now quotes the authors' position, uses the 0.100 to 0.195 step, and says why it does not separate brain information from topic learning; new question on the corrector-only input. |
| 4 | accepted | BrainMosaic Table 3: SR 0.4296 vs 0.4640, NR 0.3865 vs 0.4423, TSR 0.4158 vs 0.4431. | Verdict names the SR subset and "another task"; M07 State of the art says all three subsets; standing.today says other task and signal; notes s3, s4. |
| 5 | accepted | Défossez et al. train contrastively toward frozen wav2vec 2.0 latents (Introduction); BP-GPT contrastive alignment to a text prompt. | M02 section names MapGuide, BP-GPT and Défossez; training-target count 2 of 15; Appendix says M02 uses the M07 population and why Défossez is cited outside it. |
| 6 | accepted | Fig. 2 caption gives a paired t-test without naming pairs; Table 1 stars are against random. | First claims bullet rewritten as suggested. |
| 7 | accepted in part | Tang et al. score 200 null sequences generated without brain data (Results). Three earlier listened-speech decoders with such controls were not established, so M12 stays standard. | Claims bullet: the baseline's source scored brain-free null sequences, dropped here. |
| 8 | accepted | Table 1 labels the row "Adapter Only (Phase 1)" without stating the decoder. | Verdict no longer credits fine-tuning; M07 says "presumably the pretrained corrector"; question added. |
| 9 | accepted | Follows from 1 and 3. | linkedin.txt bullets rewritten. |

Counts: 8 accepted, 1 accepted in part, 0 rejected.
