# Evaluator: a language model separate from the writer

Date: 2026-12-01. Target: Maier-Hein, Metze, Schultz, Waibel, ASRU 2005, doi:10.1109/ASRU.2005.1566521.
Sources checked: target sc_text.txt and rendered PDF pp. 4-6 (Tables 2, 3, 5, 6 match the text layer); notes.json; both audits; wiki full texts of dtic-ada410037, isca-manabe03_eurospeech, arxiv-2010.02960, arxiv-2609.21436, isca-jou04_interspeech, isca-whispery05, isca-vanegas98_icslp, w1502046690-nitech, isca-potamianos01_avsp, naist-4544; NTRS copies 20030018896 and 20050242013 (re-downloaded, SHA-256 equal to the audit values); Crossref / doi.org for all 13 DOIs. Gate re-run: check_review 0 FAIL, 1 WARN (30 papers read, from the reused tables), body 6,988 characters.

## Confirmed correct

- Target numbers: 97.3% within-session (Table 1, all 7 channels); 76.2 to 84.1% for BASE to SC at 30 exemplars per word (Sec. 4, Sec. 4.2 item 1; Table 3); 87.1% SC&VN uses normalization vectors from all test-session data (item 3), which the authors call "impractical" (Sec. 4.2); 84.7% SC&VN enr; 96.8 to 73.8% non-audible matched vs audible-on-non-audible (Table 5) in all three speakers; 7.9 points / 10.4% and 23.0 points / 23.8% arithmetic correct; FSA only on single channels (Sec. 4.2, credited to the authors); greedy channel selection scored on the same within-session data (Sec. 4.1); train-IV/test-I pair present (Table 2); S2 99.8 vs 98.8 (Table 5).
- M04 confound is stated the right way round: the audible and non-audible parts were recorded in series with unmoved electrodes (Sec. 3.1, Sec. 4.3), so the cross-mode drop contains mode plus block and no same-mode cross-block test exists.
- Chronology: Betts & Jorgensen NASA/TM-2005-213471 has NTRS publication date 2005-11, so [concurrent] is right; Jou et al. ICASSP 2006 [concurrent] is right; all later works labelled [later].
- NTRS use is acceptable: public NASA copies, URL and SHA-256 recorded in the M03 audit, quotes found in the extracted text ("randomly drawn from the data recording sessions", "6 days in morning and afternoon sessions", "The issue of sensor placement sensitivity was not addressed").
- DOIs: all 13 resolve; Crossref metadata (authors, title, pages, year) matches refs [1]-[5], [11], [13] and the MEMB 2002 version; arXiv DOIs resolve at DataCite.
- No Japanese, model names, process notes or disclaimers in the body, References, Appendix or row JSON.

## Findings

### 1. Major: M03 "ahead" lacks a stated signal boundary, omits cross-signal and same-group priors, and the Appendix line on same-group priors is wrong
- Location: Verdict sentence 2 ("ahead for EMG ... the methods come from acoustic ASR"); M03 section; Appendix M03 ("No earlier paper of the authors' group is in the ledger"); audit `same_group_prior`.
- Evidence: the wiki holds pre-2005 decoders that move the same ASR normalization and adaptation methods onto non-air-conducted or visual speech signals and test them on held-out recordings: Jou, Schultz, Waibel, Interspeech 2004 (isca-jou04_interspeech; doi:10.21437/Interspeech.2004-318), "maximum likelihood linear regression, feature-space adaptation" and SAT on throat-microphone soft whisper, with two of the target's authors; Jou, Schultz, Waibel, ICASSP 2005 (isca-whispery05; doi:10.1109/ICASSP.2005.1415287), adapted articulatory features on throat-microphone whisper; Vanegas et al., ICSLP 1998 (isca-vanegas98_icslp), "two techniques similar to CMN and SAT" for visual speech recognition with speaker-independent leave-one-out tests; Potamianos et al. 2001 (isca-potamianos01_avsp), MAP/MLLR adaptation of visual and audio-visual HMMs to new speakers; Heracleous et al., ASRU 2003 (asru2003-heracleous-iterative-mllr-nam), iterative MLLR for a body-attached NAM microphone. None of these re-attaches electrodes, so the EMG verdict can survive, but the skill counts precedents from any signal unless a narrower boundary is justified, and the fulltext pattern (session / repositioning wording only) could not find them.
- Fix: state the boundary in the M03 text and Appendix (re-attached contact sensors, held-out session of the same speaker, not held-out speaker), name Jou et al. 2004 as the same-group prior and Vanegas 1998 / Potamianos 2001 as the nearest cross-signal priors, and replace the Appendix sentence with "same-group prior: Jou et al. 2004 and 2005, adaptation of throat-microphone whisper, no session test". Rewrite "the methods come from acoustic ASR" to say the transfer of these methods to non-acoustic and visual speech signals predates the target.

