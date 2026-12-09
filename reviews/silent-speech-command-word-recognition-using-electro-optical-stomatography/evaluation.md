# Evaluator: a language model separate from the writer

Review: Stone & Birkholz, "Silent-Speech Command Word Recognition using Electro-Optical Stomatography", Interspeech 2016 Show & Tell, pp. 2350-2351. Evaluated 2026-12-09 against the target text (`isca-stone16_interspeech`, `isca-stone16-eos`), the papers it names, both topic audits, and `components/M05/articulography-recognizer-sensing.json` at origin/main 63b95f0.

Counts: 3 high, 7 medium, 7 low (17 findings). Body is at 6,992 of 7,000 characters, so every fix below is written to cut at least as much as it adds. The budget note at the end lists the cuts.

## Checks that passed

- **No DOI.** Both manifests have `"doi": null`. The ISCA archive page (stone16_interspeech.html) gives a BibTeX entry and a "Cite as" line with no DOI field. The first page of the paper shows no DOI either. Wagner et al. 2022 (ref. 15 of [9]) attach the ICASSP 2020 DOI (10.1109/ICASSP40776.2020.9053447) to this paper by mistake, and the review rightly does not repeat it. The bibliographic line, the row (`doi: ""`) and `fixed_version` "(no DOI assigned)" are correct.
- **Simon Preuß and Simon Stone.** The review, the JSON files and the audits never say they are the same person. The same-group label rests on Peter Birkholz being a co-author, which the target's reference list supports ([3]-[5]). Keep it that way. No source here supports the identity.
- **Published M05 table is append-only.** Against origin/main: the first 7 `read_fulltext` entries are unchanged and 8 are appended. `tally` is unchanged, including its 2010-03 usual approach and its 2025 state of the art. All 103 published candidates are unchanged. 7 candidates and the slug-suffixed keys are appended, and `used_by` is appended.
- **Target numbers.** These match the text: 124 contact, 5 distance and 1 lip sensor (§2); 52% from the distance sensors only (Fig. 3 caption); 150 samples and 5+5 repetitions (§3.3, Fig. 3); "Performance Accuracy" never defined; participant given only as "the same speaker"; nothing about sessions or re-insertion of the palate; no chance level. Chance 3.3% and a standard error of about 4.1 points (√(.52·.48/150)) are correct.
- **Priors.** Birkholz 2012 Table 1 gives 64.9 / 64.9 / 69.1 (6 vowels, 97 items, four-fold, one speaker). Wang 2012 has 10 speakers, Hofe 2013 has 3 and Wang 2014 has 7. Cheah's "data were not merged across different sessions" (Sec. 4.4) is quoted correctly.
- **M04 not reported.** This holds. No section says whether the words were said silently, mouthed or aloud. The Abstract has "spoken by the same subject" and Fig. 3 has "articulated", and neither settles it. Finding M5 covers how it is framed.
- **Chronology.** Cheah 2016 (2016-02) is prior, one month before the window. [8] (2020-05) and [9] (2022-03) are labelled [later]. I found no in-setting recognizer from 2016-03 to 2017-03 in the wiki. The concurrent same-group paper (Birkholz et al., Interspeech 2016, velar state detection) uses acoustic nasal sensing, so it falls outside the setting.
- **Language.** No Japanese, and no banned wording in the review text. For the JSON files see L5 and L6.

## Findings

### H1 (high): absence claim made without the full-text step
- **Location:** M05 section, "Word recognition from palatal optical distance has no prior in the setting (0 of 18, Appendix)"; Appendix "word recognition from palatal optical distance 0 of 18"; `extra.json` `word_level_palatal_optical_prior: 0`.
- **Evidence:** In both audits `fulltext_pattern` is `null` and `recall_sample` is `[]`. The count comes from the ledger search alone. rules.txt: "Absence/novelty claims need read priors plus the full-text step in its usual form (fulltext_pattern, recall sample) over the whole wiki."
- **Fix:** Run `--fulltext-pattern` (optopalatograph|glossometr|optical distance|stomatograph plus recogni|classif) over the whole wiki and read the recall sample, then keep the sentence with the result. If that cannot be done, delete the clause "Word recognition from palatal optical distance has no prior in the setting (0 of 18, Appendix), but it" and keep "It is shown once, for one speaker". This saves about 95 characters.

