# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SynthVSR Sec. 4.5: "achieves the WER 27.9% (28.4% w/o language model"; Table 2 rows 36.7 / 28.4 (no LM) / 27.9 (LM). | M03 State of the art now 36.7% to 28.4% without LM; audit and extra updated; notes l3. |
| 2 | accept (option 2) | SIFLip Sec. 4.2 calls its 0.79 a CER, while its LipNet row (4.8) is LipNet's WER; LinProVSR names no split for 0.99% WER. | 1.011% kept as the lowest later figure with a stated metric and split; SIFLip 0.79 and LinProVSR 0.99 named in M12 State of the art, standing.today, Appendix; refs added. |
| 3 | accept | Margam Sec. 4.1.1 random 255 per speaker; Table 3 ch-CTC 3.2. | Verdict sentence 1 says "protocol" and gives the best character-level prior (2.9%); M12 text notes word-level output and 3.2%; standing.basis reworded. |
| 4 | accept | Wand and Schmidhuber 2017 Abstract: "untranscribed target speech data", GRID subset. A widened term run (untranscribed, unannotated, semi-supervised, self-training, pseudo-label, unsupervised training) also found Ngiam et al. 2011 (unsupervised feature learning on unlabelled audio-visual data). Re-screening the prior set found 67 perception, neuroscience or non-recogniser records and 2 duplicated versions; removed. | Population 262 → 193; recorded paired only 187; unlabelled video 3; generated 3; joint loop 0. Text, table, Appendix, audit, extra, slots updated; "departs from all six". |
| 5 | accept | Luo et al. 2023 Table 6 / Sec. 4: 9.59% to 6.99% with untranscribed target video, GRID unseen speakers. | M03 State of the art reworded; reference added. |
| 6 | accept | Sec. 3.3 (P2FA from audio), 3.4.3 ("pre-given duration"), 5.1.3 ("duration of the synthesized data is unknown"). | Verdict and claims bullet now state the inference from these sections, marked as our inference. |
| 7 | accept | 32,669 - 8,415 = 24,254 paired training sentences; 1 - exp(-24,254/64,000) = 32%. | M12 adds the 32% baseline overlap; 8,415 marked as own arithmetic. |
| 8 | accept | Procedure tag. | "(rule a)" removed. |
| 9 | accept | Process wording. | Appendix M12 recall clause reworded. |
| 10 | accept | No count behind the cell. | M07 usual-approach cell set to "–". |
| 11 | accept | Online 23 Dec 2021, issue 2022. | Text uses 2022, matching the reference; audit year 2022. |

Counts: 11 accepted, 0 in part, 0 rejected. Standing unchanged: below the best at publication (2.71% vs 1.3% WER) and today (1.011%).
