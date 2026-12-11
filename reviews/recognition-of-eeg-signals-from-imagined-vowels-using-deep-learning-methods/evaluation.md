Evaluator: a language model separate from the writer

# Evaluation: Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods (doi-10.3390-s21196503)

Sources checked: the target's version of record in the collection (pdf text; §§ 3.1–3.2.1, 4.1, 4.3, 5, Tables 1–5, Appendices A–B, reference list), Cooney et al. 2020 (Sec. 2.4, Table 4), Nguyen et al. 2018 (Sec. 1, 5.2), Carvalho et al. 2024 (Methods, Results, Discussion), Simistira Liwicki et al. 2022 (Abstract, Sec. 1, 3.1, Tables 1–2), Van Dyck and Van Hulle 2026 (Table 1, Table 3), Singh and Gumaste 2019/2020, Saha and Fels 2019, both topic audits. DOIs checked: all 10 references resolve to the stated titles, venues and years (Cooney 2019 SMC pp. 1311–1316; the Simistira bioRxiv DOI is posted 2022-03-23, one day after the date given, still inside the concurrent window). check_review.py: 0 FAIL, 1 WARN (read budget), body 6,743 characters.

## What holds

- **"No shared measure" standing.** It is right that no earlier or later figure on these vowels uses the target's scoring unit. Each image is one 64-sample window ("The signals were divided in trials with 64 samples and an overlap of 85%", § 3.2.1; "each trial ... is converted into a jpeg-image"). The split is a single random 70/30 draw of "the signals" per participant (§ 4.1). Cooney et al. 2020 (nested 4-fold CV), Simistira Liwicki et al. 2022 (80/10/10 per subject, whole 4-s trials, five repeats) and Carvalho et al. 2024 (held-out time-connected trials) all score whole trials. So the standing label is right. How large the leakage is, however, has not been shown (finding 1).
- **Comparator labels.** Simistira Liwicki 2022 is correctly [concurrent]: first public on bioRxiv in 2022-03, within six months of 2021-09-29. Its 35.20% is the subject-dependent, non-downsampled mean on the same five vowels. Carvalho 2024 is correctly [later]: 36.8% for the subject-dependent 4-s window, and near-chance subject-independent results ("all SI results except the 4 s window for words ... were not significantly different from chance"). Van Dyck 2026 is correctly [later], posted 2026-05-21. Its Coretto vowel pairs fall at 48.9–50.6% balanced accuracy under nested CV across the seven models (Table 3), as quoted. I found no stronger trial-level result on the UNL-CONICET five vowels in the collection. The high later scores that Carvalho lists are on Kara One.
- **M12 `behind`.** The rule is met by design. Five of the eight classified priors interleave classes and cross-validate over recorded trials: Min 2016, Yoshimura 2016, Nguyen 2018, Cooney 2020 and Singh and Gumaste 2020. The best comparable prior, Cooney 2020, was read. None of the eight uses a random split of sub-trial windows. The section names the § 5 conclusions it affects, so it is admissible under rule 10. Its wording, though, rests on the unproven leakage size (finding 1).
- The confounds and quotes I checked are correct. The Appendix layer outputs (6 × 52 × 40 and 6 × 64 × 8) do not match the 15 × 32 inputs. BD1 and BD2 differ in sampling rate (1024 vs 128 Hz), electrode count (6 vs 14) and eye closure. BD2 is one session recorded in the order /a/ to /u/. The authors' "controlled conditions" explanation is credited to them. The quote "looking to maximize accuracy" is exact. Nguyen et al. do cite Wang's 30-channel vs 15-channel left-hemisphere comparison and the drop to chance under random order.

## Findings

1. **major — the leakage size is stated as fact and rests on a reading the paper contradicts.**
   - Text at fault (M12 section): "Neighbouring segments share about 54 of 64 samples, and the image counts (1888 and 1274 per vowel) match about 47 and 51 segments per repetition of one participant<!--calc-->; nothing keeps a repetition's segments on one side of the split (§ 4.1), so test segments have near-copies in training." The Verdict says the 65.62% "scores overlapping segments split at random", and the standing basis says "The paper scores segments that overlap their training neighbours". The M12 section ends with "This undoes two conclusions of § 5".
   - Evidence: § 3.2.1 gives the counts at database level: "Database BD1 results in 1888 images for each imagined vowel, for a total of 9440 images for the training and testing of the CNNs. Database BD2 produces 1274 images for each imagined vowel, for a total of 6370 images."
   - Read literally, that is 1888/(15 × 40) ≈ 3.1 images per repetition in BD1 and 1274/(50 × 25) ≈ 1.0 in BD2. One window per 4-s repetition leaves almost no overlapping neighbours to leak.
   - The per-participant reading (47 and 51 per repetition) fits BD2 at 128 Hz. It does not fit BD1, which is recorded at 1024 Hz (§ 3.1.1). No resampling is stated, so a 4-s BD1 repetition would give about 420 windows of 64 samples.
   - The writer's own verification_status admits the point: "assume the image counts in Sec. 3.2.1 are per participant; the paper does not say". Whether "signals" in § 4.1 means windows or recordings is also unstated.
   - What is established: the test unit is a 64-sample window under one random hold-out, and the window counts are internally inconsistent.
   - Fix:
     - Recast the per-repetition figure as an inconsistency in the paper. The image counts are given per database, which implies one to three windows per repetition. That contradicts 85%-overlapping 64-sample windows over 4-s trials at 1024 or 128 Hz.
     - Word the near-copy leakage as likely, not shown ("if the split is over windows, test windows have neighbours in training sharing about 54 of 64 samples").
     - Change "This undoes" to "leaves unsupported".
     - In the standing basis, replace "scores segments that overlap their training neighbours" with "scores 64-sample windows under one random 70/30 hold-out, without stating that windows of one repetition stay together".
     - Add the count inconsistency to "Questions for the authors".