### H2 (high): "Competitive ... does not hold" uses comparators that differ in task and training data, and leaves out the closest prior
- **Location:** Verdict, last sentence; "Where the claims outrun the evidence", bullet 3; M05 **State of the art** ("in 2016 an intra-oral PMA retainer gave 75.7% ...").
- **Evidence:**
  - Cheah 2016's 75.7% is HMM word accuracy on *connected* digit sequences of up to seven digits, an 11-word vocabulary (notes c9, c15; Sec. 4.2). That is a different task and metric from 30-class isolated-word classification, which is the objection the review itself raises against the paper's EMG figure.
  - Wang 2012's 93.71% is speaker-dependent leave-one-sequence-out accuracy. 220 sequences over 10 speakers gives about 22 sequences per speaker, so about 21 training repetitions per word against the target's 5 (Sec. 3.1, Sec. 4; inference from 5,500 samples / 25 words / 10 speakers). The Verdict gives "over 10 speakers" without "speaker-dependent" or the training amount.
  - The closest prior is Hofe et al. 2010 (`isca-hofe10_interspeech`, Interspeech 2010). It is already in both populations (M05: PMA, 18 prior; M12: 6 prior) and was read in the published M05 table. It used one male speaker, 57 isolated words, whole-word models trained with Viterbi (as the target is), four-cycle jack-knife with 15 training instances per word, a forced choice, and reached 98% word accuracy (Sec. 3.1, 4.1-4.3, Conclusions). It is closer to the target than either cited work on speaker count, task and training method, and it is the best result at the time on that protocol.
- **Fix:**
  - Verdict: replace the clause from '"Competitive performance accuracies" (§4) does not hold ...' up to '[[4]](#ref-4);' with: '"Competitive performance accuracies" (§4) is not supported: a one-speaker PMA recognizer reached 98% on 57 isolated words with 15 training repetitions [Hofe 2010];'. This is about the same length.
  - M05 **State of the art**: open with Hofe 2010's 98% (one speaker, 57 words, jack-knife), not Cheah's 75.7%.
  - Claims bullet 3: change the tail "75.7% [7] and 93.71% [4] were prior" to "98% for one speaker on 57 words was prior [Hofe 2010]".
  - Add Hofe 2010 to refs.json. Cheah stays cited through M12 for the session-merging point.

### H3 (high): two miscounts in the M12 protocol tally
- **Location:** M12 **Usual approach** ("4 rotated test folds ... 3 tested 10, 3 and 7 speakers"); Appendix M12 ("rotated folds 4, one partition 1, unresolved 1; two or more speakers 3, one speaker 2, unresolved 1"); `slots.json` M12 `matched: 4`; `extra.json` M12 `n: 4`, `two_or_more_speakers_prior: 3`; M12 audit `tally_at_target_time`.
- **Evidence:**
  - Hofe 2010 is counted as "one partition", but its Sec. 4.3 says "Jack-knife training and testing was carried out in four cycles, using three subsets for HMM training and the fourth for testing". That is rotated folds.
  - `doi-10.3115-v1-w14-1906` (Wang, Samal & Green, SLPAT 2014) is counted with "unresolved" speakers, but its Abstract says "Three English talkers participated in this test, where they mouthed (silently articulated) phrases", and recognition was speaker-dependent (Sec. 2).
  - Corrected counts are rotated folds 5 of 6 and two or more speakers 4 of 6 (10, 3, 7 and 3).
- **Fix:** Correct the audit, the Appendix, `slots.json` (`matched: 5`), `extra.json`, and the M12 text: "5 rotated test folds within speakers and 4 tested 10, 3, 7 and 3 speakers". This adds about 6 characters. "Behind" still holds and is stronger: at least 3 earlier papers meet both conditions, and the best one read is named. The 4 of 6 count also supports M04, since a prior in the setting states its speaking mode ("mouthed (silently articulated)").

