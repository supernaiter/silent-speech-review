# Evaluator: a language model separate from the writer

Date: 2026-12-08. Target: Rezazadeh Sereshkeh, Yousefi, Wong, Chau, J. Neural Eng. 16(1):016005 (2019), doi:10.1088/1741-2552/aae4b9, arXiv:1809.00395 (first public 2018-09).
Checked against: the target text (wiki `arxiv-1809.00395`, arXiv v1, sha256 7ee61938…), the thesis (`oa-W3088488915`, Ch. 4 and Sec. 6.5.2), the comparator sources in the wiki (Chaudhary 2017, Leuthardt 2011, Guenther 2009, Ko 2025, Wu 2024, Wandelt 2024, Kunz 2025), the three local audits, the published topic table `components/M04/speech-task-closed-loop-bci-control.json`, slots, extra, verdict and row JSON. DOIs and online dates were checked on Crossref; Yoo 2004 on PubMed (PMID 15232289). An independent text search of every wiki folder (imagined/covert/inner speech terms ≥ 3, online/real-time/closed-loop ≥ 3, a class-count term, reference lists removed; 164 folders) found no pre-2018-03 online imagined-speech decoder with three or more classes besides those listed below.

Body is 6,974 of 7,000 characters. Every fix below should free the space it uses. Suggested cuts are in the last section.

Severity counts: must-fix 3, major 5, minor 8.

## Findings

### 1. must-fix: the M04 "ahead" leaves out an online multi-class prior from the target's own reference list, and the design definition does not count classes consistently
- **Location:** Verdict sentence 1; M04 "Usual approach" and verdict line; Appendix (setting paragraph, "Cited by the target" list, M04 entry); slots.json M04 `note`; verdict.json `short`; row `expert_take_short`/`en.summary` ("First online three-class imagined-speech BCI").
- **Evidence:** Target §1 (ref. 22): "covert repetition of a nursery rhyme was used as an activation task (along with mental calculation and two motor imagery tasks) in a 4-class BCI based on fMRI". Yoo et al. 2004, Neuroreport 15:1591, doi:10.1097/01.wnr.0000133296.39160.fe. Its abstract says the BCI used "real-time fMRI": four covert tasks moved four directional cursors, and subjects navigated a 2D maze. So this is an online BCI with four classes, one of them covert speech, first public 2004-07. The review's setting is "any signal" (Appendix), but the Appendix does not decide this paper, and it is missing from the "Cited by the target" list. The authors avoid the problem by limiting their own claim to "a portable and non-invasive neuroimaging technique, i.e. EEG or fNIRS" (§1). The review drops that limit and widens the claim to any signal. The design is also counted two ways. It is defined as "number of imagined-speech classes decided online", but the target decodes two imagined-speech classes (yes, no) plus rest, the same number of speech classes as the yes-vs-no priors (Sereshkeh 2017, Chaudhary 2017, Gallegos-Ayala 2014). "Three classes" counts rest as a class. Counted that way, Yoo 2004 has four classes. Schudlo 2018 is left out as "verbal fluency" (Appendix), and verbal fluency is covert word generation, so the boundary also needs one sentence of justification.
- **Fix:** Define the design as "one online decoder that separates two imagined-speech classes and a third state". Decide Yoo 2004 in the Appendix as a prior named through target ref. 22: "online fMRI, 4 classes, one covert-speech class among non-speech tasks, so not the compared design". Report the figure as "0 of 5", with the denominator stated. In the M04 verdict line, say that what is new is two speech classes plus rest in one online decoder, not "three classes" in general. Replace "First" in verdict.short and the row with "Ahead on M04: …".

### 2. must-fix: the reused published topic table is overwritten, not appended to
- **Location:** `<slug>.audit/M04-speech-task-closed-loop-bci-control.audit.json`, which the publish step copies to `components/M04/speech-task-closed-loop-bci-control.json`.
- **Evidence:** A key-by-key diff against the published table shows the following. `sota_candidates` went from 10 entries to 0. `ledger_tally.pattern_counts` went from a list to []. `ledger_tally.metric_pattern` went from "accura|bits|bps|hit rate" to null. `ledger_tally.better` went from "higher" to "lower". `known_item_recall.missed` went from ["pmc-12208300-cursor"] to ["pmc-5283652-clisfnirs"]. The brief requires "reuse published topic tables append-only", and SKILL step 3.1 says "Never recompute or overwrite them". The M09 and M12 audits also have empty `sota_candidates`.
- **Fix:** Restore the five fields from the published table. Store this review's recall under a suffixed key, like the other `*_online-classification-…` keys already there.

