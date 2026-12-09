# Evaluator: a language model separate from the writer

Review evaluated: can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography.md (with compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, row JSON and both topic audits), checked against the target text (PLOS ONE 15(5) e0233282), the OSF manuscript R Markdown and signal-processing R script, the AlterEgo IUI 2018 text, Meltzner et al. 2008, Maier-Hein et al. 2005, Wang et al. 2020, Tang et al. 2026, and the published topic tables.

Checked and correct (no action): first public 2019-09 (PsyArXiv 8v5yd created and published 2019-09-27; journal received 2019-09-27, published 2020-05-27); window prior < 2019-03, [concurrent] 2019-03 to 2020-03, [later] > 2020-03; all eight DOIs resolve to the stated title, venue, year, volume and pages; Bayes factors 64.45 / 532.81 appear in Tables 3 and 4 and as 64.447 / 532.811 in the text (pp. 10, 13); Rmd line 973 `dplyr::select(condition, item, OOI, ZYG, COR, FRO)` drops the participant column; Rmd line 1078 prints `RF_inner$finalModel$confusion` (randomForest out-of-bag counts on the training partition) while accuracies come from `confusionMatrix(..., df_test$item)` (lines 1001, 1072, 1124); R line 27 removes S_07, S_11, S_24, S_28 ("EMG sensors bug", line 26); Table 6 sums to 1,815; AlterEgo quotes "without producing a sound and moving their lips" (p. 50), "subtle movements of internal speech articulators" (p. 46), "92% median word accuracy" (abstract), per-user 80/20 split (p. 51) are exact; Meltzner "no better than random" (Sec. 3.2), speaker-dependent training (Sec. 2.3), respiration check (Sec. 4) and the 72% / 15 words / 5 speakers description of Jorgensen and Binsted (Sec. 1) are exact; Maier-Hein "for each speaker" quote is exact; Wang 0.90 test accuracy, 7:2:1 random split, "trained to imagine speaking", "mimed speech" (abstract) are exact; page locators p. 4, 6, 8, 17, 20, 21, 22 match the journal pagination. No Japanese and no model names found in the md, JSON or claim table.

Counts by severity: high 2, medium 9, low 11 (22 findings).

---

## 1. HIGH. The "strong null" rests on one model's Bayes factors, which the paper prints twice and which also "support" a null where a class effect exists

- Location: Verdict sentence 4 ("The strong part is the null: Bayes factors of 64.45 (OOI) and 532.81 (ZYG) favour no class effect in inner speech (Tables 3-4) ..."); M12 paragraph ("Pooling suits the group question, which the Bayesian model answers well"); verdict.json `short` ("its Bayesian null is strong") and `position` ("the strongest null on this question in sEMG work"); row JSON `expert_take_short` / `expert_take_long` / `en.summary`.
- Evidence:
  - In the skew-normal table chunk the code computes `BF01 = hypothesis(bmod1, glue("{Response}_{Term} = 0"))` (Rmd line 795), so Table 4's BF01 column is the Gaussian model's. That is why Tables 3 and 4 have identical BF01 columns (64.45, 47.05, 52.11, 379.5, 388.4, 532.81, 389.12) despite different estimates. Table 4 prints "OOI Overt Speech x Class 1.42 0.18 1.05 1.78 1.00 52.11": a 95% CrI that excludes zero next to BF01 = 52 for the null.
  - The Gaussian model itself gives BF01 = 52.11 for the OOI class effect in overt speech (Table 3), where the forest reaches 0.847 (p. 16) and the skew-normal model finds 1.42 [1.05, 1.78]. So the same Bayes factor reports "evidence for no difference" for a contrast that does differ. It cannot tell a real null from a model that misses the effect.
  - The coded priors are `prior(normal(0, 10), class = b, ...)` on baseline-standardised amplitudes with a ±0.5 class coding (Rmd lines 340, 343; 622–623 for the skew-normal model). With Savage–Dickey, a prior that wide makes any posterior near zero favour the null (prior density at 0 is about 0.04).
  - Nothing in the review or the notes supports "the strongest null on this question in sEMG work". Meltzner et al. report flat signals and no figure, and no other null is counted.
