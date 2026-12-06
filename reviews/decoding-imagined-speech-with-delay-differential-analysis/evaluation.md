# Evaluator: a language model separate from the writer

Review evaluated: "Decoding imagined speech with delay differential analysis" (Carvalho et al., Frontiers in Human Neuroscience 18:1398065, 2024, doi:10.3389/fnhum.2024.1398065, first public 2024-05-17).

Findings: 14 (major 1, moderate 6, minor 7).

## Checked and correct

- Version: the three source entries for the target hold the Frontiers/PMC version of record (PMC11140152, published 2024-05-17, received 2024-03-08). No earlier preprint of the target exists in the collection. The window (prior before 2023-11, [concurrent] 2023-11 to 2024-11) fits a 2024-05 first-public date.
- Priors: 60 prior decoders, all dated before 2023-11 (latest: lip-sync imagery, 2023-10). The 33 studies come from the published chance-reference table. Denominators of 60 hold across M03, M06 and M12. The counts match the shared tally (shallow 44, SVM 37, deep 39, nonlinear dynamics 11, DDA 0; held-out-subject term 23; CV 45, chance 37, seeds or repeats 21, validation or nested 16, AUC 2), and each is labelled a pattern match. Findings 5 and 6 cover two labels that are still wrong.
- Same-group prior [2]: Comstock, Lainscsek, Carvalho, Mendes, Fallah and Sejnowski, bioRxiv, dated November 16, 2021. It applies DDA to TMS-EEG while participants "listened to consonant phonemes played aurally and identified each with a button-press response". That is perception, not imagery. Both quoted fragments ("essentially perfect classification", "on all available data") appear verbatim. The 2022 preprint [8] also uses DDA, on TMS-EEG recorded while subjects "listened to and repeated" phonemes.
- Sarmiento et al. 2021 [4]: on the open UNL-CONICET database (BD1, 15 subjects, five vowels), CNNeeg1-1 reaches 65.62% intra-subject (random 70/30 split). Inter-subject it reaches M = 0.5008: the training set is "the data from the other 14 subjects" and the test set is the held-out subject. The task match and the number are correct.
- Van Dyck and Van Hulle [3]: a Research Square preprint posted 2026-05-21, so it is correctly marked [later]. The authors use subject-specific nested 5-fold cross-validation and seven decoders. Their UNL-CONICET data ("Pressel-Coretto et al. (2016)", 15 subjects) are the target's participants. Within-vowel pairs reach a best nCV of 50.6, within-word pairs 50.1, and all 11 targets a best nCV of 13.9 against 9.1% chance. "introduces model-selection leakage" is quoted exactly.
- Belfrouh et al. [7]: 15 subjects and five classes (BCI Competition 2020 Track 3). Zero-shot transfer stays "near the chance level", and accuracy reaches "53.71% at 60-shot". Correct.
- Saha et al. 2019 [6]: the authors "randomly shuffle and divide the data (1913 signals from 14 individuals) into train (80%), development (10%) and test sets (10%)". The target's Table 2 values (C/V 89 and so on) come from that split. Cooney et al. 2020 [5]: in the inter-subject mode, "a single set of HPs is selected for all subjects", and test folds stay per subject. Both labels in the review are supported.
- Every quote in the body matches the target or the cited source exactly. The DOIs of all nine references are correct, including Interspeech.2019-3041 and Odyssey.2026-21.
- Subject-dependent UNL-CONICET 36.8% "untested against chance": fair. Section 3 tests only the SI runs (one-sample t-tests, Bonferroni, alpha 0.0125). No permutation or chance test is reported for the SD accuracies.
- Inconsistencies listed in the review: verified. SD words are 32.0% (Sec. 3), 33.6% (Sec. 6) and 34% (Table 1). Zhao and Rudzicz are 87/82 in Table 2 and "between 80 and 91%" in Sec. 4.
- M13 not reported: the Abstract calls DDA "fast and efficient" and Sec. 2.2 says "computationally fast" and points to "real-time analysis", but no runtime is given. M09 and M10 as not applicable fit an offline benchmark.
- Published tables: M06 imagined-speech-eeg-word-classification, M03 imagined-speech-eeg-cross-subject-calibration and M12 imagined-speech-eeg-split-repetition-and-selection are append-only on top of origin/main. No published key changed. The read lists and used-by lists keep their published entries as an unchanged prefix, and the new entries' quotes appear verbatim in their sources.
- Consistency: the published Saha et al. review already cites this target as [later] work, with subject-independent results not above chance and median AUC 0.81 to 0.87 only subject-dependently. The published deep-metric-learning review uses the target's 34% (Table 1). Both agree with this review.
- Length: the body is within 7,000 characters. No CJK characters, model names or process wording appear in the body, claims, plan, notes, slots, verdict, references or audit entries, except where findings 12 and 13 say otherwise.