2. **major — the M06 design counts miss a read prior that already combines pairwise classifiers by one-vs-one voting.**
   - Text at fault: "7 of 8 earlier imagined-vowel decoders with available methods train one multi-class model"; Appendix "pairwise classifiers combined by voting 0"; table "Of 8 prior: one multi-class model (7)"; slots M06 matched 7.
   - Evidence: Cooney et al. 2020 (read, counted as "one multi-class model") reimplements the UNL-CONICET baseline "to closely approximate the original study", and states "In the original study, the linear SVM implemented one-vs-one multi-class classification" (Sec. 2.4). Its SVM result is the 22.23% the target lists in Table 1.
   - Pairwise classifiers fused by one-vs-one voting therefore already existed on the same five vowels before the target, both in Pressel Coretto 2017 and in Cooney 2020's benchmark. The target's novelty is narrower: pairwise CNNs on electrode-pair FFT-difference images. The `standard` verdict stands and is strengthened.
   - The target itself says "All these architectures have tended to use a single neural network with different layers for multiclass recognition of the imagined vowels" (§ 5). The usual-approach line restates this without crediting it.
   - Fix:
     - Count Cooney 2020 under "pairwise classifiers combined by one-vs-one voting (SVM benchmark) and one multi-class model (CNNs)". Alternatively, define the design as "single multi-class neural network" and say so.
     - Restate the counts: for example "6 of 8 one multi-class model only; one-vs-one voting 1 of 8 (Cooney 2020, following Pressel Coretto 2017)". Update the table, slots.json (matched 6), the Appendix and the audit slug keys.
     - Credit the authors' own § 5 sentence in the usual-approach line.

3. **minor — the conditions of the prior-best comparator (Cooney 2019) are misstated, and that work was not read.**
   - Text at fault: verdict.json standing.task "within-subject five-class imagined-vowel classification"; prior_best "35.68%, CNN with five-fold cross-validation over trials".
   - Evidence: per Simistira Liwicki 2022 (Sec. 1, Table 1) and Carvalho 2024 (Discussion), the 35.68% uses transfer learning. The CNN "was trained on the raw EEG data of all subjects but one. A subset of the remaining subject's data was used to finely tune the CNN". Simistira reports only "five-fold cross-validation", not "over trials".
   - Fix: "35.68%, CNN pretrained on the other 14 participants and fine-tuned on part of the test participant's data, five-fold cross-validation (as reported by the target, Table 2, and by Simistira Liwicki et al.)". Say in the Verdict that this best earlier figure used other participants' data.

4. **minor — "held-out trials" overstates Carvalho 2024's test design.**
   - Text at fault: "36.8% on the same vowels with held-out trials and a one-vs-one SVM" (M06), "36.8% with held-out trials" (M12, table, slots), and "trial-level" in the Verdict.
   - Evidence: Carvalho trains and validates on "trial permutations that were randomized in time" (non-connected trials) and tests on "time-connected trials". It does not state that these come from disjoint recordings. Its Conclusion gives 36.7% for vowels against 36.8% in Results.
   - Fix: "36.8%, trained on time-permuted and tested on time-connected whole trials". Alternatively keep "trial-level" and drop "held-out".

5. **minor — the best read comparable figure is 30.25%, not 30.08%.**
   - Text at fault: "the best comparable work, Cooney et al. on the same recordings, reports 30.08%"; also "near the 30.08% of Cooney et al.".
   - Evidence: Cooney 2020 Table 4 gives EEGNet 30.08% (intra-subject tuning) and 30.25% (inter-subject tuning). The text says "mean accuracies ranging from 28.95% to 30.25%".
   - Fix: "28.95–30.25% (EEGNet 30.25%)", or say that 30.08% is the intra-subject-tuned EEGNet figure.

6. **minor — the M05 state-of-the-art cell is not for the same condition.**
   - Text at fault: table M05 "[[3]](#ref-3) (2024): 36.8%, six electrodes"; slots M05 sota.
   - Evidence: Carvalho's result is on the BD1 six-electrode bilateral recordings. No result exists for a left-hemisphere-only montage on the same task, and the rule is "–" unless same task and condition.
   - Fix: set the M05 sota cell and slot to "–". Keep the prose mention.

7. **minor — the session confound is applied to both headline numbers.**
   - Text at fault: "so both headline numbers, 65.62% and 85.66%, measure segment and session similarity as much as vowel imagery."
   - Evidence: BD1 classes are in random order (the review's own M05 section and [10]). The one-vowel-per-block, single-session confound applies only to BD2's 85.66%.
   - Fix: "the 65.62% measures window similarity, and the 85.66% also block order within one session, as much as vowel imagery". This also needs the wording from finding 1.

8. **minor — own arithmetic is unmarked.**
   - Text at fault: "nearly doubled the best earlier figure" (Verdict, position and short). It is computed as 65.62/35.68 = 1.84.
   - Fix: add `<!--calc-->` before the clause's punctuation in the Verdict.

9. **minor — there are process notes in the JSON.**
   - Text at fault: verification_status.open_items, for example "The segment counts per repetition (about 47 and 51) assume the image counts in Sec. 3.2.1 are per participant; the paper does not say." and "The 35.68% of Cooney et al. 2019 is as the target lists it in Table 2".
   - Evidence: writer_lessons forbids process notes in JSON fields.
   - Fix: move the substance into the body as a paper inconsistency (finding 1) and a comparator condition (finding 3), then remove open_items.

9 findings (2 major, 7 minor).