- Fix: Replace Verdict sentence 4 with: "The Bayesian null is weaker than it looks: both tables' BF01 (64.45 OOI, 532.81 ZYG) come from the Gaussian model (code, Rmd line 795), which also gives BF01 52.11 for the OOI class effect in overt speech, where the forest reaches 0.847 (Table 3, p. 16)." In M12 delete ", which the Bayesian model answers well". Add a bullet to "Where the claims outrun the evidence": "Table 4's Bayes factors are Table 3's (code, Rmd line 795); Table 4 pairs a class effect of 1.42, 95% CrI [1.05, 1.78], with BF01 52.11; BF01 values rest on normal(0, 10) priors on standardised effects (code, Rmd lines 340, 343)." Rewrite verdict.json `short`, for example: "Still-face inner speech with overt and listening pairs (M04) is standard; the null rests on one model's prior-sensitive Bayes factors; one pooled forest (M12) is behind per-speaker sEMG evaluation." Drop "the strongest null on this question in sEMG work" from `position`. Add a Questions item: "Were Table 4's Bayes factors computed from the skew-normal model, and how do they change under narrower priors?" Add notes entries for Rmd line 795 and the prior lines.

## 2. HIGH. The population of 48 misses sEMG decoders first public before 2019-03, and the Appendix claims every candidate received a decision

- Location: Appendix "Setting and window" ("Every surface-EMG candidate received a decision ..."; "48 unique studies"); every count with denominator 48 in the Verdict, M04, M12, the table (22, 34), slots.json `n`, extra.json, and both audits.
- Evidence:
  - These four are in the collection, are sEMG speech decoders first public before 2019-03, and have no entry in `candidate_decisions_<slug>`. Their index year is empty, which a year filter skips.
    - Schultz and Wand 2010, "Modeling Coarticulation in EMG-based Continuous Speech Recognition", Speech Communication (doi-10.1016-j.specom.2009.12.002).
    - Meltzner et al. 2018, "Development of sEMG sensors and algorithms for silent speech recognition", J. Neural Eng. 15:046031 (doi-10.1088-1741-2552-aac965). Wang et al. 2020 cite it as ref. 22.
    - Wand et al. 2011 Interspeech, "Investigations on Speaking Mode Discrepancies in EMG-based Speech Recognition" (isca-wand11_interspeech; also a member of the published M12 table this review reuses).
    - Herff et al. 2011 Interspeech, "Impact of Different Feedback Mechanisms in EMG-based Speech Recognition" (isca-herff11_interspeech).
  - Earlier published topic tables list more sEMG decoders from before 2019 that are absent here. Examples: Lee 2008 IEEE TBME 55:930–940, which Meltzner et al. 2008 cite in Sec. 1 and the Meltzner review lists; colby-2009-icassp, janke-2012-icassp, meltzner-2011-embc, wand-2012-biosignals and lee-2010-tbme (components/M03/emg-cross-session-recalibration.json, components/M05/emg-speech-electrode-subset.json); kubo-2014-neucom; lam-2005-emg-to-speech. The writer lessons require keeping known studies from published tables as members without source text.
  - Most of these test vocalized and/or silent articulation within speakers, so both verdicts probably survive (inference). But 22/48, 34/48, 4/48, 15, 7 and 14 are all wrong as stated.
- Fix: Add decisions for these candidates and recompute every class. The denominator becomes at least 52, or about 60 with the members known only from published tables. Update the body and table counts, slots.json `n`/`matched`, extra.json and the audit tallies, then rerun audit_tally. Replace "Every surface-EMG candidate received a decision" only after it is true.

## 3. MEDIUM. The 25 reported participants are the count after exclusion; four recorded participants were dropped and the paper does not report it

- Location: "Where the claims outrun the evidence", bullet 4 ("The text reports 25 participants, while the processing script removes ..."); Questions bullet 1; row `en.speaker` ("25 French-speaking participants (as reported)").
- Evidence: The paper's count is generated as `` `r n_distinct(df$participant)` `` on the analysed data frame (Rmd line 158; data read at line 138). The processing script removes S_07, S_11, S_24 and S_28 before it writes the trial file (R lines 26–27, 329), so 29 were recorded (inference: the Rmd reads `emg_data.csv` and the script writes `emg_data_august_2019.csv`). The paper says it reports "all data exclusions" (p. 5).
- Fix: Rewrite the bullet as a finding: "The 25 participants are those left after the processing script drops S_07, S_11, S_24 and S_28 for a sensor bug (code, R line 27; Rmd line 158), an exclusion the paper does not report although it states that it reports 'all data exclusions' (p. 5) (inference)." Delete Questions bullet 1, which saves about 110 characters. Set `en.speaker` to "25 analysed participants (four further recordings excluded in the code), one random forest pooled over participants".

