# Evaluator: a language model separate from the writer

Review: decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication (Lee, Lee, Lee, IEEE TNSRE 29:1363-1374, 2021, doi:10.1109/TNSRE.2021.3096874). Evaluated 2026-12-02 against the target's text and rendered PDF (Tables III-V, Figs. 2, 4, 5 checked as images), the named papers' source texts in the wiki, the three topic audits, notes.json, slots.json, verdict.json, extra.json and the row.

Severity counts: Major 4, Moderate 6, Minor 6 (16 findings).

## Checked and confirmed (no finding)

- Version and date: the wiki source is the published article (first page: three authors Dong-Yeon Lee, Minji Lee, Seong-Whan Lee; "Date of publication July 13, 2021"; received 13 January 2021, revised 24 April and 15 June 2021). No earlier arXiv preprint found. First public 2021-07 and the [concurrent] window 2021-01 to 2022-01 are correct. (The brief's "Lee, Lee, Jeong, Lee" is not the author list; the review's three-author line is right.)
- Same-group SMC 2020 (arXiv 2008.12487 v1, 2020-08; SMC 2020-10-11): contrastive loss, "margin m=0.5", "set to 5 in the k-NN method (k = 5)", Coretto six words, per-subject 5-fold CV, 31.40 ± 2.73%, chance 16.67% stated. It is prior (more than 6 months before 2021-07). It is not in the target's reference list (same-group refs are [2] TNSRE 2020, [7] SMC 2019, [24] only).
- Table III (rendered PDF): Coretto rows 17.46 ± 0.75, 18.89 ± 1.41, 19.81 ± 2.10, 21.47 ± 1.99, CNN 22.01 ± 2.33, +SVM 38.67 ± 3.87, proposed 45.00 ± 3.13; p column "<0.01" every row. The four comparator means equal the 2020 Table IV means (2020 SD for Coretto et al. is 0.71, not 0.75). 45.00 − 21.47 = 23.53 and 45.00 − 17.46 = 27.54; Track 3 48.10 − 37.24 = 10.86 and 48.10 − 19.79 = 28.31.
- Table IV values 43.92-44.72 / 46.67-47.52 and SDs 2.41-4.19; Table V 44.50 ± 0.27, 47.12 ± 0.28; Abstract 44.50 ± 0.26, 47.12 ± 0.27; §V "45.00 ± 3.10%" and "more than 22.94%"; Fig. 4 novel-class diagonals Left 0.45, Yes 0.47.
- Quotes "to inﬁnity" (§IV.C), "any class the user wants" (§V), "directly used" (Abstract) are exact.
- M06 population: 31 prior included studies = 15 shallow + 15 class-prediction networks + 1 metric learning (arxiv-2008.12487), counted from the audit candidate list. A whole-wiki text search for Siamese / triplet / contrastive loss / prototypical / metric learning in EEG imagined-speech texts finds no other metric-learning imagined-speech decoder first public before 2022-01 (pmc-8541074 only cites a 1994 Siamese network; pmc-8791746 cites the target).
- Carvalho 2024 Table 1 rows: Lee 2020 Siamese 31%, Lee 2021 45%, Biswas and Sinha 2022 DWT+CSP 41%, DE-DDA 34% (5-fold, SD) and 17% (LOO), all "Words", 5-fold CV, subject-dependent; the paper states chance 16.66% for words.
- Cooney 2020 abstract: "words: 24.97%, ... chance: 16.67%", nested CV.
- Competition review: 70 trials per class, 60 training + 10 validation; "The test data were released as 10 trials per class"; "a classification accuracy of 82.6% represented the best performance".
- All seven DOIs resolve to the stated titles and authors (Crossref).
- No Japanese characters in any output file.

## Findings

### 1. Major: "The spectral input is the real gain" is an unmarked cross-paper inference that contradicts the paper's own same-input control
- Location: Verdict sentence 3; M06 paragraph 3 ("On the same words, folds and comparators as the 2020 study, the spectral input lifts accuracy from 31.40% to 45.00%"); verdict.json `position` ("is the real contribution"); slots.json M06 note.
- Evidence: 31.40% comes from a different paper and run: raw-EEG input 6 × 512 (2020 Table I) with batch 180, against a 2 × 520 spectral input with batch 500 and a different Table I network in 2021. Input, architecture and batch all change, so the 13.6-point gap cannot be credited to the input. "Same folds" has no support: neither paper reports fold assignment or seeds (notes u2). Only the arithmetic carries "(inference)". The only same-input comparison in the paper points to the loss and readout instead: on the same input and architecture, cross-entropy gives 22.01 ± 2.33% and the contrastive encoder with k-NN gives 45.00 ± 3.13% (Table III, a gap of about 23 points), and SVM on the embedding gives 38.67%. The review dismisses this control in one clause ("near chance and does not isolate the loss") and gives no reason. The paper's own raw-versus-spectral check is Supplementary Fig. S2, which has no values.
- Fix: Verdict: "The new element is the spectral input; its effect rests on Supplementary Fig. S2 (no values) and, across papers, 31.40% (2020, raw EEG, different network) against 45.00% (inference)." M06: drop "folds", and replace "the spectral input lifts accuracy" with "the 2021 system scores 45.00% against 31.40% (inference: input, network and batch all differ)". Restate the cross-entropy sentence: "On the same input, cross-entropy reaches 22.01% (Table III), so the paper's own control credits the loss and readout, but a near-chance baseline suggests it was not tuned (inference)." This adds about 60 characters net. Finding 2 frees more than that.

