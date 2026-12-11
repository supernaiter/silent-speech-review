# Triage: on-creating-a-brain-to-text-decoder (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Jo et al.'s random-input floor comes from pretrained BART/T5 decoders; the target's 0.13 row is BENDR + character CTC with no language model (Secs. 4.3-4.5). | Verdict sentence 1 (no "cannot be told apart"); M12 paragraph says the floor does not transfer and the paper lacks its own random-input run; standing prior_best |
| 2 | accept | The LLM conclusion rests on results discarded in Sec. 5; the encoder conclusion rests on BENDR/EEG-Conformer runs with diverging losses, not the negative-CTC runs; the source decoder reaches 9.1%/23.8% WER on the same recordings (quoted in Sec. 4.1.2). | Verdict last sentence; M12 paragraph rebuilt around the baseline weaker than its source; LLM point moved to "claims outrun" |
| 3 | accept | SemKey Table 2: prior models without teacher forcing reach 11.90 standard BLEU-1, against SemKey's 8.98; SemKey leads on content recall (2.71% vs 0.04%). | M06 State of the art line; M06 table cell; notes s4 |
| 4 | accept | Brain-to-Text '24 report, Sec. 1: the competition "officially ended on June 1, 2024"; "the top entrant achieved a 5.8% word error rate". | Verdict sentence 1; standing prior_best; notes b2, b3 |
| 5 | accept | The quoted sentence comes from the journal version only. | Quote removed; M12 now cites only the 14.2/15.5 values, which are the same in both versions |
| 6 | accept | Sec. 5: "A negative CTC indicates that some probabilities ... computed using log softmax, are positive." | M06 sentence now credits the authors' own diagnosis, with no calc marker; notes t27 |
| 7 | accept in part | Nonzero BLEU with 0.0 ROUGE is inconsistent under BLEU-1/ROUGE-1, but the variants are unstated, so it is raised as a question rather than as a finding. | Questions for the authors |
| 8 | accept | The only real-time wording describes EEG as a technique (Sec. 1); no decoder latency is claimed. | M13 set to not applicable; extra.json verdicts |
| 9 | accept | Process wording in the JSON values. | extra.json verification_status reading/open_items reworded |
| 10 | accept | en.task, vocabulary, key_result and limitations were empty. | Filled via fill_row --en |
| 11 | accept | Other ZuCo decoders outside the collection exist (e.g. BELT). | M06 Usual approach ("among them") and Appendix ("in the searched collection") |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
