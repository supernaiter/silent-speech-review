# Evaluator: a language model separate from the writer

Review evaluated: "Evaluation of a Silent Speech Interface Based on Magnetic Sensing" (Hofe, Ell, Fagan, Gilbert, Green, Moore, Rybchenko; Interspeech 2010, pp. 246-249). Evaluation date: 2026-12-06.

Checked and found correct: the target DOI is 10.21437/Interspeech.2010-102. The paper's first page prints it, and it resolves to the hofe10 entry of the ISCA archive. The alternative 10.21437/Interspeech.2010-98 resolves to a different Interspeech 2010 paper (Pellegrini et al.). The other nine reference DOIs resolve to the cited works. Volume, issue and pages for Fagan 2008 (30(4), 419-425), Gilbert 2010 (32(10), 1189-1197) and Kaushal 2026 (11(5), e70559) are correct. These target numbers match Table 3 and §4: 98.7%, 96.8% and 88.5%; 131, 37 and 15 errors; 1,138 items. 1/57 = 1.8% and 116/131 = 89% are correct. These numbers match their sources: Hofe 2013 (90.97 / 82.72 / 84.91% WordRec, 71 words, 3 speakers, b/p 15.8%), Gonzalez 2017 (43.95% vs 32.68% PER, 6 speakers), Dash 2025 (85.95%, SD 6.56%, 12 commands, 9 participants, shielded room) and Kaushal 2026 (20.2% listener WER, 19 held-out phrases). The reused M06 and M12 topic tables are append-only: every published key, candidate and read entry is unchanged, and two dated keys were added to each. The gate reports body 6,947 characters, 0 FAIL, 1 WARN (read budget, caused by the reused tables). No CJK characters were found.

Severity counts: major 5, moderate 6, minor 10 (21 findings).

## Major

### 1. The M05/M06 prior set leaves out the group's own prior PMA recognizer, which the review names elsewhere
- Location: Verdict sentence 2; M05 Usual approach; M06 Usual approach; Appendix (M05 and M06 entries; Same-group designs); 13-components table, M05 and M06 rows.
- Evidence: The Appendix lists "[2] prior (PMA recognizer, the target's reference 4)". Yet M05 states "Before 2010-03 all 3 prior recognizers in the setting tracked EMA coils", and the Appendix gives "magnets and magnetometers 0 of 3". Fagan et al. was first public in 2007-06 (online 2007-06-27). It is a recognizer from measured magnet sensing, so the review's own inclusion rule takes it in. The target also traces the design to an earlier same-group source: §2 reads "The idea behind the REdRESS silent speech interface [3] is a variation of common articulography", and [3] is the 2005 patent application by Fagan, Chapman, Ell and Gilbert. The published M06 table for the Kim et al. 2017 review already records Fagan 2008 under "cited_by_target_not_counted".
- Fix: Count Fagan 2008 in the prior population as a labelled prior design, cited as the target's reference 4. The counts become 4 prior: EMA coil positions 3, PMA 1. For M06 features, give Fagan 2008 as "unresolved 1" unless the paper is read. Rewrite "all 3 prior recognizers ... tracked EMA coils" and "absent from the 3 prior articulography recognizers" to fit. In M05, cite §2 and reference [3] together with [2] for the origin of the design.

### 2. Include decisions contradict the published M06 table under the same setting
- Location: Appendix, M05 and M06 entries; M06 Usual approach ("1 uses positions alone [6]"); [later] count "12 unique studies (10 EMA, 2 PMA)".
- Evidence: The published M06 flesh-point population records Frankel et al. 2000 as "excluded: articulation recovered from audio". This review counts it as one of only three priors. The same published population excludes Demange 2011 and Molina 2011 as acoustic-input systems; this review includes both as [later] EMA recognizers. The existing M06 topic table counts the intra-oral PMA recognizer of Cheah et al. 2016 (doi:10.5220/0005824501080116; HMM, isolated words) as a member. It is missing from this review's candidates, and its extended 2017 version is excluded here as having no text recognizer. Including Frankel 2000 is defensible on the text itself: "Both original and recovered data have been modelled." But the two tables now disagree on the same paper.
- Fix: Use one decision per paper across both tables. Keep Frankel 2000 with a one-line reason (it also models measured EMA traces) and record that the published exclusion is superseded, or drop it and recount (prior 2 EMA plus Fagan 2008). Recount [later] PMA as at least 3 by adding the intra-oral PMA recognizer. State the Demange and Molina decisions explicitly.