### 3. must-fix: the M04 state of the art is not the best online imagined-speech result in the wiki under the review's any-signal setting
- **Location:** M04 "State of the art"; slots.json M04 `sota`; extra.json M04 `state_of_the_art`.
- **Evidence:** Ko 2025 has 4 classes, EEG, 1 participant and 20 trials. Two later works in the wiki are stronger, and both are already among the audit candidates:
  - Wandelt et al. 2024, doi:10.1038/s41562-024-01867-y: "during an online internal speech BMI task … averaged 79% and 23% accuracy" over eight words, "(chance level 12.5%)", in 2 participants (Abstract; Results "High-accuracy online speech decoder").
  - Kunz et al. 2025, Cell, doi:10.1016/j.cell.2025.06.015: real-time inner-speech sentence decoding, with "WERs of 24% … 14% … and 33%" on a 50-word vocabulary and "26% … to 54%" on a 125,000-word vocabulary in 3 participants (Results).

  Also, "25% chance" for Ko 2025 does not appear in Ko's text ("chance" is never used there). It is the reviewer's own calculation.
- **Fix:** "Wandelt et al. (2024) [later]: online internal speech, eight words, 79% and 23% at 12.5% chance in two intracortical participants; Kunz et al. (2025) [later]: real-time inner-speech sentences, 14–33% WER on 50 words." Keep Ko 2025 only as the non-invasive comparator, with "(four classes)" in place of "25% chance", or mark the 25% as inference. Move the cell text accordingly.

### 4. major: the bits/min comparison in the Verdict is not like-for-like
- **Location:** Verdict sentence 2; "Where the claims outrun" bullet 1; verdict.short ("no faster than binary priors").
- **Evidence:** The arithmetic is correct: 0.284 bits/trial, 1.14 bits/min at 15 s and 0.517 bits/min at 33 s. The thesis figure for Sereshkeh 2017 (0.94) can be reproduced exactly with τ = 10 s, the task period only: ITR(75.9%) = 1.22 and ITR(69.3%) = 0.66, mean 0.94 (inference). The thesis therefore uses the task duration (Eq. 6.7, "𝜏 is the trial duration"). On that yardstick the target's 1.1 bits/min equals or exceeds 0.94–1.08. The 0.52 bits/min per cycle cannot be set against those numbers. The same thesis paragraph also gives "0.94 ± 0.83 bits/min" for the group's offline ternary yes/no/rest EEG BCI, which the review does not mention.
- **Fix:** "…0.28 bits per trial, 1.1 bits/min over the 15 s task, level with the 0.94 to 1.08 bits/min the group's [concurrent] thesis computes the same way for three binary yes/no BCIs [3] (inference)." Delete the 33 s figure (this saves characters). Keep "adds classes, not speed".

### 5. major: the 81.5% criticism is misplaced, and the circular 83.8% claim is missed
- **Location:** Verdict last sentence; M12 paragraph ("The 81.5% drops P5, P7 and P11 …").
- **Evidence:** 81.5% is a subgroup mean, not a chance test, so "claim more than an exact chance test supports" does not apply to it. The review's own M12 paragraph says the exclusion was not based on performance, and Table 1 prints both rows, so the authors report it openly (§3.1, §4.1, Table 1 footnote "discomfort and fatigue"). The real issue is a different number. The Abstract's "9 out of 12 participants were performing above chance (p<0.001), with a 3-class accuracy of 83.8±9.4%" averages only the participants selected for being above chance in that same block. The mean of the final-block values of P1, P2, P3, P4, P6, P7, P8, P9 and P10 is 83.8 (inference). That is a selection-on-outcome figure. On the 81.5%, §4.1 itself notes that P5 and P11, the two excluded at 25.0%, "had difficulties obtaining accuracies above chance in both sessions".
- **Fix:** Verdict: "The 83.8% in the Abstract averages only the nine participants already above chance, and the '***' at 62.5% of 24 trials claims more than an exact test supports." M12: shorten the 81.5% sentence to "The 81.5% drops P5, P7 and P11 for cap removal (§3.1), including both chance-level participants; the authors print the 12-participant 71.5% beside it."

### 6. major: the §4.1 cross-metric comparison is the paper's real overreach and is not named
- **Location:** "Where the claims outrun the evidence".
- **Evidence:** §4.1: "In terms of the average classification accuracy across participants, our results surpassed the outcome of all previous mentioned BCIs except [42]". This sets 3-class accuracy against "~70% average binary classification accuracies" (§4.1). The review's own bits/min point (finding 4) is the correct answer to this sentence, but the review never ties it to the paper's claim.
- **Fix:** Rewrite bullet 1: "§4.1 ranks its three-class accuracy above the ~70% binary priors; per trial-second the rate is level (Verdict, inference)." This replaces the current "First … holds only within imagined speech" bullet, which repeats the M04 section.

