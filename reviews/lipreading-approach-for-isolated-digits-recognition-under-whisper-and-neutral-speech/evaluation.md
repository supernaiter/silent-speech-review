# Evaluator: a language model separate from the writer

Review: Tao, F., Busso, C. "Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech", Interspeech 2014, pp. 1154-1158, doi:10.21437/Interspeech.2014-294.
Date of evaluation: 2026-12-05.

Totals: 2 major, 9 medium, 13 minor (24 findings). The body stands at 6,998 of 7,000 characters, so every fix below has to free as many characters as it adds.

## Verified without a finding

- Dating: Interspeech 2014 (14-18 September 2014) gives first public 2014-09; prior before 2014-03, [concurrent] 2014-03 to 2015-03. The window is applied the same way in the text, the metadata and all four appended topic entries.
- DOIs (Crossref): target 10.21437/Interspeech.2014-294 (pp. 1154-1158); Florescu et al. 10.21437/Interspeech.2010-195 (pp. 450-453). The review uses the correct DOI. One wiki manifest for this paper carries 10.21437/Interspeech.2010-96, which Crossref assigns to an unrelated paper (Fayolle et al.), and the review does not repeat that error. Also correct: Ru et al. 10.21437/Interspeech.2008-347, Petridis et al. 10.1109/ICASSP.2018.8461596 (pp. 6219-6223), Heracleous et al. 10.1587/elex.6.77 (6(2), 77-83) and NestLipGNN 10.32604/cmc.2026.078089.
- Table 1 arithmetic: 82.64-71.85 = 10.79; 52.34-50.87 = 1.47; 82.64-52.34 = 30.30; 80.78-52.93 = 27.85; the gap between them is 2.45; adaptation gains 24.38, 23.90 and 17.27; 2.06/52.93 = 3.9% and 3.3/68.0 = 4.9% relative. Abstract and Sec. 5 values (80.8, 52.9, 80.78, 8.9) match Table 1.
- Retained and discarded clips: 3,562+838 = 4,400 neutral and 3,591+809 = 4,400 whisper (40 speakers x 11 labels x 10 repetitions).
- The 71% (Sec. 4) and 63% (Sec. 5) figures are quoted correctly and both cite the target's ref. [5].
- Heracleous et al. 2010: two speakers, clean-trained visual HMMs, 9% average relative decrease on Lombard speech. Florescu et al. 2010, lips only, portable system: vocalised reference 36% on vocalised tests and 26.8% on silent tests, four speakers, mean with 95% confidence interval.
- Potamianos and Neti 2001: speaker-independent audio-, visual-only and audio-visual HMMs adapted with MLLR, MAP and their combination, with separate adaptation and test sets (Table 2, LVCSR and DIGITS). Lucey et al. 2005: speaker-dependent models built by per-speaker MLLR of visual HMMs.
- Luo et al. 2023: 87.91% at 0 minutes rising to 90.45% at 5 minutes on LRW-ID (Table 4), the same figures as the published speaker-adaptive lip-reading review. NestLipGNN: 92.3 ± 0.2% top-1 on LRW (Table 3).
- Counts match the appended dated counts: M03 34 and 10 of 125; M06 115 of 125; M12 54, 32 and 30 of 125.
- Published topic tables are append-only. Every earlier field and list item of the M03, M04, M06 and M12 tables is unchanged, and new material sits only under keys carrying this review's slug, plus used_by and added read entries.
- Banned wording: none of the listed process words appears in the review, slots, verdict, plan, extra metadata, row, reference JSON or the appended table entries. The gate reports 0 FAIL; its single WARN is the read-budget count from reused tables.
- The M03 point that the value of adaptation is unmeasured is fair. No speaker-dependent model trained on the three adaptation samples per digit is reported (Sec. 4, Table 1, Fig. 4), so the value of the 39-speaker prior over the target speaker's own data is not isolated.
- The Petridis et al. 2018 state-of-the-art line does concern speaking-mode mismatch: its Table 1 trains on normal speech and tests on whispered speech, giving 68.0 (2.1) and 64.7 (1.3). It agrees with the published Petridis review, which treats this target as the earlier whisper-drop precedent.

## Findings

