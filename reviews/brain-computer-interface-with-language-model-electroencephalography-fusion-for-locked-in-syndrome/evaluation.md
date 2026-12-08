# Evaluator: a language model separate from the writer

Review: Oken et al., "Brain-computer interface with language model-electroencephalography fusion for locked-in syndrome", Neurorehabil Neural Repair 28(4):387-394 (doi 10.1177/1545968313516867; online 2013-12-26; PMC3989447). Evaluated 2026-12-08 against the target text, the five open-access prior texts (PMC5644496, PMC3029027, PMC3771530 and the notes for PMC3360927, PMC4065780), Table 1 and the reference list of the later review (pmc-5495144-lmbci), and the published M07 table.

Findings: 18 (High 2, Medium 8, Low 8). The body is at 6,986 of 7,000 characters, so each fix below says what to cut.

## Checks that passed

- All seven DOIs resolve to the cited titles. Ryan 2011 was online 2010-12-28, Speier 2012 2011-12-12, Speier 2017 2016-11-15, the target 2013-12-26 (issue 2014-05), and Orhan 2013 2013-10-08, so [concurrent] is correct.
- The window (prior before 2013-06-26; [concurrent] up to 2014-06-26) is correct, and Roark 2013 (online 2012-10) is correctly prior.
- Orhan 2012 does report "two healthy subjects and one locked-in subject typed some sentences ... in real-time" with the 6-gram NY Times Gigaword model and naive Bayes fusion. M07 standard holds.
- The Table 1 counts of Speier 2016 match as stated: 15 rows before the cutoff, 12 with an improvement value, 4 of them online (Ryan, Volosyak, Kaufmann, Park). This holds before the dedupe in finding 5.
- Table 2 lists LIS completers as 6, 4, 2, 1, 1, and Table 3's highest level of 2.3 (1-5) agrees with that.
- Speier 2017: online figures 9.90 selections/min at 95.64% (five subjects A, B, D, E, F, all ALS); offline figures PF 10.38 vs DYN 7.53 selections/min over six subjects.
- Ryan 2011: n = 24, a 58-character sentence, counterbalanced, 12 min 43 s vs 20 min 20 s.
- Discussion quotes are exact and credited: "strong contribution of the language model" (para. 1), "with and without fused language models" plus "no direct comparison with another system was performed" (para. 5), and medication, ventilators and small samples (para. 2).
- The reused published M07 table is append-only. A key-by-key diff against `components/M07/spelling-language-assistance.json` shows `read_fulltext` growing from 4 to 10 entries, `used_by` from 1 to 2, and eight new slug-suffixed keys. No earlier value is changed or removed.
- No Japanese, no tool or model names, and none of the listed banned words appear in the published text or JSON values. The only hits are the generated [wiki: ...] labels and `wiki_commit`, which are allowed. Some process wording remains; see finding 16.

## Findings

### 1. High: the M07 state of the art contradicts the published table under the same declared setting
- Location: M07 `**State of the art:**`, the M07 table row (`sota`), and `state_of_the_art_<slug>` in the M07 audit and extra.json.
- Evidence: The Appendix, plan and inclusion rule all say the setting is "the same ... as the published spelling-language-assistance table" (any signal type). That table's `state_of_the_art` is pmc-13633126-bitype (2026, [later]): attempted finger typing, intracortical, with a 5-gram language model, 110 characters per minute at 1.6% WER. The table's other user, generalizable-spelling (Metzger 2022), reports 29.41 characters per minute at 6.13% CER over 1,152 words with a language model. That participant had anarthria and severe paralysis after a brainstem stroke, which is a locked-in-type user. The review instead names Speier 2017 at 9.90 characters/min. Two rules are broken: the "one setting definition" rule, and the rule that a state-of-the-art line must name the best result in its setting. The comparison is also across metrics. 9.90 is a selection rate (Speier 2017 Table 3, "SR (selections/minute)") at 95.64% accuracy, while the target's 1.8 is correct characters per minute. The sentence "Display and users differ" never says so.
- Fix: Do one of the following.
  - Cite the setting's best result with its conditions: 110 characters/min, intracortical, attempted typing, 5-gram LM, one participant [later]. Then add the matched-user line: Metzger 2022, ECoG, 29.41 characters/min, 1,152 words, brainstem-stroke anarthria.
  - Or state a narrower boundary explicitly ("non-invasive, people with LIS or ALS at home") and justify it, both in this line and in the Appendix.
  
  In either case, label 9.90 as selections per minute, not correct characters. Pay for the added length by replacing "Display and users differ, so the gap does not measure the fusion (inference)" (about 75 characters) with the metric and condition labels.