### 2. Major: the population of five earlier sEMG decoders is incomplete and two of the five are unread, while the verdict uses the authors' own claim to cover them
- Location: Verdict ("the authors state that only session-dependent systems existed (Sec. 1)"); M03 Usual approach ("Of five earlier sEMG speech decoders ... none held out a session"); Appendix M03 ("5 sEMG speech decoders; 3 read"); slots M03 n=5.
- Evidence: Manabe & Zhang 2004 (target ref. [9]) and Jorgensen & Binsted 2005 (target ref. [7], HICSS, January 2005, prior) are unresolved (extra.json `unresolved`); neither is in the wiki or NTRS (NTRS search returned no Jorgensen & Binsted record). Earlier sEMG speech decoders outside the target's reference list are also missing from the population, for example Sugie & Tsunoda 1985 (IEEE TBME, vowel discrimination from perioral EMG), Morse et al. 1986 and 1991 (neck and face EMG word recognition) and Kumar et al. 2004 (ISSNIP, EMG vowel recognition); these are outside knowledge whose session handling is unverified. The authors' Sec. 1 sentence "only session dependent MES based speech recognition systems have been developed so far" is their claim and should be credited as such, but it cannot stand in for read priors under the `ahead` rule.
- Fix: read Manabe & Zhang 2004 and Jorgensen & Binsted 2005, or state in the Appendix that their designs are unresolved and that the verdict rests on the three read priors. Add the older decoders as dated, unread priors with the denominator changed accordingly, or give the reason they are outside the population. In the M03 text write "none of the three read held out a session" so that "none" does not cover all five.

### 3. Moderate: the "12 session pairs" repetition belongs to BASE only
- Location: Verdict ("pooling sessions helps all three speakers over 12 session pairs each"); M12 ("Tables 3 and 4 average all 12 ordered pairs"); row `expert_take_long` ("in all three speakers over 12 session pairs").
- Evidence: Sec. 4.1: "each cell corresponding to method BASE represents the results for sN · (sN −1) = 4 · 3 = 12 experiments". SC trains on three sessions and tests on the remaining one (Sec. 4.2 item 1), so each SC cell has 4 held-out test sessions per speaker. The SC gain is repeated over 3 speakers × 4 held-out sessions, not 12 pairs.
- Fix: "pooling helps all three speakers (4 held-out sessions each; BASE averages 12 ordered pairs)". In M12, say the BASE rows average 12 ordered pairs and the SC rows test each session with models trained partly on later sessions; both include backward-in-time tests.

### 4. Moderate: Jorgensen et al. 2003 already claimed compensation for electrode-position changes
- Location: M03 evidence paragraph (Jorgensen quote).
- Evidence: NTRS 20030018896, Sec. I: routines "used to perform tasks such as transform the raw signals into feature sets, dynamically threshold them, compensate for changes in electrode position, adjust signal/noise levels". No method or held-out-session test is given (test exemplars "randomly drawn from the data recording sessions", Sec. II-C).
- Fix: quote it and say the target's contribution is the held-out-session protocol and its measured recovery, not the idea of compensating for electrode shifts.

### 5. Minor: reference [4] does not point to the copy whose locators are cited
- Location: References [4]; M03 locators "Sec. II-C", "Sec. I".
- Evidence: the locators come from the NTRS copy (NTRS title "Subauditory Speech Recognition based on EMG/EPG Signals", NTRS date 2003-01-01), not the IJCNN version ("Sub auditory speech recognition based on EMG signals", Crossref, pp. 3128-3133). The reference gives the NTRS number but no URL. The audit records URL and SHA-256 but no retrieval time.
- Fix: add https://ntrs.nasa.gov/citations/20030018896, use the NTRS title spelling, state that the locators refer to the NTRS copy, and add `retrieved_at` to the audit's `read_outside_wiki` entries.

### 6. Minor: the mixed-system comparison uses one matched row
- Location: M04 ("Pooled training gives 95.3% (12 Gaussians) and 96.0% (24) against 96.8%").
- Evidence: Table 5 does not say what the mixed systems are tested on. If they are tested on both manners, the matched comparator is the mean of the non-audible (96.8) and audible (98.1) rows, 97.45 (inference).
- Fix: say the test set is unstated and compare with both matched rows, or add it to the first Question.

