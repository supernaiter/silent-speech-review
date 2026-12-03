# Triage of the evaluation (18 findings)

| # | Decision | Evidence (own check) | Where applied |
|---|---|---|---|
| F1 | accepted | Crossref confirms Roucos et al. ICASSP '86 (doi:10.1109/ICASSP.1986.1169208) and the related BBN papers (1986.1169116, 1984.1172546); no lawful full text obtained, so the sensor configuration stays unsettled. The absence claims were narrowed to the ledger, and "opens a line" was removed. | Verdict sentence 2; M05 and M12 Usual approach; slots M05/M12 field; Appendix ("by its bibliographic record"); M05 audit dated_counts lists the related DOIs; verification_status open item |
| F2 | partly accepted | The audit labels the 2025 Whisphone entry timing "prior"; corrected to "later". Replacement rejected: the rules require like-for-like state-of-the-art lines, and Whisphone is 15 whispered phrases with off-the-shelf recognizers, not murmur dictation. The 2006/2007 calibrated-noise NAM dictation test is the like-for-like result (recorded as state_of_the_art_like_for_like in the M12 dated counts). | M12 audit timing; M12 dated counts; conditions added (see F18) |
| F3 | accepted | ASRU 2003 Sec. 3.1: monophone initial models, 200 adaptation utterances, 71.09%; Sec. 3.2: PTM models, 350 utterances, 88.62%; unadapted PTM -0.81%; 72 test utterances. The "within 2.2 points from a sixth of the data" sentence mixed model types. | M03 body rewritten ("retraining wins against the same model type only") |
| F4 | accepted | naist-4824: MLLR and MAP combination from 3000-state PTM models; 88.9% stethoscopic, 93.9% silicone. | Verdict last sentence rewritten |
| F5 | accepted | The table cells used all-years denominators (0 of 82; 44 of 123 mentions). Usual approach must be at the target's time. | slots M05/M12 field "None before 2002-10 (Appendix)"; M03/M04 matched set to null with prior counts stated in the field text; 44/15 of 123 kept in the Appendix only |
| F6 | accepted | "not in the wiki" was present in extra.json, the M05 audit notes and the dated counts; "unclassified" keys renamed; "audit finds" and "audited" removed from the Verdict; "classified" replaced. | extra.json, all four audits, Verdict, M03 Usual approach, Appendix |
| F7 | accepted | Target Sec. 6 describes three tests (quiet room, music, TV news); the journal version says C is the same room as A. | slots M12 choice "3 conditions" |
| F8 | accepted | Crossref: 10.1109/ASRU.2003.1318406 (pp. 73-76) and 10.21437/Interspeech.2004-559 (pp. 1469-1472) match the papers; ICASSP 2003 vol. V; Tatara pp. 653-656; Manabe pp. 2717-2720. | refs.json |
| F9 | accepted | Crossref issued date of doi:10.1155/2007/94068 is 2006-09-27. | refs.json first_public 2006-09; M12 state-of-the-art line says 2006 |
| F10 | accepted | naist-4824 Sec. 2: "MLLR [10] and MAP [11] adaptation methods" combined, PTM initial models. | M03 State of the art; slots M03 sota |
| F11 | accepted | naist-4824 Sec. 2.1 already reports 88.9% for the stethoscopic microphone. | M05 State of the art and gap sentence cite the 2005 paper only |
| F12 | accepted | Tatara Sec. 4: performance given by the word correct rate (% correct). | M04 Usual approach and body; the 19-point number removed |
| F13 | accepted | naist-4544 Table 2: NAM microphone with audible speech 93.8 to 93.2 under TV news; close-talking 94.4 to 91.7, error 5.6 to 8.3 (+48% relative). | M12 body rewritten |
| F14 | accepted | Tatara cites Itoh 2001 only as the corpus source; recognizer status rests on the title. | Appendix wording; M03 "only prior study with a stated method" |
| F15 | accepted | The bullet concerned a later paper, not a claim of the target. | Bullet deleted; journal version moved to the Appendix version sentence |
| F16 | accepted | Journal version Sec. 3.6 names Mainichi newspaper test sentences (notes c3); target Sec. 4.3 says consonants were hardly recognized at the parotid (notes t48). | Question 2 rewritten, Question 4 removed; M05 body cites Sec. 4.3 |
| F17 | accepted | Target Sec. 6 gives the music level as the volume the authors usually enjoy. | M12 body quotes it |
| F18 | accepted | EURASIP Sec. 3.2: silicone microphone, female speaker, 100 clean adaptation utterances, averages over four noise types. | M12 State of the art line |

Verdict changes: none (M03, M04, M05, M12 remain standard). Accepted 17, partly accepted 1 (F2), rejected 0 in full.