### 2. High: a read prior says predictive spellers were already used at home by people with ALS, which undercuts "one locked-in user among 15" and "a home cohort"
- Location: the Verdict, sentence 2 ("What it adds is a cohort ... against one locked-in user among 15 earlier language-assisted BCI spellers"); verdict.short ("new is a home cohort of six LIS users"); the M07 verdict line; the M13 table cell "Laboratory sessions in read priors"; the Appendix sentence "Locked-in users among the 15 ...: 1".
- Evidence: Ryan 2011, which the review read and names as its best prior, says in its Introduction: "While predictive spellers have been used in-home with ALS patients, a formal comparison between the use of a predictive P300-speller and a conventional P300 speller has never been conducted." Its reference list supports this with Vaughan et al. 2006, "The Wadsworth BCI Research and Development Program: at home with BCI" (IEEE TNSRE), and Sellers et al. 2010, "A brain-computer interface for long-term independent home use" (Amyotrophic Lateral Sclerosis). Both predate 2013-06-26 and are missing from the 29-study population. The count "1 of 15" relies on Speier 2016 naming no ALS users. That review covers only classifier-integrated language models, so it cannot rule out home word-prediction users.
- Fix: Add Vaughan 2006 and Sellers 2010 to the population (word prediction, ALS, home). Recount the LIS/ALS users as at least 2 studies. Rewrite the contribution as cohort size: "six LIS completers, against single-user reports before (Appendix)". Change the M13 field to "Home use by single ALS users in prior work". Keep the length unchanged by replacing, not adding.

### 3. Medium: the mastery-confound sentence applies the Table 2 footnote to a column it does not cover
- Location: M12, paragraph 3 ("AUC and error 'include only participants who successfully completed a given level' (Table 2), so the LIS fall from 1.8 to 0.4 correct characters per minute over levels 1 to 3 mixes predictability with who remained (6, 4, then 2)").
- Evidence: The footnote reads "AUC and total error rate include only participants who successfully completed a given level." It does not mention correct characters per minute. The LIS correct-characters ranges include 0.0 at level 2 (0.0-2.5) and at level 3 (0.0-0.9). A participant who completed a level copied at least two target words correctly, so a 0.0 rate means the column also averages people who attempted the level without completing it. The rate denominators are therefore unstated, not 6, 4 and 2. The 6, 4, 2 completer counts are correct, and the confound itself (order, word set, survivors) still stands.
- Fix: Use "Completers fell from 6 to 4 to 2 over levels 1 to 3 (Table 2), so the drop from 1.8 to 0.4 correct characters per minute mixes predictability with who remained; the rate's denominator is not stated." This is about the same length. Also add to the Questions section: "Over whom is correct characters per minute averaged in Table 2?"

### 4. Medium: the Table 3 versus Table 2 AUC "inconsistency" does not follow
- Location: Where the claims outrun the evidence, bullet 2.
- Evidence: The bullet's inference ("a mean of maxima is at least the mean of one value each") holds only if Table 2 weights each participant once. The Table 2 footnote says "All levels contain data from multiple sessions with the same participant." A session-weighted level-1 mean (.73) can exceed the participant mean of maxima (.71) when a high-AUC participant contributes several sessions. The ranges are also compatible (level-1 minimum .56 against a minimum maximum of .62).
- Fix: Delete the bullet, which frees about 200 characters. Or reword it as a question: "Are Table 2 AUCs weighted by session or by participant?"

