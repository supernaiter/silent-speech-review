# Evaluator: a language model separate from the writer

Review evaluated: "DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark" (arXiv:2612.06184v1, 3 Dec 2026). Date of evaluation: 2026-12-05.

Checked against the target's full text (all sections, Tables 1 to 5, reference list), the source texts of the named works, the four topic tables, and the published reviews on MultiDiffNet, covert vowel articulation, subvocalized speech and EEG foundation models.

Confirmed without finding: the dating windows (prior before 2026-06, [concurrent] 2026-06 to 2027-06); the dates of Csaky et al. (bioRxiv 2025-10), Chisco (2024), Sato et al. (arXiv 2024-07), Nieto et al. (2022; bioRxiv 2021), Van Dyck and Van Hulle (posted 2026-05-21, so prior) and MultiDiffNet (arXiv 2025-11). Also confirmed: every DOI and arXiv id in the References; Csaky et al. absent from the target's reference list; the target values 7.62% (p = 0.056), 7.63/8.13/8.60% bounds, 30.5%, 43 of 64 electrodes with FT9 at 14.4%, occipital 8.8 to 12.0%, above 55 Hz 14.3 to 17.2%, 8.18% (pHolm 0.19), 8.68% and 7.46%, and xDAWN +14.1 points; the topic-table counts 100/114, 71/114, 38 and 25 of 114, and 56/14/3/7 of 114. Pattern-match counts are labelled as upper bounds with the denominator 114, and the 29 studies with an unresolved 2026 month are reported separately. Body length is within the limit. The LinkedIn text matches the review and is not promotional (one wording point below).

Counts: 4 high, 9 medium, 6 low.

---

## H1. Csaky et al. do not hold out sessions

- Severity: high
- Location: M12 section ("Csaky et al. hold out sessions without a label-permutation null [2]"); claim-table row 20; the same reading supports M04's "ten EEG sessions of one participant were already recorded" as a design precedent for held-out-day testing.
- Evidence: Csaky et al. Sec. 3.3 pool sessions under cross-validation ("Running the same decoding approach on all 10 sessions reduced cross-validated accuracy to 23.2%") and state "Evaluating transferability between sessions was also not feasible as most sessions displayed chance-level performance." Their stated aim ("to assess between-session transferability", Sec. 3.1) was not carried out. Per-session models use 5-fold cross-validation within each session (Fig. 9).
- Fix: "Csaky et al. record ten EEG sessions of one participant but pool them under cross-validation and report that between-session transfer could not be evaluated [2]." The recording precedent for M04 stands. The M12 comparison changes: no read prior holds out sessions.

## H2. The M12 verdict reasoning does not follow the repetition rule

- Severity: high
- Location: Verdict ("the protocol ... is shown on one participant"); M12 section closing verdict; M12 row of the 13-components table; verdict.json position; row expert_take_long; LinkedIn text.
- Evidence: The review states that none of the 114 priors pairs a held-out session with a label-permutation null (pattern match), and it names and reads the deciding priors (Van Dyck and Van Hulle; Csaky et al.). Under the rule, a single-participant study needs another form of repetition to be judged, and the review must say which form it considered. The protocol is repeated over eight leave-one-day-out folds and two conditions, with nested selection inside each fold (Sec. 2.8, Table 4). The review neither accepts nor rejects this as repetition. "Standard because one participant" also judges the dataset rather than the protocol, which the rules forbid. After H1, no read prior holds out sessions at all, so the case for "ahead" is stronger than the text allows.
- Fix: State explicitly whether eight held-out days and two conditions count as repetition of the protocol. If they count, complete the absence step (M3) and rate M12 ahead. If they do not, give the reason in one sentence (for example, that day folds within one person do not test the protocol on a second corpus) and keep standard on that ground, not on "one participant" alone.

## H3. M05 "behind" relies on a paper outside the one setting

