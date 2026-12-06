# Evaluator: a language model separate from the writer

Review: Zhu et al., "Towards optimizing electrode configurations for silent speech recognition based on high-density surface electromyography", J. Neural Eng. 18:016005, doi:10.1088/1741-2552/abca14. Evaluated 2026-12-06 against the target text, the named papers and the published topic tables.

Summary: 19 findings (high 2, medium 8, low 9). Checked and correct: the window (prior before 2020-05, first public 2020-11); Meltzner 2018 scored all 2,047 subsets of 11 sensors because "algorithmic-based search methods may not guarantee finding the best performing subset" (best 10.4% WER with 8 sensors), and the target cites it only in Sec. 1 (91.1%) and Sec. 4 (feasibility list); 200 ms windows with a 100 ms step, 28 repetitions in one trial, rest as one of 11 patterns, and the Fig. 5 spread over patterns; Raugas 2010 80.77% to 38.85% (9 speakers, 65 mouthed words, MFCC baseline, Table 2); SilentWear 77.5 ± 6.6% and 59.3 ± 2.2% (silent, 4 subjects, 14 channels, unseen day); Chen 2023 97.17 ± 1.53% (33 phrases, 15 subjects, 60/20/20 per subject); Hwang 2026 70 subsets, best 47.2% WER, at least 10 better than the greedy subset, single speaker; [later] labels; all ten DOIs and the arXiv ids resolve to the cited works; the published M05 and M12 tables are only appended to (no earlier key changed); all quotes in the notes are found verbatim. No banned wording, model names or non-English text found in the review or its data files.

## 1. Chen 2023 used 64 electrodes, not 256
- Severity: high
- Location: M05 "State of the art"; 13-components table M05 row; slots M05 `sota`; extra data `task_matched` metric; M05 table entry appended for this review (`state_of_the_art_…` task_matched); notes s4.
- Evidence: Chen et al. Sec. II-A-2: "A total of 64 electrodes were arranged in four pieces of HD electrode arrays". The Methods also describe rearranging "the position of 64 electrodes" and converting "64 channel signals" into images. The Abstract phrase "four pieces of 64-channel electrode arrays" is ambiguous, and the Methods settle it at 64 in total. The 256 figure is a reading of that phrase, not a stated count.
- Fix: Replace "256 HD-sEMG electrodes" with "64 HD-sEMG electrodes in four arrays" everywhere. This changes the comparison: the [later] task-matched result used about half the target's 120 electrodes, with no subset selection. One clause can carry this, for example "64 electrodes, about half the target's grid, without selection". Correct notes s4 and quote the Methods sentence.

## 2. Selection on testing folds is stated as fact, though the paper never names the selection data
- Severity: high
- Location: Verdict, sentence 4 ("SFS keeps the channel with the highest CA (Sec. 2.5), scored on testing folds …"); verdict.short ("subsets are chosen on the reported window-level CA"); M05 verdict text in extra data and the appended M05 table entry ("selection is scored on the reported CA").
- Evidence: Sec. 2.5 says SFS picks "the optimal channel x* with the highest CA". CA is defined on "testing samples" (Sec. 2.4, Eq. 10). No passage says which partition SFS scores. The review's own M12 section says the paper does not state "SFS selection data", and Questions 1 asks it. Notes t44 records it as unstated. The Verdict therefore states as fact what the Questions treat as open.
- Fix: Frame it as the reading the paper allows. For example: "SFS keeps the channel with the highest CA (Sec. 2.5); the only CA the paper defines is test-fold accuracy (Sec. 2.4, Eq. 10), and no selection set is named, so '…' may set a test-chosen maximum against fixed groups (inference)." Make the same change in verdict.short ("selection data unstated; the only defined CA is on testing folds") and in the two verdict strings. This costs about +40 characters; cut the same from finding 19's candidates.

