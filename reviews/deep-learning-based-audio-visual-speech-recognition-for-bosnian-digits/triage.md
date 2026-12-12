# Triage: Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Lu and Li divide distinct utterances 80/20 (Sec. 3.2); Jeon and Kim, Sensors 22(20), validate on held-out repetitions 21-30, 51-60, 81-90 (Sec. 4.1); Jeon and Kim, Sensors 22(8), evaluate in an environment different from data collection with augmentation on training data only. 3 of 6 meet the condition the target fails; unstated divisions are now "not stated", not "none". | Verdict; M12 section (now behind); slots M12 (n 6, matched 3); Appendix M12; M12 audit slug keys; extra.json; reference to Jeon and Kim 2022 Sensors 22(8) added |
| 2 | accepted | The paper adds noise to all recordings (Methodology); what is missing is a condition in which audio alone errs. | Verdict; slots M06 note |
| 3 | accepted | "Successful" is undone by the 100% audio ceiling; the leak undoes "evaluate the performance of the model on unseen data" (Results and Discussion). The order is inferred from the 75-clip test set and is now worded as an inference. | Verdict; M12 section; short; slots M12 choice |
| 4 | accepted | 92.90/98.17 are the clean end of the café sweep; at 0 dB audio 55.77%, audio-visual 91.16% (Table A3b). | M06 section |
| 5 | accepted | Lu and Li divide distinct utterances without augmentation; the target's division over augmented copies favours it. | verdict.json basis and short; M06 section |
| 6 | accepted | The [later] Assamese digit study (CNN with LSTM) reports 83% (Table 5). | Verdict; M06 State of the art; standing today; references |
| 7 | accepted | Wording "with source text" removed from the text and JSON. | Verdict; M12 section; extra.json; Appendix |
| 8 | accepted | The M12 count now uses the design condition (3 of 6) with the split 1 train/test, 1 train/validation, 4 not stated given in the Appendix. | slots M12; Appendix |
| 9 | accepted | The Conclusion plans more words and subjects, not a release. | What the field needs next |
| 10 | accepted | The sentence is in Results and Discussion and refers to Table 2. | Claims section |

Counts: 10 accepted, 0 in part, 0 rejected.