## 4. MEDIUM. The test-set size is wrong, and the paper's "resampling-based" CI is an exact binomial interval

- Location: "Where the claims outrun the evidence", bullet 1 ("against about 490 test trials (inference)"; "(code, Rmd line 1078)").
- Evidence: Table 6 holds 1,815 out-of-bag training rows from an 80% partition, so the inner-speech set is about 2,269 trials and the 20% test set about 454. "About 490" appears to apply 7,285/3 to a condition that is smaller than average (Table 5 sums to 2,176 and implies about 2,720 overt trials). The reported interval 0.472 [0.426, 0.52] is the exact Clopper–Pearson interval for 213–215 correct out of 451–455 (computed). caret's `confusionMatrix` reports that interval (Rmd lines 1072–1073), whereas the paper calls it "resampling-based" (p. 16). The confusion tables are printed at Rmd lines 1007, 1078 and 1130, not only line 1078.
- Fix: "... Table 6 sums to 1,815 trials, against about 450 test trials, the size that its exact binomial interval [0.426, 0.52] implies (inference)" and "(code, Rmd lines 1007, 1078, 1130)". Same length.

## 5. MEDIUM. The authors' own account of the AlterEgo gap is presented as the reviewer's rebuttal; the authors also propose the motor-content account

- Location: Verdict last sentence ("The authors' sensor account of the gap to AlterEgo's 92% [4] is untested: that study allowed subtle internal articulation and chose sites for accuracy"); M04 paragraph 3 ("Motor content, not the decoder, separates ..."); verdict.json `position` (last clause).
- Evidence: The authors write that AlterEgo's sensors, "whose position and number was defined iteratively in order to maximise the classification accuracy" (p. 21), are one candidate explanation. They also propose instructing participants "to mentally articulate the nonwords, as if they were dictating them to someone" to obtain "stronger articulatory involvement" (pp. 21–22), which is the motor-content hypothesis. The review credits neither and states the motor-content account as fact without "(inference)".
- Fix: Verdict: "The authors attribute the gap to AlterEgo's 92% [4] to sensor count and accuracy-tuned placement (pp. 20–21) and to instructions (p. 22); no study separates these, since AlterEgo's task involves 'subtle movements of internal speech articulators' [4] (inference)." In M04, change "Motor content, not the decoder, separates" to "Motor content, which the authors also invoke (p. 22), plausibly separates ... (inference)". See finding 6 for the stronger evidence.

## 6. MEDIUM. The sensor and motor accounts are confounded in the cited data, and the review misses the strongest evidence and a third difference

- Location: M04 paragraph 3; "Where the claims outrun the evidence", bullet 2.
- Evidence:
  - AlterEgo ranks its best regions as "Mental, Inner laryngeal, Outer laryngeal, Hyoid, ..." (Table 1, p. 46). It also filters at "1.3 Hz to 50 Hz" with 250 Hz sampling (p. 46). The target records no submental, laryngeal or hyoid site and band-passes at 20–450 Hz (pp. 6, 8), so the two studies barely share a frequency band.
  - Wang et al. record "the extrinsic tongue and the digastric anterior belly" (channel 4, Sec. 2) and assert "There is no articulator motion in silent speech" (Sec. 2), without a check.
  - The evidence that favours motor content over site coverage is Meltzner et al.: eleven face and neck sensors that include submental and laryngeal sites (Sec. 2.1.2) gave flat mental-rehearsal signals (Sec. 3.2).
- Fix: Replace "Wang et al. name no movement check (Sec. 2) [5]; Meltzner et al. checked engagement by respiration (Sec. 4)" with "Wang et al. assert 'no articulator motion' without a check (Sec. 2) [5]; Meltzner et al., with submental and laryngeal sensors (Sec. 2.1.2), found rehearsal flat despite task engagement (Sec. 4) [2]." In bullet 2 add: "AlterEgo also decodes 1.3–50 Hz signals (p. 46), below this study's 20 Hz high-pass." Add notes entries (AlterEgo Table 1 and filter band; Meltzner Sec. 2.1.2; Wang Sec. 2).