### 1. Major: the M04 usual-approach count keeps 3 known false hits
- Location: M04 "Usual approach" line; the 13-components table, M04 row; slots M04 (matched 7); extra metadata M04 usual_approach (n 7, with 4 pids); Appendix M04 paragraph ("Usual design: ... 7").
- Evidence: the Appendix says the 7 prior hits split into "4 report such a result, 3 are conversion, a thesis chapter and a false hit". The appended check names the three non-results: a whisper-to-clear conversion study, a thesis chapter, and a lexical-modelling speechreading paper. Even so, the text, table and slots still state 7, and the metadata lists only the 4 true studies as pids. One quantity has two values.
- Fix: give the confirmed count with its tier, "4 of 99 (checked, Appendix)", in the text, table and Appendix, and set matched to 4 with a confirmed tier in the slots. If finding 2 adds studies, use the new confirmed total instead.

### 2. Medium: the M04 design class misses confirmed EMG audible-to-silent priors from the review's own population
- Location: M04 "Usual approach" ("on acoustic [5] or ultrasound-plus-lip signals [3]"); Appendix M04.
- Evidence: the published M04 overt-to-silent-transfer table lists studies that test a recognizer trained on audible surface EMG on silent EMG: doi-10.1109-asru.2005.1566521 (2005), doi-10.5220-0002814100220031 (2010) and doi-10.5220-0003169702950300 (2011). All three are prior, and all three sit in this review's 99-study population (whisper prior list), yet none is in its "normal-trained model tested on the unvoiced mode" class. The usual approach therefore omits the signal with the most such tests, and the count is too low.
- Fix: add the EMG studies to the confirmed count and name EMG among the signals, for example "on acoustic, EMG or ultrasound-plus-lip signals".

### 3. Major: appended per-review tally entries in three published tables contradict the review
- Location: the M03, M04 and M12 topic tables, keys "tally_" plus this review's slug. The M06 table has no such key.
- Evidence: the M04 entry under this slug gives as usual approach "large-vocabulary continuous dictation of whispered or murmured speech ... at the target time (2004-09)", n 3 of 5, and as state of the art a 2005 NAM dictation result of 93.9%. Those are another review's values, not 7 (or 4) of 99 and Petridis et al. 2018. The M12 entry gives n 52 of 159 and a 3.0% GRID WER state of the art (arxiv-1611.05358), not 54 of 125 and 68.0%. The M03 entry gives n 19 of 79, not 34 of 125. Because these entries are labelled with this review's slug, anyone reading the published tables gets the wrong numbers for it.
- Fix: rewrite each "tally_" entry for this slug from this review's dated counts, usual approach and state of the art, or remove it. Add the matching entry to M06, and set the confirmed flag on its state of the art.

### 4. Medium: "visual mode-mismatch tests date from 2010" is contradicted by a paper the review already cites
- Location: Verdict, sentence 2; M04 slot note.
- Evidence: Potamianos and Neti 2001 [4] report unadapted visual-only WER for HMMs "trained in normal speech" and tested on impaired speech, LVCSR and connected digits (Table 2). That is a visual train-on-normal, test-on-another-mode result nine years before [2] and [3]. The review cites [4] only for adaptation.
- Fix: "visual mode-mismatch tests date from 2001 [4]". Heracleous 2010 [2] then becomes optional (see finding 12).

### 5. Medium: the authors' broader first claim is not assessed, and Wojdeł 2003 is misdescribed
- Location: M04 paragraph ("Earlier, whispered sessions were pooled unscored in a Dutch lipreader [7]"; "The first-multi-speaker claim (Sec. 1) holds as worded").
- Evidence: Sec. 1 makes two claims. The review checks only the second (multiple speakers, isolated digits). The first reads in full: "With the exception of our early work which proofed the concepts [2], this is the ﬁrst study that use lipreading to recognize whisper speech." Wojdeł's Dutch lipreader was trained and tested on data that included whispered sentences, and was scored on them: "The test sentences were chosen such that we had one sentence from each of the subjects, with all normal, slow and whispered sentences present in this set." So "unscored" is wrong (the sentences were scored, pooled with the others), and the first claim does not hold as worded.
- Fix: "whispered sentences were scored, pooled with normal and slow ones, in a Dutch lipreader [7], so the Sec. 1 claim of the first lipreading of whisper fails; the multi-speaker, separately scored claim holds (Appendix: 0 prior)".