## Findings

### 1. Major: the "consistently" rebuttal attacks a claim the authors did not make, and misses the real problem

- Location: Verdict, last sentence. The same point is made in verdict.json "position" and the row's "expert_take_long".
- Evidence: the full sentence in Section 4 reads: "Overall, the DDA approach has been shown to consistently perform above chance levels, with median AUC values ranging from 0.76 to 0.9 across participants." It concerns subject-dependent median AUCs. The authors report the subject-independent failure themselves: Sec. 3 ("The latter resulted in near-chance accuracies"; "the models are not generalizable across participants"), Sec. 5 ("This would be a considerable limitation") and Sec. 6 ("did not generalize"). Answering the claim with the SI runs turns the authors' own caveat into a finding of the review. The real defects are elsewhere. The range 0.76 to 0.9 appears nowhere else: Sec. 3 gives 0.81 to 0.87 and Sec. 6 gives 0.82 to 0.88. The UNL-CONICET SD AUCs are 0.64 to 0.67 (Sec. 3) and have no chance test, so "consistently above chance" is unsupported for that dataset.
- Fix: quote the sentence in full and drop the SI argument. State that 0.76 to 0.9 matches neither Sec. 3 (0.81 to 0.87) nor Sec. 6 (0.82 to 0.88). State that UNL-CONICET SD (AUC 0.64 to 0.67) carries no chance test. Credit the authors' SI caveats with their section numbers.

### 2. Moderate: "stay at chance" leaves out the one SI condition that the authors report as different from chance

- Location: Verdict ("Leave-one-participant-out models (M03) stay at chance"); M03 paragraph; verdict.json "short" ("subject-independent runs at chance"); the row's key_result.
- Evidence: Sec. 3 says that "all SI results except the 4 s window for words (p = 0.008) were not significantly different from chance". That p is below the stated alpha of 0.0125. The 17% in Table 1 sits barely above 16.67% chance.
- Fix: write "at or near chance (one of four UNL-CONICET SI conditions, words with the 4 s window, differs from chance at p = 0.008; Sec. 3)". Keep the comparison with Sarmiento's 50.08%.

### 3. Moderate: the comparator-label critique names two studies where the evidence supports three, and its wording on Cooney is imprecise

- Location: M12 paragraph and Verdict ("its tables mark two comparators that test seen subjects as not subject-dependent").
- Evidence:
  - Table 1 lists Cooney et al. 2020 twice, with SD "Yes" (30%/24%) and with SD "No" (30%/25%). Only the "No" row, which is the inter-subject hyperparameter mode, is wrong. The review says Table 1 "marks Cooney et al. 2020 as not subject-dependent", which overstates the error.
  - Table 2 marks Rusnac and Grigore 2022a (Sensors 22:4679, 4-fold CV, 37%) as SD "No". That paper builds "a subject's shared system" over eight subjects, and "50% of the timeframes from each recording were randomly distributed in the training set and 50% in the testing set". It therefore tests seen subjects, and even seen recordings. The paper is in the review's own population (Appendix: "CNN architectures and features 2022").
  - Saha et al. call their own pooled split "subject-independent classification" in their abstract. The target's "No" repeats the source's label, and the review should say so.