### 2. Major: the "p < 0.001 versus < 0.01" inconsistency is not an inconsistency
- Location: "Where the claims outrun the evidence", bullet 3 (first clause); slots.json M12 note ("p-value ... inconsistencies").
- Evidence: §IV.B: "there were signiﬁcant differences between the accuracies of the different methods (p < 0.001)". This is the omnibus one-way ANOVA across methods. Table III's p column holds the post-hoc paired t-tests with Bonferroni correction (§III.E: "One-way analysis of variance (ANOVA) was used, and post-hoc analysis was performed using a paired t-test"). Different tests can give different p-values.
- Fix: delete "p < 0.001 in the text (§IV.B), <0.01 in every Table III row;" (saves about 70 characters). Change the slots.json M12 note to "accuracy and ± inconsistencies (§IV.B, §V, Table V)".

### 3. Major: the M12 "usual approach" rests on one study in a population with known-item recall 0.33, and the pattern missed the target itself
- Location: M12 "Usual approach"; table row M12 "CV instead of released test, of 1 prior (pattern match 1)"; slots.json M12 (n = 1, matched = 1); Appendix M12.
- Evidence: the audit `known_item_recall` is `{"found": 1, "seeds_in_wiki": 3, "missed": ["arxiv-2307-14389-diffe", "doi-10.1109-tnsre.2021.3096874"]}`, so the Track 3 pattern fails on the target's own text. The published table's usual approach ("subject_independent", 10 of 16, all years) is overridden by a one-study per-review value. The single prior [7] (arxiv-2012.03632) is by the same lab. One study is not a field practice. It also leaves out that every Track 3 competition entry was scored on the test set: the competition ran with the 9th IEEE Winter Conference on BCI, 2021 ([8] §1), and 31 teams took part across tracks, before the target's July 2021 publication. A Track-3-only setting also departs from the one setting used for M06 and M03 (EEG imagined-speech decoders, 41 studies).
- Fix: either (a) judge M12 on the M06 population (31 prior EEG imagined-speech decoders, with an evaluation-protocol count such as per-subject k-fold CV against held-out test), or (b) keep the Track 3 topic but set `matched` to null. In that case, write "Before the paper, one Track 3 paper (same lab) also validated on released training data [7]; competition entries were scored on the test trials [8]". State in the Appendix that the Track 3 pattern missed the target (recall 0.33).

### 4. Major: the M03 state of the art is not the best new-vocabulary result in its own audit, and its conditions are incomplete
- Location: M03 "State of the art" ("Across signals, the best new-vocabulary result (Appendix) is 82.85% ..."); table row M03; Appendix M03.
- Evidence: the M03 audit `sota_candidates` lists arxiv-2302.05907 (LipLearner, read in this audit) at 98.75% with 5 shots. Its source says "The accuracy rose from 96.04%±4.12% with 3 shots to 98.75%± 2.60% with 5 shots" (30 commands, lip video). So 82.85% is the best only for one-shot, 20-way. The Jeon preprint's conditions are not named: 20-way (chance 5%), pretraining on all participants followed by "participant-specific metric learning", silent-articulation EMG rather than imagined speech, and accuracy over new words only. The target reports overall 6-class accuracy after one word is added. "A different signal and task size" does not cover the metric difference.
- Fix: "Across signals, the best one-shot result is 82.85% for 20 new EMG words (chance 5%; participant-specific metric learning after pretraining; new words only) [6] [later]. With five shots, lip reading reaches 98.75% on 30 commands [LipLearner]. Neither is comparable with the target's overall 6-class accuracy." To stay under 7,000 characters, keep only the first clause plus "new-word-only, chance 5%" and cut the second sentence of the M12 SOTA line.