### 5. Medium: a duplicate report is counted twice, and very recent priors are called "uncited"
- Location: Verdict ("9 of 29", "12 of those 15"), M07 Usual approach, M07 paragraph 3 ("7 further fused systems in Table 1 of [3] go uncited"), M12 Usual approach, table rows M07 and M12, the Appendix, extra.json and the audits.
- Evidence: Speier 2016 Table 1 has two Ulas rows with identical entries: "Ulas [51] P300 Speller N-gram Hidden Markov model 6 offline 55.3 (ITR)" and "Ulas [52] ... 6 offline 55.3 (ITR)". These are Ulas & Cetin at SIU 2013 and at ICASSP 2013, both with the same subjects and the same improvement. The rule says to "dedupe multiple reports of the same experiment". After merging, n-gram fusion is 8 of 28, language-assisted BCI spellers number 14, and 11 of 14 report a no-LM comparison (still 4 online). Separately, Kindermans 2013 (TBME, 2013-05) and Ulas (ICASSP, 2013-05) appeared about 7 months before the target went online, probably after it was submitted, so "go uncited" overstates the omission.
- Fix: Merge the two Ulas reports, or give evidence that they are distinct experiments. Propagate the new counts everywhere. In the M07 paragraph, change the sentence to "Speier et al. [5], first public two years earlier, goes uncited".

### 6. Medium: same-group earlier designs are missing, including the group's own earlier comparisons without the language model
- Location: the Appendix population, M07 Usual approach, M12 paragraph 3, and the rule that same-group priors are counted.
- Evidence: Orhan 2012 (read) says "An extensive off-line analysis of the proposed fusion approach was done in a previous study. An initial demonstration of RSVP keyboard was done in [ref]." Its reference list names Orhan et al. 2011, "Fusion with language models improves spelling accuracy for ERP-based brain computer interface spellers" (IEEE EMBC 2011), and Hild et al. 2011, "An ERP-based brain-computer interface for text entry using rapid serial visual presentation and language modeling" (ACL-HLT 2011 System Demonstrations). Neither is in the 29. Orhan et al. EMBC 2012 is in the population, as Speier 2016 ref. 49 with an offline EEG-only comparison, but the text does not name it as the group's own. As a result the review never says that the group had already measured fusion against EEG alone offline before the target (2011, and again in 2012), and then left that comparison out of the online LIS study. That fact strengthens the M12 position.
- Fix: Add both 2011 papers as same-group priors and update the counts (fusion +1 or +2, offline comparisons +1). In M12, replace the [concurrent] Orhan 2013 sentence with something like "The group had compared fusion with EEG alone offline in 2011 and 2012 (Appendix); the target does not." This is about the same length.

### 7. Medium: the borrowed population leaves out interface-level language assistance, so "most common prior design" is fragile
- Location: M07 Usual approach, the M07 verdict line ("the fusion is the most common prior design"), and the Appendix design counts.
- Evidence: Speier 2016 limits itself to models inside the classifier and leaves interface methods to the earlier review [39], Mora-Cortes 2014. Its text says: "Many of the methods covered in the previous review are similar to those already used in other AAC systems such as arranging the interface optimally [40, 41] or dynamically [8] based on letter frequency and choosing between groups rather than individual characters [42]." Ref. 42 is Höhne et al. 2011, "A novel 9-class auditory ERP paradigm driving a predictive text entry system" (Front Neurosci 5:99, PMC3163907). Ref. 40 is Volosyak et al. 2009, the Bremen SSVEP speller in real-world conditions. Both are prior and absent from the 29. Hex-o-Spell (Blankertz 2006, target ref. 20) is left "unclassified", although its later report (Williamson et al. 2009) places symbols by language-model probability; please check this. The M07 inclusion rule covers all use-time language assistance, which is wider than Speier's table, so adding these could bring word-level or interface assistance level with or above the 8-9 fusion studies.
- Fix: Add these priors, or narrow the M07 inclusion rule explicitly to models inside the letter decision. Change "the fusion is the most common prior design" to "fusion was published at least 8 times before (Appendix)". This is shorter.

### 8. Medium: an absence claim about three online studies nobody read
- Location: Verdict ("4 online, one of them counterbalanced [4]").
- Evidence: The text reads as if only Ryan 2011 counterbalanced. Volosyak 2011, Kaufmann 2012 and Park 2012 are known here only from the Table 1 row ("online"). Their order designs were not checked.
- Fix: Use "4 online, including a counterbalanced test [4]". This is shorter.