- Fix: write "Table 1's inter-subject row for Cooney et al. 2020" and add Rusnac and Grigore 2022a as a third comparator, citing it. Note that Saha et al. label their pooled split subject-independent themselves.

### 4. Moderate: the Appendix count of target-cited decoders "not in the population" is wrong

- Location: Appendix, first paragraph ("15 decoders on its two datasets that are not in the population").
- Evidence: Rusnac and Grigore 2022a is in the population as "CNN architectures and features 2022" (the PMC9268757 entry), yet the tally also lists it among the 15 outside the population. The correct number is 14.
- Fix: change 15 to 14. Make sure the same study is not counted both inside and outside the population.

### 5. Moderate: the nonlinear-dynamics count (11) is inflated by cross-entropy loss and is stated as use

- Location: M06 "Usual approach" ("11 nonlinear-dynamics features such as entropy"); Appendix M06 line; extra.json nonlinear_dynamics_prior.
- Evidence: the term "entropy" counts at three mentions, and loss functions match it.
  - Saha et al. 2019 mentions entropy four times, all as cross-entropy.
  - Lee et al. 2020 (length-wise) has six cross-entropy hits among seven.
  - Sarmiento et al. 2021 uses entropy only as "cross entropy loss" and as "transfer entropy" in related work.
  These are CNN decoders without nonlinear-dynamics features. The sentence says the 11 "use" such features. Unlike the M03 and M12 lines, it does not call the count an upper bound.
- Fix: exclude "cross-entropy" and "cross entropy" from the term and retally, or relabel the count as an "entropy-term mention count, upper bound". Change "use" to "carry the term".

### 6. Moderate: the M03 usual design of 37 is the complement of a match, but it is shown as a pattern-matched design

- Location: M03 "Usual approach" ("37 of the 60 priors train and test within subjects only"); 13-component table "Per-subject training only (pattern match 37)"; slots.json M03 (field "Per-subject training only", matched 37, tier "pattern match"); extra.json usual_approach "per-subject training and testing only".
- Evidence: the tally takes 37 as the 60 priors minus the 23 with a held-out-subject term. A study without such a term may still pool subjects on a shuffled split, as Rusnac and Grigore 2022a do (finding 3). That is neither per-subject training nor held-out-subject testing. The 37 is therefore not a count of studies matching a per-subject-only pattern.
- Fix: relabel the count as "no held-out-subject term 37 of 60 (derived complement of an upper-bound term count)" in the body, table and slots. Use that design name, or set matched to null and keep 23 of 60 as the stated count.

### 7. Moderate: the Kara One window "inconsistency" is not shown, and the actual inconsistency is missed

- Location: "Where the claims outrun the evidence", third bullet ("The Kara One epoch is 500 ms, the sliding window 700 ms (Sec. 2.2)").
- Evidence: Sec. 2.2 describes two separate approaches. The first is a single epoch (4 s for UNL-CONICET, 500 ms for Kara One). The second is a 700 ms sliding window with 50% overlap. Kara One's imagined-speech period is 5 s (Sec. 2.1), so a 700 ms sliding window need not conflict with a 500 ms single epoch. The real contradiction is in the captions of Figures 3, 4 and 6. They label the Kara One single-window condition "4 s single window" / "4 sec single-window approach", while Sec. 2.2 gives 500 ms.
- Fix: replace the bullet with "Sec. 2.2 gives a 500 ms single epoch for Kara One, but Figures 3, 4 and 6 label it 4 s." Keep the question "Which window produced Tables 1 and 2?"

### 8. Minor: sharper numeric inconsistencies are missing

