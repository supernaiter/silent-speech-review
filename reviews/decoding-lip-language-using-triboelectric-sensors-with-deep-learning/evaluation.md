# Evaluation: Decoding lip language using triboelectric sensors with deep learning

Evaluator: a language model separate from the writer

Date: 2026-12-06. Target: Lu, Tian, Cheng, Zhu, Liu, Wei, Ji, Wang, Nature Communications 13:1401 (2022-03-17), doi:10.1038/s41467-022-29083-0, with its Supplementary Information.

Summary: 13 findings (high 1, medium 3, low 9). The numbers the review states check out against their sources. That covers the M05 state of the art (95.83% and 91.13%), Kim 2022 (49.87% with 2 channels against 87.53% with 8), the M06 counts (11 / 10 / 10 / 4 / 0), Freitas 2014 DTW, 94.50% against 91.75%, 85.23% against 31.46% with the sweeps on the prototype model only (Supplementary Fig. 9d-f), Jeon 2026 (82.85% and 90.17%), the M12 protocol (2,000 shuffled samples, first 1,600 for training, groups of 15), 14 of 17, 8 and 2, Raugas 2010 (80.77% to 38.85%) and Hong 2026 (85.8%, 26 words, 6 participants, subject-independent folds). The M04 findings also check out: one phrase in Fig. 3c, 150 against 100 repetitions, standardization described before the split, and no error rate for identity verification. Every quote in the notes appears in its source, and all 10 reference DOIs match their titles, authors and years. The three reused topic tables are append-only against the current published main branch. Earlier entries and published keys are unchanged, and only new read entries and per-review keys were added. The weak point is the prior population. "0 of 17 mechanical" holds inside the 17, but the 17 omit a skin-mounted accelerometer word classifier from 2016 and at least one sEMG word classifier from 2016.

---

## 1. Prior skin-mounted accelerometer word classifier missing; "only mechanical-sensor word classifier ... is [concurrent]" does not hold

- **Severity:** high
- **Location:** M05 "Usual approach" paragraph; Appendix setting and the M05 entry ("accelerometer 0"; the mechanical-term check); `verdict.position` sentence 2 depends on it.
- **Evidence:** The setting explicitly includes accelerometers, voiced or silent. Liu, Norton, Qazi, Zou et al., "Epidermal mechano-acoustic sensing electronics for cardiovascular diagnostics and human-machine interfaces", *Science Advances* 2(11):e1601185, 2016, doi:10.1126/sciadv.1601185, places a skin-mounted mechano-acoustic sensor on the throat and classifies four spoken commands. It states: "Implementation begins with a training phase based on four commands"; "Classification occurs in real time using linear discriminant analysis (LDA)."; "In this example, the recognition accuracy is 90%." (Fig. 5D–E; Materials and Methods). This is a closed-set word classifier from a wearable mechanical sensor on the neck, first public in 2016, well before 2021-09. The M05 sentence "the only mechanical-sensor word classifier near that date, one graphene strain gauge on the throat [2], is [concurrent]" is therefore false for the field. "Accelerometer 0" is true only for the 17 studies the review counts. The narrower claim survives: no prior strain, piezoelectric or triboelectric word classifier was found.
- **Fix:** Add Liu 2016 as a prior and label it as a study not in the 17-study population. Restate the M05 usual-approach sentence as "no prior word classifier used a strain, piezoelectric or triboelectric skin sensor; one used a throat accelerometer (Liu 2016, 4 commands, 90%)". Update the Appendix M05 tally (accelerometer 1, or 1 added to the counted population) and the extra JSON M05 topic. Keep "new in the setting" only for the triboelectric/strain principle.

## 2. Dated prior population is incomplete (at least one sEMG closed-set word classifier missing)

- **Severity:** medium
- **Location:** Appendix setting paragraph ("17 prior unique studies (16 first public before 2021-02, plus one from 2021-08)"); every count in M05, M06 and M12 (17, 14, 11, 10, 10, 4, 8, 2); the extra JSON `setting` field and topic tallies.
- **Evidence:** Dobrucki, Pruchnicki, Plaskota, Staroniewicz, Brachmański, Walczyński, "Silent Speech Recognition by Surface Electromyography" (2016), doi:10.5772/60467, records surface EMG from the neck during silent articulation. It classifies vowels and "eight isolated words" (stop, start, dalej, ...), reaching 97.40% for words with a Bayes network (Table 3). It meets the setting's inclusion rule and is first public before 2021-09, but it is not among the 17. The Appendix's own description shows how the population was built: 16 members end at 2021-02 and one study was added for 2021-02 to 2021-09. The population was therefore extended from an existing cut instead of being rebuilt over all studies before 2021-09. "All surface EMG" still holds (n would be 18), but the denominators and the M06/M12 splits change.
- **Fix:** Rebuild the dated population over every study first public before 2021-09 under the stated rule. Add Dobrucki 2016 and anything else the rebuild finds, then recount M05 (sensing principle), M06 (decision rule) and M12 (speakers and split). Describe the population only by its rule and dates, without the 2021-02 boundary.