### 5. Moderate: M03 uses two different setting definitions
- Location: M03 "Usual approach" and table row (EEG subset, "of 31 prior (EEG)"); Appendix M03 ("Boundary: ... this slot uses the any-signal table").
- Evidence: the Appendix says the slot is judged on the any-signal table, but the count shown is the EEG-only M06 population. The any-signal count at the target's time is left out. The audit note says the earliest any-signal few-shot vocabulary entry is [concurrent] (arxiv-2111.01740, 2021-11), so 0 of the any-signal studies are prior. The verdict branch is also unstated: the paper departs from the usual approach, so "standard" must rest on "difference not supported", not on "matches".
- Fix: in M03 "Usual approach", add "and none of the 30 any-signal vocabulary-enrollment studies is prior (earliest [concurrent], 2021-11; Appendix)". End the paragraph with "standard: the departure has a cited precedent [3] and no from-scratch control".

### 6. Moderate: the authors' own class-addition comparator is not credited
- Location: M03 paragraph 3; Verdict last clause; Questions.
- Evidence: the paper reimplements García-Salinas et al.'s incremental method. Fig. 5 gives "** indicates p-value < 0.01" for every adapted class, and Table V gives 17.54 ± 1.10 against 44.50 ± 0.27 (Coretto) and 21.54 ± 1.24 against 47.12 ± 0.28 (Track 3). Fig. 6 tests base-class preservation. The review mentions only §I's critique of [3]. Fairness requires reporting the authors' control before criticising it. The gap mirrors the base-decoder gap (21.47 against 45.00, Table III), so it does not isolate the addition procedure (inference).
- Fix: add one clause to M03 paragraph 3: "The authors' reimplementation of [3] reaches 17.54% against 44.50% (Table V), a gap that mirrors the base decoders (Table III) (inference)". Fund it by shortening "Overall accuracy is dominated by the base classes;" to "Five of six classes are base classes;".

### 7. Moderate: the M12 state-of-the-art timing is mislabelled and contradicts the audit
- Location: M12 "State of the art" ("reported in 2022 [8] [later]"); table row M12 "[later]"; extra.json and audit `state_of_the_art.timing: "prior"`.
- Evidence: the 82.6% is a competition result. [8] §1 says the competition "was jointly held with the 9th IEEE Winter Conference on Brain-Computer Interface" (2021), so the result was public before the target's publication in July 2021, although the review article dates from 2022. The text and the JSON disagree. Fairness point: the target was submitted on 13 January 2021, possibly before the test trials were released, and was revised in April and June 2021. The release date of the test labels is unresolved. The organisers also allowed "N-fold cross-validation using all data" for validation ([8] §2.3.4), so folding all 70 trials is within the rules; what is missing is a test-set score.
- Fix: "The best competition entry reached 82.6% on the test trials (five words and phrases, chance 20%, inference) at the 2021 competition, reported in [8]". Make the audit and extra.json timing agree. Say "the paper does not add the test trials in its April-June 2021 revisions" only if the release date can be established; otherwise keep "never scores".

### 8. Moderate: "comparators near chance" is generalised beyond Coretto
- Location: Verdict sentence 4; verdict.json `position` ("margins are over in-house comparators near chance"); claims bullet 2 quote.
- Evidence: on Track 3, Coretto et al. reach 37.24 ± 6.24% against chance 20%, and the smallest margin is 10.86 points (Table III). The quoted claim is truncated before "in Coretto DB" and its first word is capitalised ("Outperformed").
- Fix: in verdict.json, write "near chance on the Coretto words". In the bullet, quote "outperformed the state-of-the-art methods by 23.53% to 27.54% in Coretto DB" in lower case.

### 9. Moderate: the M06 state of the art is the target itself, and the recorded value is not the best later comparator named
- Location: M06 "State of the art"; table row M06; slots.json/extra.json `state_of_the_art` (DDA 34%).
- Evidence: the text says the paper's 45% "heads the 2024 tally", above Biswas and Sinha at 41%, while the recorded state of the art is DDA 34%, which is lower than a later entry the review itself names. Biswas and Sinha 2022 was not read (verification_status). Its 41% comes only through [4]'s Table 1 ("5-fold CV Yes Words 41%"), so the number of words and subjects is unconfirmed.
- Fix: record the best later entry as 41% "(Biswas and Sinha 2022, as tabulated by [4])" and label it as such in the text and table. Alternatively, read that paper and confirm six words, all 15 subjects and per-subject 5-fold CV. Keep DDA 34% as the best read later result.

### 10. Moderate: Cooney's 24.97% is set beside the target as if it were the target under nested CV
- Location: Verdict sentence 3 ("with fixed settings and no stated selection data; nested cross-validation on these words gave 24.97% [5]"); verdict.json `position` ("but with fixed hyperparameters while nested cross-validation gave 24.97%").
- Evidence: 24.97% is for three EEG CNNs (EEGNet, shallow and deep ConvNets) trained per subject with nested-CV hyperparameter search. Cooney's Results give the best mean as "EEGNet (24.90%, std. 1.27%)". The value is not the target's method under nested CV, so the sentence implies a drop it does not show. It does support another point: the target's reimplemented "Cooney et al." comparator gets 18.89% (Table III), below Cooney's own 24.97% (inference).
- Fix: "nested cross-validation of three EEG CNNs on these words gave 24.97% [5], above the 18.89% the paper credits to that work (Table III) (inference)". This is about the same length if "with fixed settings and no stated selection data" moves to M12 or the Questions, which already ask it.