- Location: "Where the claims outrun the evidence", second bullet.
- Evidence:
  - Sec. 6 gives "36.7% (vowels)" against 36.8% in Sec. 3. Its "33.6% (words)" equals the Sec. 3 sliding-window vowel accuracy (33.6%), which suggests a transposition. The 34% for words in Table 1 matches neither window (29.8% or 32.0%).
  - Bakhshali et al. 2020 is 87 (C/V) and 84 (/uw/) in Table 2 but "86 and 83%" in Sec. 4.
  - Sec. 4 lists Sarmiento et al. 2021 among the "few exceptions" where inter-subject does not trail intra-subject, yet its own figures are 65.6% intra and 50.0% inter.
- Fix: add these in one sentence within the character budget.

### 9. Minor: the permutation-split bullet ignores what Section 2.3 does state

- Location: "Where the claims outrun the evidence", first bullet; first question for the authors.
- Evidence: Sec. 2.3 states that "non-connected trials across channel triples are used for training ... and validation, and time-connected trials are used as a test set". The captions of Figures 1 to 4 repeat the split. What remains unclear is whether the time-randomised permutations come from the same recorded trials that form the connected test set.
- Fix: write "Sec. 2.3 separates non-connected (permuted) training trials from time-connected test trials, but does not say whether the permutations come from the test trials' recordings; if they do, the SD test is not held out (inference)."

### 10. Minor: some of the authors' own caveats and comparisons go uncredited

- Location: M03 paragraph; M06 paragraph.
- Evidence:
  - The target reports Sarmiento's result itself ("65.6 and 50.0% for intra- and inter-subject classification", Sec. 4). The review presents the gap to 50.08% as its own comparison.
  - Sec. 5 offers two explanations for the SI failure: delay specificity, and the possibility that "the assumptions from DE-DDA of dynamical similarity between trials are no longer valid". It calls this "a considerable limitation". The review gives only the first.
  - Sec. 4 states that "Investigating the possibility of overfitting and leakage is therefore needed", and Sec. 5 lists healthy-only participants as a limitation.
- Fix: credit Sec. 4 for the Sarmiento comparison and the leakage caveat, and Sec. 5 for both SI explanations, with section numbers.

### 11. Minor: the Van Dyck and Van Hulle dataset count is understated

- Location: M12 "State of the art" ("seven datasets"); 13-component table M12 ("One nested protocol over seven datasets"); reference [3] note ("UNL-CONICET, Kara One and five other datasets").
- Evidence: the abstract says "seven public and two in-house imagined-speech EEG datasets".
- Fix: write "nine datasets (seven public)" or "seven public datasets".

### 12. Minor: verification_status contains process wording, not open items

- Location: extra.json and the row's verification_status open_items.
- Evidence: the field names the sources from which two papers' values were taken rather than listing open questions. This is process narration.
- Fix: replace it with substantive open items. Examples: whether the permuted training trials share recordings with the connected test trials; which window produced Tables 1 and 2; the Kara One class shares.

### 13. Minor: process wording in the Appendix M03 line

- Location: Appendix, M03 entry (the phrase after [[7]](#ref-7) naming where the reference came from).
- Evidence: the phrase says where the reference came from, not what it shows. The source supports the cited value (53.71% at 60 shots; zero-shot "near the chance level"; 15 subjects).
- Fix: write "Read: [4], [3], [7]."

### 14. Minor: the M06 precedent discussion omits DDA classification on other signals that the paper itself cites

- Location: M06 paragraph and Verdict ("the group had used it on phoneme-perception EEG").
- Evidence: Sec. 2.2 cites DDA detection and classification work on ECoG/iEEG and scalp EEG: Lainscsek et al. 2017 on seizures; 2019a to c, including schizophrenia EEG; and 2021. Published reviews count precedents from any signal when judging novelty. Adding these supports the standard verdict on M06.
- Fix: add one clause stating that the paper itself cites DDA as an established classifier feature on intracranial and scalp EEG (Sec. 2.2).
