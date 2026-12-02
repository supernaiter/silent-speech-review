# Evaluator: a language model separate from the writer

Review: towards-continuous-speech-recognition-using-surface-electromyography (Jou et al., Interspeech 2006, doi:10.21437/Interspeech.2006-212). Date: 2026-12-02.
Sources checked: target `papers/isca-jou06_interspeech/source/sc_text.txt` and the rendered PDF (Figs. 2-5); Maier-Hein et al. 2005, Chan et al. 2001, Manabe et al. 2003, Wrench and Richmond 2000, Jou et al. ICASSP 2006, Walliczek et al. 2006, Benster et al. 2024 (wiki text); NTRS copies of Jorgensen et al. 2003 (sha256 f82b5c28…, same file as the published M03 table) and Betts and Jorgensen 2005 (sha256 2367280c…); Crossref for all 9 DOIs; the published M06/M07 topic tables.
Severity counts: High 2, Medium 4, Low 7 (13 findings).

## Checked and correct

- Version: the wiki text is the Interspeech 2006 paper itself (pp. 573-576, DOI on p. 1).
- Target design: one male speaker, one recording session (Sec. 2.1); 380 training utterances (38 sentences x 10) and 120 test utterances = 12 distinct news sentences read 10 times (Sec. 2.1); training and test sentence sets are disjoint.
- 108 decoding words; 415 training words, 35 shared, so 73 decoding words unseen in training (Sec. 2.3); trigram BN LM; vocabulary restricted to test-set words; test sentences absent from LM training text (Sec. 2.3). All correct.
- 86.8% / 32.0% (Abstract, Sec. 5). Rendered figures: S0 at 0 ms is about 86.8 (Fig. 2) and S0 at 50 ms about 79 (Figs. 2, 5); SSMR at 50 ms about 41 (Figs. 3, 5); E4 at 50 ms 32 (Figs. 4, 5); E4 spans about 32 to 38 over 0-100 ms (Fig. 4). "About 9 points" and "about 47 of the 54.8 points" are correct arithmetic.
- Maier-Hein et al. 2005: three speakers (S1 female, S2 and S3 male), five sessions on four days, within- and across-session testing (Secs. 3.1, 4); described correctly. Chan 2001 (2001-10, two subjects), Manabe 2003 (2003-09, three subjects), Maier-Hein 2005 (2005-11) are all before the 2006-03 window start; ICASSP 2006 (2006-05) and Walliczek 2006 (2006-09) are correctly [concurrent]; ICASSP 2006 uses the identical corpus (380/120 utterances, 45.9/10.6 min), so "same-data" is right.
- Wrench and Richmond 2000: 55% phone accuracy for fsew0 with an articulatory-only vector (EPG PCs + laryngograph voicing energy + 30 EMA PCs; Sec. 3.4-3.5, Fig. 2); speaker-dependent continuous phone recognition. Correct as a precedence citation (no cross-metric number comparison is made).
- Benster et al. 2024: 3.7% vocal EMG, 12.2% silent EMG, 2.6% MONA LISA on Gaddy audio (Table 3, Abstract), open vocabulary, LLM rescoring of a 10-model ensemble, single speaker (Sec. 8). Correct.
- Quotes in the review body are exact. All DOIs resolve to the stated works (Crossref). No Japanese, model names or process wording in the review, slots, verdict, row, refs, bib or extra JSON. `check_review.py`: 0 FAIL, 1 WARN (read budget, reused tables); `verify_quotes.py`: 52 found, 0 missing.

## Findings

### 1. High - M06 novelty claim contradicted by priors the review read
- Location: Verdict sentence 2 ("Phone units are new to sEMG, where all 7 earlier decoders classify words or vowels"); M06 section ("All 7 sEMG decoders before 2006-03 classify whole words or static vowels"; "holds for sEMG (0 of 7, Appendix)"); Appendix M06 ("0 phone units"); M06 audit `filtered_population_...` (jorgensen-binsted-2005-hicss: "whole-word classes", `phone_units: 0`); verdict.json and row `expert_take_long`.
- Evidence: Maier-Hein et al. 2005, Sec. 2.2 (read for this review): "Recently, Jorgensen et al. expanded their earlier isolated word experiments to the recognition of vowels and consonants as a first step towards phoneme based speech recognition." Walliczek et al. 2006, Sec. 2 (read for this review): Jorgensen and Binsted 2005 "trained and recognized eighteen vowels and twenty-three consonant phonemes. He reached a recognition rate of 50% using a Neural Network classifier. In [1] phonemes were recorded isolated and independently." The published M06 table (triage note of the intracranial-phoneme topic) already records this. Manabe et al. 2003, Sec. 4.1, explicitly adopts the phoneme approach ("The other approach is based on phoneme recognition ... We decided to take the latter approach") and its five vowels are phoneme classes; Sec. 6 records consonant EMG.
- Fix: Reclassify Jorgensen and Binsted 2005 as isolated phoneme classification (41 classes, known through [5] and [10]) and Manabe 2003 as static phoneme (vowel) classification. Restate the novelty as "continuous decoding with phone HMMs is new to sEMG; isolated phoneme classification preceded it (2 of 7)". Qualify the authors' Abstract claim: "isolated" holds for all 7 priors, "word" does not, and the Sec. 1 statement that earlier units were "restrained to a whole utterance" overstates. Update slots M06 `field`, Appendix, audit member, verdict.json, row.