### 6. Medium: the authors' own earlier visual whisper-mismatch study is not named where it matters
- Location: M04 section; Appendix M04 ("the target's reference 2 ... is named by citation"); appended M04 table field "named_by_citation".
- Evidence: the target's ref. [2] (Fan, Busso and Hansen, EUSIPCO 2011) is the closest prior design and comes from the same group: lip features, isolated digits, trained neutral and tested whisper, one speaker. The target reports its numbers itself: "we achieved lipreading accuracies below 71% in matched conditions, and 55% in mismatched conditions" (Sec. 4). The M04 section never mentions it, although it is the precedent the "established mismatch test" verdict most depends on. The Appendix gives it no author or year. The rule asks for same-group priors to be named, described through the target's citation and labelled.
- Fix: add one sentence to M04: "The same group already ran this mismatch on one speaker with lip features (Fan et al. 2011, the target's ref. [2]): below 71% matched, 55% mismatched (Sec. 4)." In the Appendix and the table field, replace "named by citation" with "described through the target's ref. [2] (Fan, Busso, Hansen, EUSIPCO 2011)".

### 7. Medium: the appearance-only result is misread
- Location: M06 paragraph ("Appearance-only features are called about 40% worse (Sec. 4) without a table").
- Evidence: Sec. 4 says "the drop in performance is worse when only appearance based features are considered", with "approximately 40% in matched conditions" in parentheses. This sits in the speaker-dependent to speaker-independent discussion, right after the "approximately 27%" drop. It is the size of the speaker drop for appearance-only features, not a statement that those features score 40% worse.
- Fix: "Appearance-only features lose about 40% from speaker-dependent to speaker-independent, against about 27% combined (Sec. 4), with no table."

### 8. Medium: "the second fits no row" overstates the 18% inconsistency
- Location: "Where the claims outrun the evidence", bullet 3.
- Evidence: "over 18%" is literally true of two of the three Table 1 gains (24.38 and 23.90), so it does fit rows. Sec. 5 also qualifies it: "adaptation with only few samples per digit can improve the accuracy of the system over 18%". That may refer to fewer than three samples (Fig. 4, ADPT-1 and ADPT-2), whose values the text does not give. The real problems are that the minimum gain (17.27, neutral-to-whisper) falls under 18 and that Sec. 1 and Sec. 5 state different floors.
- Fix: "Sec. 1 says over 24% and Sec. 5 over 18%; Table 1 gives 24.38, 23.90 and 17.27 points (inference), so neither floor covers the mismatched row, and the sample count behind 18% is not stated."

### 9. Medium: the CUAVE overreach misses the authors' own 85% citation, and the M12 state of the art is not the best speaker-independent digit result
- Location: "Where the claims outrun the evidence", last bullet; M12 "State of the art"; table M12 row.
- Evidence: Sec. 2 cites Benhaim et al. [16]: "They reported 85% accuracy in speaker independent tests (36 speakers)" on CUAVE isolated digits. Sec. 4 then compares 52.93% only with 47%, 53.3% and 64% on CUAVE and calls it "very competitive". The paper itself holds the strongest counter-evidence, and the review does not use it. The authors' own caveat should also be credited: "Since the recording of the AVW database are less controlled than the recordings of the CUAVE database" (Sec. 4). Separately, the M12 state of the art (68.0%, 10 digits) is lower than a prior speaker-independent digit result the target cites. If the line is meant as a protocol exemplar (validation speakers, SD over runs), it should say so.
- Fix: in the bullet, "the authors' own Sec. 2 cites 85% speaker-independent on CUAVE digits [their ref. 16], left out of the Sec. 4 comparison". For M12, label the state of the art as the best spread-reporting protocol on mode mismatch, or choose a best speaker-independent digit result and state its conditions.

### 10. Medium: the Petridis et al. 2018 conditions are misstated
- Location: M04 "State of the art" ("a speaker-independent lipreader on 53 speakers"); M12 "State of the art" ("10 digits, 53 speakers"); extra metadata state-of-the-art metric strings.
- Evidence: Sec. 4.2 reads "30, 10, 13 participants are used in the training, validation and test sets, respectively, for the digits experiments", with 650 test utterances. The SD is over 10 runs that differ in initialisation (Sec. 4.3), not over speakers. There are 10 classes (chance 10%).
- Fix: "30 training, 10 validation and 13 test speakers, 10 classes, SD over 10 initialisations". The validation split also sharpens the M06 point about selecting features without one.