### 9. Medium: "LIS" and "ALS" are used inconsistently across the target, the priors and the state of the art
- Location: Verdict ("one locked-in user"), M07 State of the art ("five ALS patients at home, none fully locked in"), the Appendix ("Locked-in users among ..."), the audit field `lis_or_als_users`, and the M13 note.
- Evidence: The target defines LIS functionally. In the Introduction, "Incomplete LIS can be defined functionally as a condition where individuals cannot consistently rely on oral motor speech or upper extremity function", which includes cerebral palsy, muscular dystrophy, MS and other causes. Its nine enrolled participants were ALS (4), brainstem stroke (2), cerebral palsy (1), brainstem AVM (1) and Duchenne muscular dystrophy (1), with 6 incomplete, 2 classical and 1 total. Speier 2017's subject A is "on ventilator with only gaze control" (ALS-FRS 2, eye tracker), which is classical LIS by the target's own definition, although that paper's authors write "none of them were fully 'locked-in'". So the contrast between "six with LIS" and "none fully locked in" compares two different definitions. The audit merges LIS and ALS, while the text says "locked-in".
- Fix: State the target's functional definition once, for example in the M07 paragraph: "LIS as the target defines it, by function". Count "LIS or ALS users" in both places. Drop "none fully locked in" from the state-of-the-art line, which also saves characters.

### 10. Medium: the basis of the M12 "behind" verdict is not said plainly, and the tier label "confirmed" overstates it
- Location: M12 Usual approach, the M12 verdict sentence, the table cell "(confirmed 12)", and slots M07/M12 `matched_tier`.
- Evidence: Of the 12 studies with a no-LM comparison, two were read: Ryan 2011 (online) and Speier 2012 (offline). The other 10 come from the improvement column of the later review's table and have no folder in the collection. The rule asks for at least 3 earlier comparable ledger papers, with the best one read, and asks the review to "say explicitly how the rule is met". Using "confirmed" for 9 (M07) and 12 (M12), when 7 and 10 of them were not read, overstates the tier. The direction of the verdict is safe, since two read priors plus the target's own Discussion admission support it.
- Fix: Use "12 of 15 (2 read; 10 from Table 1 of [3], where a value means a comparison without a language model)". Write the tier as "Table 1 of [3]" rather than "confirmed". In the verdict sentence, name both read priors: Ryan (online) and Speier 2012 (offline).

### 11. Low: the Abstract quote drops its qualifier
- Location: M07 paragraph 3 ("The Abstract says no BCI for LIS had 'incorporated a statistical language model during text generation'").
- Evidence: The Abstract reads "Some non-invasive brain computer interface (BCI) systems are currently available for LIS but none have incorporated a statistical language model during text generation." "Currently available for LIS" refers to deployed systems. Rebutting it with offline prototypes tested on healthy users (Speier 2012) misreads it. The Introduction's "The current systems do not integrate a language model with signal detection" and the Discussion's "For the first time" are the right targets.
- Fix: Aim the rebuttal at the Introduction and the Discussion, and quote the Abstract in full or drop it. The net change in length is zero.

### 12. Low: the model citation is credited to the wrong reference
- Location: M07 Usual approach ("The target reuses that model and fusion (ref. 26)").
- Evidence: The target cites the character language model to "following described methods [30]" (Roark 2013) and the fusion and stopping rule to [26].
- Fix: Use "(refs 26, 30)".

### 13. Low: verdict.short is ambiguous
- Location: verdict.json `short`, the row `en.summary` and `expert_take_short`.
- Evidence: "the fusion is the group's 2012 RSVP Keyboard design, used by 9 of 29 earlier spellers" reads as if 9 spellers used the RSVP Keyboard.
- Fix: "M07 standard: fusion appeared in the group's 2012 RSVP Keyboard and 8+ earlier spellers; M12 behind: no condition without the language model; new is the size of the LIS cohort." Use counts that match findings 5-7.

### 14. Low: slots.json denominators and two field cells
- Location: slots.json M07, M12, M04 and M13.
- Evidence:
  - M07 and M12 have `n` 7388 (all studies scanned) beside `matched` 9 "of 29" and 12 "of 15". The rule says counts are design counts with their denominator at the target's time.
  - The M04 field "RSVP Keyboard (2012 prototype)" is a single prior, not the field's usual approach. Most priors in the population are P300 matrix spellers.
  - The M13 field "Laboratory sessions in read priors" is contradicted by Ryan 2011 (finding 2).