### M1 (medium): wrong date for when palatal contact entered recognizers, and "onto the palate" claims too much
- **Location:** Verdict sentence 1, "palatal contact entered recognizers in 2000 [[2]]"; M05 **Usual approach**, "The paper moves word recognition onto the palate."
- **Evidence:** The review's own Appendix counts Soquet et al. as an EPG prior "reported in [2]". Wrench & Richmond 2000 date it to 1999 (ref. 3: "Complimentary cues for speech recognition", Proc. ICPhS 1999, 1645-1648). They describe 3 EPG contact coefficients with Movetrack lip and jaw data (Sec. 1) and "improvements determined at word level by Zlokarnik [1] and Soquet [2]" (Sec. 4). Cheah 2016's sensors also sit on the palate, in a dental retainer "mounted under roof of the user's mouth" (Abstract), and that system recognizes words.
- **Fix:** Change "in 2000 [[2]]" to "by 1999 (Soquet et al., in [[2]])", which adds about 20 characters. Change "moves word recognition onto the palate" to "moves word recognition onto palatal optical distance", which adds about 17.

### M2 (medium): the stated reason for the M05 verdict does not follow the rule
- **Location:** Verdict sentence 1 ("this is standard, since palatal contact entered recognizers ... and the same group recognised vowels ..."); `slots.json` M05 note.
- **Evidence:** The review's usual approach is point tracking with EMA or PMA in 15 of 18, and palatal sensing is a minority (4 of 18), so the target departs from the usual approach. "Standard" is right only because the departure is shown without repetition (one speaker, one split). rules.txt: "A single-participant study needs another form of repetition to be judged — state which." The Verdict instead argues that the design is not new. That conflicts with the M05 section's own 0 of 18 (see H1).
- **Fix:** Verdict sentence 1: replace "this is standard, since palatal contact entered recognizers in 2000 [[2]] and the same group recognised vowels from the combined palate in 2012 [[3]] (Appendix)" with "this departs from EMA/PMA point tracking (15 of 18, Appendix) but is standard: one speaker and one split give no repetition, and the group's 2012 vowel recognizer [[3]] used the same palate". This is about the same length. Point the M05 note at the missing repetition across speakers, splits or sessions.

### M3 (medium): the M12 state of the art is outside the review's own setting and leaves out its deciding conditions
- **Location:** M12 **State of the art**; 13-components table M12 cell "88.87% inter-session, 50 words, radar, 2022"; `extra.json` M12 `state_of_the_art`.
- **Evidence:** The setting is "sensors that track or touch the articulators: EMA, PMA, EPG, palatal optical distance, EOS" (Appendix). Wagner et al. 2022 placed radar antennas "on the left and right cheek and on the chin" (Methods). Neither the text nor the cell gives that it is speaker-dependent, 2 male speakers, 3 sessions over two days, leave-one-session-out with 3 splits, or 50 classes. rules.txt: "Apply ONE setting definition across slots", and state-of-the-art lines "state the conditions that decide the result".
- **Fix:** Either use the in-setting result (EOS, 56.17% across speakers on 30 words [8], via [9]) as the M12 state of the art, or keep the radar figure and say in the same line "outside the setting (cheek and chin antennas), speaker-dependent, leave-one-session-out over 3 sessions". To pay for the characters, drop "99.17% multi-session and" from the text.

