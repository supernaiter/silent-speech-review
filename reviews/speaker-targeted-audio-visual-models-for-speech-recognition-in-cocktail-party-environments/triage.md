# Triage: Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Khan and Milner 2013 (Interspeech, Sec. 4) and 2013 (AVSP, Sec. 4.4), and Khan et al. 2015 (Sec. 5) recognise the separated target with a recogniser, which meets the inclusion rule; Khan 2015: GRID, 0 dB, male target and female masker, 72% accuracy. The AVSP 2013 paper was also included. Journal versions of Nakadai, Shao and Barker were merged as versions. | Population 3 to 6; Verdict; M06 usual approach; Appendix; slots M06 n/matched; audit M06 slug keys; standing prior_best |
| 2 | accept | Nakadai 2003 Sec. 4 trains acoustic models on ADPF-separated recordings. | M06 usual approach rewritten (four separate first, two clean-trained) |
| 3 | accept in part | Mixture-trained audio-only DNN recognition credited to Weng et al. 2015 from its bibliographic record; its text is not in the collection, so no number from it is used. The ahead verdict is reworded as a first demonstration of target-lip input to a recogniser trained on the raw mixture, and the inference sentence was removed. | M06 verdict paragraph; Appendix; refs; verification_status |
| 4 | accept | Shi et al. 2022 Table 2: 2.9% WER, LRS3 433 h, one secondary utterance at 0 dB. A further check found MoHAVE-Large 2025 Table 5 at 2.3% under LRS3 speech noise at 0 dB, which is now the today figure. The evaluator's DOI for Shi et al. (2022-227) is wrong; Crossref gives 10.21437/Interspeech.2022-99. | Verdict; M06 and M03 state of the art; slots M06 sota; audit sota keys |
| 5 | accept | standing.today was null. | verdict.json and the slug verdict copy: today filled (2.3% LRS3, 2.9%, 3.5% LRS2) |
| 6 | accept | Sec. 3.3: audio-only models have 4 layers, so the 3.6% identity result (audio-only B) and the 4.4% AV result have equal depth. | Verdict now names further adaptation training (Sec. 2.2); size bullet replaced by the capacity point in M06 |
| 7 | accept | Sec. 1 compares the code to i-vectors [4]; speaker codes [7]-[10] are cited separately. | Verdict wording |
| 8 | accept | One sentence added: no earlier AV recogniser took an identity input, but the one-hot code does what known-identity model selection did; standard kept. | M03 verdict paragraph |
| 9 | accept | Recall now uses 5 seeds not built by this search (the earlier topic table's pre-2016 members and the two Khan studies): 5 of 5. | Appendix; audit known_item_recall slug key |
| 10 | accept | Sec. 3.1 states only the mixing and length rule. | Baseline bullet now says "presumably" |