### 7. major: the full-text step behind the absence claim is not run in its usual form
- **Location:** Appendix setting paragraph; all three audits.
- **Evidence:** `fulltext_pattern` is null and `recall_sample` is [] in all three audits. A custom "text term search" was used instead. By the Appendix's own account it "found 2 of the 3 online imagined-speech priors with text", missing Chaudhary 2017, which the "think ja/nein" wording explains. The rules require `fulltext_pattern` plus a recall sample over the whole wiki for "ahead" and absence claims. My own search (see header) found no further counterexample, so the verdict does not change. The procedure still has to be run as specified.
- **Fix:** Run `slot_candidates.py --fulltext-pattern` with "think|thinking" and "yes/no" wording added, read the recall sample, record it in the audit, and report the figures in the Appendix.

### 8. major: the M12 and M09 denominators use the same number "4" for different populations
- **Location:** M09 and M12 "Usual approach"; slots.json M04/M09/M12 `matched_tier`; Appendix M09 and M12 entries; topic slugs `imagined-speech-online-decision-feedback` and `online-imagined-speech-chance-and-confound-controls`.
- **Evidence:** M04's 4 is the imagined subset: Leuthardt, Gallegos-Ayala (no text), Chaudhary, Sereshkeh. M09's and M12's 4 are the studies with text: Guenther (attempted speech), Leuthardt, Chaudhary, Sereshkeh. The table shows both as "confirmed 4", and the topic slugs say "imagined-speech" although Guenther's attempted speech is inside the M09 and M12 base. "Confirmed" is not a glossary tier. The M12 "2 of 4 with a confound control" includes Chaudhary 2017, which was retracted in 2019-12.
- **Fix:** In the table, "(4 of 4 imagined, Appendix)" for M04 and "(4 of 5 speech-task, with text)" for M09/M12. Name the retracted study in the M12 count ("one of them since retracted [6]"). The tier string must be a glossary term or the Appendix denominator.

### 9. minor: the Chaudhary retraction bullet is in the wrong section
- **Location:** "Where the claims outrun the evidence", bullet 3.
- **Evidence:** The retraction (doi:10.1371/journal.pbio.3000607, 2019-12-16) came after the target (2018-09). It does not show that the target claims more than its data support.
- **Fix:** Delete the bullet (about 150 characters saved) and add the short note from finding 8 to M12.

### 10. minor: the cue confound is wider than letter case
- **Location:** M04 evidence paragraph.
- **Evidence:** §2.3: in speech trials a question ("Is this word in uppercase letters? WORD") is shown for 3 s and requires a judgment. In rest trials the word "rest" is shown instead. Hemodynamic lag of several seconds places the response to the question and judgment inside the 15 s window whose mean HbO is the feature (§2.4.3) (inference). Speech-vs-rest separation therefore carries a cue and decision difference, not only yes-vs-no.
- **Fix:** Change "yes and no trials are also cued by uppercase versus lowercase words (§2.3)" to "speech trials open with a judged question, rest trials with the word 'rest', and yes and no differ in letter case (§2.3)".

### 11. minor: one more lenient chance mark
- **Location:** M12 binomial sentence.
- **Evidence:** I checked the values: 62.5% (15/24) gives p = 0.0032, 50.0% (12/24) gives p = 0.068, 52.8% of 72 gives p = 0.0005, and the final-block claim (lowest *** value 70.8% = 17/24) gives p = 0.0002. All are correct. In addition, 58.3% (14/24) is marked "**" with p = 0.0103 > 0.01 (Table 1: P7 S1-B3, P8 S2-B2, P12 S1-B3 and S2-B1).
- **Fix:** Optional. "…and '*' (58.3% at p = 0.010 is marked '**')". Leave it out if there is no room.

### 12. minor: filter claim correct but incomplete
- **Location:** M12, "The low-pass passband edge is 0.1 Hz …".
- **Evidence:** §2.4.1 gives a 0.1 Hz passband edge and a 0.5 Hz stopband, so the stated "respiration at ~0.3 Hz" also lies in the transition band and is not fully removed. The review's Mayer-wave point is correct.
- **Fix:** Optional. "…passband edge 0.1 Hz and stopband 0.5 Hz, while the text says it removes Mayer waves at 0.1 Hz and respiration at ~0.3 Hz (§2.4.1)."