- Severity: high
- Location: Verdict ("behind corpora that record EMG [3], [4], [2]"); M05 section ("three prior corpora read in full"); Appendix M05 entry; slots M05 note; verdict.json position; row expert_take_long ("three prior corpora record EMG").
- Evidence: All four topics use one population: scalp-EEG imagined, covert or inner-speech decoders (114 prior). Sato et al. 2024 is overt speech only. It is not a candidate in the M05 population and does not meet the inclusion rule. Only Nieto et al. and Csaky et al. are in-setting EMG priors that were read, so the three-paper rule is not met as written. Two in-setting replacements are available. Suppes et al. 1997 is already recorded with the M05 topic as an EMG prior from the published M12 table ("For S1-S5 and all conditions EMG sensors also were recorded"). The target's own Table 1 lists the 1000-hour corpus by Sato et al. 2026 (see M1) with EMG and a covert condition, but that corpus has no decoder.
- Fix: Replace Sato et al. 2024 with Suppes et al. 1997 as the third in-setting prior, cite it, and say how the rule is met ("three in-setting priors read: [3], [2], Suppes 1997; best comparable: Csaky et al."). Alternatively, widen the M05 boundary to overt-speech EEG corpora explicitly and recount 71/114 on that population. Keep Sato 2024 only as the state of the art.

## H4. Chinese characters in the appended M12 component table

- Severity: high
- Location: M12 topic table (imagined-speech-neural-test-partition-and-artifact-controls), candidate entry for the 2021 Chinese-language article "[Key technology of brain-computer interaction based on speech imagery]".
- Evidence: The published table on origin/main has the English title only. The appended version adds the original Chinese title after it. Published files must contain no CJK characters, and the entry should have been carried over unchanged.
- Fix: Restore the published title string exactly.

---

## M1. A prior corpus cited by the target replaces the M04 and M05 state of the art