## 3. M12 verdict inconsistent with the published review of a population member, and the table cell reports a different design from the one the topic compares

- **Severity:** medium
- **Location:** M12 section closing verdict ("Verdict: not reported."); M12 row of the 13-components table ("2+ speakers; prior n = 17 (pattern match 14)"); Verdict sentence 4.
- **Evidence:** The published review of Wang et al. 2021 (all-weather tattoo-like electronics) is one of the 17 priors here. That review judged M12 `behind` against the same yardstick (14 of 16 prior sEMG classifiers test two or more speakers) because no participant count was given. This review reaches `not_reported` for the same deficit, even though it states that the classifier data come from "one described participant" (Supplementary note 8: "The participant speaks “apple” 150 times"). By the behind rule, 14 of 17 prior studies meet a condition the target does not, and a deciding prior is read and named (Raugas 2010), so either verdict needs an explicit reason. Also, the topic's design compared is "how test samples are separated from training samples", but the table cell gives the speaker count. On the split itself, the within-recording shuffle is the field's most common resolved design (8 of 17, 7 unresolved). The text itself notes the same 80/20 protocol in Tang 2024, so the split is standard and the defect is the speaker count.
- **Fix:** Either apply `behind` (one described speaker against 14 of 17 testing two or more, Raugas 2010 as the read prior, with the yardstick named) to match the published review, or state in one sentence why `not_reported` is chosen here. In the table, give the split design (within-recording random split, 8 of 17) and put the speaker count in the note. In the Verdict, say the shuffled split matches field practice, and then why that practice hides session effects (Raugas 2010).

## 4. Process wording in published JSON fields and appended topic-table entries

- **Severity:** medium
- **Location:** extra JSON and review JSON `verification_status.open_items[1]` (the item on speaker and split classes for 16 of 17 studies); the appended per-review tally in the M12 topic table (its `source` field); the `setting` field of all three appended tallies, which describes the population as another topic's published population with a 2021-02 cut; the M05 appended tally `mechanical_check`, whose opening words name the kind of text searched instead of the sensor terms; plan JSON `inclusion_rule` fields that open by pointing to the earlier rule and its `reuse` repository paths.
- **Evidence:** These fields are published with the review or the topic tables. They describe where the counts came from instead of what the population is, which the format rules forbid. The phrase the caller flagged about "singular wording" does not occur anywhere. The phrase about where 16 of the 17 classifications come from does occur, in `open_items[1]`.
- **Fix:** Replace `open_items[1]` with a substantive open item, for example "speaker and split classes for the 17 prior studies rest on their methods sections; 7 splits remain unresolved", or drop it once finding 2 is fixed. Rewrite each appended `setting` and `source` field as the inclusion rule plus dates, and the M05 check as "a pattern for mechanical sensor terms over all studies first public up to 2021". Strip provenance wording and paths from the plan's inclusion rules.

## 5. M06 usual approach rests on name-mention counts dominated by 2001–2010 studies

- **Severity:** low
- **Location:** M06 "Usual approach"; M06 table row ("HMM named; prior n = 17 (pattern match 11)").
- **Evidence:** The 11 count studies whose text names an HMM anywhere. Raugas 2010 uses an SVM; the 2017 close-talk sEMG study uses neural networks; Wang 2021 uses LDA. All six priors from 2017–2021 decide with neural-network output layers, LDA, SVM or kNN, not HMMs. The text labels the counts as upper bounds, but the table presents "HMM" as the usual approach at 2021-09. The brief asks for design counts in the table, or `matched` null for mention counts.
- **Fix:** Set M06 `matched` to null, or count the decision rule each study actually uses. Name the usual approach at 2021-09 as a softmax neural network or a discriminative classifier (LDA/SVM), which is also the target's own baseline.

## 6. verification_status quote summary is inaccurate

- **Severity:** low
- **Location:** extra JSON and review JSON `verification_status.quotes`.
- **Evidence:** It says 9 entries carry no quote, 8 of them items the paper does not state. In the notes, the eight "not stated" entries each carry a context quote. Only two entries are empty: the standardization summary (Supplementary notes 6 and 9) and the data-availability item. The field also narrates a checking step instead of stating an outcome.
- **Fix:** State the outcome only, for example "all 91 quoted entries match their sources; 2 entries (standardization; data availability) are summaries without a quote".

## 7. Cross-study softmax comparison at 20% of training data needs both starting points