## 7. MEDIUM. Calling AlterEgo and Jorgensen 2003 "no-movement" contradicts the review's own motor-content argument

- Location: M04 usual approach ("4 test a no-movement condition"); Appendix M04 counts and inclusion rule ("internal vocalization without lip movement"); slots.json M04 note; extra.json.
- Evidence: AlterEgo defines its task as "characterized by subtle movements of internal speech articulators" (p. 46). Jorgensen et al. 2003 is recorded as "'little if any' movement" (audit member note). Meltzner's rehearsal was "without articulator movement" (Sec. 2.1.3), and the target asks participants to remain "as still as possible" (p. 7). The review counts all four as one class and then argues that motor content separates AlterEgo from the nulls.
- Fix: Split the class: "no visible movement, internal articulation allowed (Jorgensen et al. 2003, Kapur et al. 2018)" versus "no articulation instructed (Jorgensen and Binsted 2005 as Meltzner describes it, Meltzner et al. 2008)". Restate "4" as "2 + 2" in the body and table note. The pairing claim (1 with overt speech in the same speakers, Meltzner) is unchanged.

## 8. MEDIUM. Neither Bayesian model lets the class effect vary by participant, and the skew-normal specification has no participant term

- Location: M12 paragraph 3 (no mention); "Where the claims outrun the evidence".
- Evidence: The Gaussian model's coded formula is `0 + condition * item_c + (0 + condition | participant)` (Rmd line 369, commented call; the fitted object is loaded from file). It has no by-participant class slope. The skew-normal specification (Rmd lines 631–664) has `OOI ~ 0 + condition * item_c` with no participant term. The Methods say "we also included in this model a varying intercept by participant" (p. 9). Table 4's SE for the inner-speech OOI class effect is 0.02, against 0.14 in Table 3 (inference: consistent with trials treated as independent). A pooled class effect with no participant variation is why a group null and a two-participant effect (p. 21) can coexist untested. This is a stronger M12 point than the forest's pooling.
- Fix: Replace the deleted clause from finding 1 with: "Neither Bayesian specification lets the class effect vary by participant, and the skew-normal one has no participant term (code, Rmd lines 369, 631–664), against the varying intercept stated on p. 9." Add a code_condition notes entry. Net length is about +150; offset by the cuts in findings 3 and 21.

## 9. MEDIUM. M04 "today" state-of-the-art line is neither the best nor like-for-like, and it omits chance

- Location: M04 **State of the art** ("Today, 0.90 on 10 Chinese words ..."); table M04 SOTA cell ("0.90, 10 imagined words, pooled split"); slots.json, extra.json, M04 audit `state_of_the_art_<slug>`.
- Evidence:
  - The "today" value (0.90, 2020) is below the "at the time" value (92%, 2018).
  - Wang's 10 labels include '噪' = 'null', i.e. noise ("ten Chinese words are selected, including '噪' ... which mean 'null'", Sec. 2), and "the label distribution is various" (Table 1). Chance is therefore not 10%, and the line states no chance at all. The split is random over 69,296 windows pooled across seven subjects (Sec. 2, Sec. 4.1).
  - The collection holds a later design that is closer to the target's: Ahmadi et al. 2026 (Research Square, doi:10.21203/rs.3.rs-9365678/v1). It records perception, overt and covert phases with EMG and EEG in the same 10 participants and evaluates held-out subjects on 4 classes: 0.42 covert-test accuracy against 0.25 chance. "Suppressing covert EMG increased mean covert-test accuracy from 0.42 to 0.46".
- Fix: Name a no-movement sEMG decoder after 2020 if one exists. Otherwise write: "Today: no later sEMG study repeats a video-monitored still-face condition; Wang et al. report 0.90 on nine words plus a null class with unequal labels, pooled random split, a task their abstract calls mimed [5] [later] (2020)." Consider Ahmadi et al. 2026 [later] as the later paired overt/covert line (covert EMG did not help). In the table cell, replace "10 imagined words" with "9 words + null class, imagined/mimed".

## 10. MEDIUM. M12 state-of-the-art line lacks the deciding conditions and overstates the result