## 3. Fig. 5 (and possibly Fig. 6) is "a typical example", and the review builds on it as if it were the cohort result
- Severity: medium
- Location: Verdict, last sentence ("Neck over face holds on equal-count groups (Fig. 5)"); "40 non-optimized electrodes" bullet (86.1, 73.6, 90.2, 96.8%); row summary field key_result (96.8% and 99.2% for all 120).
- Evidence: Sec. 3.1: "the CAs in classifying 11 subvocal patterns were compared among different groups, and a typical example was shown in figure 5". The Abstract's 86% and 94% equal the Fig. 5 S_10ch values (86.1, 94.1). Fig. 6 is "averaged across different words" (caption), and no averaging over subjects is stated. Fig. 6 puts Chinese at 95% with 12 channels (Sec. 3.2; Sec. 4: "24 for English and 12 for Chinese"), but the cross-subject means in Fig. 8 are 25.3 and 22.8 channels at 95% (Sec. 3.3). The Discussion also says ten selected electrodes reach "a CA close to 90%" (Sec. 4), against 86.1% in Fig. 5 and "above 86%" in Sec. 5.
- Fix: In the Verdict, write "Neck over face holds in the Fig. 5 example (equal counts), which Sec. 3.1 calls typical without saying whose data". In the bullet, say that the 86/94% headline is the Fig. 5 example. Add one clause, or one Questions item: "Whose data are Figs. 5 and 6, and why does Chinese need 12 channels for 95% in Fig. 6 but 22.8 on average in Fig. 8?" Pay for it by shortening Questions 4.

## 4. The quotation in the Verdict is not in the paper
- Severity: medium
- Location: Verdict, sentence 4: "ten optimal match 40 non-optimized electrodes"; verdict.position.
- Evidence: The Abstract reads "Using only ten optimal electrodes could achieve a classification accuracy of 86% for English and 94% for Chinese, whereas as many as 40 non-optimized electrodes were required to obtain comparable accuracies." No passage contains the quoted string.
- Fix: Quote verbatim ("as many as 40 non-optimized electrodes were required to obtain comparable accuracies"), or drop the quotation marks and paraphrase. The paraphrase is shorter.

## 5. "New are the grid start" contradicts the Appendix, and "new in scale" rests on a prior that was not examined
- Severity: medium
- Location: Verdict, sentence 3; M05 closing sentence ("the grid start is new in scale (1 of 9 priors, Appendix)"); M05 verdict string in extra data and the appended table entry.
- Evidence: The Appendix lists "grid start 1" among the 9 priors (Kubo 2014 [7]), and the review itself says "EMG grid redundancy for speech was studied in [7]". In the topic entry, Kubo's design is "selection method unresolved" and no text of it is held, so its grid size is unknown. "New in scale" therefore has no support.
- Fix: In the Verdict, write "New is the bilingual comparison; a grid start was preceded by [7] (Appendix)". In M05, write "the grid start has one prior [7] (1 of 9, Appendix)". Either way, drop "new in scale", or establish Kubo's electrode count from its text before keeping it. Both cuts are net negative in characters. Record Kubo's grid size as an open item in verification_status.

## 6. One of the "4 search over trained models" is neither cited nor named
- Severity: medium
- Location: M05 Usual approach ("4 search over trained models, all from one group [5], [3], [2]"); References.
- Evidence: The dated population's four members are Colby 2009 (ICASSP, doi:10.1109/ICASSP.2009.4959623, 2009-04), Deng 2014, Meltzner 2017 and Meltzner 2018. The text cites three. Colby 2009's all-subsets design is known only from Meltzner 2017 Sec. I ("all possible subset combinations … [28]"), and its text was not examined.
- Fix: Add Colby et al. 2009 as a reference (Colby, G., Heaton, J. T., Gilmore, L. D., et al., "Sensor subset selection for surface electromyograpy based speech recognition", ICASSP 2009, 473–476, doi:10.1109/ICASSP.2009.4959623) and cite it with the other three. Its design attribution comes from [3] (Sec. I); the Appendix can say so in plain data form. About +10 characters in the body.

## 7. The tier label "pattern match, passages read" overstates the evidence for several members and is not a glossary tier
- Severity: medium
- Location: M05 and M12 Usual approach parentheses; Appendix M05 "Usual design" line; the extra data and both appended table entries (tier "pattern match (passages read), unique studies"); slots M05/M12 `matched_tier` ("pattern match (unique studies)"), which disagrees with the text.
- Evidence: For M05, Colby 2009 and Kubo 2014 have no passage examined. For M12, five of 18 members (Sugie 1985, Chau 2015, Khan 2016, Khan 2018, Jong 2019) are classified only from the target's own description of them ("as stated by the target"). The glossary tiers are slot-filled / pattern match (unique studies). "Passages read" is a description of process.
- Fix: Use "(pattern match, unique studies, Appendix)" in the text, the slots and the JSON. In the Appendix, state as data how many members were classified from their own text and how many from the target's or a same-group description: M05 7 of 9 and 2 of 9; M12 13 of 18 and 5 of 18. Removing "passages read, " twice saves about 30 characters.

