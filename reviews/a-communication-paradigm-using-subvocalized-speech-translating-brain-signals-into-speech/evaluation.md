# Evaluator: a language model separate from the writer

Review evaluated: "A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech" (Mohanchandra and Saha, Augmented Human Research 1:3, 2016, doi:10.1007/s41133-016-0001-z). Date of evaluation: 2026-12-05.

Findings: 20 (High 3, Medium 9, Low 8).

## What holds

- Version: the source text is the published article itself (received 2016-06-04, accepted 2016-09-14, published online 2016-10-10); first public 2016-10 is correct, so prior means before 2016-04 and [concurrent] 2016-04 to 2017-04. Yoshimura 2016-05 and Min 2016-12 are correctly [concurrent]; arXiv 1705.07771 is correctly [later].
- The ledger prior set of 3 (Suppes 1997, Deng 2010, Torres-Garcia 2012) agrees with the published tables and reviews at that date: the vowel-imagery ELM review (prior before 2016-06) counts the same 3 plus Yoshimura 2016-05, and the covert-vowel cortical-current review published today (prior before 2015-11) counts the same 3 scalp-EEG decoders plus 4 ECoG ones. No further pre-2016-04 scalp-EEG closed-set covert-speech decoder exists in the wiki ledger. The target itself is marked [concurrent] (excluded) in the M06 and M12 published tables, which is consistent with those tables' own targets.
- Every DOI in the reference list resolves on Crossref to the stated title, authors, venue and year (target vol. 1, issue 1, article 3).
- Zhang et al. 2026 values are exact in the source: 27.26% ± 6.97% (SD) over 57 participants, leave-one-block-out within participant, linear SVM, 20% chance; within-block permutation null 20.01% (95% CI 18.86 to 21.14%); leave-one-participant-out 20.56% ± 3.62%. Xiong et al. 2025 values are exact: 13 valid subjects, intelligibility of each word above 90%, DTW frame-order correction against reference speech, random presentation order.
- The Torres-Garcia quotes in the notes and in the appended table entries ("to interpret the signals to recognize five unspoken words of the Spanish language", "We have recorded EEG signals from 21 subjects", "above chance for five classes, which is 20%", "Accuracy percentages for each classifier obtained after 10-folds cross validation on the data of each subject.", "uses a 5 words vocabulary, EEG signals from seven subjects were recorded", and the four-classifier sentence) all occur in its text once ligatures and line-break hyphens are normalised. Suppes and Deng quotes also match (one quotation-mark exception, L7).
- Target facts checked against the article: Eq. (19) defines per-word accuracy with TN; Table 3 accuracies 0.80, 0.76, 0.80, 0.92, 0.60 and recalls 0.60, 0.40, 0.20, 0.60, 0.40 (mean recall 0.44); Results give 60 to 92%, Conclusion "80–92 %"; Table 2 Feature 1 means 143.12 to 807.84 with SDs 0.09 to 0.34 over 50 trials; FPZ 0.6193 is the largest PRF-1 coefficient (F2 0.5587, FZ 0.5202); only blinks removed; Fig. 5 is subject 1 only; two sessions of 25 trials per word, random fivefold split. All exact.
- The appended topic-table entries keep the current published version (after today's wording cleanup) unchanged as a prefix: every earlier field, decision, read entry and used_by value is preserved, and no old wording is reintroduced. One exception in form is in L6.
- Body length 6,964 characters (limit 7,000); the gate passes with 0 FAIL and 1 WARN (read count, caused by the reused tables). Any fix below that adds text must be offset by cuts.

## Findings

### 1. High: "all 3 prior scalp-EEG covert-speech decoders" states a ledger count as if it were the whole field
- Location: Verdict sentence 1; M04, M06 and M12 "Usual approach" lines; Appendix ("0 unclassified").
- Evidence: the 3 are the ledger priors. The target's own Table 4 and Related Work cite four more pre-2016-04 scalp-EEG covert-speech decoders: DaSalla et al. 2009 (imagined vowels), D'Zmura et al. 2009 and Brigham and Kumar 2010 (imagined syllables /ba/ and /ku/), Porbadnigk et al. 2009 (five unspoken words, 45.50%). The Appendix names them but leaves them out of every denominator while stating "0 unclassified". The published vowel-imagery ELM review handles the same situation by labelling such cited priors "unclassified" in its counts. For M04 the target's Table 4 describes all four as covert tasks, so M04 can be counted from the target's description (labelled); for M06 and M12 the target gives no method, chance or per-subject information, so those four are unclassified.
- Fix: write "all 3 ledger priors" in the Verdict and the Usual approach lines, and add to the Appendix: "plus 4 cited by the target (Table 4), all covert tasks by the target's description (M04: 7 of 7 cue covert production, 4 by citation); for M06 and M12, 4 unclassified". The M12 behind verdict still stands on the 3 ledger priors (see L3).

### 2. High: two M12 design counts are wrong (held-out subject, within-subject split)
- Location: Appendix, M12 paragraph ("within-subject trial split 2; ... held-out subject 0"); the same counts in the component-review JSON and in the entry appended to the published M12 table.
- Evidence: Suppes 1997 has a section "Subject-Independent Predictions": prototypes of one subject classify test samples of another ("using S1 O/E prototypes, 16 S2 E/O samples were correctly classified ... The three results of 16, 16, and 18 are significant at the 0.01 level"), which is a held-out-subject test. Deng 2010 Sec. 2.7: "Trials were randomly partitioned into a testing set and a training set", a within-subject trial split. Correct values: within-subject trial split 3 of 3; held-out subject 1 of 3 (Suppes, three subject pairs, best sensor); held-out session 0 of 3.
- Fix: correct the counts in all three places. The M12 state-of-the-art sentence on held-out participants [6] stays, but no longer contrasts with "0".

### 3. High: banned process wording in a published JSON field
- Location: verification_status, "quotes" field, in the component-review JSON and the extra JSON that feeds it.
- Evidence: the field reads "... Torres-Garcia 2012 quotes matched" followed by a banned two-word phrase for manual matching. It is also a process note.
- Fix: replace the field with a plain status, for example "all quotes found in their source texts", or drop the field.

### 4. Medium: the Verdict says the paper does "neither" (chance nor per-subject); the paper does reference chance
- Location: Verdict sentence 3 ("the paper does neither"); also verdict.short ("no chance level").
- Evidence: Results, Fig. 7: "An ROC curve of Fig. 7 reflects that the performance of the proposed BCI model is better than chance level." The M12 body already credits this ("The paper offers only 'better than chance level' from an ROC curve").
- Fix: "the paper gives no chance value or test and no per-subject accuracy". verdict.short can stay, as "no chance level" there means no level is stated.

### 5. Medium: the novelty claims are quoted in part, and the refutation rests on the reviewer's equating of subvocalization with silent saying without saying so
- Location: Verdict sentence 2; M04 body ("Nobody has reported about decoding a complete meaningful word" (Related Work)); Where the claims outrun the evidence, item 1.
- Evidence: the full Related Work sentence is "Nobody has reported about decoding a complete meaningful word using EEG signals during subvocalized speech production, so we claim that the present work is novel." The Abstract claim is "The current work is considered to be the first to utilize the subvocal verbalization for EEG-based BCI in speech communication." Table 4 labels Suppes and Porbadnigk "Speech imagery", and the authors separate imagery from subvocalization (Introduction). The direct internal contradiction is a different sentence: "And the noninvasive teams are able to decode only the phonemes and syllables" (Related Work) beside Table 4 rows for silently spoken words [2] and five unspoken words [3]. The case that the Abstract claim fails needs the definitional step: Suppes asked subjects "to silently 'say' the word immediately after seeing it", and the target's own data section says the subject "talks silently in his mind".
- Fix: quote both claims in full (the rule asks for claims in full), state the phonemes-and-syllables sentence as the contradiction with Table 4, and give the definitional argument in one clause. Net length can be held by cutting Where-the-claims item 1, which repeats the Verdict.

### 6. Medium: "level with [3]" compares across metrics and protocols, and rests on a number known only through the target's citation
- Location: M12 body ("Five-class accuracy is mean recall, 0.44 (inference), level with [[3]]").
- Evidence: the 45.50% is known only through the target's Table 4. The title of [3] ("impact of temporal effects") concerns block-order effects on such rates, so its protocol differs from the target's. The overreach to flag is the authors' own: "The classification accuracy varied between 60 and 92 %, which appreciably is good compared to the results given in Table 4" (Results and Discussion) sets one-against-rest accuracy beside five-class rates.
- Fix: replace "level with [3]" with the authors' comparison: "the authors compare 60 to 92% one-against-rest accuracy with five-class rates such as 45.50% [3] (Table 4)".

### 7. Medium: known-item recall reported for the published tables, not for this target's computed seeds
- Location: Appendix, M04 ("Known-item recall of the published table 1.0"), M06 (0.4), M12 (0.0).
- Evidence: the values computed for this target are M04 0.64 (7 of 11), M06 0.09 (1 of 11) and M12 0.09 (1 of 11). The seeds are the target's cited works, mostly intracortical and ECoG speech decoders (Brumberg, Guenther, Mugler) outside the scalp-EEG setting, which explains the low values. The published M12 table's own recall of 0.0 misses Suppes 1997, one of the three deciding priors here, so the published-table figure tells the reader nothing about this review's population.
- Fix: report the computed values with one clause on the seeds ("seeds are the target's cited works, 4 of 11 intracortical or ECoG, outside the setting"), or drop known-item recall from the Appendix. Report every repetition figure the same way.

### 8. Medium: the M06 state-of-the-art line omits the condition that matters at the decoder step
- Location: M06 "State of the art" ("... with a linear SVM, leave-one-block-out, chance 20% ... The split separates them, not the classifier.").
- Evidence: Zhang et al. classify broadband source-localized activity, 148 ROIs by 150 time points, 22,200 features per trial (Results, Phrase classification), not hand-crafted variances. The two differ in features as well as in split, so "The split separates them, not the classifier" is not supported as written.
- Fix: add "on source-localized EEG time courses (22,200 features)" and change the last sentence to "Features and split both separate them; the classifier family does not."

### 9. Medium: the M06 leakage point is aimed at the wrong step; the feature count was picked on accuracy
- Location: M06 body ("Whether the projection was fit on training folds is not stated (Feature Selection)."); What the field needs next (M06); Questions 2.
- Evidence: Table 2 and the Results give the features as variances per trial ("An optimal number of coefficients, contributing to 99 % of the variance, were selected as features for each trial"), so a per-trial decomposition needs no cross-trial fit. What the text does state is a selection on test results: Fig. 6 plots classification accuracy against the number of features for word 1, and "the classification accuracy increases as the number of features increases and remains constant after the fourth value. So in the current work, only four discriminating features are used" (Results and Discussion). No nested selection is described.
- Fix: keep the question whether the PRF basis was shared across trials, and add the Fig. 6 point: the number of features was chosen on classification accuracy, without nested folds.

### 10. Medium: the authors' own statements on EMG and on their limits are not credited
- Location: M04 body and What the field needs next (M04); Where the claims outrun the evidence, last item.
- Evidence: the Introduction says "One of the main techniques for studying subvocalization is electromyography" and also defines subvocalization as "the subconscious motor activity that occurs during speech without the presence of a sound wave", which conflicts with "without moving any speech articulators" in the same paragraph. The Conclusion concedes "an accurate mechanism to capture the subject's focus is required", the low signal-to-noise ratio and recording "in a restricted atmosphere"; the Introduction calls the study "a preliminary investigation". The review credits only "needs improvement".
- Fix: in M04, say the authors themselves name EMG as the main technique for studying subvocalization and give a motor definition, yet record none. This is the strongest form of the muscle confound and fits in one sentence. Add the focus-mechanism concession next to "needs improvement".

### 11. Medium: the M04 state of the art (microphone check) is weaker than the 1997 EMG control and drops Zhang's own caveat
- Location: M04 "State of the art" and the 13-components row.
- Evidence: Zhang et al. state "we did not record electromyography or use laryngeal sensors" and "a microphone cannot bound articulator movement below its noise floor" (Discussion; Results). For a claim about subvocalization, a muscle-level check matters, and Suppes 1997 recorded EMG during internal speech [2]. The "57 participants" figure belongs to the EEG cohort; the text gives no participant count for the microphone analysis of the covert blocks (valid overt audio n = 53).
- Fix: "Zhang et al. (2026) [later] show no audible production by microphone in covert blocks but record no EMG; the muscle-level check remains Suppes's 1997 EMG [2]". Drop "in 57 participants" from the microphone clause, or attach 57 to the EEG cohort.

### 12. Medium: process notes in the plan file
- Location: plan file, "dropped_from_draft" (for example "design regex in key=value form matched 0 papers"; "usual approach from 2 slot-filled papers").
- Evidence: the plan file must carry no process notes. These entries describe our search mechanics, not the field.
- Fix: remove the "dropped_from_draft" block, or reduce it to a neutral reason per slot ("compared under M04 and M12"; "argued from the M06 population").

### 13. Low: Table 3 is internally inconsistent, which affects the 0.44 calculation
- Location: M12 body; Where the claims outrun the evidence.
- Evidence (inference): on a balanced test set, per-word accuracy equals 1 − [(1 − recall) + recall × (1 − precision)/precision]/5. Rows 1 to 4 reproduce 0.80, 0.76, 0.80 and 0.92 exactly. Word 5 (recall 0.40, precision 0.20) implies 0.56, not the reported 0.60. Summed false negatives (2.8 per 10 test trials per word) and false positives (3.0) differ, so the five rows cannot come from one confusion matrix. The ratios fit 10 test trials per word, one fold of 250 trials, rather than three pooled subjects.
- Fix: add one bullet: "Word 5's accuracy (0.60) does not follow from its recall and precision (0.56 on a balanced set), and false negatives and positives do not balance (Table 3) (inference)". Also add a question on whether Table 3 is one fold.

### 14. Low: the trivial-baseline point can be stated more strongly, and "80–92 %" drops two rows
- Location: Verdict; M12 body; Where the claims outrun the evidence, item 2.
- Evidence: the 0.80 constant baseline equals words 1 and 3 and exceeds words 2 (0.76) and 5 (0.60); only word 4 (0.92) beats it. "80–92 %" (Conclusion) drops 0.76 as well as 0.60.
- Fix: "only word 4 exceeds it" in M12; "drops 0.76 and 0.60 (Table 3)" in item 2.

### 15. Low: the behind rule is stated tersely, and the choice of Deng as best comparable is not argued
- Location: M12 body ("Rule for behind: 3 earlier ledger papers; best comparable work [[4]].").
- Evidence: the rule is met (3 of 3 ledger priors give per-subject results and a chance value; the target gives neither a chance value nor per-subject accuracy), but the sentence does not name the condition. Suppes [2] is the closer design (whole words, silent saying, EMG, 1/7 test, per-subject and cross-subject results) and is the review's main counterexample elsewhere; why Deng is "best" is not said.
- Fix: "Behind: 3 of 3 earlier ledger papers report per-subject accuracy against a stated or tested chance level, which the target does not; best comparable work Suppes 1997 [2]" (or justify Deng in a clause). Add the 4 cited priors as unclassified (Finding 1).

### 16. Low: the M08 state-of-the-art line lacks the deciding conditions
- Location: M08 "State of the art".
- Evidence: the rule asks for vocabulary, speaker dependence and online or offline status. Xiong et al. synthesise a small closed set of Chinese words, per subject, offline, and the output is DTW-corrected against reference speech of the same word before scoring.
- Fix: add "closed set of Chinese words, per-subject, offline".

### 17. Low: the [later] top ledger value carries an unresolved metric label in its source
- Location: M06 "State of the art" ("99.67% on four words (2022)").
- Evidence: Table 6 gives average accuracy 99.67% and F-score 99.66% for the all-subject scheme; the Abstract reverses the labels (F-score 99.67%, accuracy 99.66%).
- Fix: write "99.66 to 99.67%" or "(Table 6)".

### 18. Low: appended table entries without a consumer label, and one field added to an earlier entry
- Location: appended read entries in the M04 and M06 topic tables; the target's candidate row in the M04 table.
- Evidence: the appended M04 read entry for Yoshimura 2016 carries role "prior" and no used_by; for this target Yoshimura is [concurrent], and the review does not use the entry. The appended M06 entry for Wei 2022 (Table 6 row) also has no used_by. In the M04 table the target's existing candidate row gains "decision: include, reason: target". Nothing published is overwritten, but the addition changes an earlier entry rather than only appending.
- Fix: add used_by to both entries and mark the Yoshimura role relative to this review ([concurrent]), or remove the entry. Accept the candidate decision only if adding decisions to undecided rows is allowed.

### 19. Low: quotation marks and a name differ from the sources
- Location: notes and the appended M04 read entry (Suppes quote); the component-review JSON and appended notes ("DZmura").
- Evidence: the Suppes source has curly quotation marks around say ("silently “say” the word"); the stored quote has straight ones, so it is not character-exact. "DZmura" lacks the apostrophe (D'Zmura).
- Fix: copy the source characters; write D'Zmura.

### 20. Low: one quote location is imprecise
- Location: Where the claims outrun the evidence, item 4 ("these channels alone is just sufficient" (Table 1)).
- Evidence: the sentence is in the Feature Selection text that discusses Table 1, not in the table.
- Fix: "(Feature Selection, on Table 1)".