- **Severity:** low
- **Location:** M06 paragraph, sentence beginning "The 85.23% against 31.46%".
- **Evidence:** Lin 2026 reports 83.06% (CNN-LSTM) and 60.00% (CNN) at 20% of training data. That is on 30 words with about 120 recordings per class and overlapping-window augmentation of the training set (its Sec. 3.3, Fig. 4c and 4e). The target has 20 words and 80 training samples per class. The sentence is marked (inference), but the rule on comparing degradations asks for each side's vocabulary and sample count.
- **Fix:** Add "(30 words, about 24 training recordings per class before windowing, against 20 words and 16 here)" or similar, or move the comparison to the confound list as a plausibility check.

## 8. Raugas 2010 comparison: conditions and relative change missing; the parallel to the target's split goes unused

- **Severity:** low
- **Location:** M12 paragraph, "On 65 sEMG words a held-out session cut accuracy from 80.77% to 38.85% [10]".
- **Evidence:** Raugas used nine speakers, MFCC features, mouthed words ("Our investigation was limited to data in the mouthed condition."). Its 80.77% session-dependent test held out repetition 2 of each word within the same sessions, which is the same kind of within-recording split as the target's. The drop is about 52% relative (inference). The writing rules ask for both absolute and relative change and for the conditions on both sides.
- **Fix:** Add "(nine speakers, mouthed, MFCC features; about 52% relative, inference)". Say that the 80.77% figure itself comes from a within-session repetition split like the target's.

## 9. Jeon 2026 state of the art: the test is on new user-defined words

- **Severity:** low
- **Location:** M06 "State of the art"; M06 table cell.
- **Evidence:** The source says "The best performance was achieved by pre-training on data from all participants followed by participant-specific metric learning." The 82.85% and 90.17% are 20-way results on user-defined words the network did not train on, per participant. "Pretrained on 20 participants classifies 20 silently articulated EMG words" omits both conditions, and these are what make the result relevant to prototype heads.
- **Fix:** "a prototypical network, pretrained on other participants' system vocabulary, classifies 20 new user-defined silently articulated EMG words per participant at 82.85% from one example and 90.17% from three".

## 10. "Tuned on test curves" is stronger than the source

- **Severity:** low
- **Location:** 13-components table M03 note; `en.limitations` in the row JSON ("hyperparameters tuned on test accuracy for the prototype model only").
- **Evidence:** The paper reports that "The impact of hyperparameters, including the number of layers and neurons in each layer, on the test accuracy" is shown in Supplementary Fig. 9d–f. It never states that the final configuration was picked from those curves. The body of the review words this correctly ("read test accuracy"); the note and row field do not.
- **Fix:** "Hyperparameter effects reported on test accuracy, prototype model only" or add "(inference)".

## 11. Prior check of the target's references and the authors' own earlier work is partial

- **Severity:** low
- **Location:** Appendix setting paragraph ("The target's speech-interface references (refs. 8-18) ...").
- **Evidence:** The check covers refs. 8–18 only. The target also cites wearable triboelectric sensors closest to its own principle: ref. 42 (Cai 2016, passive wearable sensors for muscle motion), ref. 44 (Guo 2018, triboelectric auditory sensor) and ref. 45 (Lee 2018, attachable triboelectric ionic communicators). The Appendix says nothing about whether any of these classifies words, and it reports no search for the authors' own earlier designs, which the brief requires.
- **Fix:** Add one clause on refs. 42–45 (whether any is a word classifier) and one on the authors' earlier work, with the count of distinct earlier designs (0 if none).

## 12. Appended read entries: locations and roles

- **Severity:** low
- **Location:** appended read entries in the M12 and M05 topic tables.
- **Evidence:** The M12 entry for the target gives the location as Supplementary notes 8–9, but its quote is the main-text Results sentence ("Each category contains 100 training samples ..."). Tang 2024 is entered with role `sota` in both tables, but the review uses it as protocol and single-channel evidence. Kim 2022 is also `sota` in M05, though it serves as channel-count evidence.
- **Fix:** Use the Results location for that quote, or quote Supplementary note 9 ("The total samples (2000 samples) are shuffled firstly."). Mark Tang 2024 and Kim 2022 with the role that matches their use.

## 13. M05 switches the reused topic's compared design from channel count to sensing principle

- **Severity:** low
- **Location:** M05 table row; Appendix M05 entry.
- **Evidence:** The reused topic compares channel count and placement. The published textile-strain review's M05 cell for the same topic reads as a multi-channel usual approach. This review's cell reports the sensing principle (surface EMG, 17 of 17) and gives no channel-count tally for the 17, although its own argument rests on channel count. The target wires two films into one signal, and the text cites Kim 2022 on 2 against 8 channels. The prior sEMG classifiers record from several channels.
- **Fix:** Add the channel-count distribution of the dated population to the Appendix and the M05 note, for example "all prior studies multi-channel; this paper one output signal". Alternatively, state in the Appendix why the dated tally classifies by principle instead of channel count.

---

Body length is 6,961 of 7,000 characters. Fixes 1, 3 and 8 add text, so the M05 and M12 paragraphs will need matching cuts to stay within the limit.