### M4 (medium): the M05 state of the art is second-hand and its comparison is not like-for-like
- **Location:** M05 **State of the art** ("The paper's 52% is 45 points below the later within-speaker figure on a vocabulary of the same size (inference)"); 13-components table M05 cell "97%, 30 words, one speaker, EOS, 2020 [[8]] [later]".
- **Evidence:** The 97% and 56.17% exist in the wiki only as one sentence in Wagner et al. 2022 (Discussion; read_fulltext role sota). The ICASSP 2020 paper is not in the wiki (`stone2020cross` pid `[]`). The text attributes the numbers correctly ("as summarised in [9]"), so using them is acceptable. The table cell cites [8] alone, though, as if [8] had been read. [9] does not give the sensor subset, classifier, repetition count or session handling behind the 97%, so the 45-point gap mixes a distance-only nearest-neighbour baseline with an unknown full-system setup. SKILL.md also asks for relative change as well as absolute: error 48% against 3%, a 16-fold difference (inference).
- **Fix:** In the table cell, change "[[8]](#ref-8) [later]" to "[[8]] via [[9]] [later]". In the text, change "on a vocabulary of the same size (inference)" to "with conditions [[9]] does not give (inference)". This is about the same length.

### M5 (medium): the speaking-mode framing leaves out the authors' definition and the "reference only" label
- **Location:** Verdict sentence 4 ("although the interface records an audio track (Figure 2)"); claims bullet 1 ('"Silent-speech" in the title and Abstract ... Figure 2 shows a recorded audio track'); table M04 "Not stated; audio recorded"; row `en.mode`.
- **Evidence:** The authors define the term by input: "Silent-speech recognition refers to the recognition of speech without any acoustic data" (Abstract; also §1). Fig. 2 labels the track "audio track (reference only)". The system meets the authors' own definition. What is missing is the speaking mode, not a misuse of the title. SKILL.md: "report what the authors themselves say before criticising it".
- **Fix:**
  - Claims bullet 1: replace with '"Silent-speech" is defined by input, recognition "without any acoustic data" (Abstract), and audio is "reference only" (Figure 2); whether the words were voiced is never stated (§3, Figure 3).' This is about the same length.
  - Verdict: change "although the interface records an audio track (Figure 2)" to "although an audio track is recorded for reference (Figure 2)".
  - M04 cell: change to "Not stated; audio kept for reference".

### M6 (medium): the new M12 table carries chronology labels from another target
- **Location:** `M12-articulator-sensor-recognizer-test-protocol.audit.json`, `candidates[].chronology`.
- **Evidence:** `isca-wang12e_interspeech`, `isca-hofe13_interspeech`, `isca-wang14g_interspeech`, `isca-wang15g_interspeech`, `doi-10.3115-v1-w14-1906` and `doi-10.5220-0005824501080116` (2016-02) are all marked `"chronology": "later"`. The labels were carried over from the published M05 table, whose target is 2010-03. The same file's `tally_at_target_time` counts them as prior to 2016-03. This is a new table, not a reused one, so its candidates must be dated against this target.
- **Fix:** Re-date the M12 candidates against 2016-09 with prior before 2016-03 and [concurrent] from 2016-03 to 2017-03. Leave the published M05 candidates as they are (append-only).

### M7 (medium): the "confirmed" tier includes designs that were never read
- **Location:** M05 **Usual approach** "15 of 18 ... (confirmed, Appendix)"; table "of 18 prior (confirmed 15)"; `slots.json` M05 `matched_tier: "confirmed"`; `extra.json` M05 `tier: "confirmed"`.
- **Evidence:** Of the 15 point-tracking studies, 4 (Zlokarnik 1995, Fagan 2008, Gilbert 2010, and Hofe 2013 in Speech Communication) are known only from other papers' reference lists (`prior_without_source_text_list`). Counting only studies with source text gives 11 of 12. The Appendix lists those 6 studies but still calls the total confirmed.
- **Fix:** In the text, change "(confirmed, Appendix)" to "(11 of 12 read, Appendix)". Keep 15 of 18 in the Appendix with its split. In the JSON, either give the tier with the split or use 11 of 12 as the confirmed count.

### L1 (low): "as the target does" claims more than the target says
- **Location:** M05 section, "with EPG reduced to four indices after Nguyen, as the target does (§3.1)".
- **Evidence:** The target says only "the EPG coefficients proposed by [9] are used" (§3.1) and gives no count. The four indices come from Birkholz 2012 Sec. 3. The 52% used no EPG input (Fig. 3).
- **Fix:** Change "as the target does (§3.1)" to "the method the target cites (§3.1)". This is about the same length.