### 13. minor: the Wu 2024 "stated 50% chance" misreads the source
- **Location:** M12 "State of the art"; slots.json M03/M12 `sota`; extra.json M12 metric.
- **Evidence:** In Wu 2024 the 50% is the trial-labelling threshold in the predicted-accuracy simulation ("labeled as correctly or wrongly classified based on the average value being above or below a 50% chance level", Methods). It is not a significance reference for the online accuracies. What Wu has that matters for M12 is a confound control: "The same visual feedback was used for both classes to minimize potential confounds", with sessions at least 3 weeks apart in counterbalanced order.
- **Fix:** "Wu et al. (2024) [later] gave both classes identical feedback to remove sensory confounds and ran static and adaptive sessions in counterbalanced order, 20 participants: 55.7% vs 52.3% (binary)."

### 14. minor: the "ahead" repetition statement should give the actual figure
- **Location:** M04 verdict line ("12 participants, two sessions").
- **Evidence:** The rule requires repetition. The repetition across people is 9 of 12 above chance at p<0.001 over the last three blocks (Abstract, Table 1), and 3 of 12 are not.
- **Fix:** "(… 9 of 12 participants above chance over the last three blocks, Table 1)".

### 15. minor: M04 "State of the art" states no gap
- **Location:** M04 "State of the art".
- **Evidence:** SKILL requires the gap at the time and today. With finding 3, the gap is large: up to eight online classes and sentence-level inner speech intracortically, against three classes non-invasively.
- **Fix:** Add half a sentence with the gap and its direction. Name the invasive-versus-fNIRS difference as the condition that decides it.

### 16. minor: JSON schema keys containing "pattern"
- **Location:** extra.json and `<slug>.json` `pattern_match_unique`.
- **Evidence:** This is a machine key, not prose, and it is published inside `component_review`. It is not on the allowed list in the evaluation brief (wiki_commit, review_basis, tier labels).
- **Fix:** If the publisher treats keys as published text, rename it to `term_search_unique`. Otherwise leave it and note it in the hand-off.

## Checked and correct (no finding)
- Thesis handling: `oa-W3088488915` cites "arXiv Prepr. arXiv1809.00395, 2018" and lists the JNE paper as "Under review" (thesis reference list and publication list), so it appeared after 2018-09. It is correctly treated as [concurrent], same group, not as a version of the target. The first public date of 2018-09 is unaffected. Using its Ch. 4 as the text of Sereshkeh 2017 IJNS is sound.
- Window: Schudlo & Chau 2018 went online on 2018-03-12 (Crossref), so it is [concurrent] by 12 days. Correct.
- DOIs and bibliographic data: the DOIs of the target, Sereshkeh 2017 IJNS ("Online EEG Classification of Covert Speech for Brain–Computer Interfacing", 27(8):1750033, online 2017-11-02), Leuthardt 2011, Gallegos-Ayala 2014, Chaudhary 2017 and its retraction, Guenther 2009, Schudlo 2018 and Wu 2024 all resolve with matching titles and authors. Ko 2025 matches arXiv:2511.07920 (Ko, Kim, Jo). The thesis handle is 1807/97898. The author line is correct, and Rudzicz appears nowhere except as a target reference.
- Numbers: 64.1, 71.5, 58.0, 61.8, 53.8, 81.5 and 75.0 (P7) match Table 1. The 81.5% subgroup is P5, P7 and P11 excluded, and the final-block mean of the remaining nine is 81.5. The 0.1 Hz passband edge and the Mayer-wave sentence match §2.4.1. The EEG prior's motor-channel/EMG re-scoring and question-period-at-chance claims match thesis §4.4 and §4.3.4. The M09 descriptions of [2], [4], [6] and [7] match their quotes.
- Language: no Japanese, no tool or model names, and none of the listed banned words in the published text or JSON values, apart from "First" (finding 1) and the key in finding 16.

## Suggested cuts to stay under 7,000
- Delete "Where the claims outrun" bullet 3 (Chaudhary retraction): about −150.
- Delete "and 0.52 bits/min over the 33 s cycle": about −40.
- Replace the M12 81.5% sentence as in finding 5: about −60.
- Replace "Where the claims outrun" bullet 1 with the §4.1 sentence: about ±0.
- Shorten "Correction (M10) does not apply to cued known-answer trials (§2.3)." in M09, since the table row already says it: about −70.
These free about 320 characters for findings 1, 3, 10 and 14.
