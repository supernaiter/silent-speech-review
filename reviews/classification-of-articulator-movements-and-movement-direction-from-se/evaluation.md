# Evaluator: a language model separate from the writer

Review: Salari et al. 2019, "Classification of articulator movements and movement direction from sensorimotor cortex activity", Sci Rep 9:14165 (doi 10.1038/s41598-019-50834-5). Date: 2026-12-08.
I checked the review .md, slots, verdict, extra, refs, notes.json, the three audits, the target source (pmc-6775133-artic / -articulclass, identical text, Version of Record, received 2019-05-09, published 2019-10-02) and the source passages of Kern 2019, Branco 2017, Ramsey 2018, Conant 2018, Metzger 2023, Willett 2023 and Offenberg 2026.

Gate rerun on a scratch copy: check_review.py 0 FAIL, 1 WARN (read budget, 18, inflated by reused tables). Body 6,915 / 7,000 characters, so every fix below says what to cut.

Severity: major = changes a verdict, its stated reason, or a state-of-the-art line. Moderate = wrong count, label or fairness problem in published text. Minor = wording or completeness.

## Findings

### 1. Major: Branco 2017 did not run a patch-size sweep
- **Location:** Verdict sentence 4 ("a patch-size sweep that repeats the group's hand-gesture analysis [4]"); verdict.json `short` ("patch sweep (M05) are standard same-group replications") and `position`; M05 Usual approach ("None of the 11 sweeps patch size (Appendix); the group did so for hand gestures [4]"); slots.json M05 `note`; Appendix M05 ("the hand-gesture patch analysis [4]"); ref [4] note ("template classifier and patch-size analysis for hand gestures"). The M05 audit `target_time_population` note says the same.
- **Evidence:** Branco et al. 2017 (pmc-5322832-s1ecog) has no sub-grid, searchlight or grid-size procedure. Its electrode analysis is a random-combination search: "the classification accuracy was re-computed using combinations of increasing number of electrodes ... up to 1000xN random combinations" (Methods). The target's random search for informative electrodes (Fig. 2) inherits this method; its contiguous searchlight (Fig. 3, Fig. 4) does not. The "2 cm²" in Branco comes from the M1-only and S1-only electrode subsets. Branco also states it as position-independent: "regardless of the grid position, a mean (over subjects) classification accuracy of 80% was achieved when using a patch of cortex as small as 2 cm2" (Discussion; notes c16). The target instead reports "the maximum accuracy score per grid size (best of all sampled locations)" (Methods; t58). So the group's own prior made the stricter, position-independent claim, and the target relaxed it.
- **Fix:**
  - Verdict and M05: say the contiguous sweep has no precedent among the 11 priors or in [4], and that [4] reported area accuracy regardless of position while the target takes the best position.
  - M05 can stay `standard`, but on a different rule: the difference is not supported, because its validation fails (M12). The reason is no longer "repeats".
  - M12: name [4] as the group's own position-independent precedent. This is the strongest support for `behind`.
  - Update `short`, the slots M05 note, the Appendix and the ref [4] note.
  - The net character change is about zero: "repeats the group's hand-gesture analysis" and "the position-independent estimate of [4]" are about the same length.

### 2. Major: an unread prior partly does the tongue-direction absence claim, and the "shown once" reason is wrong
- **Location:** Verdict sentence 3 ("Tongue directions appear in none of the 4 prior articulator decoders (Appendix)"); M04 Usual approach ("None of the 4 decodes directions of one articulator"); M04 body ("The tongue result (84.58%, n = 3, Fig. 1) is shown once"); slots M04 note ("shown once").
- **Evidence:**
  - Conant et al. 2018 (pmc-5864145-vsmcvowel) is one of the 4 priors, and the Appendix does not list it as read in full. It decodes the kinematics of one articulator, including direction, from vSMC: "we used L1-regularized decoding models to predict the articulator kinematics", namely position, speed, velocity and acceleration (Results, Fig. 6). Its tongue points are tracked "front/back and top/bottom" (Methods).
  - That is continuous, speech-time regression, not discrete non-speech direction classes, but it is within-articulator direction decoding. The rule for absence claims needs the deciding priors read. Mugler 2018 is not read either.
  - "Shown once" contradicts the rules' repetition criterion. The tongue result is repeated across 3 participants (84.58%, SD 6.41, n = 3; t21), in an outside-mouth variant (80.00%, n = 2; t23) and in a second run (76.25%, n = 1; t22).