### 11. Minor: the relative-drop comparison is presented as agreement although the starting points differ
- Location: M04 paragraph ("3.9% relative (inference), close to the [later] 4.9%").
- Evidence: the two drops start from 52.93% and 68.0%, with 11 against 10 classes, leave-one-speaker-out over 40 speakers against a fixed 13-speaker test, HMM against BLSTM, and no spread in the target. Under the review rules a comparison from different starting points is not evidence of similarity.
- Fix: "3.9% relative (inference), the same direction as the [later] 4.9% from a 68.0% start on 13 test speakers".

### 12. Minor: a Lombard (voiced) study decides an unvoiced-mode verdict
- Location: Verdict sentence 2; M04 paragraph; slots M04 note.
- Evidence: the M04 inclusion rule excludes voiced-only recognizers. Heracleous 2010 tests Lombard speech, a voiced mode, and the appended check itself calls it "a voiced mode". Using it as a deciding prior applies a wider setting than the one counted.
- Fix: present [2] as a boundary case and rest the verdict on [4] (finding 4), [3] and the target's ref. [2] (finding 6).

### 13. Minor: "whisper is not visually harder" goes further than the review's own evidence standard
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: the claim rests on 82.64 against 80.78, a 1.86-point difference with no spread, while the review faults the paper for having no spread. The authors' own reading should be reported first: "The drop by 9% in accuracy suggests slight visual differences in speech production between neutral and whisper mode" (Sec. 4).
- Fix: "Table 1 gives no sign that whisper is visually harder: matched whisper scores 1.86 points above matched neutral (no spread); the authors read the 9-point mismatch as slight visual differences (Sec. 4), but the loss follows the training mode."

### 14. Minor: "on one whisper test set" states something the paper does not say
- Location: Verdict sentence 4.
- Evidence: Sec. 4 defines the speaker-dependent folds ("one sample per digit as testing set"), but it does not say that the neutral-trained whisper test uses the same whisper samples as the whisper-on-whisper folds.
- Fix: add "(inference)" after "on one whisper test set", or ask the authors in the Questions section.

### 15. Minor: the dropped feature alternatives are framed as a finding when the authors disclosed them
- Location: M06 paragraph ("dropped alternatives were judged on the test corpus with no validation split (Sec. 3.2)").
- Evidence: Sec. 3.2 says only "During our preliminary evaluation" and "These features did not improve the performance presented here, so these results are not included." It does not name the data used, so "judged on the test corpus" is an inference. The omission is the authors' own disclosure and should be credited as such.
- Fix: "The authors report dropping three alternatives in preliminary tests without results (Sec. 3.2); with no validation split described, selection on the evaluation data cannot be excluded (inference)."

### 16. Minor: the chance level is the authors' own figure
- Location: "Where the claims outrun the evidence", last bullet ("chance here is 9.1% (inference)"); slots M07 note.
- Evidence: Sec. 4 already says "(chance level is 9%)".
- Fix: "chance is 9% (Sec. 4; 1/11 = 9.1%)".

### 17. Minor: the discarded-clip share is rounded wrongly and its point is unclear
- Location: "Where the claims outrun the evidence", bullet 5; slots M11 note.
- Evidence: 838/4,400 = 19.0% but 809/4,400 = 18.4%, so "about 19% of each mode" is inexact. The bullet also never says why the discards matter. The paper reports the totals honestly (Sec. 3.2) but gives no breakdown by speaker or digit, so the speaker-independent folds may be unbalanced.
- Fix: "about 18-19% of each mode (inference), with no per-speaker or per-digit breakdown (Sec. 3.2)". Question 3 already asks for the breakdown.