- Severity: medium
- Location: M04 "State of the art" ("the deepest single-speaker EEG corpus (2024) is overt, 175 h"); M05 "State of the art"; the M04 and M05 cells of the 13-components table.
- Evidence: Sato et al., "A 1000-hour EEG-EMG-audio dataset of Japanese speech production", arXiv:2606.01264v1 (31 May 2026, so prior), is in the wiki and is cited by the target as [30] and in its Table 1 ("3 —, 1020 h total, 62–128, overt, covert, yes/yes"). It records three speakers "across many sessions over several months" with facial EMG, including covert-speech sessions (for example 168.5 recording hours in one participant's listening-and-covert configuration). That is more per-speaker depth than the 175 h corpus (about 340 h per speaker on average, inference) and includes a covert condition with EMG. It is a data descriptor without a decoder, so it does not enter the 114, but the state-of-the-art lines include work of any design. "Deepest single-speaker EEG corpus (2024)" no longer holds.
- Fix: Name it as the M04/M05 state of the art for recording depth with covert speech and facial EMG (2026, prior, no decoder reported). Drop "deepest" for the 2024 corpus, or restrict that claim to decoded overt speech.

## M2. Same-group work not named (M04, M06)

- Severity: medium
- Location: M04 section; M06 section ("no pretrained model is run, though §4 proposes fine-tuning foundation models"); What the field needs next (M06 item); Appendix.
- Evidence: (a) The target cites UGR-MINDVOICE [13] (Vales Cortina, Khanday, Ouellet, ..., Gonzalez-Lopez; Computer Speech & Language 100 (2026) 101964; doi:10.1016/j.csl.2026.101964). It shares three authors with the target and is listed in Table 1 as Spanish, 15 participants, 1–2 sessions, 64 channels, overt and covert, audio. It is the group's earlier paired overt/covert, multi-session design and has no wiki folder. (b) The same group's "Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding" (Khanday, Ben Ticha, Belfrouh, Ouellet, Gonzalez-Lopez; arXiv:2607.27268, 2026-07, [concurrent]) fine-tunes LaBraM and EEGMamba on speech EEG and has a published review. It bears directly on the M06 point and on the "pretrained EEG model" proposal. The rules require same-group priors to be counted and reference-list priors missing from the ledger to be named, described through the target's citation.
- Fix: In M04, name UGR-MINDVOICE through the target's citation [13] as a same-group prior that pairs overt and covert speech over 1–2 sessions. In M06, name the foundation-model benchmark as same-group [concurrent] work and adjust "What the field needs next" accordingly. List both in the Appendix.

## M3. The M12 absence claim lacks the full-text step

- Severity: medium
- Location: M12 section ("None of the 114 prior studies pairs a held-out-session term with a label-permutation term (pattern match, Appendix)"); Appendix M12 entry.
- Evidence: The M12 topic has no full-text pattern or recall sample for this target (the recall sample is empty). The count covers the 114 dated priors of a population drawn from the M06 ledger pattern, not the whole wiki, and leaves out the 29 studies with an unresolved 2026 month. The rules require read priors plus the full-text step in its usual form over the whole wiki for any absence claim. The regexes are also broad ("across sessions", "different days", "separate days" count as held-out session).
- Fix: Run the full-text pattern for the held-out-session plus permutation-null combination over the whole wiki, read the recall sample, and report the figures in the Appendix. Resolve or state the dates of the 29 studies in this statement, or limit the sentence to "114 dated priors".

## M4. The M12 state of the art omits the table's own covert-speech entry and is inconsistent with today's published reviews

- Severity: medium
- Location: M12 "State of the art"; M12 cell of the 13-components table.
- Evidence: The published covert-vowel and subvocalized-speech reviews (both today) use Zhang et al. 2026 (Communications Biology, source-localized scalp EEG, published 2026-10-06, [concurrent] here) as the M12 state of the art. It uses leave-one-block-out cross-validation with a within-block label-permutation null (20.01%) and a leave-one-participant-out test (20.56%), with 57 participants. It is scalp EEG on covert speech and pairs a held-out partition with a permutation null, which is exactly the combination the M12 section discusses. State-of-the-art lines include [concurrent] and [later] work.
- Fix: Add Zhang et al. 2026 as the [concurrent] M12 state of the art for held-out partitions with a permutation null (held-out participants, not sessions), next to Van Dyck and Van Hulle for nested selection. Do not count it as prior.

## M5. MultiDiffNet state of the art is inconsistent with its published review

- Severity: medium
- Location: M06 "State of the art" ("on an unseen-subject split, 11 classes and 14 subjects, MultiDiffNet reaches 12.12% against 10.61% for EEGNet"); M06 cell of the 13-components table.
- Evidence: 12.12% is the MultiDiffNet + Mixup row; the base model is 11.62% (Table 1). The published MultiDiffNet review establishes that the unseen-subject split holds 2 of 14 imagined-speech subjects (from the code). It also finds that the best unseen ablation without diffusion reaches 13.76%, and that unseen-subject normalization takes label-free statistics from trials that are then scored, which it calls transductive. The DarijaEEG review criticizes the same kind of transduction in the target (§2.7) but presents MultiDiffNet's value without it. "14 subjects" reads as 14 test subjects.
- Fix: "MultiDiffNet with Mixup reaches 12.12% against 10.61% for EEGNet on two held-out subjects of 14 (11 classes, chance 9.1%, inference), with label-free normalization on the scored trials [6]." Optionally cite the published review.

## M6. "Largely peripheral" overstates the paper's maps and does not credit the authors

- Severity: medium
- Location: Verdict ("the articulated positive control is largely peripheral by the paper's own maps (§3.3)"); M05 section ("The paper's own maps point to a peripheral source"); LinkedIn text ("largely muscular").
- Evidence: §3.3: "A signal that reaches almost every electrode, peaks over the jaw and appears only with production is consistent with a large peripheral contribution, but a diffuse map is also what volume conduction of a left-dominant cortical motor network would produce, and without electromyography these readings cannot be separated." §6: "with a peripheral contribution that only electromyography could isolate." The authors already draw the inference and state its limit. The review turns their "consistent with" into a finding of its own, and the only well-supported part (above 55 Hz decoding) is a different control.
- Fix: "By the authors' own reading (§3.3, §6), the articulated signal is consistent with a large peripheral contribution that only EMG could separate; the positive control therefore does not show that the pipeline can extract a cortical signal of imagined-speech size." Apply the same wording in the LinkedIn text.

## M7. "Unseen day" is quoted but not in the paper, and the transduction is the authors' own disclosure

- Severity: medium
- Location: Verdict ("the "unseen day" enters a projection through its unlabelled trials (§2.7)"); first bullet of "Where the claims outrun the evidence".
- Evidence: The string "unseen day" does not occur in the target. The paper's wording is "every result measures generalisation to a recording day the decoder has not seen" (§2.8). §2.7 states plainly that the projection is "unsupervised and transductive: the mean covariance is computed once, before cross-validation, and includes the trials of the test session, but never their labels". It says the same of session compensation and adds that "an online system would estimate the session mean from a few calibration trials". The review presents a disclosed choice as its own finding.
- Fix: Quote the §2.8 sentence exactly and credit §2.7: "The authors disclose that projection and recentring use the test session's unlabelled trials (§2.7), yet §2.8 describes every result as generalisation to "a recording day the decoder has not seen", and the benchmark definition (§2.10) does not exclude it."

## M8. Published topic tables are not append-only

- Severity: medium
- Location: M06 imagined-speech-eeg-word-classification and M12 imagined-speech-neural-test-partition-and-artifact-controls tables.
- Evidence: Compared with origin/main, both tables have a rewritten ledger_tally block. In M06 the first design value changes from "model_family=other" (48, slot-filled) to "ProcessingStep.step_role=decode" (85). In M12 the published "EvaluationProtocol.statistical_plan" design values are replaced by "EvaluationRun.execution_stage=executed" (97) and others. The tally read lists also change. Earlier entries must be kept unchanged, and target-specific results must go under target-specific keys, as is already done for usual_approach and state_of_the_art.
- Fix: Restore the published ledger_tally and tally blocks. Put any recomputed values under keys named for this review.

## M9. M04 "standard" ignores the paired-condition half of its own topic

- Severity: medium
- Location: M04 section; Appendix M04 entry ("overt-condition term 63 of 114; both terms 7 of 114").
- Evidence: The M04 inclusion rule compares two things: an overt condition on the same items, and one participant over several sessions or days. The verdict rests only on Csaky et al. (multi-session), whose tasks are silent reading and inner speech with no overt condition. Nieto et al. has pronounced and inner speech, but on one day. The 7 priors that carry both terms are neither named nor read. The target's Table 1 lists paired imagined and articulated corpora (KaraOne, DAIS, and same-group UGR-MINDVOICE with 1–2 sessions).
- Fix: Say which read prior combines both elements, or state that none of the read priors does and name the closest (Nieto et al.: pronounced and inner speech over three sessions on one day; UGR-MINDVOICE: overt and covert over 1–2 sessions, through the target's citation [13]). Keep standard only if one of them meets the combined design.

---

## L1. The authors' own conclusion is restated without credit

- Severity: low
- Location: M12 section ("The checks overturn three apparent imagined results: ...").
- Evidence: §6: "Three imagined-speech results that would have appeared positive did not pass its checks: (1) the best of 32 pipelines ..., (2) transfer from articulated speech ..., and (3) the only time-resolved information preceded production."
- Fix: Attribute it ("As the authors conclude (§6), ...") or cut it to save length.

## L2. "Table 4 uses it" is too broad

- Severity: low
- Location: first bullet of "Where the claims outrun the evidence".
- Evidence: The projection is applied to covariance matrices (§2.7). Table 4 also holds the EEGNet and ShallowConvNet rows, and the text does not state that these use the projection.
- Fix: "the covariance-based rows of Table 4, including the nested-selection estimate, use it."

## L3. "uncited here" is ambiguous

- Severity: low
- Location: Verdict ("were already recorded [2], uncited here").
- Evidence: The review itself cites [2], so "here" can be read as this review. The intended meaning is that the target does not cite it (confirmed against the reference list).
- Fix: "not cited by the paper".

## L4. An author caveat listed as an overreach

- Severity: low
- Location: third bullet of "Where the claims outrun the evidence" ("The 8.13% bound assumes independent trials, as the authors note (§2.9)").
- Evidence: §2.9 states this and adds that significance is decided by session-grouped permutation tests. The bullet adds no overreach of its own.
- Fix: Drop the bullet, or turn it into a reviewer point (for example, that the bound for the eight-fold grouped test was not given).

## L5. The M04 table cell describes something the count does not measure

- Severity: low
- Location: 13-components table, M04 "Usual approach (count)": "Several participants, one session each (pattern match 100)"; slots M04 field.
- Evidence: The 100 counts priors with no held-out-session or multi-day term. Participant number is not counted.
- Fix: "No multi-session or held-out-day term (pattern match 100)".

## L6. Role label of the same-group Odyssey paper is inconsistent

- Severity: low
- Location: notes entry for the Odyssey 2026 paper (role "prior") against the review and the M12 table, which label it [concurrent] same-group work.
- Evidence: Odyssey 2026 falls in the [concurrent] window (2026-06 onward). The text is correct; the notes role is not.
- Fix: Set the notes role to concurrent or same-group so that the claim table and text agree.