- **Fix:**
  - Have the reader confirm Conant's decoding passage and add a notes entry.
  - Reword: "None of the 4 classifies discrete non-speech directions of one articulator; Conant et al. regress tongue position and velocity during vowels [n] (Appendix)."
  - Base `standard` on that precedent, not on "shown once". Replace "is shown once" with the precedent clause; the character count is about the same.

### 3. Major: the M05 state-of-the-art line is not on the slot's own step and misses the direct later work
- **Location:** M05 State of the art (Willett 2023, "far more classes on a different signal"); slots M05 `sota`; M05 audit `state_of_the_art_<slug>`.
- **Evidence:**
  - M05 is judged on cortical area and patch size. The Willett line gives task accuracy, not area, and states no gap.
  - Willett's text does carry the area step: "all speech articulators were clearly represented within both 3.2 × 3.2 mm2 arrays", and it argues for "accurate decoding possible from only a small region of cortex". That is two arrays of about 0.1 cm² each, against the target's "ca. 1 cm²".
  - The direct later work in the wiki is Offenberg et al. 2026 (doi-10.1016-j.clinph.2026.2111940; bioRxiv 2025-03, [later], same Utrecht group: Freudenburg, Ramsey, Vansteensel). It reports a "smaller, rectangular, configuration with a surface area of 325 mm² to 561 mm² (32 electrodes)" giving "76±16% versus 75±17%" against the full grids for 12 spoken words, with 8 participants and practical chance 16.7% (Abstract). It cites the target as "areas of less than 100 mm² were sufficient for classifying four articulator movements".
  - Offenberg is missing from the M05 and M12 tables and from the review. Its M04 candidate decision is `exclude` ("outside the setting"), which is right for M04 but leaves it unseen for M05.
- **Fix:**
  - Make Offenberg 2026 the M05 state of the art, with these conditions: 12 words, 8 participants, overt speech, HD-ECoG, 32-electrode configurations, chance 16.7%, offline. The reader needs a notes entry.
  - Label it [later] and same group.
  - State the gap: 3–6 cm² for 12 words against ca. 1 cm² for 4 movements, so class count drives area (inference).
  - Willett moves to M04 (finding 4). This replaces the Willett sentence at about equal length.
  - Append Offenberg to the M05 published table, append-only.

### 4. Moderate: the M04 state of the art should be Willett 2023, and the Metzger line lacks conditions
- **Location:** M04 State of the art; slots M04 `sota`.
- **Evidence:**
  - Willett 2023 decodes "from among 33 orofacial movements with 92% accuracy" (notes c8). That is on the M04 task step, with 5.5 times as many classes as Metzger's six at 87.8% (c5), so it dominates.
  - The Metzger line omits that the result is offline ("Offline, for the articulatory-movement task, we trained a small feedforward neural-network model"), is a median over 10 cross-validation folds, and has chance of 16.7% (inference). The rules require both online/offline status and chance.
  - The target side is a mean over 4 participants (run 1, spatial). Willett and Metzger each have one participant with paralysis and attempted movements.
- **Fix:**
  - M04 SOTA: "Willett et al. (2023) [later] classify 33 attempted orofacial movements at 92% (chance ~3%, inference) from two 6v arrays in one participant with ALS [9]".
  - Drop the Metzger clause. That saves about 60 characters and frees one read for Conant.

