# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | MRI2Speech v2 Table IV: 15.18% WER is speaker M4 in an LJSpeech voice (F5 15.25, M5 17.32); own voice 65.65%; 10% of each speaker's samples held out (Sec. III); text route. Not the target's task or metric. | Verdict sentence 1 rewritten (no WER as "today"); M06 State of the art names the conditions of both values; M06 table cell and slots `sota` set to "–"; `standing.today`, extra.json and audit state_of_the_art key updated; notes s8-s10 added; Appendix lists the paper as read at Table IV. |
| 2 | accepted | Target Sec. 2.3: FC-DNN from [9-11], CNNs [12, 13], recurrent [12]; [5] here = target ref. [9], FC-DNN with consecutive frames. | Verdict and M06 Usual approach now credit only the stacked-frame input to [5] and the network types to the group's ultrasound work (Sec. 2.3). |
| 3 | accepted | Yu 2021 Sec. II-B: "4 were used for validation and 2 for testing" of 92 sentences; mean over F2, F3, M2, M3. | Verdict adds "on other test sentences"; M06 State of the art names the speaker set and the 2 test sentences per speaker; note s11. |
| 4 | accepted | Toutios 2016 uses the same midsagittal USC rtMRI; one setting definition across slots. | M05 usual approach "Midsagittal rtMRI (1)". |
| 5 | accepted | Sec. 2.3.3 hypothesis and Sec. 3.2 "having multiple images as input is advantageous"; Secs. 4-5 credit recurrence. | Verdict sentence 4 credits Sec. 3.2 and limits the overreach to Secs. 4-5; note t45. |
| 6 | accepted | Abstract and Sec. 1 make the novelty claim. | Verdict sentence 1 opens "As the author claims (Sec. 1) and the Appendix confirms". |
| 7 | accepted | The upper-bound point is the reviewer's reasoning. | "should be read as an upper bound". |
| 8 | accepted in part | Wu 2022 is EMA, outside the population; it stays cited because it is an earlier entry of the topic table recorded as read. | Appendix states it is an EMA waveform-output comparison outside this population. |
| 9 | accepted in part | The gate counted 6,845 characters with the table; the evaluator's count was over 7,000. Trimmed anyway. | One duplicate question and one redundant sentence removed, bullets shortened; body now 6,694 by the gate count (6,898 raw text). |

Counts: 7 accepted, 2 accepted in part, 0 rejected.