### 2. High - M12 count wrong: Jorgensen et al. 2003 tested three speakers
- Location: Verdict ("behind three earlier sEMG decoders that test two or three speakers"); M12 Usual approach ("Of 7 earlier sEMG decoders, 4 have a resolved speaker count; 3 test two or three speakers"); M12 verdict line; table cell "Two or more speakers (confirmed 3)"; slots M12 `matched: 3`, `matched_tier` "4 of 7 resolved"; Appendix M12 ("two or more speakers 3, one speaker 1, unresolved 3 of 7"); extra.json `resolved: 4`.
- Evidence: the NTRS copy of Jorgensen, Lee and Agabon 2003 (sha256 f82b5c28bb5b…, the file the review lists as read for the published M03 table), Sec. II-B: "Three subjects aged 55, 35, and 24 were recorded while sub auditorially pronouncing six English words"; "One hundred exemplars of each word were recorded for each subject over 6 days". The review marks this paper as read yet leaves its speaker count unresolved.
- Fix: two or more speakers 4, one speaker 1, unresolved 2 of 7 (5 resolved); `matched: 4`; Verdict "four earlier sEMG decoders that test two or three speakers"; add [8] to the M12 citations. The verdict stays behind (rule met more strongly); the best read prior remains Maier-Hein 2005.

### 3. Medium - M07 usual-approach range omits the 41-phoneme set
- Location: M07 Usual approach ("choose among 5 to 16 words or vowels"); table cell "Closed 5-16 classes, no LM"; Appendix M07 ("closed set of 5 to 16 items"); audit `largest_prior_vocabulary: 16`.
- Evidence: as in Finding 1, Jorgensen and Binsted 2005 classified 18 vowel and 23 consonant phonemes (Walliczek 2006 Sec. 2; Maier-Hein 2005 Sec. 2.2) besides 6 words plus 10 digits.
- Fix: "closed sets of 5 to 16 words or up to 41 isolated phoneme classes, no LM"; the "no LM, accuracy scored" part stands.

### 4. Medium - Setting-wide precedent incomplete for M06 and M07 (Wrench and Richmond 2000)
- Location: M06 ("phone recognition from EMA, EPG and laryngograph data reached 55% phone accuracy in 2000 [2]"); M07 ("new to sEMG (0 of 7 priors use an LM, Appendix)"); Appendix setting line ("novelty is checked against every signal in the setting").
- Evidence: Wrench and Richmond 2000, Sec. 2.2: "A phone bigram was trained using all 460 sentences. 57 monophones models were trained from a flat start and cloned to produce approximately 5500 triphones"; bigram weight and insertion penalty "optimised to maximise accuracy scores on the first jackknife test set". The 55% is speaker fsew0 only (Sec. 3.5), NIST accuracy, 5-fold jackknife over 460 sentences.
- Fix: In M07 name the setting-wide prior LM (phone bigram in [2]) so the "new" claim is explicitly limited to sEMG word-level n-gram decoding; in M06 note that [2] already used context-dependent triphones, so the target's context-independent phones are below the articulatory precedent on context modelling; give the 55% condition (one speaker, speaker-dependent, phone bigram, jackknife). Note also that [2] tuned decoding weights on a test fold, which places the target's test-set tuning (Finding 5 context) within contemporaneous practice.

### 5. Medium - Authors' own statement about the delay not credited
- Location: "Where the claims outrun the evidence", bullet 1 ("The Abstract credits the drop to the feature extraction methods, but it includes the delay"); Verdict sentence 3; verdict.json `short` ("also folds in a delay tuned on test").
- Evidence: Abstract: "Additionally, we also model the anticipatory effect of the electromyographic signals compared to the speech signal." Sec. 5: "Modeling the EMG anticipatory effect also improves the performance." Sec. 4.1: "adding time delays for modeling the anticipatory effects also helps."
- Fix: Report first that the authors state the delay helps (Abstract, Secs. 4.1, 5); the overreach is narrower: the single headline sentence assigns the whole 86.8% to 32.0% to "our novel feature extraction methods" and the paper never separates the two contributions. Keep the 79% vs 32% decomposition (Fig. 5) as the reviewer's addition.