### 3. The absence claim on velocity-only features lacks the required field-wide text search and rests on three studies
- Location: Verdict ("velocity-only features, absent from the 3 prior articulography recognizers (Appendix)"); M06 ("none uses derivatives alone"; "new against the Appendix population").
- Evidence: Neither the M05 nor the M06 topic has a text-search pattern, and the recall sample is empty. Two of the three priors come from one MOCHA recording set. Fagan 2008's feature design is not resolved (finding 1). Before 2010-03, non-acoustic recognizers on other signals (EMG, ultrasound) also used delta features, and these were not checked for delta-only designs. Further prior EMA recognizers are plausible candidates not listed in the Appendix: Frankel and King 2001 (Eurospeech, linear dynamic models on measured MOCHA EMA), and Zlokarnik 1995 (EMA coil positions with first derivatives, isolated words), which appears in the M05 tally note but not in the Appendix.
- Fix: Run the field-wide text search for derivative-only or delta-only features over all non-acoustic recognizers up to 2010-03, and report the count with its tier. Name the extra candidates in the Appendix, labelled as known through the citing paper. Otherwise remove the absence and "new" wording and state only the 3 of 3 (or 4) design count.

### 4. "Best later result" for PMA isolated words is contradicted by an earlier report
- Location: M06 State of the art ("For PMA isolated words the best later result (2013) is 90.97% word accuracy"); M06 table SoA cell; Verdict sentence 4.
- Evidence: Gonzalez et al., Interspeech 2014 (isca-gonzalez14_interspeech, §1), reports for the group's Speech Communication paper (Hofe et al. 2013, the journal extension of the target): "isolated word recognition using PMA data on a vocabulary consisting of 57 words ... (98.80 % vs. 99.70 %, respectively)", and for connected digits "the word accuracy results for PMA and audio were 95.90 % and 96.30 %, respectively". That is a later result on the target's own 57-word task, and it is higher than 90.97%. The 90.97% comes from a different 71-word rhyme vocabulary with a vocabulary grammar (WordRec).
- Fix: Give the later same-task result (98.80%, 57 words, one speaker, PMA), labelled as known through Gonzalez 2014's citation and [later]. Keep Hofe 2013 Interspeech as the multi-speaker result, naming its WordRec condition. Drop "best".

### 5. M12 misdates a prior study as concurrent, so the count is wrong
- Location: M12 Usual approach ("0 of 5 prior"); Appendix M12 entry ("5 prior unique studies ... [concurrent] 2"); M12 table row (n 5, confirmed 4).
- Evidence: Hueber et al., "Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips" (Speech Communication, doi:10.1016/j.specom.2009.11.004) is first public 2009-11. The published review of that paper uses 2009-11 as its date, and the record was created on 2009-11-28. The cutoff here is 2010-03, so it is prior, not concurrent. The paper names laryngectomy as the use and tested no laryngectomy participant.
- Fix: Recount as 0 of 6 prior (none 5, unresolved 1), with 1 [concurrent] (Florescu et al. 2010). Update the table row (n 6, matched 5) and the appended M12 dated key.

## Moderate

### 6. The M06 usual-approach count is dated at 2009-11, not at this review's cutoff
- Location: M06 Usual approach ("10 of 12 prior, pattern match, Appendix"); Appendix M06 entry.
- Evidence: The appended M06 key labels the count "10 of 12 prior non-acoustic recognizers at 2009-11 (topic-table source)". That is the earlier ultrasound review's cutoff. Between 2009-11 and 2010-03, at least Hueber et al. 2010 (first public 2009-11, HMM) and Schultz and Wand 2010 (doi:10.1016/j.specom.2009.12.002, record created 2009-12-12, HMM) became prior.
- Fix: Redate the tally at 2010-03, which gives roughly 12 of 14 HMM, recounted from the table, and state the date in the Appendix.

### 7. The M05 state of the art lies outside the review's own setting
- Location: M05 State of the art; 13-components table, M05 SoA cell ("85.95%, 12 silent commands, 9 users, 2025").
- Evidence: The setting is "measured articulator point tracking (EMA coils, or magnets sensed by magnetometers as in PMA)". Dash et al. 2025 senses the magnetic field of muscle activity ("electrical neuromotor activity (magnetomyography"), uses no articulator markers, records with optically pumped magnetometers in a shielded room, and is not among the M05 candidates. The text does concede "Neither is like-for-like".
- Fix: Take the M05 state of the art from the topic population: the 98.80% PMA 57-word result (finding 4), or the best measured-EMA recognizer (for example Kim et al. 2017, speaker-independent EMA, already reviewed), with its conditions. If Dash 2025 is kept, mark it as a cross-signal aside rather than the slot's state of the art.