- Location: M12 **State of the art**; table M12 SOTA cell ("per-participant shuffle chance"); extra.json / audit `state_of_the_art_<slug>`.
- Evidence: Tang et al. classify 5 emotion categories, "chance = 20%" (abstract). sEMG-only accuracy is 39.3% across all bands and 42.8% in the high-gamma band (Sec. 3.3), from within-participant 25-fold CV that holds out stimulus speakers (Sec. 2.2.2), on a 5-participant subsample. The source says "Overall, sEMG features alone yielded classification accuracies that were statistically significantly above chance". It does not say each of the five exceeded chance, so "exceed chance ... in five participants" overstates it.
- Fix: "Per-participant cross-validation with 100-fold label-shuffle chance; facial sEMG alone reaches 39.3% on five emotion classes (chance 20%) across a five-participant imagined-vocalisation subsample [7] [later] (2026)." Table cell: "per-participant shuffle chance; 39.3%, 5 classes". Add notes entries for the numbers.

## 11. MEDIUM. Banned wording and process notes in published text and JSON

- Location:
  - md Appendix: "Counts (published table, all years, all signals)"; "Known-item recall: published table 0.5"; "Counts (published table, all years)"; "Known-item recall: published table 0.67". The same text appears in compact.md and claims.md.
  - slots.json M04 `matched_tier` ("... or in a published table ...").
  - extra.json: `fixed_version` ("journal PDF"); `verification_status.quotes` ("AlterEgo quotes come from the authors' PDF (MIT Media Lab copy ...)"); `verification_status.dois` ("All eight DOIs resolve ..."); open item 2 ("from published tables"); M04 note ("Target-cited seeds with source text in the collection").
  - The same strings are in the <slug>.json `component_review`.
- Evidence: "published table" and "PDF" are on the banned list (rules.txt, banned.txt). The `verification_status` entries about how quotes and DOIs were checked are process notes.
- Fix: Replace "published table" with "M04 topic table" / "M12 topic table" (or "all signals, all years" with no source word). Use "journal version" for "journal PDF". Remove the quotes/DOIs process sentences from `verification_status` and keep only genuine open items. Replace "seeds with source text in the collection" with "target-cited sEMG decoders". Regenerate compact.md.

## 12. MEDIUM. The M04 tier label "confirmed" is not supported for the 22 silent-articulation designs

- Location: slots.json M04 `matched_tier` ("confirmed (read, or stated in the paper or in a published table) ..."); table cell "confirmed 22"; extra.json `usual_approach_at_target_time.tier`.
- Evidence: Only Meltzner, Kapur and Maier-Hein were read. The production modes of the other members are assigned in the audit build without a per-paper source. The M12 audit labels the same population's speaker classes "keyword matches" (the M12 inclusion rule says so).
- Fix: Label M04 at the tier that produced it (slot-filled or keyword matches, with "3 read"), in the body sentence, table and JSON. Name the tier in the body sentences "22 of 48" and "34 of 48" too: every count must carry its tier.

## 13. LOW. Known-item recall is misstated

- Location: Appendix M04 ("this population 1.0 (1 of 1 target-cited sEMG decoder)").
- Evidence: The target cites two sEMG decoders, ref. 32 (Meltzner et al. 2008) and ref. 61 (Kapur et al. 2018), and both are members of the population.
- Fix: "this population 1.0 (2 of 2 target-cited sEMG decoders)".

## 14. LOW. The "behind" rule wording does not match its basis

- Location: M12 last sentence ("three read priors with per-speaker evaluation meet the rule"); Appendix M12.
- Evidence: Kapur et al. 2018 has no copy in the collection (refs.json `pid` is empty). Two of the three read priors are collection papers. The count of at least 3 comparable earlier papers is met by the 28 keyword-matched per-speaker designs plus 6 one-speaker designs. The verdict holds, but the sentence should say how. The best comparable work is also named as Kapur et al., a paper outside the collection.
- Fix: "the rule is met by 34 within-speaker designs (keyword matches, Appendix), of which Maier-Hein et al. [3] and Meltzner et al. [2] were read; the closest, Kapur et al. [4], scores each user."

## 15. LOW. M12 yardstick: give the authors credit for labelling the forest exploratory

