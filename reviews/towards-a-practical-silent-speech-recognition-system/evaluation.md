# Evaluator: a language model separate from the writer

Target: Deng, Heaton, Meltzner, "Towards a Practical Silent Speech Recognition System", Interspeech 2014, doi:10.21437/Interspeech.2014-296.
Version check: both wiki folders (isca-deng14b_interspeech, isca-deng14b-practicalssi) hold the target article itself; the PDF sha256 matches extra.json (f047d8ad...e800).
Gates rerun read-only: check_review.py 0 FAIL, 1 WARN (read budget: "34 papers read in full besides the target (budget 8)"); verify_quotes.py 130 found, 0 missing, 11 unchecked; body 6,959 characters.

Findings: 3 High, 8 Medium, 9 Low.

---

## 1. High: M06 LDA and decision-tree counts are wrong (4 of 10 each)

- **Location:** Body, M06 Usual approach ("Decision-tree units and LDA each appear in 4 of 10 prior sEMG phone recognizers [[7]]"); Appendix M06 articulatory ("decision-tree context-dependent units 4, LDA over stacked frames named 4"); appended `filtered_population_towards-a-practical-...` in M06-articulatory audit (`counts`); claims.md row 7.
- **Evidence:** 9 of the 10 listed priors state LDA over stacked frames. Only Walliczek 2006 does not.
  - Jou 2006 Interspeech: "linear discriminant analysis (LDA) is applied to a 15-frame (-7 to +7 frames) seg[ment]".
  - Jou 2007 ICASSP: the same sentence.
  - Wand 2007: "In all experiments, an LDA is applied to the final feature".
  - Wand 2009 BIOSIGNALS: "an LDA transformation matrix".
  - Schultz and Wand 2010: LDA.
  - Janke BIOSIGNALS 2010: "apply LDA on the TD15 feature".
  - Janke 2010 Interspeech and Wand 2011 Interspeech: "In all cases, we apply LDA on the TD15 fea[ture]".
  - Wand 2011 BIOSIGNALS: "In all cases, we apply LDA on the TD15 feature to reduce it to 32 dimensions".

  Decision-tree or bundled context-dependent units appear in at least 6 of the 10, not 4. Besides the four counted, Janke 2010 Interspeech says "We use bundled phonetic features to optimally model phonetic units", and Wand 2011 BIOSIGNALS says "All experiments used bundled phonetic features (BDPFs) for training and decoding". The member label for Wand 2011 BIOSIGNALS ("KIT phone recognizer") hides both. Claims.md row 7 supports the claim only with a frame-size quote (p7).
- **Fix:** Recount and write "LDA over stacked frames 9 of 10; decision-tree or bundled context-dependent units 6 of 10" (pattern match, passages read), and correct the appended `counts` and member labels. This makes the M06 verdict stronger: a discriminant transform over ±4 context frames (HLDA here) was the norm in sEMG at the time. Replace the claims.md quote for row 7 with one of the LDA or BDPF quotes above.

## 2. High: the 2017 state-of-the-art setting is misread; the group's later best fixed window is the 2014 "baseline"