## 8. M12: most of the "16 within-session" are unresolved; the table cell and "follows the majority" overstate it
- Severity: medium
- Location: M12 Usual approach ("16 test within the training session or leave it unresolved … The paper follows the majority"); 13-components table M12 cell "Within-session test, of 18 priors (pattern match 16)"; slots M12 `field`.
- Evidence: In the dated member list, 7 of 18 state a within-session or pooled split: Meltzner 2008, Deng 2009, Sridhar 2010, the 2012 Portuguese study, Freitas 2014, the 2020 tattoo patch, and Jong 2019 as the target describes it. 2 of 18 hold out a session (ASRU 2005, Raugas 2010). 9 of 18 are "not stated" or "unresolved". The table drops "or unresolved", so it shows an established within-session norm that the population does not show.
- Fix: In the text, write "7 of 18 state a within-session or pooled split, 2 hold out a session and 9 leave it unresolved; the paper is among the unresolved". In the table, write "Within-session or unresolved, of 18 priors (16)". The same counts belong in the Appendix line and extra `dated_counts`, which already lists them merged. The net change is close to zero if "The paper follows the majority but" is dropped.

## 9. Language confound: the authors raise it themselves, so the overreach is elsewhere
- Severity: medium
- Location: "Language effect (Sec. 4)" bullet.
- Evidence: Sec. 4 makes both points itself: "all the recruited subjects are native Chinese speakers and they were more fluent in Chinese speaking tasks", and "It might also be explained by the different proficiency in English among subjects". The bullet's "so language and fluency are confounded" presents the authors' own point as the review's finding. What does outrun the evidence: the Abstract ("more electrodes were required for English recognition to achieve the same accuracy") and Sec. 5 ("Statistical results showed …") state the language difference without that qualifier. No test on channel counts is reported, and Fig. 8 gives 25.3 against 22.8 channels at 95% (Sec. 3.3).
- Fix: Write "The authors attribute part of the gap to fluency, since all subjects are native Chinese speakers (Sec. 2.1, Sec. 4); the Abstract and Sec. 5 still state the English–Chinese difference as a finding, with no test on channel counts (Fig. 8: 25.3 vs 22.8 at 95%)." This is about the same length as the current bullet.

## 10. Placement-guideline bullet omits the authors' own caveat
- Severity: medium
- Location: "Placement guidelines (Sec. 5)" bullet.
- Evidence: Sec. 4 says: "due to the significant individual differences in pronunciation habits, more subjects with various speaking styles should be recruited in future studies before more solid guidelines could be established." The bullet argues the same point (per-subject sets, Figs. 8–9) without crediting it. The overreach lies in the Abstract and Sec. 5, which present the result as "useful guidelines about electrode placement".
- Fix: Open with "The authors concede that more subjects are needed before guidelines (Sec. 4), yet the Abstract and Sec. 5 offer them:" and keep the Fig. 8 and Fig. 9 numbers. About +60 characters; trim "No fixed layout is tested on new subjects." to "No fixed layout is tested." to offset.

## 11. "Rarely been investigated": hedged, and partly answered by the paper itself; the stronger target is the Abstract
- Severity: low
- Location: "Rarely been investigated (Sec. 1)" bullet.
- Evidence: The sentence is about "comprehensive exploration of the optimal electrode number and positions" and is hedged "to the best of our knowledge". The paper itself credits the reduced-sensor result of [23] (Sec. 4) and cites [16] as support (Sec. 4), which is honest reporting. "Rarely" is not contradicted by 9 priors. A clearer overreach is the Abstract's "most of the previous studies used only a quite limited number of electrodes that were placed empirically without prior quantitative analysis". The 2,047-subset search [2], the subset screening [5], [3] and the mutual-information selection [6] are all quantitative.
- Fix: Retarget the bullet: **"placed empirically without prior quantitative analysis" (Abstract).** Then: "[2], [3], [5] and [6] chose sensor subsets quantitatively, and the paper cites [2] and [3]." The length is about the same.

## 12. SilentWear classifies 9 classes, not 8
- Severity: low
- Location: M12 State of the art ("8 silent commands"); table M12 cell ("8 commands"); slots M12 `sota`; extra data; appended M12 entry metric.
- Evidence: SilentWear Sec. II-D: "discriminate between the 9 classes (8 commands plus rest)". The review emphasises that the target's rest class is one of 11, so the condition matters for comparing the two.
- Fix: Write "8 commands plus rest (9 classes)" in the text, and "9 classes" in the table cell. About +10 characters.

## 13. The M05 reduction state of the art also selects without separate selection data
- Severity: low
- Location: M05 State of the art, second sentence.
- Evidence: The review's central confound is selection on the reported metric. The topic entry records that [9] has "no separate selection data", but the text does not say so. The published fewer-channels review sets this same result against held-out selection, labelled [later].
- Fix: Add ", also scored without a separate selection set" after "best 47.2% WER". About +45 characters; finding 7 and the cuts listed under finding 19 cover it.