### L2 (low): a notes quote is cut short before one of its numbers
- **Location:** `notes.json` b2, which supports "64.9% vowel recognition from contact sensors alone".
- **Evidence:** The quote "optical sensors as input, a recognition rate of 64.9% was" does not contain the contact-sensor condition. The source sentence is "Hence, based on only the contact sensors or only the optical sensors as input, a recognition rate of 64.9% was achieved." (Sec. 3). SKILL.md lists this as the most frequent error: every number and condition must be inside the quote.
- **Fix:** Put in the full sentence and run verify_quotes again.

### L3 (low): the EMG figure is presented as the paper's comparator
- **Location:** Claims bullet 3, "the comparison offered is an EMG word error rate of up to 60% (§1)".
- **Evidence:** §1 cites the 60% as background ("word error rates are still relatively high ... e.g., up to 60 % in [2]"). §4 gives no comparator at all. The target's 52% accuracy (48% error, inference) falls inside that range, which is probably the authors' unstated frame.
- **Fix:** Change to "no comparator is given; §1 cites EMG error rates up to 60%, another sensor, task and metric". This is shorter.

### L4 (low): condition words are missing from Wang 2012 in the M12 verdict line
- **Location:** M12 closing line, "the best 93.71% on 25 words over 10 speakers [[4]]".
- **Evidence:** g2 condition: speaker-dependent, leave-one-sequence-out per speaker, one session per speaker. SKILL.md frequent errors: name speaker dependence and session on both sides of every comparison.
- **Fix:** Change to "93.71% speaker-dependent on 25 words, 10 speakers, one session each [[4]]". This adds about 30 characters, paid for by L3.

### L5 (low): banned wording in `slots.json`
- **Location:** `slots.json` M13 note, "Contact-sensor noise named by the authors (Sec. 4)."
- **Evidence:** "named by" is on the banned list.
- **Fix:** Change to "Contact-sensor noise conceded by the authors (Sec. 4)."

### L6 (low): process notes in `verification_status`
- **Location:** `extra.json` and `<slug>.json` `verification_status.gates` ("check_review 0 FAIL, 1 WARN (read count includes reads already in the reused published M05 table); verify_quotes 0 missing; audit_tally 0 FAIL"); open item "Fig. 3 confusion-matrix diagonal not tallied cell by cell; the 52% is the caption value."
- **Evidence:** These are script names, gate output and a note about what was not done, in published JSON values. The brief says no process notes in JSON values, including verification_status.
- **Fix:** Remove `gates` from the published JSON and put it in the hand-off. Restate the second item as a fact about the paper: "The 52% is the Fig. 3 caption value; the paper gives no per-word accuracies in text." Keep the first open item (the 2020 figures come from [9]).

### L7 (low): one earlier same-group design is missing from the Appendix
- **Location:** Appendix "Setting", same-group sentence.
- **Evidence:** The audit records `isca-preu13_interspeech` (Preuss, Neuschaefer-Rube & Birkholz, Interspeech 2013, real-time vocal-tract animation driven by optopalatography; the wiki also has it as `doi-10.21437-interspeech.2013-176`). It was excluded because it has no recognizer, but the Appendix names only the 2011 and 2015 same-group papers. rules.txt asks for the authors' own earlier designs to be listed.
- **Fix:** Add "the 2013 optopalatography animation paper" to the list of excluded same-group work. Name it by year and topic only, and do not link it to the target's first author. This is in the Appendix, so it does not count toward the body length.

## Budget note (body 6,992 of 7,000)

Additions: H2 is about +0, H3 about +6, M1 about +37, M2 about +0, M3 about +0 (net of the dropped 99.17%), M4 about +0, M5 about +0, L1 about +0, L4 about +30. That is about 73 in total.

Cuts:
- H1 deletion: about -95.
- L3: about -25.
- Delete "; in MOCHA, EPG cut phone error a further 1.5% absolute on top of EMA [[10]]": about -70. [10] stays cited in the M05 usual approach.

Net is about -117, which leaves room under 7,000.
