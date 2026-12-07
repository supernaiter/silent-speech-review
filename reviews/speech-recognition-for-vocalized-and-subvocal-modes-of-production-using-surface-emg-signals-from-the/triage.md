# Triage of the independent evaluation (2026-12-07)

Review: Meltzner et al., Interspeech 2008. The evaluation has 18 findings (4 High, 6 Medium, 8 Low). Result: 18 applied, 0 rejected. L3 and L5 were applied in part, as their entries explain. The pre-triage state is backed up outside the work folder.

The H3 fix enlarged the population to 19 papers. Because of H2, M04, M05 and M12 now count recordings, and there are 16 of them. Some counts therefore differ from those the evaluator proposed.

| # | Decision | Evidence checked | Change |
|---|---|---|---|
| H1 | applied | **Betts and Jorgensen 2005, NASA TM, abstract:** "A single channel of EMG data was used" and "a neural network classifier".<br>**Jorgensen et al. 2003, Sec. B:** two electrode pairs recorded; recognition used "signals from only one electrode pair"; neural network. | Betts is now 1 channel and a neural network. Jorgensen 2003 is now 2 pairs recorded and 1 evaluated. Both are updated in the M05/M06 audits, slots, extra.json and Appendix. Source entries p31, p32 and p37 were added and checked by hand against the NASA report texts. |
| H2 | applied | Jou ICASSP 2006, Jou Interspeech 2006, Jou ICASSP 2007 and Wand 2007 report one male speaker in one session with six channels. Wand 2007 reuses the same data set. | M04, M05 and M12 count recordings, with the four Karlsruhe reports as one. M06 still counts papers. The Appendix setting line states this rule. The member list carries a `recording` field. |
| H3 | applied | **Betts and Jorgensen Sec. 2.2 describes:**<br>• Sugie 1985: 3 channels, three subjects, finite automaton.<br>• Morse 1985 and Morse and O'Brien 1986: 4 channels, two subjects, maximum likelihood.<br>• Morse 1991: neural network.<br>• Chan 2002: acoustic and EMG fusion.<br>• Kumar 2004: 3 channels, three subjects, neural network.<br>• Morse 1989: listed only.<br>**Scheme 2007** (IEEE TBME, doi:10.1109/TBME.2006.889175) is cited by Sridhar [7] and Raugas [4] but not described there.<br>**Chan:** the conference paper states "The MES data set used in this study was a subset of the data used in the previous study [4]", where [4] is the MBEC journal paper, which is target ref. [1]. | All of these are added to the population with the stated classes; undescribed items are unresolved. Chan MBEC is merged with Chan 2001 as one recording, on the strength of the quoted sentence (entry p30). The wording matches the published Maier-Hein review, which lists Sugie, Morse 1991 and Kumar as unresolved for session handling. They stay unresolved here too. |
| H4 | applied | Of the 10 recordings with two or more speakers, only Chan 2001, Jorgensen 2003 and Manabe 2003 also state a within-recording or pooled split. | The M12 field is now "Two or more speakers": matched 10, n 16. The joint count of 3 is in the audit and the Appendix. |
| M1 | applied | The authors' claim is about the 65-word rates. The largest earlier silent vocabulary is 32 words (Walliczek 2006, Sec. 4.1). 96.7% and 97% differ by less than one of 180 test digits. | Verdict and claims bullet now say "unsupported, not refuted". verdict.json is reworded. Entry p29 was added. |
| M2 | applied | Raugas Sec. 4 says "(we use identical training and test sets)" with [5] = target. Sec. 1 gives instances 1 and 3 of both sessions for training. | The M12 body states the split as Raugas states it, with no inference label. The old open item about corpus identity is removed. Entries s17 and s18 were added. |
| M3 | applied | Raugas Sec. 1 says the session-independent training includes instances 1 and 3 of session two. Sec. 4 says it trains on one session and tests on another. The 38.85% comes from an MFCC SVM (Table 2). | The Verdict reads "mouthed MFCC-SVM accuracy". The M12 SOTA line says "with MFCC SVMs". The M12 body states the second description. An open item records the conflict. Entry s19 was added. |
| M4 | applied | The table and slots showed 38.85% as the M12 state of the art, while the body showed Inoue. | The slots and table now give Inoue 95.3%, held-out sessions. The M12 SOTA line gives 64 words, eight speakers, held-out sessions and EEG plus EMG. |
| M5 | applied | Jorgensen 2003 Sec. I describes subauditory speech as like silent reading, with "little if any external movement". Betts describes Jorgensen and Binsted as using a similar architecture. | Both Jorgensen studies are now in one class, "sub-auditory or mental rehearsal". The Appendix says the latter is mental rehearsal as the target describes it. Entry p38 was added. |
| M6 | applied | verification_status named tools and process. The Appendix had process wording about how two priors were classified, and the report-copy wording. Three references had a non-paper bibliographic source label. | verification_status.quotes now reads "All quotes match their sources". The gates key is removed, and open items are reworded. The Appendix lists Jorgensen 2003 as "(IJCNN)" and states "As the target describes them". The three references were checked against the target's reference list, given initials, and labelled paper_text. Audit member sources no longer use the report-copy wording. |
| L1 | applied | Target Sec. 2.3 uses eight emitting states. Chan Sec. II uses a six-state HMM. | Verdict: "the word HMM follows [3]". verdict.json: "follows Chan et al.". The M06 audit verdict states six against eight states. |
| L2 | applied | The authors base the null result on flat signals (Sec. 3.2, Fig. 3) and on the respiration check (Sec. 4). | Verdict and verdict.json now say "is reported with". |
| L3 | applied in part | Sridhar Table 2 gives figures "only for mouthed condition". Subsets are chosen per subject. The abstract gives 79.6% and Sec. 6 gives 79.7%. | M05 now reads "five sensors per speaker ... 80.6% mouthed". 79.7% is kept because it is the Sec. 6 figure quoted in entry s8. |
| L4 | applied | The target's author list has eight authors. Goldstein, Heaton et al., IEEE TBME 2004 (doi:10.1109/TBME.2003.820373) is a neck-strap EMG electrolarynx and not a recognizer; checked against the DOI record. | The same-group sentence names all eight authors and excludes the electrolarynx with that reason. The audit text is updated to match. |
| L5 | applied in part | No new collection-wide pattern search was run. | The absence claims are scoped to the population instead. The verdict.json M05 claim is now "larger than any of the 11 prior arrays with a stated count". The M04 sentence "None of the 12 priors records three modes" is deleted. The three-modes count of 0 stays in the Appendix as a population count. |
| L6 | applied | Maier-Hein lost 21.1 points (97.3 to 76.2). This corpus lost 41.9 points (80.77 to 38.85). | M12 gives both drops in points, in one sentence marked as inference. |
| L7 | applied | Tang pools four subjects with a random 80/20 split, so the numbers are not like for like. | ", level with 96.7% on mouthed digits here" is deleted. |
| L8 | applied | Sridhar segments by "user generated triggers" (Sec. 2). The target uses its own EMG detector (Sec. 2.2.2). | M06 now reads "is 7.0 points, confounded by its trigger-based segmentation (inference)". Entry s20 was added. |

## Counts after triage

| Slot | Usual approach | Matched of n | Verdict |
|---|---|---|---|
| M04 | One mode per recording | 9 of 16 recordings; 10 resolved, 6 unresolved | standard |
| M05 | One to seven channels | 11 of 16 recordings; most often three, 4 of 11 | standard |
| M06 | HMM recognizer, the most common family | 7 of 19 papers; 16 resolved, neural network 6 | standard |
| M12 | Two or more speakers | 10 of 16 recordings; 12 with a stated count; 1 held-out session | standard |

The body is 6,999 characters. Cuts paid for the additions:
- M04: the mode breakdown and the "None of the 12 priors" sentence.
- M05: the Tang "level with" clause.
- Verdict and claims bullet 1: shortened.
- Claims bullet 4: the speaker-dependence restatement.
- M12: the usual-approach sentence, shortened.