### 18. Medium: the row fields are wrong or empty
- Location: row JSON, en block.
- Evidence: speaker, session and mode are "Not stated". The paper gives 40 speakers with both speaker-dependent and leave-one-speaker-out folds (Sec. 4), one isolated-digit session per subject (Sec. 3.1), and neutral and whispered modes with offline evaluation. Task, vocabulary, key_result and limitations are empty, and tags is empty. The published rows for the Petridis and speaker-adaptive reviews fill all of these.
- Fix: speaker "Both (40 speakers; speaker-dependent and leave-one-speaker-out)"; session "Isolated-digit session; fold-to-session assignment not stated"; mode "Offline"; task "Visual-only isolated digit recognition, neutral and whispered speech"; vocabulary "11 digit labels (1-9, zero, oh)"; key_result from Table 1; limitations from the claims section. Add the usual modality, body-site and deployment tags.

### 19. Minor: the metadata SHA-256 is labelled as the PDF but is the text file's hash
- Location: extra metadata, component_review (fixed_version, sha256).
- Evidence: the value given (6d26c7c2...) is the hash of the extracted text. The ISCA PDF has a different hash (012e08ea...).
- Fix: label it as the text hash or give the PDF hash.

### 20. Minor: Ru et al. 2008 lacks pages, and its conditions are not stated beside the comparison
- Location: reference 5 and its BibTeX entry; M04 paragraph ("acoustic whisper digits fall from 95.45% to 32.95% [5]").
- Evidence: Crossref gives pp. 1141-1144. In the text the comparison omits Mandarin, acoustic HMMs, and the 10/10 speaker-disjoint split (Sec. 3.3).
- Fix: add the pages, and write "Mandarin acoustic digits, 10 training and 10 test speakers".

### 21. Minor: the M06 state of the art lacks its deciding conditions and confirmation flag
- Location: M06 "State of the art"; appended M06 state-of-the-art entry.
- Evidence: the line gives "500-word LRW" only. It omits word-level classification from in-the-wild clips with speakers not held out by design, and the reported ± 0.2. The appended entry has no confirmed flag, although the value is confirmed in Table 3.
- Fix: "92.3 ± 0.2% top-1, 500 words, word-level in-the-wild clips [11]", and set the flag.

### 22. Minor: the M03 verdict reason is implicit
- Location: M03 section.
- Evidence: the usual approach is mean normalisation (34 of 125), while the target's design, MLLR plus MAP, is named in only 10 of 125. The "standard" verdict therefore rests on the 2001 precedent [4] combining both methods, not on matching the most common design. That should be said in one clause. Seko et al. 2013 (MAP of visual HMMs with an open, separate-test condition), which the speaker-adaptive review uses for the same table, is a closer pre-2014 precedent if room allows.
- Fix: "Verdict: standard, because [4] already combined MLLR and MAP on visual HMMs with separate adaptation and test sets."

### 23. Minor: process-flavoured wording in the Appendix
- Location: Appendix (dating sentence "checked overrides"; population sentence "a checked list"; M04 "(checked: ...)").
- Evidence: these phrases describe the reviewer's procedure rather than the data.
- Fix: replace them with plain data, for example "months from arXiv ids, ISCA venue months or the publisher record", "non-decoders removed by category", and "4 report such a result".

### 24. Minor: the "different whisper strategies" bullet should credit what the authors did
- Location: "Where the claims outrun the evidence", bullet 2.
- Evidence: the authors present this as a suggestion ("suggesting that people use different whisper strategies (e.g., hyper/hypo-articulation)", Sec. 4), not a result. The bullet's arithmetic is right, but it should say the authors hedge and that the 2.45-point gap carries no spread.
- Fix: begin with "The authors suggest" and keep the arithmetic.

## Top findings

1. The M04 count is 7 although the review's own check finds only 4 true designs (finding 1). The same design class misses three confirmed EMG audible-to-silent priors that are in its own population (finding 2).
2. The appended per-review tally entries in the published M03, M04 and M12 tables carry another review's usual approach and state of the art (finding 3).
3. Visual speaking-mode mismatch is dated to 2010, but Potamianos and Neti 2001 [4], already cited, tested normal-trained visual HMMs on impaired speech (finding 4).
4. The Sec. 1 claim of the first lipreading of whisper is left unassessed, although Wojdeł 2003 scored whispered sentences, and "unscored" is wrong (finding 5). The same group's Fan et al. 2011 visual whisper-mismatch study is not named in M04 (finding 6).
5. The appearance-only 40% is misread (finding 7), "fits no row" overstates the 18% inconsistency (finding 8), and the CUAVE overreach misses the authors' own 85% citation (finding 9).