### 8. The authors' own caveats and stated future work are not credited
- Location: M12 paragraph; Verdict ("with no spread reported"); What the field needs next, items 1, 2 and 4.
- Evidence:
  - The authors raise the endpointing confound themselves (§6.1): "One factor that might have influenced the current system's performance is the definition of start and end points of utterances in the audio domain."
  - They give a reason for pooling (§4.3): "In order to cancel out drifts in the data over the four sessions, for example due to fatigue of the test speaker".
  - They give a reason for same-day sessions (§4.1): "This allowed the magnetic pellets to stay in place throughout the four sessions, avoiding data inconsistencies arising from imprecision in pellet replacement."
  - They state a single-speaker design (§3.1): "an evaluation of inter-speaker performance was not carried out", with future patient trials.
  - They report a significance test (§5): "(McNemar's test [11]: p<0.005)".
  - Next items 1 (silent use, §6.1), 2 (more speakers and patients, §3.1) and 4 (reference sensors, §6.3) repeat the authors' own plans.
- Fix: Credit each with its section before the criticism. Say that the McNemar test covers one partition, so it does not replace repetition over partitions. Present the next items as what the review adds beyond §3.1, §6.1 and §6.3 (for example, sessions held out after the magnets are re-attached), not as new proposals.

### 9. The voicing bullet compares a different metric and inverts the 2013 authors' reading
- Location: Where the claims outrun the evidence, bullet 3 ("b/p confusions stayed at 15.8% over three speakers in 2013 [3]").
- Evidence: The 15.8% is a segment-level relative confusion rate in the SegRec condition that disregards other errors ("(20+15)/(20+15+64+122)=15.8%"). It is not a word-level confusion count comparable to Table 4. Its authors read it as evidence for discrimination: "This is significantly below chance level (p<0.01) for all the phones observed." Better counter-evidence is in the wiki: Gonzalez et al. 2014 conclude that voicing is "less accurately modelled by PMA" and that "PMA provides little information regarding the voicing".
- Fix: Drop "stayed at". Cite Gonzalez 2014 [later] for the voicing limitation, and give Hofe 2013 only with its metric and the authors' reading.

### 10. Gonzalez 2017 is described as "the same sensor"
- Location: Verdict sentence 5; also echoed in claims bullet 2.
- Evidence: Gonzalez 2017 used "Six cylindrical neodymium-iron-boron magnets" and "3 tri-axial magnetoresistive sensors sampled at 100 Hz". The target used seven magnets and six dual-axis sensors at 500 Hz. The 43.95% PER comes from frame-wise RNN phone classification with no language model, a weak proxy for large-vocabulary recognition.
- Fix: Write "the same sensing principle", and name the task as frame-wise phone classification without a language model.

### 11. verification_status and the claim table contain process wording, and one open item is stale
- Location: verification_status in the review JSON and the extra fields ("quotes", "dois", "open_items"); claim table row 11.
- Evidence: several values describe how the checks were run (automatic quote checks, DOI resolution, the source of bibliographic data), and one says the Kaushal et al. 2026 value came from the M12 topic table. Claim table row 11 gives a bibliographic source for "Med. Eng. Phys. 32:1189-97, online 2010-09-21" instead of a notes entry. The Kaushal item is also out of date: the 20.2% figure and the 19 held-out phrases are quoted from the paper itself (Abstract; Methods).
- Fix: Rewrite as plain facts. For example: "all 10 reference DOIs resolve; the target DOI is printed on the paper's first page"; "Fagan 2008 and Gilbert 2010: bibliographic data verified, papers not consulted; Fagan 2008 participant status not stated". Delete the Kaushal open item. Give row 11 a notes entry for Gilbert 2010 (journal, volume, pages, first public 2010-09).

## Minor

### 12. Topic-table source wording in the Appendix and the appended entries
- Location: Appendix ("rule borrowed from the topic table"; "Known-item recall 0.5 (topic-table source)"; "Known-item recall 1.0 (topic-table source)"); appended M06 key ("at 2009-11 (topic-table source)"); appended M12 key ("confirmed in the topic table").
- Evidence: This is close to the banned process phrase about values taken from an existing topic table.
- Fix: State the inclusion rule itself and the tier ("confirmed"), with no reference to where the value was taken from.

