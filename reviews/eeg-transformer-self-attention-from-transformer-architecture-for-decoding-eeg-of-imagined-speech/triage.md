# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | arXiv 2105.14787 Sec. 2.2.3: multi-channel identification uses all channels; the ten Broca/Wernicke channels are tested one at a time; it is a speaker-identification study outside the population. M05 stays standard on the population count (4 of 33 prior decoders with an a-priori subset). | Verdict, M05 body, slots M05 note, verdict.json, row, reference note, M05 audit entry |
| 2 | applied | The two chance sentences share value and reasoning but differ in wording (target Sec. II.C; 2105.14787 Sec. 2.2.2). | Verdict and M12 body ("same reasoning"), verdict.json, reference note, M12 audit entry, claim table |
| 3 | applied | Krishna et al. Sec. 3: data sets A and B are "simultaneous speech and EEG data"; listening appears only in the description of other work. | M06 body, Appendix, reference note, notes s12 and new s25, M06 audit, claim table |
| 4 | applied | MultiDiffNet ref. 45 (Zhao and Rudzicz), 14 subjects, 11 classes; seen-subject values near chance. | M06 and M12 State of the art lines, slots M12, notes s28 |
| 5 | applied | The appended tally and state-of-the-art records carried the earlier target's 31 of 53 and "prior" for a 2024 study. | M05 audit: target-time usual approach 16 of 33, timing later |
| 6 | applied | Target Sec. II.A cites refs. 16 and 20 for the protocol; ref. 38 is the group's 2019 SMC paper; DOIs checked on Crossref. | Appendix sentence naming them by citation; three references added; notes t63 |
| 7 | applied | The published Diff-E review found test-set epoch selection in the released script and per-subject training on session 1. | M06 State of the art line, slots M06, M06 audit metric, notes s27 |
| 8 | applied | Source wording is lower case; the abstract sentence ends "for practical BCIs". | Claims-outrun bullets 1 and 2 |
| 9 | applied | The abstract states a purpose; Sec. II.D tests overt against imagined speech, not the attention gain. | M06 body ("aims at"), bullet 1 ("test of the attention gain") |
| 10 | applied | 7 studies carry both families, 5 neither. | Appendix M06, M06 audit |
| 11 | applied | The target states a chance level, so it meets the counted design; behind rests on class-count chance and spread. | M12 body sentence, table cell for M12 |
| 12 | applied | Deng, Yoshimura, Chengaiyan and Shah are passages from published tables. | Appendix M05 and M12 wording |
| 13 | applied | Missed seeds: one 2024 study after this target; three 1997-2016 studies already in the 33. | Appendix M12, M12 audit note |
| 14 | applied | Rest-trial count is unstated; 7.69% assumes 25 trials per class. | M12 body |
| 15 | applied (sentence removed) | The concurrent pseudo-online comparison did not isolate channel count; it was cut to keep the body within length. | M05 body |
| 16 | applied | ADNN Table I is titled subject-independent task; ten subjects, four words. | M06 body, notes s29 |
| 17 | applied | Training epochs versus data epochs. | Questions for the authors |
| 18 | applied | Claim-table quotes replaced by exact source strings from notes.json. | claims.md |
| 19 | applied | Wording in the reused M12 table field. | M12 audit copy |
| 20 | applied | 199 candidate reasons, one basis field and the M05 usual-approach note reworded. | M05 and M12 audit copies |
| 21 | applied | Wording in the appended M05 tier. | M05 audit |
| 22 | applied | Two unattributed read rows (Pawar Sec. 1, Thinking out loud) not used by any review. | Removed from the M05 audit copy |
| 23 | applied | The scan pattern run is stored; one non-decoder hit (osf-jfuws). | M06 audit, Appendix ("decoder hits") |
| 24 | rejected | The Diff-E population (32, before 2023-01) is defined through a different ledger topic population (M02 reconstruction-loss topic) and belongs to that published review; nothing in this review depends on it. | none |