### 7. Minor: the M04 confound needs its size and the authors' own claim
- Location: M04 section and Verdict.
- Evidence: the cross-block step here moves no electrodes, yet the cross-mode result (73.8%) is lower than the target's own cross-session BASE with re-attached electrodes (76.2%, Table 3). Block alone is therefore unlikely to explain the whole drop (inference). The confound limits the size of the mode effect but does not remove it. The authors' Sec. 1 claim ("no study has investigated the differences between audible and non-audible speech relevant for MES based speech recognition") is not credited. Heracleous et al. EUSIPCO 2004 (naist-4544) compared audible speech and inaudible murmur through a body-attached NAM microphone with HMM adaptation. It falls outside the non-acoustic boundary, but that boundary is not stated in the body.
- Fix: keep `standard`, but write "the 23.0-point drop is an upper bound on the mode effect". Credit the Sec. 1 claim, and name the boundary and the NAM precedent in the Appendix.

### 8. Minor: inconsistent M04 counts
- Location: Appendix M04 ("confirmed 23 unique studies, the earliest in 2009"); M04 Usual approach ("3 of 3 read"); slots M04 n=3.
- Evidence: the audit tally for this review gives `confirmed_unique: 28`, and the target itself is an include (2005-11), so "earliest 2009" holds only when the target is left out. The pre-2005 sEMG population for M04 is the same five decoders as for M03, so "3 of 3" should be "3 of 5 (2 unresolved)".
- Fix: use one confirmed count from audit_tally, write "earliest other than the target: 2009 (Toth et al.)", and align the denominators with M03.

### 9. Minor: the state-of-the-art lines omit deciding conditions
- Location: M03 and M12 State of the art; table rows M03 and M04.
- Evidence: (a) Wand & Schultz 2011: speaker-dependent, continuous speech. The session-dependent 19.96% baseline was "trained only on a single session of 40 sentences", against 280 utterances of 7 sessions for the 21.93% system (s1, s2). Without these conditions, "worse than a session-dependent system" reads as like-for-like. (b) AESSI: six participants' final recordings held out, 25 Mandarin sentences (chance 4%, inference), around-ear electrophysiological electrodes. The M03 table cell still shows the 2011 value as the state of the art, while the topic audit's state of the art is AESSI 2026. (c) Gaddy & Klein 2020: Table 4 is a human intelligibility evaluation of synthesized audio on the closed vocabulary (67 words, single speaker). "Our model" trains on silent and vocalized EMG together. "closes the gap by target transfer, not pooling" is therefore inaccurate: it pools modes and transfers targets.
- Fix: add these conditions; align the M03 table cell with the stated best work; reword the Gaddy sentence to "pools modes and transfers audio targets".

### 10. Minor: the single-channel enrollment value is ambiguous
- Location: "Where the claims outrun the evidence", bullet 1 ("51.0% on one channel (Table 4)").
- Evidence: 51.0 is SC&VN enr&FSA enr. The best enrollment-based single-channel row is SC&VN enr&FSA enr it, 51.3 (Table 4); SC gives 47.9 and BASE 43.9.
- Fix: name the row, and give 51.3 if the point is the best deployable value.

### 11. Minor: a missed internal inconsistency and a missing question
- Location: "Where the claims outrun the evidence", last bullet; Questions.
- Evidence: Sec. 4.1 says it is "crucial to apply more than one electrode" (Best 1 vs Best 2), but Sec. 5 says "applying more than two electrodes is crucial". The paper also does not say whether the two enrollment examples per word (Sec. 4.2 items 4, 7) are removed from the test session's scored data.
- Fix: add the inconsistency to the greedy-selection bullet, and add the enrollment-overlap question.

### 12. Minor: the accustomed-speaker point is the authors' own reasoning
- Location: Verdict, last sentence; "Where the claims outrun the evidence", bullet 5.
- Evidence: Sec. 4.3: "We believe that this relies to the fact that speaker S2 had the most experience in speaking non-audibly." The review's own addition is that the claim has n = 1 and that experience was not manipulated.
- Fix: "As the authors note, the claim rests on S2 (Sec. 4.3); with one speaker and experience not varied, it is untested."

## Scores

Procedure 6/10 (verdict rules followed on the read priors, but the counterexample search missed cross-signal and same-group priors, and two of five deciding priors are unread). Final text 7/10 (target numbers and confound handling are accurate; repetition count, boundary and the state-of-the-art conditions need correction).
