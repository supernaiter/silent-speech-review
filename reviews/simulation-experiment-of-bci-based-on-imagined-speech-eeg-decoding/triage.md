# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | LipNet arXiv v1 2016-11-05; target v1 2017-05-22; more than six months apart, so prior under the review's own window. | M06 section ("LipNet, a prior lipreading system (2016)"); reference 5 note and JSON timing without the concurrent tag. |
| 2 | accepted | Krishna et al. 2019 (arXiv:1908.05743, Sec. 5) used CTC on real EEG of spoken and heard sentences; Willett et al. 2023 (Results) report 23.8% WER on 125,000 words with an RNN trained with CTC; Card et al. 2024 (Abstract) report 2.5% WER. | M06 State of the art rewritten; Verdict; standing.today; M06 audit state of the art and reads; Appendix; three references added. |
| 3 | accepted in part | Rule now stated in the M06 section and Verdict (0 of 29 would meet the design rule; novelty judged across signals; no held-out brain data for a first demonstration). Deep Speech is named through the target's Sec. II-C rather than as a reference; Bashivan et al. not added because it was not read and is not needed for the verdict. | M06 section; Verdict. |
| 4 | accepted | The paper describes its input (Sec. III-A); the cell is filled, so not_reported is wrong. | slots.json M05 standard. |
| 5 | accepted | Sec. II-A: "we describe the EEGnet with assumption that EEG signal segment has the shape of 118 channels and 50 time samples". | Claims-outrun item; M05 cell "Table I assumes 118"; notes t28. |
| 6 | accepted | Full sentence in Sec. V. | Claims-outrun item quotes it in full. |
| 7 | accepted | The recycling follows from Sec. III-A (only the 30 trials enter the synthesis); Sec. III-C states only that the test set is generated before training. | M12 Usual approach sentence. |

Counts: 6 accepted, 1 accepted in part, 0 rejected.