### 5. Moderate: the M12 argument names the wrong remedy, and the yardstick is not stated in the text
- **Location:** Verdict sentence 5 ("and no best-of-n null [6]"); M12 body (Suppes "used an order-statistic null [6]"); M12 verdict line ("against 3 prior studies ...").
- **Evidence:**
  - The target scores each position with leave-one-trial-out on 80 trials (4 classes x 20; t72), chance 25% (t30).
  - Under the null, one position's accuracy has an SD of about 4.8 points (inference). The best of roughly 100 positions lands near 37%, far below the 70% and 80% thresholds (inference). A best-of-n null would therefore pass trivially.
  - The defect is the optimistic bias of a position chosen and scored on the same trials. Only selection on separate data addresses it (Martin [5]; the review's own next step, run 1 to run 2). Suppes's null addresses significance, not bias.
  - Count: the M12 inclusion rule counts a best-of-n null as meeting the condition, so Suppes makes 4 priors, not 3.
  - Is `behind` justified by the rule? Yes on count: 3 priors keep selection off scored data, and the best of them, Martin 2017, was read. But the priors' selections serve their main decoders, and the target's main decoder also keeps selection in-fold (t13). The `behind` therefore concerns a secondary estimate against best comparable work, not typical practice: at the target time the usual approach is a 3 to 3 tie (Appendix). The slots note says "Best comparable work"; the body text does not.
- **Fix:**
  - Delete "and no best-of-n null [6]" from the Verdict and the Suppes clause from M12. That saves about 90 characters.
  - Write: "Verdict: behind against best comparable work (3 priors keep selection off scored data, best read [5]; the group's own [4] claimed position independence), not against typical practice."
  - Keep Suppes in the Appendix as a significance-only safeguard.

### 6. Moderate: Kern 2019 is mislabelled, and the missed-citation charge needs its timing
- **Location:** M04 Usual approach ("2 decode non-speech movement sets [2], [3]"); Verdict sentence 2 ("Kern et al. had already classified four orofacial classes ... uncited by the target").
- **Evidence:**
  - Kern's four classes are "lip licking, speech production, laughing, and smiling" recorded during "non-experimental, real-life conditions" (notes c1). One class is speech, and none is a cued movement of a single articulator.
  - "Up to 85%" is the best participant and feature set out of six participants (c2, c4), not a mean.
  - Kern was published online on 2019-03-26 (article epub date), six weeks before the target was received on 2019-05-09. It is prior under the window, so the charge is allowed. Fairness asks that the timing be stated.
- **Fix:** Label Kern "natural orofacial behaviours including speech" and change "up to 85%" to "up to 85% (best of six participants)". Add "published six weeks before submission" or drop "uncited by the target" from the Verdict; the Appendix and ref [3] note already say it.

### 7. Moderate: the M04 Appendix counts do not match the audit decisions
- **Location:** Appendix M04 ("Included: 14 studies with source text ... [later] 8"); M04 audit `at_target_time.later_unique` 8, `included_unique_with_source_text` 14.
- **Evidence:**
  - The audit has 21 `include` rows. Deduped by study, they are 13 unique studies, not 14.
  - The 14 comes from counting the target twice. `pmc-6775133-articulclass` carries a truncated title key ("...from se").
  - The 8th [later] study, "Across-speaker articulatory reconstruction 2026" (doi-10.1088-1741-2552.ae4cca), has candidate decision `exclude` ("speech-unit ... without an articulator-movement target"). Articulatory reconstruction meets the inclusion rule, so the decision is wrong, but the decision and the count disagree.
- **Fix:** Set ae4cca to `include` ([later], articulatory kinematics) and merge the target's title-key variant. Then 14 = 13 + ae4cca holds and [later] 8 holds. Otherwise recount to 13 and 7.

### 8. Moderate: banned wording and a process note in published files
- **Location:**
  - Ref [2] note "four non-speech articulator movements ... classified from 7 T fMRI" appears in the .md References, `<slug>.json` `references[1].citation`, `<slug>.refs.json` and `.bib`.
  - extra.json and `<slug>.json` `component_review.topics.M04.usual_approach.note`: "one of the four (Bleichner et al. 2015) has no source text and is classified from the target's description".
- **Evidence:** "classified from" is a banned string. The second note is also a process note about our own sources.
- **Fix:**
  - Ref [2]: "four non-speech articulator movements (lips, tongue, jaw, larynx) decoded with 7 T fMRI".
  - M04 note: "prior decoders at the target time; Bleichner et al. 2015 is described through the target's citation (ref. 18)".
  - No body characters are affected. No Japanese, model names or other banned terms were found in the .md or in any JSON value. The tier labels "pattern match (term search, ...)" and the [wiki: ...] link labels are allowed.

### 9. Minor: credit the authors' own disclosure of the area method, and note survivorship in the 80% figure
- **Location:** "Where the claims outrun the evidence", Area bullet.
- **Evidence:**
  - The text states the method openly. Methods: "best of all sampled locations" (t58). Results: "the maximum classification accuracy score that can be obtained".
  - The unqualified form is in the Abstract ("only a small part ... is needed ... (ca. 1 cm 2)", t73), the Discussion and the Conclusion.
  - The tongue 80% figure averages only the two participants who reached it ("subject A did not reach 80%"), which biases the mean area downward.
- **Fix:** "Methods state best-of-positions; the Abstract drops it. The 80% tongue area (1.05 cm²) averages the two subjects who reached 80%." This costs about the same as the current wording.

### 10. Minor: ambiguous "as in [8]"
- **Location:** M05 body: "but no grid is subsampled to test it, as in [8]".
- **Evidence:** Ramsey 2018 also did not subsample. It says only that HD density "is likely to also explain the improved classification" (Discussion; c17). The sentence reads as if [8] did subsample.
- **Fix:** "...untested here and in [8]."

### 11. Minor: incomplete state-of-the-art conditions and a missing date month for Alba Diaz
- **Location:** M12 State of the art; refs.json `albadiaz2026optimal.first_public` "2026".
- **Evidence:** The line gives a binary task but not 7 participants or chance 50%. `first_public` must be YYYY-MM.
- **Fix:** Add "7 participants, chance 50%". Set the month from the article.

### 12. Minor: same-group and Appendix priors not cited
- **Location:** Appendix M04 ("vowels (2018)"); Appendix M12 ("a 2016 EEG covert-vowel decoder", Leuthardt et al. 2011, Kellis et al. 2010).
- **Evidence:**
  - Salari et al. 2018, J Neural Eng 15:066025 (pmc-6240458, target ref. 19) is a same-group prior and one of the 4 significance-filter designs in M05. It is unnamed.
  - The 2016 EEG study (pmc-4853397-covertvowel) is one of the 3 priors that support `behind` but is unnamed.
  - Offenberg 2026 is a [later] same-group design and is absent (finding 3).
- **Fix:** Name these with author and year in the Appendix. Appendix text does not count toward the 7,000 characters.

### 13. Minor: qualify the "mmm" acoustic inference
- **Location:** "Where the claims outrun the evidence", Larynx bullet.
- **Evidence:**
  - "mmm" is the only voiced class (t4), and HFB is 60–130 Hz (t10). That is right.
  - A hum's fundamental falls in that band only for lower-pitched voices, and 2 of 4 participants are female (t3) (inference).
  - The authors themselves say the SMC focus is meant "to exclude contributions of auditory processing of own and other's speech" (Discussion; t68). That is the claim the bullet tests.
  - The published M12 table intracranial-overt-speech-acoustic-contamination-control covers this confound: 20 of 20 prior decoders ran no contamination test; Roussel et al. 2020 [later].
- **Fix:** "...its fundamental can fall in the 60–130 Hz band for low voices (inference), against the authors' aim to exclude own-speech audition (Discussion); no audio control is reported." Fund the extra characters by cutting the "Dynamics (M04)" bullet, which is weaker and adds nothing (about 150 characters).

### 14. Minor: Bleichner 2015 is unread but carries part of the M04 reason
- **Location:** Verdict sentence 2; M04 body ("where accuracy was ca. 90% (Introduction)").
- **Evidence:** There is no source text in the wiki. The 90% and the movement set come from the target's description (t61, t62). The text attributes the 90% to the target's Introduction, which is correct, but the Verdict presents the replication as a field fact.
- **Fix:** Keep the attribution "as described by the target", as the M04 body already does.

### 15. Minor: read budget
- **Location:** extra.json `papers_read_fulltext`.
- **Evidence:** 9 named papers were read besides the target, against about 8. Findings 2 and 3 add Conant and Offenberg.
- **Fix:** Drop Metzger (finding 4) and the Salari 2020 read if it is not needed beyond one [later] clause. Otherwise log the overrun in `verification_status`.

## Checked and correct
- **Version and source:** the target text is the Version of Record (PMC6775133). Authors, venue, 9:14165, published 2019-10-02 and received 2019-05-09 all match the first page. There is no preprint.
- **Target numbers match the text:**
  - 92.19% (SD 6.64, n = 4) and 84.58% (SD 6.41, n = 3), with electrode selection "only based on the training set" inside the 10 folds (Methods).
  - Chance 25% (Fig. 1).
  - 0.62 / 1.18 / 0.87 / 1.05 cm², and the 1.05 cm² figure has n = 2.
  - Leave-one-trial-out for the searchlight and random search.
  - The quote "could not be accurately assessed" (Results).
  - The quotes "replicate earlier fMRI findings by Bleichner et al." (Methods), "ca. 90%" (Introduction) and "most likely hampers" (Discussion).
  - Table 1 run counts.
- **Prior and state-of-the-art numbers match their sources:** Kern "up to 85%", six participants, "exaggerated results"; Metzger 87.8% median; Willett 92% / 33 movements; Martin inner-loop forward selection (Sec. 3.3.4); Suppes order-statistic null; Alba Diaz 7.4 sensors, 85.8% vs 62.1%, training set only, chronological 70/30.
- **Chronology:**
  - The window is prior < 2019-04 and [concurrent] 2019-04 to 2020-04.
  - Kern (epub 2019-03-26) is prior. Anumanchipalli (2019-04) and Correia (2020-03) are [concurrent].
  - Salari 2020 (2020-07), Metzger, Willett and Alba Diaz are [later], and all are labelled.
  - No [concurrent] or [later] work is counted as prior or as a missed citation.
- **DOIs:** all 11 DOIs resolve to the named works.
- **Same group:** Bleichner 2015 [2], Branco 2017 [4], Ramsey 2018 [8] and Salari 2020 [11] are named and labelled.
- **Reused tables:** M05 neural-speech-channel-subset-selection and M12 neural-speech-channel-selection-validation are append-only against the published files. Every published key is unchanged, including `tally`, `usual_approach`, `state_of_the_art`, `candidates` and `used_by`. Only `read_fulltext` grows, by 3 entries each, and new `*_<slug>` keys are added.
- **Prior populations:**
  - The M04 prior population of 4 is complete within the wiki as far as I can tell. Bouchard 2013 is not in the wiki and is not a decoder. Chartier 2018 is encoding-only and correctly excluded. Lotte 2015 decodes segmental features and is excluded under the stated boundary.
  - The M05 prior population of 11 and the counts 4 / 3 / 2 / 1 / 1 / 0 match the target-time audit.
  - The M12 counts 8 / 3 / 2 / 3 / 2 / 1 match the target-time audit, apart from the Suppes condition in finding 5.

## Counts
Total 15: major 3 (1, 2, 3), moderate 5 (4, 5, 6, 7, 8), minor 7 (9–15).

Character budget for the fixes:
- Cuts: Dynamics bullet about 150, "no best-of-n null" and the Suppes clause about 90, Metzger clause about 60.
- Additions: Conant precedent, Offenberg SOTA, yardstick wording, Kern qualifier and acoustic qualifier, together about 300.
- Net change is roughly zero.