### 11. Minor: the 22.94% pairing is assumed
- Location: "Where the claims outrun", bullet 3 ("the Discussion (§V) gives 22.94% ... for 23.53%").
- Evidence: §V says "an improvement of more than 22.94% ... over baseline methods". "Baseline methods" may include the cross-entropy CNN (45.00 − 22.01 = 22.99), so 22.94 need not be a misprint of 23.53. It matches no Table III difference.
- Fix: "§V gives 22.94%, matching no Table III difference, and 45.00 ± 3.10% for 45.00 ± 3.13%."

### 12. Minor: the conclusion about the ± sits outside the "(inference)" mark
- Location: claims bullet 4 ("so the ± is over which word was added, not over subjects"); verdict.json ("a ± that is not a subject spread").
- Evidence: the support is real but inferred. The population SD of the six Coretto Table IV means is 0.27 and of the five Track 3 means is 0.28, equal to Table V in both datasets. Table V's García-Salinas row (17.54 ± 1.10) is consistent with Fig. 5's per-class bars.
- Fix: move "(inference)" to the end of the sentence. In verdict.json, write "a ± that matches the spread over added words, not over subjects (inference)".

### 13. Minor: process wording in published fields
- Location: md M06 "Usual approach" ("hand-triaged"); md Appendix M03 ("Prior outside the wiki: [3]"); slots.json notes "Inherited from the datasets." (M01) and "Inherited." (M04, M07, M08, M11); `<slug>.json` / extra.json topic notes ("hand-triaged", "Outside the wiki, the target cites ...", "triaged by hand"); audit `scope` "triaged by hand".
- Evidence: the brief bans process notes and "inherited" wording in every published field, JSON included. These notes are published with the topic tables and the slots table.
- Fix: replace "hand-triaged" with "screened for inclusion". Replace "Prior outside the wiki: [3], named through the target's citation" with "Earlier class addition cited by the target: [3]". Replace the slot notes with "Taken from the datasets." / "Same as the datasets' protocol." Change the topic-table note to "The target cites one earlier class-addition study [3]". verification_status may keep the open item.

### 14. Minor: the row's `en` fields are wrong or empty
- Location: `<slug>.row.json` / `<slug>.json` `en`.
- Evidence: `speaker: "Not stated"`, but models are trained and tested per subject ("We evaluated the performance on each subject using 5-fold cross-validation", §III.D). `mode` and `session` say "Not stated" and `task`, `vocabulary`, `key_result` and `limitations` are empty, although the paper gives cued imagined speech, six Spanish words and five English words/phrases, single-session public data, offline.
- Fix: speaker "Subject-dependent (per-subject 5-fold CV)"; mode "Imagined speech, offline"; vocabulary "6 words (Coretto); 5 words/phrases (2020 BCI Competition Track 3)"; key_result "45.00 ± 3.13% (6-class), 48.10 ± 3.68% (5-class)"; task "Closed-set word classification; adding one class".

### 15. Minor: M12 state-of-the-art wording
- Location: M12 "State of the art" ("on five phrases (chance 20%)").
- Evidence: the classes are "hello", "help me", "stop", "thank you", "yes", that is three words and two phrases. Chance is not stated in the quote, and [8] gives no subject-dependence condition next to the 82.6%.
- Fix: "five words and phrases (chance 20%, inference)". This can be merged with Finding 7.

### 16. Minor: audit role labels
- Location: M12 audit `read_fulltext` (pmc-11595501-hybriddl, role "prior"); M03 audit `read_fulltext` (arxiv-2302-05907-liplearner, role "target"); extra.json `papers_read_in_full` (4 entries, while the audits list 7 read pids).
- Evidence: pmc-11595501 is from 2024, so it is [later], not prior. LipLearner is not this review's target. The count of papers read differs between extra.json and the audits.
- Fix: relabel the roles ("later" or "sota-candidate", or "earlier-review read" for appended tables). State in extra.json which reads come from the reused published tables.

## Character budget

The body is at 6,994 of 7,000 characters. Net effect of the fixes:
- Removed: Finding 2 (about −70), Finding 6's shortened clause (about −30), Finding 10's moved clause (about −50), and the second sentence of the M12 state of the art if needed (about −90).
- Added: Finding 1 (about +60), Finding 4 (about +60), Finding 5 (about +90), Finding 6 (about +90).
- If the total still exceeds 7,000, cut the "Directly used" bullet (about −120). Its point is already in the M13 slot note.
