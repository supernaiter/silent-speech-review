# Evaluator: a language model separate from the writer

Target: Card et al., "Long-term independent use of an intracortical brain–computer interface for speech and cursor control", Nature Medicine 32(7):2504–2510 (doi 10.1038/s41591-026-04414-6). Evaluated 2026-12-08 against the target text (pmc-13375540-ibciterm, PMC13375540 Version of Record; sha256 45c914ef… matches extra.json), the named priors' source texts, notes.json, the three audits, slots.json, extra.json and the published-JSON files.

Checks that passed: version (wiki text is the Version of Record; received 2025-07-22, online 2026-06-15); first public 2025-07 (bioRxiv 10.1101/2025.06.26.661591 v1 posted 2025-07-07, confirmed with the bioRxiv API) and the ±6-month window; preprint dates of Card 2024 (medRxiv 2023-12-26), Wairagkar (bioRxiv 2024-08-19), Singer-Clark (bioRxiv 2024-11-22), Wilson (bioRxiv 2023-02-04), Fogg (bioRxiv 2026-07-27, [later] correct); all 14 DOIs resolve (Dekleva 10.1088/1741-2552/ac16b2 is correct; the wiki manifest's ac196b is the wrong one); the target does not cite Wilson, Jarosiewicz 2016, Candrea or Oxley; Card 2024 fine-tunes on correctly decoded sentences ("Correctly decoded sentences are used to fine-tune the neural decoder online", Video 4 legend); Wairagkar ran a Transformer online in T15; Card 2024 3.7% WER is for "selected Conversation Mode sessions"; the authors' "did not perform a formal multiple-repetitions evaluation" (Methods) is quoted correctly. No Japanese, tool or model names, or banned words in the review or JSON values (key names such as pattern_counts and the rendered "pattern match" tier are allowed).

Severity counts: major 4, moderate 9, minor 8 (21 findings).

---

## 1. Major: the M03 "behind" rule is not met like-for-like, and the target's cursor decoder is described inaccurately

**Location:** Verdict sentence 4; M03 section, paragraph 2 and Verdict line; table row M03; slots.json M03 (verdict, note); verdict.json short; Appendix M03.

**Evidence:**
- The target, Methods, "Decoder architecture and training": "After day 654, cursor control used an RNN-based decoder. The RNN was trained offline on up to 44 prior sessions of cursor calibration data. Unlike the linear decoder, the RNN was not updated online during calibration. However, the calibration task was still used daily to train a click decoder and to collect up-to-date input feature statistics". After day 654 the cursor velocity decoder is therefore one fixed decoder with daily normalization; only the click decoder is retrained daily. The review's "cursor and click decoders are updated only in a calibration task" repeats the authors' general sentence but leaves this out.
- The four "no daily task" precedents differ in kind:
  - Wilson 2023: 2D cursor with dwell selection and no click decoder; about 5 research sessions (days 0–28) in a random-target task, with "an open-loop (OL) block at the beginning of each day" (Results, "PRI-T demonstrates superior performance during one month").
  - Jarosiewicz 2016: cursor plus click; 11 research sessions over 29 days, and the first session starts with a center-out calibration (Methods).
  - Candrea 2024: an ECoG click-only switch-scan decoder, fixed for 90 days.
  - Oxley 2021: an endovascular threshold click classifier, "fixed on the thirteenth training session … required no further recalibration"; the cursor is driven by eye tracking.
- For 2D cursor velocity only 2 precedents are comparable (Wilson, Jarosiewicz), fewer than the 3 the rule needs. For click there are 3 (Jarosiewicz, Candrea, Oxley), but the named "best" yardstick, Wilson, has no click decoder. The text never says why Wilson is the best (Candrea's 90 days and Oxley's home use are longer).
- Only Oxley ran in unsupervised daily use. The others are short researcher-run demonstrations, while the target ran 19 months of independent use. The target's cursor design also matches the usual approach (29 of 37).

**Fix:** Rate M03 standard. Replace the M03 paragraph-2 tail with about this text (roughly the same length): "The cursor side matches the usual approach: after day 654 the RNN cursor decoder stayed fixed, and the daily 9.2-min task retrains only the click decoder and normalization (Methods). Earlier work dropped the task in short research series, by retrospective labels over 29 days [13] or unsupervised recalibration over one month [3], or fixed a click decoder [14], [6]; the paper cites none of them (Appendix). Verdict: standard." Update the Verdict sentence, slots.json M03 (verdict "standard", note), verdict.json short and the en/expert_take fields. If "behind" is kept, restrict it to the click decoder, name Jarosiewicz 2016 as the best comparable work and say how the rule is met (3 click decoders: [13], [14], [6]).

## 2. Major: the Dekleva contradiction cuts the authors' claim short and overstates what Dekleva shows

**Location:** M13 section, paragraph 3, sentence 2.

**Evidence:**
- The authors' full sentence (Discussion): "Whether multielectrode array-based BCIs could support independent and stable long-term use remained previously unknown." The claim is about independent *and stable long-term* use. The review paraphrases it as "independent multielectrode-array use".
- Dekleva 2021 (Methods): "Once the participant was comfortable using the system, he could perform sessions with no assistance from researchers. All at-home data for P2 (total of eighteen sessions) was collected between 1795 and 1909 days post-implant." These were 18 self-run research-task sessions over 114 days, recorded on microelectrode arrays ("Both participants also had two 64-channel arrays…"; P2 has 96-channel motor arrays). Dekleva does use a multielectrode array and runs without researchers, but it is not long-term daily use.
- Weiss 2019 (the portable system Dekleva's home sessions used) is cited by the target (ref. 14, for portability) but appears only as "unclassified".
- The other quote is also cut. The full sentence reads "…few have supported independent daily use in a home environment, and none to our knowledge have done so for speech or for both speech and computer control simultaneously" (Discussion).

**Fix:** "Their claim that 'independent and stable long-term use' of multielectrode arrays 'remained previously unknown' (Discussion) holds for long-term use only: a participant had run 18 home sessions 'with no assistance from researchers' [7]." Also quote the full "none to our knowledge" clause, which can be shortened elsewhere. The net change is about +40 characters; cut them from finding 19.

## 3. Major: the 3,800 h figure includes researcher-supervised use, so the "15 times" ratio counts the same hours twice

**Location:** Verdict sentence 3; verdict.json position; <slug>.json expert_take_long; en.session ("3,800 h of independent use"); M13 State of the art ("444 of 653 days").

**Evidence:**
- Results: "Before post-implant day 281, usage was limited to 2–4 weekly sessions requiring a research assistant … (3.7 h d−1 average)". Then: "As of 22.6 months after the implant surgery, he had accumulated more than 3,800 h of BCI use". Methods: "This study includes data from post-implant days 25–678."
- The 3,800 h therefore start at day 25 and contain the researcher-present period, including the 248.3 h that Card 2024 reported "over 8.4 months". Dividing one by the other compares a total with its own part.
- The Abstract's "more than 3,800 h at home with no researchers present" overstates by the pre-day-281 hours. This is a claim outrunning the evidence that the review misses and repeats in en.session.
- The independent-period day count is "364/397 days after independent use was enabled" (Discussion), not 444/653.

**Fix:** Replace Verdict sentence 3 with: "Its 3,800 h include the researcher-supervised sessions before day 281 (Results), so the Abstract's 'no researchers present' covers less than the total." This is about the same length. Set en.session to "Post-implant days 25–678; more than 3,800 h of use, independent after day 281". In the M13 State of the art, use "364 of 397 days after independent use began".

## 4. Major: the self-rating confound leaves out the authors' own caveat, cuts their sentence, and misses the check the prior system had

**Location:** Verdict last sentence; first bullet of "Where the claims outrun the evidence"; What the field needs next, M12.

**Evidence:**
- The full Methods sentence reads "He was informed that these labels would be used for ongoing recalibration and system improvement, incentivizing accurate reporting." The authors give the incentive as a reason for *accurate* reporting. The next sentence concedes the point the review presents as its own finding: "although we note that we did not have a way to independently check the ground truth of independent use sentences" (Methods).
- Only sentences rated correct enter training ("Neural data from correctly decoded sentences are used to fine-tune", Supplementary Video 5 legend). The "mostly correct" class (26.1%), which makes up part of the 92% headline, carries no training incentive in either direction.
- The stronger field-based point is missing. Card 2024 checked the intended text of 925 conversation sentences "through directly asking him, contextual analysis, and examining the decoded phoneme probability patterns" and reported 3.7% WER on them (Results). The target drops that check for all 183,060 sentences.

**Fix:** Bullet: "The authors concede they could not check independent-use ratings (Methods); the prior system confirmed 925 conversation sentences by asking him [2], a check this paper drops." Verdict: "The main confound, which the authors concede (Methods), is that independent-use accuracy rests on unchecked self-ratings." Needs next, M12: cite [2] as the precedent. The net change is about +60 characters; offset by finding 9.

## 5. Moderate: M12 is listed as incidental but has no section, and its table row hides that self-rating is inherited

**Location:** extra.json `incidental: ["M12"]`; table row M12; slots.json M12.

**Evidence:**
- SKILL step 5 requires one `###` per changed or incidental component. There is none for M12.
- Card 2024 already used self-reports: "the participant self-reported that 52.9% and 32.3% … were decoded correctly or mostly correctly" (Results). So "Usual approach: Online WER" is not the lineage this target follows.
- The SOTA cell "3.7% WER, selected Conversation Mode sessions" omits its conditions: 925 sentences whose intended text was confirmed, sessions 1–31. It also omits Card 2024's own caveat that WER "reported only for sentences with known ground truth labels may be inflated".

**Fix:** The cheapest option is to remove M12 from `incidental` (finding 4 carries the point), set the slots.json M12 note to "Self-ratings as in [2]; no confirmed-sentence WER", and set the sota cell to "[@card2024accurate] (2024): 3.7% WER, 925 confirmed conversation sentences".

## 6. Moderate: the M06 "standard" verdict rests on the wrong reason

**Location:** Verdict sentence 5; M06 section; slots.json M06 note "Same group ran a Transformer online before."

**Evidence:**
- The usual approach is recurrent (9 of 13, Appendix), so the target departs from it. A single earlier Transformer does not make the Transformer the usual design.
- Wairagkar's Transformer decoded "spectral and pitch features of the target speech every 10 ms" for a vocoder (Methods), not phonemes for text.
- The rule basis for "standard" here is "difference not supported": the authors "did not perform a formal multiple-repetitions evaluation" (Methods), and the review already quotes this.

**Fix:** Verdict: "The Transformer departs from the recurrent norm (9 of 13, Appendix) but rates standard: no repeated comparison ties the 99.2% to it (Methods); the group's earlier Transformer synthesized voice [4]." This is about the same length. slots.json M06 note: "Departs from recurrent norm; switch not tested with repetitions."

## 7. Moderate: the M06 state-of-the-art comparison omits the speaking-mode condition, and the target is recorded as its own state-of-the-art source

**Location:** M06 State of the art line ("68% cut in errors (inference)"); table row M06; audit M06 `state_of_the_art` and `read_fulltext`; extra.json topics M06 state_of_the_art.

**Evidence:**
- The text never says which speaking mode gives the 99.2%. Results: "During vocalized speech, accuracy exceeded 99% at 30.6 WPM average; with silent speech, accuracy reached 96.5% at 49.7 WPM average." In the silent mode the participant used day to day, copy accuracy is below the prior system's 2.5% WER (97.5% accuracy). The 68% reduction holds only for the best condition, and the review does not state that.
- Consistency: the table SOTA cell is Card 2024, while the text and the audit give the target itself (audit `state_of_the_art.pid = pmc-13375540-ibciterm`, `timing: "target"`, and a `read_fulltext` entry `{pid: target, role: "sota"}`). This is the known prep defect "target itself as SOTA". Once published to components/M06, the topic table would list the target as its own state-of-the-art source.

**Fix:** "This paper (2025): 99.2% word accuracy, copy task, speaking mode not stated, 125,000 words; silent copy accuracy 96.5% (Results), against 2.5% WER in [2]'s final 5 sessions." Drop the 68% clause; the net change is about +20 characters. In the audit, set `state_of_the_art` to Card 2024 (pid pmc-11328962-rapidcal, 2.5% WER, prior), keep the target value as a target result, and change the target's read_fulltext role from "sota" to "target" (or remove it). Mirror this in extra.json.

## 8. Moderate: "Mostly correct" is misreported, and an authors' own disclosure is presented as a finding

**Location:** "Where the claims outrun the evidence", bullets 2 and 3.

**Evidence:**
- Methods: "T15 reported using a threshold of approximately two thirds of words decoded correctly to distinguish 'mostly correct' from 'incorrect'". This is a lower threshold (at least about two thirds), not "about two thirds of words right".
- The 26.1% split is given by the authors themselves (Results).
- Bullet 3: the authors themselves name speaking strategy, sentence length and "System updates—including new feature implementations, bug fixes and decoder upgrades—also contributed to performance variability" (Results). The bullet presents this as the reviewer's finding.

**Fix:** Bullet 2: "'Mostly correct' admits about a third of words wrong (Methods), and that class is 26.1% of the 92% headline [1]." Bullet 3: "As the Results concede, the later-months gain mixes speaking strategy, sentence length and system updates [1]." Alternatively, drop bullet 3 to save about 115 characters.

## 9. Moderate: the gaze-versus-cursor bullet compares gaze with the unoptimized neural blocks

**Location:** "Where the claims outrun the evidence", bullet 5.

**Evidence:** The target's neural-cursor value on the 6×6 grid, "1.67 ± 0.21 bits per second", is the same as Singer-Clark's "preliminary blocks was 1.67 ± 0.21 bps", measured before the settings change that gave "optimized blocks … 2.90 ± 0.16" (Singer-Clark Results; notes c20). The bullet also names no claim of the authors that it contradicts.

**Fix:** Drop the bullet, which saves about 95 characters and pays for findings 2 and 4. If it is kept, write: "The gaze comparison (2.59 vs 1.67 bits per second, Methods) uses the neural cursor's preliminary blocks [8]."

## 10. Moderate: Fogg 2026 does not run the independent-use system with a second participant

**Location:** M13 State of the art ("A [later] same-group paper runs the system with a second participant [10]"); What the field needs next, M13; refs.json and References note for ref 10 ("the independent-use system with a second participant (M13)").

**Evidence:** Fogg Methods: "All self-generated speech trials with T21 were closed loop and collected during research sessions." T21 used "the independent use system" only to confirm ground-truth labels.

**Fix:** "A [later] same-group paper decodes a second participant in research sessions [10]." refs.json note: "Later work from the same group; speech decoding in a second participant, research sessions (M13)."

## 11. Moderate: Singer-Clark 2024 is counted as "without researchers present" on weak evidence and reports part of the target's own deployment

**Location:** M13 Usual approach ("this participant's cursor use [8]"); Verdict "4 of 37"; Appendix M13 counts; audit M13 read_fulltext.

**Evidence:**
- The only supporting quote is "The participant also used the BCI to control his own personal computer independently" (Abstract). The Results section ("3.5 Personal use of desktop computer") never says researchers were absent. "Independently" here means self-directed computer use.
- The cursor feature was added to the same deployment ("Cursor control functionality was added on post-implant day 358", target Results). Singer-Clark is therefore an earlier report of part of the same experiment, which the inclusion rule says to merge, or at most a same-group prior.

**Fix:** Reclassify Singer-Clark as staff-run or merged with the target. Then use "3 of 37 (or 36) without researchers present" in the Verdict, M13 and the Appendix, and drop "and this participant's cursor use [8]" from M13 (saves about 35 characters). Rerun audit_tally.py.

## 12. Moderate: the same-group priors are incomplete, and the M03 precedents come from the target's own trial consortium

**Location:** Appendix, "Same-group priors: Card 2024, Wairagkar 2024, Singer-Clark 2024."

**Evidence:**
- Brandman et al. 2018, "Rapid calibration of an intracortical BCI" (pmc-5823702-rapidcalib), lists Brandman DM, Stavisky SD and Hochberg LR, the target's senior authors and a co-author, and is among the M03 usual-approach pids.
- Jarosiewicz 2016 (Hochberg LR is an author) and Wilson 2023 (Hochberg LR is an author) are BrainGate2 studies, the target's trial.
- The rules require counting distinct earlier designs by the authors as same-group priors.

**Fix:** In the Appendix, list as same-group priors (distinct designs): Card 2024, Wairagkar 2024, Singer-Clark 2024, Brandman 2018 (daily rapid calibration), Jarosiewicz 2016 and Wilson 2023 (BrainGate2, Hochberg). In M03, add a clause such as "from the same trial" after "the paper cites none of the four" (about +25 characters).

## 13. Moderate: the Appendix says "Read in full" for comparators that were read only in their abstract or introduction, including the M03 yardstick

**Location:** Appendix M03, M13, M06 "Read in full: …"; extra.json verification_status.reading.

**Evidence:**
- verification_status: "Wilson 2023 Introduction; Jarosiewicz 2016 Introduction; Candrea Abstract; Fan 2023 Abstract; Vansteensel 2024 Abstract". The audit read_fulltext locations match (Wilson "Introduction", Candrea "Abstract").
- The behind rule requires the best prior to be read. The conditions that decide Wilson's comparability (session count, random-target task, no click decoder, daily open-loop block) are in its Results, which were not read.

**Fix:** Read Wilson's closed-loop Results and Jarosiewicz 2016's Methods and record them as read_fulltext entries with those locations. Otherwise, relabel the Appendix lists "Read:" so the text does not claim more than was done.

## 14. Minor: the state-of-the-art lines omit the conditions that decide the result

**Location:** M03 State of the art; table row M03 SOTA cell.

**Evidence:**
- Wilson: "one month" means about 5 research sessions (days 0–28), a random-target dwell task, one participant, cursor only.
- Fan 2023: "403 days" means 15 monthly evaluation sessions ("15 evaluation sessions in total"), handwriting copy task, 93.84% accuracy, one participant.
- The target's own speech-side recalibration from confirmed sentences ran daily over about 19 months.

**Fix:** "For text, pseudo-label recalibration in 15 monthly handwriting sessions over 403 days (2023) [12]; for cursors, one month of research sessions 'without any supervised retraining' (2023) [3]." This is about +35 characters. Table cell: "[@wilson2023longterm] (2023): one month of research sessions, no supervised retraining".

## 15. Minor: the M03 usual-approach wording claims more than the term search shows

**Location:** M03 Usual approach, "29 of 37 priors recalibrate per session or day under supervision".

**Evidence:** The audit design is "per-session or daily supervised calibration (no self-recalibration or fixed-decoder term)", which includes "or not stated" (inclusion rule). The 29 are studies with neither term.

**Fix:** "29 of 37 priors show neither use-data recalibration nor a fixed decoder (term search, Appendix)". This is about the same length.

## 16. Minor: the authors' single-participant limitation is not credited

**Location:** Verdict sentence 2 ("the result rests on one participant"); slots.json M13 note.

**Evidence:** Discussion: "This study has several limitations. It involved a single participant, and the generalizability … is not yet known." The rules also ask which form of repetition a single-participant study needs. The 364 of 397 days of use are repetition over time, not across participants.

**Fix:** Change to "rests on one participant, as the Discussion concedes" (+25 characters). Optionally add that months of daily use are repetition over time only.

## 17. Minor: the cursor throughput sentence sits in the speech-decoder section

**Location:** M06 section, last paragraph, sentence 2 ("The cursor's 2.90 ± 0.16 bits per second equals the value already reported for this participant [8]"); notes c18 and c20 are tagged slot M06.

**Evidence:** The sentence concerns the cursor (M03 or M13), not the speech decoder. The target itself says "we previously described how he performed two-dimensional cursor movements", so the overlap is disclosed.

**Fix:** Drop the sentence (saves about 100 characters), or move it to M03 with "as the authors note (Results)". Retag c18 and c20 to M03.

## 18. Minor: the audit, table and text name different states of the art for M03

**Location:** audit M03 `state_of_the_art` (Fan 2023, "403 days"); extra.json topics M03; slots.json/table M03 SOTA (Wilson); M03 text (both).

**Evidence:** One quantity should have one value: the table names Wilson, while the audit's state_of_the_art is Fan, with a metric string that also embeds Wilson.

**Fix:** Pick one per topic. Pointer decoders are the deciding side, so use Wilson in the audit's `state_of_the_art`, or split into two topics. Keep the text's two-part line and make the table cell match the audit.

## 19. Minor: the target's own reference list is not used to describe relevant unclassified priors

**Location:** Appendix, "7 without and so unclassified (… Weiss 2019; Jarosiewicz 2015 …)".

**Evidence:**
- Weiss 2019, "Demonstration of a portable intracortical brain–computer interface", is cited by the target (ref. 14) and is the portable system behind Dekleva's self-run home sessions, so it bears directly on M13.
- Jarosiewicz 2015 (self-calibrating virtual typing) is the kinematic self-calibration that Jarosiewicz 2016 builds on ("Combined with our previously published methods for self-calibration of the kinematic decoder", Jarosiewicz 2016 Introduction), so it bears directly on M03.
- The rules ask for such priors to be named and described through the target's citation, with a label.

**Fix:** Appendix: "Weiss 2019 (portable intracortical BCI, cited by the target for portability) and Jarosiewicz 2015 (self-calibrating typing, built on by [13]) bear on M13 and M03." This is in the Appendix, so it does not count toward the body limit.

## 20. Minor: the recall sample does not support the absence claim

**Location:** Appendix "Recall sample: 30 source-text hits … 0 joined it"; all three audits (identical list, seed 1).

**Evidence:** The 30 sampled pids are off-topic: a materials roadmap, cochlear-implant electrodes, mask speechreading, EEG speech-synthesis and wearable-EEG reviews, a Kazakh speech dataset, among others. A sample with no implanted-BCI records cannot test whether the population missed an implanted speech BCI used independently.

**Fix:** Redraw the sample from the 309 unique hits restricted to records with an implant term (intracortical, ECoG, Utah, endovascular, stereo-EEG) and report the result. Record the limitation in verification_status, not in the text.

## 21. Minor: the "behind rule" wording reads as an internal rule reference

**Location:** M13 section, paragraph 3 ("fewer than the three the behind rule needs").

**Evidence:** Stating how the rule is met is required. The phrase "the behind rule" is internal shorthand in published prose.

**Fix:** "…leave it short of the two fully implanted precedents, too few to call it behind." This is about the same length.

---

Character budget for the body (now 6,984 of 7,000): findings 2, 4, 7, 12, 14 and 16 add about 200 characters in total. Findings 9 (drop), 11 and 17 (drop) together remove about 230. The other fixes keep the length about the same.