- **Location:** Body, M06 State of the art ("against 11.4% for the best fixed 30 ms / 20 ms setting [[8]]"); extra.json and the M06-window audit `state_of_the_art.metric` ("30 ms / 20 ms: 11.4%"); notes.json entry at line ~1820.
- **Evidence:** The 2017 paper reports window/**overlap**, not window/shift:
  - "the window/overlap pair of 30ms/20ms was the most effective for the largest number of subjects (3) providing a mean WER of 11.4%"
  - "windows with 25 ms overlap produced the highest WERs"

  A 30 ms window with 20 ms overlap has a 10 ms shift. That is exactly the target's Table 3 baseline "B-Baseline with 30ms window and 10ms shift", which the target calls "far from optimum for sEMG-based speech recognition" (Sec. 3.1; Abstract key finding 1). The review uses the target's size/shift notation, so readers will take "30 ms / 20 ms" as a 20 ms shift.
- **Fix:** Write "30 ms window, 10 ms shift (20 ms overlap)". Add one sentence (inference) saying that the group's own later best fixed setting is the acoustic default that this paper calls far from optimum. Give the conditions as well: 8 laryngectomy speakers, vocabulary of about 2,000 to 2,500 words, speaker dependent, per-subject choice on test WER.

## 3. High: the M05 verdict rests on a paper that was not read, and its design is presented as if read

- **Location:** Body, M05 Usual approach ("a search over trained models by this group, 11 sensors cut to 8 [[10]]") and the M05 verdict line ("Verdict: standard: the search is the group's 2009 design [[10]]"); verdict.json `position`; row.json `expert_take_long`; Appendix M05 ("search over trained models 1 [[10]], named by citation in the target"); slots.json M05 `matched_tier` "confirmed (read or named by citation...)".
- **Evidence:** Colby 2009 (doi:10.1109/ICASSP.2009.4959623, which Crossref confirms) is not in the wiki and was not read. The target does not describe a search over trained models. It says only "based on a sensor subset selection study, with less than 0.5% loss in recognition accuracy [26]" (Sec. 4.3). The "all subsets" design comes from the later 2017 paper: "systematically analyze subvocal speech recognition performance from all possible subset combinations ... [28]". So the appendix names the wrong source for the classification. Under the rules, a verdict may not rest on an unread paper, and a citation-only prior must be labelled as such.
- **Fix:**
  - Label Colby 2009 in the body as "known through the target's citation and its description in [[8]], not read".
  - In the appendix and the appended `members.source`, say that the design is taken from [[8]] (2017, same group).
  - In slots.json, separate the tiers: matched 1 by citation, read 0.
  - Base the "standard" verdict on the read priors. Sridhar 2010 (read) already ranks sensors with a cheap proxy before recognition (mutual information) and reports "80.6% with the best 5 sensor subset ... in comparison with 79.6% ... complete set of 11 sensors". The monophone screen is a variant of that idea.
  - Keep Colby 2009 only as supporting context, with its label.

## 4. Medium: the best comparable M12 result is not like-for-like (audible EMG, 2 speakers)

- **Location:** Body, M12 State of the art ("21.93% WER on held-out sessions, 108 test words (2011) [[13]]"); table row M12; slots.json M12 `note` and `sota`; extra.json M12 verdict.
- **Evidence:** In Wand and Schultz 2011, the session-independent systems were "trained on audible EMG". Silent EMG appears only in cross-modal testing on 13 sessions ("took the acoustic models from these systems, which had been trained on audible EMG, and applied them to the available silent EMG test sets").
  - 21.93% is the multi-session SI recognizer, trained on 280 sentences from 7 sessions of 2 speakers.
  - Decoding used "a trigram Broadcast News language model giving a perplexity on the test set of 24.24" over 108 test words.
  - The target is silent mouthing by 6 speakers with no stated LM.
  - The value 21.93% and the held-out-session condition are correct ("No data from the session on which the system is tested may form part of the training corpus").
- **Fix:** Write "21.93% WER on held-out sessions, audible EMG, 2 speakers, trigram LM over 108 test words (2011)". Also cite the paper's silent cross-modal result if it is needed as a closer comparison.

## 5. Medium: the state-of-the-art values disagree across extra.json, the table and the body

- **Location:** extra.json `topics.M12/...state_of_the_art` (Benster 2024, value 3.7, vocal EMG); extra.json `topics.M06/articulatory...state_of_the_art.value` 3.7; table M12 SOTA cell (Wand 2011, 21.93%); body M12 (both 21.93% and 12.2%); table M06 SOTA cell (Benster 12.2%) while the body's window result is the 2017 study.
- **Evidence:** The target is silent mouthing, so vocal-EMG 3.7% is the wrong value from Benster. For M12, a 2011 prior sits in the "State of the art" column. Benster 2024 is one speaker and has no held-out session, so it is not a result on M12's step (speaker or session hold-out). Three different values are given for the same slot.
- **Fix:** Use one value per slot everywhere. For M12, keep Wand 2011 as the "best comparable prior". In the state-of-the-art column, give a later held-out-session or held-out-speaker sEMG result, or write "–" and state that none was found. For M06, use 12.2% (silent), not 3.7%. Consider showing the 2017 window result in the M06 table cell, because the changed component is the window.

## 6. Medium: the 199 validation sentences cannot be disjoint from the test sets (arithmetic, inference)

- **Location:** Body, "Where the claims outrun the evidence" bullet 3 ("separation is not stated (Sec. 2.1)"); Questions for the authors.
- **Evidence:**
  - Sec. 2.1 says "a total 1200 utterances", of which 150 SI + 450 SX = 600 are TIMIT, which leaves 600 for the four tasks.
  - Table 1 lists 138 + 246 + 152 + 90 = 626 test sentences, which is already more than 600.
  - C + T test sentences total 246 + 152 = 398 = 2 × 199.
  - "Half of the data from the common phrase and text messages sets were reserved for cross validation. The validation set contained 199 sentences."

  So the 199 validation sentences must be part of the C and T test sets. Sec. 3.2 says the per-speaker windows were chosen on that validation data ("we used the cross validation data (mono-phone model) to find the best performing window parameters").
- **Fix:** Replace "separation is not stated" with the arithmetic, labelled (inference). For example: "the 199 validation sentences, on which windows were chosen (Sec. 3.2), are half of the 398 C and T test sentences; 626 test sentences exceed the 600 non-TIMIT utterances (Sec. 2.1, Table 1; inference)". Link this to the M06 gain.

## 7. Medium: the authors' own statements are not credited, and one field need contradicts the paper

- **Location:** Body, M06 section; "What the field needs next" ("M06: windows chosen on validation data only, 50 ms included"); Verdict sentence on four sensors.
- **Evidence:**
  - (a) Sec. 3.2: "we used the cross validation data (mono-phone model) to find the best performing window parameters for each speaker". The review never reports this. Its field need implies that the paper did not choose on validation data.
  - (b) Sec. 3 already cites the 54 ms / 4 ms window of Walliczek ([19] in the target) and concludes "The large variability in windowing parameters indicates that the best approach has yet to be determined". The review presents the window priors as if the paper ignored them.
  - (c) Sec. 4.3: "the best four-sensor subset achieved WER of 15.2%, which is only a 4% absolute drop from the full eight-sensor configuration". The authors give the 4-point loss themselves. The review's addition is the relative framing and the contrast with "little impact".
- **Fix:** Credit (a) through (c) with their locations. Rewrite the M06 field need to ask for "validation sentences disjoint from the test sets (see finding 6), with each speaker's chosen setting reported". Phrase the four-sensor sentence as "the authors' 4-point rise (Sec. 4.3) is 36% relative (inference), not 'little impact' (Abstract)".

## 8. Medium: same-group priors in the target's reference list are not named

- **Location:** Appendix (all topics); body M06 and M12; the published M07 table already lists both under `same_group_outside_wiki`.
- **Evidence:** The target cites two same-group papers from before 2014-03 that are not in the wiki:
  - [10] Meltzner, Deng, Colby, Heaton, "Signal acquisition and processing techniques for sEMG based silent speech recognition", EMBC 2011, 4848-4851, doi:10.1109/IEMBS.2011.6091201 (Crossref). The target cites it for "96.9% recognition rate on a continuous vocabulary of 200 words" and for real-time speech activity detection.
  - [15] Deng, Colby, Heaton, Meltzner, "Signal Processing Advances for the MUTE sEMG Based Silent Speech Recognition System", MILCOM 2012, doi:10.1109/MILCOM.2012.6415781 (Crossref). The target cites it for its data-collection protocol, and it may hold earlier front-end (window) work.

  The rules require priors from the target's reference list that are missing from the ledger to be named and labelled, and same-group earlier designs to be counted. The caller's check of the same group's 2012 priors is not met.
- **Fix:** Name both in the M06, M07 and M12 appendix entries as same-group priors known only through the target's citation and unclassified. Mention 2011 or 2012 in the M06 body if the window claim ("this group already used 50 ms windows") needs the latest prior setting.

## 9. Medium: the M12 "not classified as held out" residual label

- **Location:** Body, M12 Usual approach ("9 are not classified as testing a held-out speaker or session"); Appendix M12; slots.json M12 tier "pattern match (passages read)"; appended `members.held_out`.
- **Evidence:** "Not classified as" reads like an unclassified remainder, yet the tier says passages were read and the 9 count as the usual approach. The passages give a positive design. For example, Jou 2006: "collected from one male speaker in one recording session". Wand 2007: "data was collected from one male speaker in one session". The KIT corpora were trained and tested session-dependently. Separately, the target itself cites session-independent work ([8] Wand and Schultz 2011; [9] Maier-Hein et al. 2005, "Session Independent Non-Audible Speech Recognition"). This shows the authors knew the held-out-session design, which bears on the "behind" verdict.
- **Fix:** Label the 9 as "trained and tested within the same session(s)", or move any that were not checked to "unclassified" with a count. Add that the paper cites held-out-session work itself ([8], [9]) yet tests within one session. Leave the "behind" rule statement unchanged: 3 priors, best read and named.

## 10. Medium: the window novelty claim lacks the recorded full-text step

- **Location:** Body, M06 ("which none of the 19 does"); Appendix M06 window ("full-text design patterns ..."); M06-window audit `fulltext_pattern: null`, `recall_sample: []`, `tier_note` "full-text pattern over the whole wiki".
- **Evidence:** The audit records no full-text pattern and no recall sample, but the tier note claims one. Known-item recall is 0.5: Schultz and Wand 2010, Manabe 2003 and Meltzner 2008 were missed. The rules require an absence or novelty claim to rest on read priors plus the full-text step in its usual form.
- **Fix:** Run a full-text pattern for per-speaker or adaptive window selection over the whole wiki (for example `(?i)(speaker[- ](dependent|adaptive|specific)|per[- ](speaker|subject)|optimal).{0,40}(window|frame)`). Record it with a recall sample and report the counts. Otherwise soften to "none of the 19 read".

## 11. Medium: the "36% relative" in the Verdict compares tables whose data may differ

- **Location:** Verdict, last sentence; verdict.json; row.json `key_result`.
- **Evidence:** Table 7 is titled "Cross validation of sensor subset performance". Its subjects and test data are unstated, as the review itself says in M05 and in its Questions. 11.2% is the Table 6 test mean. The authors do make the same comparison ("4% absolute drop from the full eight-sensor configuration"), but the review states 36% as its own fact.
- **Fix:** Attribute the comparison to the authors (finding 7c) and add "if Table 7 uses the Table 6 test data".

## 12. Low: the third window comparison is citation-only and unlabelled in the body

- **Location:** Body, M06 Usual approach ("3 compare settings [[2]], [[3]]").
- **Evidence:** The third prior, Lam et al. 2005, is known only from a 2010 thesis (w-2246823171), and the inclusion rule excludes theses. The appendix labels this, but the body cites two references for a count of 3.
- **Fix:** Write "3 compare settings (one known only by citation in a 2010 thesis) [[2]], [[3]]" and justify counting a thesis citation under a rule that excludes theses.

## 13. Low: a second labelling error in the paper is missed

- **Location:** "Where the claims outrun the evidence", bullet 4.
- **Evidence:** Sec. 4.2.3 says "Table 6 summarizes the recognition performance of the triphone recognition system with HLDA and MLLT", but those values are in Table 5 (Table 6 is SGMM). The review reports only the MLLR/MLLT mismatch. Its other numbers check out: SGMM gives 18.2% from the means (13.7 to 11.2) against the stated 18.5%, and the 31.5% figure (20.0 to 13.7) is correct.
- **Fix:** Add "and Sec. 4.2.3 calls Table 5 'Table 6'".

## 14. Low: the "hides ... no spread reported" wording overstates

- **Location:** "Where the claims outrun the evidence", bullet 2; row.json `en.limitations` ("no spread reported").
- **Evidence:** Sec. 5 gives the low end itself ("the best performing speaker achieved a WER as low as 1.4%"), and Table 6 lists all six subjects (1.4 to 22.4).
- **Fix:** Write "'at the 10% level' (Sec. 5) names the best subject (1.4%) but not the worst (22.4%, Table 6)". Remove "no spread reported", or change it to "no standard deviation or interval".

## 15. Low: two quotes are not exact (case)

- **Location:** "Where the claims outrun the evidence", bullets 1 and 2.
- **Evidence:** The source reads "push the state-of-the-art" and "at the 10% level" (Sec. 5). The review writes "Push the state-of-the-art" and "At the 10% level".
- **Fix:** Quote in lower case or write "[P]ush" and "[A]t".

## 16. Low: M07 "unseen test words need one" (language model)

- **Location:** Body, M07 ("No lexicon or language model is named (Secs. 4.1-4.2), though unseen test words need one.").
- **Evidence:** Unseen words need a pronunciation lexicon. A language model is not required. The check found no "language model", "grammar", "lexicon" or "dictionary" anywhere in the target text, so "not stated" is correct.
- **Fix:** Write "though unseen test words need a lexicon".

## 17. Low: the M07 verdict count in extra.json disagrees with the appendix

- **Location:** extra.json `topics.M07/...verdict` and the appended M07 `verdict_...` ("11 of 12 prior WER-scored sEMG recognizers state theirs").
- **Evidence:** The appendix and the appended `counts` give "not stated 0". The 12 split into trigram 10, a word list with no model 1, and isolated-word classification 1, so all 12 state a use-time constraint.
- **Fix:** Write "all 12 state theirs (10 a trigram LM)".

## 18. Low: the venue of reference 15 is wrong

- **Location:** References, item 15 (Janke, Wand, Schultz 2010); bib and refs.json `container`.
- **Evidence:** Crossref gives 10.5220/0002814100220031 as "Proceedings of the 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications" (B-Interface 2010), pages 22-31, not "Proc. BIOSIGNALS 2010". The other 13 DOIs resolve to the stated title, authors and year:
  - 10.21437/Interspeech.2014-296, Eurospeech.2003-524, Interspeech.2006-425, 2008-661, 2009-227 and 2010-377 (Sridhar: title, authors and Interspeech 2010, pp. 1205-1208 all correct)
  - 10.1016/j.specom.2009.12.002
  - 10.5220/0001549601550162 and 10.5220/0003169702950300
  - 10.1109/TASLP.2017.2740000
  - 10.1109/ICASSP.2009.4959623 and 10.1109/ICASSP.2007.366934

  The MUTE 2013 ISCA URL returns 200 with the right title. There is no Crossref DOI for it: the wiki manifest's 10.21437/Interspeech.2013-211 does not resolve, so the bare URL is correct.
- **Fix:** Correct the container and add the pages 22-31.

## 19. Low: banned phrase "outside the wiki" in the audit JSON (pre-existing)

- **Location:** <slug>.audit/M05 line 1047; M06-articulatory lines 2236, 2248, 2254, 2266; M07 lines 1524, 1536, 1542, 1554, 1735; M12 lines 2004, 2016, 2022, 2034 (`source` and `grammar_from_test_sentences` fields).
- **Evidence:** Every occurrence is already in the published tables in REVIEWS/components (for example the M05 table, line 1011). None was appended by this review, and the appended `filtered_population_`, `usual_approach_`, `verdict_` and `tally_` entries are clean.
  - The other banned phrases (unscreened, inherited, redrawn, not in the wiki, index, triaged, not read, hits checked, left unclassified, without a folder, reference-list residue, audited, named only through, single run, by hand, hand-decided) do not occur in any file in the work directory except notes.orig.json.
  - "free model" and "free reader model" occur in no file, including extra.json `verification_status`, plan.json, claims.md, compact.md and every audit.
  - No Japanese, Chinese or Korean text occurs in any file except notes.orig.json, and there are no model names.
- **Fix:** No change is needed for this review. If the published tables are cleaned later, use "known through citation" in place of "outside the wiki". Make sure the writer's report and open items do not carry the phrase "free reader model".

## 20. Low (info): the read budget, and the second wiki folder's metadata

- **Location:** check_review WARN; the wiki manifest of isca-deng14b-practicalssi.
- **Evidence:** The gate counts 34 papers read in full besides the target, not 14. The WARN comes from `read_fulltext` entries in the reused append-only tables, which the rules accept. The read claims in the appendix match the appended quotes ([[2]]-[[6]] for windows; [[13]], [[7]], [[6]], [[14]] for M12; [[11]] for M05; [[15]] for M07). The second folder's manifest lists authors "Deng, Meltzner, Heaton, Roy, Brousseau". This is wrong in the wiki, but the review's reference 1 matches Crossref (Deng, Heaton, Meltzner).
- **Fix:** None for this review. Report the WARN as caused by the reused tables.

---

### Verified without finding
- **Dating:** prior before 2014-03; target first public 2014-09 (Crossref 2014-09-14); concurrent and later labels are right. MUTE 2013 is prior and correctly excluded from the WER populations. Its "portable, self-contained" quote is exact.
- **M06 windows:**
  - 16 of 19 fixed, 9 at 27 ms / 10 ms (all KIT), 4 at 50-54 ms (Jou ICASSP 2006, Meltzner 2008, Deng 2009, Sridhar 2010).
  - Manabe 2003 ("frame length was changed from 20ms to 400ms") and Walliczek 2006 (54 ms against 27 ms) are real window comparisons.
  - The group's 50 ms windows are confirmed: Meltzner 2008, "every 25 ms over a 50 ms window"; Deng 2009 Table 1, 50 ms at 40 frames/s against 25 ms at 100 for audio.
- **Table 3 against Table 2:**
  - The B and U columns for subjects 1 and 2 equal Table 2 cells (16.7/8.7; 39.0/30.6).
  - O = 7.2 and 23.4 match no cell (subject 1 grid minimum 7.0; subject 2 minimum 28.2, 4.8 points above 23.4).
  - The B and U columns show Table 3 shares Table 2's scoring, so the inconsistency claim holds; no stated condition (model or feature set) explains it.
- SGMM gains in all six subjects (Tables 5 and 6). The "standard" verdict for a transferred acoustic-ASR technique matches the published M06 verdict for Schultz and Wand 2010.
- **M05:** 11.2 to 15.2 is 35.7% relative; the "little impact" quote is exact (Abstract); the rank check covers 3 of 70 subsets (sets 1, 2 and 5 of the top six).
- **M07:** 10 of 12 use a trigram Broadcast News LM over 101 or 108 words (101 in Wand 2009 BIOSIGNALS and Schultz and Wand 2010; 108 elsewhere).
- **M12:**
  - 3 of 12 held out: Wand 2009 and Schultz and Wand 2010 for speakers, Wand 2011 for sessions.
  - 21.93% is the stated value.
  - 35 of 108 decoding words were in training in Jou 2007.
  - One two-hour session per speaker is quoted exactly.
- Table 1 unseen words (36-70) and vocabularies (88-167) are correct.