### 13. Fagan 2008 chronology
- Location: M05 ("a design its authors had published in 2008").
- Evidence: First public online 2007-06-27; the 2008 date is the issue year.
- Fix: Give 2007-06 as first public in the Appendix; "2008" can stay as the citation year.

### 14. "rounds"
- Location: Where the claims outrun the evidence, bullet 1.
- Evidence: §7 gives 98%, while Table 3 gives 98.7%, which rounds to 99%. §7 truncates.
- Fix: Write "states as 98%" or "truncates".

### 15. "Position features"
- Location: Verdict sentence 2.
- Evidence: The review's own M05 says the paper "drops position recovery". The Sensor condition is raw field values, which §6.2 calls "a representation of articulatory positions".
- Fix: Write "raw field values (the authors' position representation, §6.2)".

### 16. Frankel 2000 recognizer label
- Location: Appendix M06 ("neural network with linear dynamic models 1 of 3").
- Evidence: The neural network maps acoustics to articulation. On measured EMA, the classifier is the linear dynamic model.
- Fix: Write "linear dynamic models 1 of 3".

### 17. Hofe 2013 conditions, and evidence the review could use
- Location: M05 and M06 State of the art; Verdict sentence 4.
- Evidence: 82.72-90.97% is WordRec, with a grammar that forbids out-of-vocabulary segment combinations; SegRec gives 74.89-86.76%. The same paper used positions plus first derivatives, not velocity-only features ("The first time derivatives were computed for all 15 magnetic field components and added to the original time series data"). The group did not keep the velocity-only design, which bears on M06.
- Fix: Name WordRec. Optionally add the later feature choice in one clause to M06.

### 18. Trace of the folds claim
- Location: M12 Usual approach ("one or two speakers with within-corpus folds [7], [5]").
- Evidence: The notes support folds only for Uraga 2006. Wrench and Richmond 2000 use a jackknife over sentence groups (§3), but no notes entry records it.
- Fix: Add a notes entry for the Wrench jackknife, or cite only [7] for folds.

### 19. Tier labels
- Location: 13-components table, M05 and M06 rows ("pattern match 3", "pattern match 2") compared with the M12 row ("confirmed 4").
- Evidence: Each of the M05/M06 priors has a recorded include decision and was read in full.
- Fix: Use one tier wording for read-and-decided counts across slots, or state in the Appendix why M05/M06 stay at pattern match.

### 20. The head-motion inference leaves out the competing explanation
- Location: M06 paragraph ("consistent with drift rather than kinematics (inference)").
- Evidence: Sensor to SensorD (88.5% to 96.8%) shows that velocity adds information beyond offset removal. SensorD to SensorDex (96.8% to 98.7%) also halves the feature dimension (24 to 12) for single-Gaussian, eight-state word models trained on about 15 tokens per word (§4.3, Table 2). The head-motion explanation is fair as an inference, since the authors concede head movement (§3.3) and list reference sensors (§6.3). But it is not the only candidate.
- Fix: Name both explanations. Point to next item 3 as the test.

### 21. The 2005 patent application is missing from the same-group designs
- Location: Appendix, Same-group designs.
- Evidence: The target's reference [3] (Fagan, Chapman, Ell, Gilbert, "Generation of data from speech or voiceless mouthed speech", patent application P40152GB, 2005) is cited in §2 as the source of the idea.
- Fix: List it as a prior same-group design, cited as the target's reference 3 and labelled.

## Top findings
1. Fagan 2008, the group's own prior PMA recognizer, is named as prior but left out of the M05/M06 counts, which makes "all 3 prior ... EMA" and "absent from the 3 prior" wrong (finding 1).
2. The include decisions conflict with the published M06 table (Frankel 2000, Demange and Molina 2011, intra-oral PMA 2016) (finding 2).
3. The velocity-only absence claim lacks the field-wide text search and rests on three MOCHA-era papers (finding 3).
4. The "best later" PMA result of 90.97% is contradicted by the 98.80% same-task result reported in Gonzalez 2014 §1 (finding 4).
5. Hueber 2010 is prior at 2010-03, not concurrent, so M12 is 0 of 6, and the M06 count of 10 of 12 is dated at 2009-11 (findings 5 and 6).
