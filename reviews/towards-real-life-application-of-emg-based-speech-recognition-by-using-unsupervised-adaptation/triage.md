# Triage: towards-real-life-application-of-emg-based-speech-recognition-by-using-unsupervised-adaptation

Evaluation: 18 findings (1 critical, 7 major, 10 minor). Result: 17 accepted, 1 partly accepted, 0 rejected.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Janke et al. 2010 prints doi 10.21437/Interspeech.2010-712 (first page); the registry gives 2010-102 to Hofe et al. (magnetic sensing). | refs.json (doi, version ids), bib, references JSON, extra.json registered DOIs; the review link to the magnetic-sensing review is gone after rebuild. |
| 2 | accepted | 2011: 32 sessions, LDA 32, lattice rescoring (2011 Secs. 3-4); target: 48 sessions, LDA 24, corpus enlarged (Secs. 3-4). | Verdict sentence 4 reworded ("same 7-session, 280-utterance recipe on an enlarged 48-session set ... 24 rather than 32 LDA dimensions ... a gap the paper does not discuss"); claims bullet 3; Question 3 asks which change causes it; en.json limitations. |
| 3 | accepted | Full sentence (Sec. 1) claims extension by removing enrollment, not an accuracy gain. | Claims bullet 3 now criticises the missing WER comparison. |
| 4 | accepted | 2018 Table 2 (DNN 29.9% to 28.5%), "4.7%" and "17.0%" relative (Sec. 6), 24 sessions per half (Table 1), per-session normalization (Sec. 4.1), "varies drastically" (Sec. 6). | M03 State of the art rewritten on the adaptation step with matched counts and the 2018 caveat; table cell; audit and extra.json state_of_the_art. |
| 5 | accepted | Maier-Hein 2005: four non-audible sessions (Sec. 4.2), incremental variant item 8, supervised equals unsupervised (Sec. 4.2). | Verdict sentence 1 ("silently mouthed"); M03 evidence paragraph; the 5.0% inference sentence dropped. |
| 6 | accepted | Table rule admits held-out-session tests only; the counted population covers all sEMG decoders. | Appendix states both rules; added "Of the 3 that test on a held-out re-attached session, 2 adapt and 1 without labels"; audit population setting and held_out_session_test list; M03 usual approach names the 3. |
| 7 | accepted | 2011 Sec. 5.4 value uses 280 sentences (7 sessions); target 7-session 67.1%/61.1% (Sec. 6); Benster 2024 vocal 3.7% (Abstract). | M07 State of the art rewritten; table cell names the same work (3.7%, audible EMG); audit and extra.json. |
| 8 | accepted | 2 of 24 classified priors adapt; denominators were mixed. | M03 verdict sentence ("standard, not ahead: 2 of 24 ..."); slots note; audit verdict text. |
| 9 | accepted | Source wording "without using any transcribed data"; lower-case "convincing evidence". | Verdict sentence 3; claims bullet 1. |
| 10 | accepted | Authors name the Spec constraint (Sec. 6), the missing silent subset (Sec. 3) and the identical BASE set (Sec. 3). | Verdict sentence 3 credits the rerun; bullet 4 "state that their corpus subset lacks silent recordings"; bullet 5 opens "As the authors state". |
| 11 | accepted | "around 25% less and clearly makes a lot of difference" (Sec. 6). | Claims bullet 1. |
| 12 | accepted | M07 subset counts the 12 classified members; the 2011 list is one of the 10. | Appendix M07; M07 usual approach ("1 of these 10"); audit note. |
| 13 | accepted | 2018 Sec. 3 uses speaker ids 2 and 8; the table numbers are ordinal. | Speaker-label clause and its question removed. |
| 14 | accepted | Audit lists 4 concurrent works. | Appendix names them; extra.json concurrent list adds Freitas et al. 2014. |
| 15 | accepted | Wording rule for published text. | The former tier label replaced by "term search" in the Appendix; extra.json key renamed term_search_unique. Tier labels inside published topic tables written by earlier reviews are kept unchanged (append-only). |
| 16 | accepted | "portable Varioport" (Sec. 3). | slots.json M13. |
| 17 | partly accepted | MLLR on EMG predates the target (2009, 2011). | Verdict sentence 1 now names decoded transcripts with confidence weights as the new part; the MLLR clause and the Kemp and Schaaf credit were not added for length. |
| 18 | accepted | Same as 4. | Covered by the rewrite of 4. |

Gates after triage: check_review 0 FAIL, 1 WARN (papers read across the reused published topic tables); verify_quotes 0 missing; audit_tally passes for both audits.