- Fix: Set `n` to 29 and 15, or whatever the corrected counts are. M04 field: "P300 matrix; RSVP in the group's prototype". M13 field: as in finding 2.

### 15. Low: internal inconsistencies in the JSON
- Location: `usual_approach_<slug>.note` (audit and extra.json), and `state_of_the_art` metric strings.
- Evidence:
  - The note says "Among the 16 language-assisted BCI spellers", while every other place says 15.
  - The online state-of-the-art metric says "five patients (ALS or brainstem lesion, none fully locked in)". The five online users were all ALS. Subject C, with brainstem necrosis, did not take part online (Speier 2017 Table 3: "Subject C did not participate in the online trial").
  - The M12 state of the art (offline, six subjects) includes subject C with a channel-limited classifier (Speier 2017, Results).
- Fix: Correct the note to the right count and the online metric to "five ALS patients". In the M12 metric, add "subject C with selected channels".

### 16. Low: process wording in the Appendix and the JSON values
- Location: the Appendix paragraph (each "without text", "11 with text, 18 without", "No language-assisted BCI speller in the collection has text and a date before 2013-06-26 (term search above)", "693 folders", "104 further folders"); extra.json, `<slug>.json` and audit `design_counts` ("(title)", "(term count)", "unclassified (without text)").
- Evidence: These describe what our collection held and how studies were sorted, not facts about the field. The rule says "no ... notes on what was read". They are not banned words, but they are coverage notes.
- Fix: Turn them into data, for example "unclassified 5 (Farwell 1988, Krusienski 2008, Blankertz 2006, Treder 2010, Brunner 2010)", and move coverage remarks to `verification_status`. The Appendix does not count toward the body limit.

### 17. Low: a corpus is included in the population although corpora are excluded elsewhere
- Location: the M07 population of 29, and the Appendix "excluded 33 (... corpora and tracking 7 ...)".
- Evidence: "The LIUM-AVS database: a corpus to test lip segmentation and speechreading systems" (isca-daubias03_eurospeech) is counted as an included spelling study, while 7 corpora are excluded. The rule says systems only. Six of the 29 are 1994-2003 audio-visual letter recognizers with no language assistance, which pads the denominator of "9 of 29".
- Fix: Exclude the corpus, giving 28 or the corrected total. Consider reporting fusion as a share of the language-assisted BCI spellers, for example 8 of 14, alongside the all-signal count.

### 18. Low: wrong section label, and a possible stronger M12 state-of-the-art candidate
- Location: Where the claims outrun the evidence, bullet 4 ("The Conclusions single out incomplete LIS"); M12 `**State of the art:**`.
- Evidence: The paper has no Conclusions section. The sentence is in the Abstract's Conclusions ("Individuals who have incomplete LIS may benefit ...") and in the last Discussion paragraph. For M12, Speier 2016 Table 1 lists Mainsah et al. 2015 (J Neural Eng 12:016013, "an ALS study"): n-gram, naive Bayes, 10 online, 254.6% ITR improvement. That would be an online comparison in 10 ALS users, which is a stronger evaluation design than Speier 2017's offline analysis of six, if its baseline is a condition without the language model.
- Fix: Change the label to "The Abstract's Conclusions". Read Mainsah 2015's comparison. If it isolates the language model, use it as the M12 state of the art with its conditions (online, 10 ALS, ITR). If it does not, keep Speier 2017.

## Top findings for triage

1. Finding 1. The M07 state of the art contradicts the published table's 110 characters/min (2026, intracortical, 5-gram LM) under the same declared setting, and it compares selections per minute with correct characters per minute.
2. Finding 2. Ryan 2011, a read prior, states that predictive spellers were used at home by ALS patients (Vaughan 2006, Sellers 2010). This weakens "one locked-in user among 15", the "home cohort" contribution and the M13 cell.
3. Finding 3. The Table 2 footnote covers AUC and error only, and correct characters per minute reaches 0.0 among "completers", so the 6, 4, 2 survivorship sentence needs rewording.
4. Findings 5 to 7. The counts are off: the Ulas reports are counted twice, same-group priors from 2011 are missing (the group had already compared fusion with EEG alone offline), and interface-level priors were left out by the borrowed table's scope.
5. Finding 9. LIS is defined by function in the target, ALS is used in the priors, and "not fully locked in" is used in the state of the art. One definition is needed across all three.