## 14. Meltzner's 91.1% came from the 8-sensor subset the search chose, which the target attributes to 11 sensors
- Severity: low (optional strengthening)
- Location: Verdict, sentence 2; M05 paragraph on [2].
- Evidence: Meltzner 2018 Discussion: "achieve a WER of 8.9% on average … with a final 8-sensor system", and 8.9% WER is the 91.1% rate. The target writes "a 91.1% recognition rate … using 11 sEMG sensors" (Sec. 1). The figure the target cites is therefore itself a product of the exhaustive subset search it does not mention.
- Fix (optional): Write "cites only for its 91.1% rate, which came from the 8-sensor subset that search chose (Sec. 1 attributes it to 11 sensors)". Add a notes entry with the Meltzner Discussion sentence. Use this only if the length budget allows.

## 15. Raugas "held-out session": the authors' label is "session independent"
- Severity: low
- Location: Verdict ("a held-out session halved accuracy in [4]"); M12 State of the art; Appendix.
- Evidence: Raugas Sec. 1 labels the condition "session independent". Its description of that training set reads "all three utterances from the first session, and instances 1 and 3 from the second session", which does not plainly hold out a session. The published tattoo-electronics review uses the same "held-out session" wording for this result.
- Fix: Optional. For consistency with the published review, keep the wording and add the training-set description to the notes as a recorded caveat. Otherwise use "session-independent condition" in both places at the next revision.

## 16. Appended M12 entry labels the tattoo patch "(same group)"
- Severity: low
- Location: The M12 table entry appended for this review, member for doi:10.1038/s41378-019-0127-5 ("tattoo-like epidermal patch (same group)").
- Evidence: The label was carried over from the tattoo-electronics target, whose group it shares. In an entry keyed to Zhu et al. it reads as the target's group. The appended M05 entry correctly says the target group has no earlier speech decoder.
- Fix: Write "tattoo-like epidermal patch (same group as the tattoo-electronics review target)", or drop the parenthesis. This is an appended key only, so the published keys stay unchanged.

## 17. Rest windows come from a separate block, which inflates the 11-pattern mean
- Severity: low
- Location: M12 paragraph ("Rest is one of 11 classes; chance is about 9.1% …"); Questions.
- Evidence: Sec. 2.4 slices each word trial "to get rid of the non-EMG signals during the resting state". The only other rest recording is the roughly 40 s baseline before the tasks (Sec. 2.2). The rest class therefore probably comes from a separate recording block (inference). Its accuracy enters every mean over 11 patterns (Figs. 5–6).
- Fix: Optional, about +70 characters. Write "rest likely comes from the 40 s baseline block (Sec. 2.2, inference) and enters every 11-pattern mean". Alternatively, fold it into Questions 3.

## 18. The target's date differs from the published M12 table
- Severity: low
- Location: Appendix window; the appended M12 entry.
- Evidence: The published tattoo-electronics population in the same table dates this target "2021-01". This review uses 2020-11, the accepted manuscript of 12 November 2020. The 2020-11 date is correct by the rules and changes no prior/[concurrent] boundary for the counts here.
- Fix: No change to published keys. The appended entry already states the basis. Note the difference in verification_status so a later table pass can align the two dates.

## 19. Traceability gap, and length budget
- Severity: low
- Location: M05 paragraph ("Sridhar et al. chose 5 of 11 sensors before recognition, off the test data"); body length.
- Evidence: Notes p5 and p6 support "a priori" but not "off the test data". Sridhar Sec. 4 says "We used the entire training data in the analysis". The body is 6,980 of 7,000 characters, so findings 1, 2, 3, 8, 9, 10, 12 and 13 must be paid for.
- Fix: Add a notes entry for the Sridhar Sec. 4 sentence. Candidate cuts that lose no comparison:
  - "The paper starts from 120 electrodes, not at most 11 sensors, and searches greedily." This restates the method; about −85.
  - "with the other three" in finding 6 replaces the separate list.
  - "passages read, " twice; about −30.
  - "The paper follows the majority but" becomes "The paper"; about −30.
  - Questions 4 shortened to "Per-subject spread, chance level and ANOVA unit for Figs. 5–6?"; about −40.
  - In "Clinical use", "The authors concede that patient and online studies are still needed (Sec. 4)" becomes "Patient and online studies are, as the authors say, still needed (Sec. 4)"; about −10.