### 6. Medium - M12 state-of-the-art line does not report a result on the slot's own step
- Location: M12 State of the art ("also has one speaker, but a fixed sentence-disjoint split and an audio reference: 2.6% WER beside 3.7%"); table cell "[6] (2024): one speaker, fixed split".
- Evidence: Benster et al. 2024 gives no statement that the split is sentence-disjoint (notes s1-s4 hold no such entry); it concludes the gap "may yet be closed for a single speaker" (Sec. 8). The slot judges speaker and session count, so a single-speaker benchmark is not the best evaluation protocol today, and the line as written undercuts the behind verdict without saying so.
- Fix: Either cite a read multi-speaker or cross-session sEMG result (speakers, sessions, vocabulary, metric stated), or state plainly that the leading open-vocabulary benchmark is still one speaker, so the field's best current protocol also lacks speaker replication and the behind verdict rests on the 2001-2005 priors only. Drop "sentence-disjoint" unless a source passage is added to notes.json.

### 7. Low - Comparability of the M12 priors not stated
- Location: M12 section and Appendix M12.
- Evidence: all multi-speaker priors evaluate each speaker separately on 5-15 isolated classes (Chan 2001 Sec. II, split per subject; Maier-Hein 2005 Table 1, per-speaker; Manabe 2003 Sec. 5.2, per-subject accuracy; Jorgensen 2003, per-subject). None is speaker-independent or continuous.
- Fix: Add one clause: the yardstick is replication across speakers (speaker-dependent, isolated tasks), not cross-speaker generalisation, and the task difficulty differs.

### 8. Low - State-of-the-art conditions incomplete
- Location: M06 and M07 State of the art; table M07 cell "[6] (2024): 12.2% WER, open vocabulary".
- Evidence: 12.2% is silent EMG while the target is audible EMG; Benster's figures use the Gaddy training corpus (hours of parallel data) and a 10-model ensemble with fine-tuned LLM rescoring (Secs. 5-6), against 45.9 minutes of training data here (Sec. 2.1).
- Fix: Add "silent EMG" to the M07 cell, and name training-data size and the ensemble on both SOTA lines as conditions that decide the gap.

### 9. Low - Figure-read value not marked in the Verdict
- Location: Verdict ("86.8% is plain spectra at 0 ms (Fig. 2)"); row `en.key_result` ("plain spectral features, no delay").
- Evidence: the text never states the delay of the 86.8% system (Abstract, Sec. 5); the 0-ms assignment comes from the curve in Fig. 2 (correct on the rendered figure).
- Fix: "(Fig. 2, read from figure)", as already done for Fig. 5.

### 10. Low - All-years count used as a "later" count in a verdict sentence
- Location: M06 verdict line ("the time-domain family later appears in 18 of 83 sEMG studies (pattern match, Appendix)").
- Evidence: Appendix M06 encoder topic gives 18 as an all-years pattern count; it includes priors with time-domain features (Chan 2001, Manabe 2003; same Appendix entry).
- Fix: Drop the sentence or say "18 of 83 sEMG studies in all years (pattern match, including 2 priors)"; it should not support the verdict.

### 11. Low - Version note missing for Manabe et al. 2003
- Location: References [4]; Appendix ("target reference [5], HFCS version" appears only in the audit).
- Evidence: the target cites Manabe, Hiraiwa and Sugimura, "Unvoiced speech recognition using EMG-mime speech recognition," Proc. HFCS 2003 (target ref. [5]); the review cites the Eurospeech 2003 paper.
- Fix: Add "The target cites the HFCS (CHI 2003) version of this study", as done for [3] and [9].

### 12. Low - M05 cell imprecise
- Location: table M05 "5 wet EMG pairs, 600 Hz"; row `en.sensor`.
- Evidence: six electrode pairs attached, EMG5 dropped as unstable, features from channels 1, 2, 3, 4, 6; channels 2 and 6 bipolar, the others referenced to nose or ears (Secs. 2.1, 4).
- Fix: "6 Ag/AgCl gel channels attached, 5 used (2 bipolar, 3 referential), 600 Hz".

### 13. Low - Concurrent articulatory continuous recognizer not named
- Location: Appendix setting line, [concurrent] list.
- Evidence: the published M06 dated population lists isca-uraga06_interspeech (Interspeech 2006, EMA-based continuous recognition with context-dependent units), first public 2006-09, inside the window.
- Fix: Add it to the [concurrent] list or state why it falls outside the setting; it is not a prior and not a missed citation.