- Location: M12 paragraph 3; Verdict sentence 3.
- Evidence: The forest sits under "Exploratory (non-preregistered) analyses" (p. 13). The pooled model still tests seen participants, so it is speaker-dependent like the per-speaker priors. The shortfall is per-participant reporting for a claim that the abstract makes ("in two participants"). The "behind" verdict holds on that basis.
- Fix: Add "(an analysis the authors label exploratory, p. 13)" after the forest's first mention in M12. This also answers whether the yardstick is fair to a paper whose goal was a phonetic-feature test.

## 16. LOW. "Chance appears only as 'random guessing'" is inaccurate

- Location: M12 paragraph 3 ("Chance appears only as "random guessing" (p. 17)"); verdict.json `position` ("gives no numeric chance").
- Evidence: p. 17 also says "not better than chance". The exact interval [0.426, 0.52] spans 0.5 and acts as a group-level chance test for a near-balanced binary task.
- Fix: "No per-participant decoder or chance test is reported" (merge into the preceding sentence; saves about 40 characters).

## 17. LOW. Quote altered

- Location: "Where the claims outrun the evidence", bullet 3 ("Seems to support the abstraction view").
- Evidence: The source reads "Instead, it seems to support the abstraction view" (p. 21).
- Fix: Quote "it seems to support the abstraction view" (p. 21).

## 18. LOW. Confusion-table labels

- Location: notes t33–t35 ("rows as predictions"); not stated in the review.
- Evidence: randomForest's `$confusion` has observed classes in rows and predictions in columns, with `class.error` per observed class. The paper labels rows "Prediction" (Rmd `added_stub_head = "Prediction"`, lines 1015, 1086, 1138).
- Fix: Correct notes t33–t35. Optionally add "with rows mislabelled as predictions" to bullet 1 if characters allow.

## 19. LOW. M03 table row is internally inconsistent

- Location: 13-components table, M03 ("One forest per condition, participants pooled" | "Per-speaker training" | standard).
- Evidence: The row shows a departure from the stated usual approach but carries "standard". The note says pooling is judged under M12.
- Fix: Usual cell "Per-condition training (speaker pooling judged under M12)", or choice cell "One forest per condition".

## 20. LOW. The listening-condition absence claim has no recorded search

- Location: M04 paragraph 3 ("Listening is new among sEMG decoders (Appendix)"); Appendix M04 ("listening 0").
- Evidence: The M04 audit's `fulltext_pattern` and recall sample come from an ECoG topic, so no search over sEMG decoders for listening or perception conditions is recorded. A check of the members' texts for "listening to", "perception condition" and "passive listening" finds only listening tests of synthesized audio (Toth 2009, Diener 2015, Janke 2017). The claim survives once recorded.
- Fix: Record the search terms and result in the audit and in the Appendix ("listening or perception condition: 0 of N, full-text keyword search of member texts").

## 21. LOW. Wording precision on AlterEgo and Wang

- Location: Verdict ("that study allowed subtle internal articulation"); table M04 SOTA cell ("10 imagined words").
- Evidence: AlterEgo defines internal vocalization as "excluding deliberate lip or discernible muscle movement" and "characterized by subtle movements of internal speech articulators" (p. 46). It describes this rather than instructs it ("allowed"). Wang's abstract says "mimed speech situations", which conflicts with "imagined".
- Fix: Covered by the replacements in findings 5 and 9.

## 22. LOW. A weak next-step item and an answerable question take up characters

- Location: "What the field needs next", bullet 4 ("M04: a decoder on the same group's rumination paradigm [8]"); Questions bullet 1.
- Evidence: The rumination item is an inference with no link to a gap shown in the review. The participant-count question is answered by the code (finding 3).
- Fix: Delete both (about 170 characters). [8] stays cited in the Appendix. This offsets most of the additions in findings 1, 6 and 8 and keeps the body within 7,000 characters.

---

Length note: with the deletions in findings 3, 16 and 22 (about −320 characters) and the replacements in findings 1, 5, 6, 8 and 9 (about +450), the body grows by about 130 characters. Trim the M04 paragraph 3 citation sentence ("The authors cite Meltzner et al. (...) and extend McGuigan and Winstead [6], who used no decoder.", about 150 characters) to "The authors cite Meltzner et al. (p. 4) and extend McGuigan and Winstead [6]." to stay within 7,000.
