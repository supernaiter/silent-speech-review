Evaluator: a language model separate from the writer

Target checked against the bioRxiv v1 text and PDF in the wiki (`papers/doi-10.1016-j.clinph.2026.2111940/source/sc_text.txt`, `sc.pdf`; Table 1 read from PDF p. 3). Comparator checked: Berezutskaya et al. 2023 (`papers/doi-10.1088-1741-2552-ace8be/source/text.txt`), Duraivel et al. 2023, Salari et al. 2019, Kellis et al. 2010 (the matching passages). DOIs and the target's volume and article number checked against Crossref (all match; Crossref gives the print issue as 2026-10, the "online 2026-06-01" date could not be confirmed there).

## Findings

1. **major: standing "below the best" compares across conditions.**
   Text at fault: Verdict sentence 1 "below the 92%-100% word identification the same group reached on five of the same participants through speech reconstruction with full grids [2]; that remains the reference on this word set today"; `verdict.json` standing `at_publication: "below the best"`, `prior_best`/`today` 92-100%; `short` "below the group's earlier 92-100%"; M08 state-of-the-art cell "[2] (2023): 92-100%, same 12 words, 5 of the same participants, full grids".
   Evidence: in Berezutskaya 2023 the 92-100% comes from "a linear logistic regression classifier ... trained on target audio spectrograms per subject and tested on corresponding reconstructions from the test set per subject and model (including optimized and non-optimized versions of each model)", i.e. both the reconstruction model and the word classifier are trained with the participants' audio, and the figure is a range over 5 subjects × 3 architectures × optimized/non-optimized, on one "test set of 12 words" per subject. The target trains a label-only SVM on neural features, reports a median ± MAD over 8 participants and 10 folds. Berezutskaya's own label-only control on the same data is the matched condition: "For reference, we retrained each logistic regression on brain input rather than audio spectrograms and tested it on the same test set of 12 words", with "larger variance in word classification accuracy across subjects" and values only in its Fig. 5a. The review's own `basis` concedes "rather than a label-matched one". Format rule: state-of-the-art cells only for the same task and condition.
   Fix: set `at_publication` to "no shared measure" (`prior_best`/`today` null), or, if Fig. 5a of [2] is read, compare against its brain-input classifier on the overlapping five participants with that condition named. Rewrite Verdict sentence 1 and `short` accordingly (e.g. lead with "76% from the best 32-electrode subgrid vs 75% from the full grid on 12 overt Dutch words; no earlier footprint result on this task"). Set the M08 state-of-the-art cell to "–". If [2] stays in the text, name it as audio-trained reconstruction, not a like-for-like word classifier.

2. **major: test-fold selection is an inference stated as fact in the heading, table, `short` and LinkedIn text.**
   Text at fault: heading "### M12 Evaluation: footprint chosen on the scored folds"; slots M12 choice "Best 4x8 placement per test fold"; `short` "the subgrid is picked per test fold"; linkedin.txt "the best 4x8 placement is picked per test fold".
   Evidence: the paper never names the data used to pick each fold's subgrid. Sec. 2.6: "each of the 10 folds could yield a different best-performing subgrid based on classification performance"; Sec. 3.3: "The median classification accuracy of the best-performing subgrids across cross-validation test sets was 76±16%"; Fig. 9 caption: "Individual 32-electrode subgrids across 10 cross-validation test folds". By contrast Sec. 2.5 names "a validation set" for the SVM constant and Sec. 2.7 names "the highest accuracy on the validation set" for the RFE step. The reading that selection used the test repetition is well supported but remains a reading; the writer's own `extra.json` open item says so. The Verdict sentence ("not said to be chosen on the validation repetition") words it correctly; the other places do not. The M12 section is justified: it undoes the named conclusion in the Abstract ("a 32-electrode ECoG grid placed optimally can be sufficient") and Sec. 5 ("can match the word classification accuracy of larger grids"). The `behind` verdict holds under the "best comparable work" yardstick (4 of 24 earlier decoders state a training-only choice; Salari 2019 read) but only on this reading; otherwise the target falls into the modal "selection data not stated" category shown in its own table row, which would make it `not_reported`.
   Fix: heading "footprint scored on the folds that select it" → e.g. "footprint selection data not stated; reported as best per test set"; M12 choice "Best 4x8 placement per fold; selection data not stated (reported on test sets)"; `short` and LinkedIn "the subgrid appears to be picked on each test fold". Add the Fig. 9 caption as evidence in the M12 section, and say in one clause that the `behind` verdict rests on the Sec. 3.3/Fig. 9 wording.

3. **minor: `<!--calc-->` covers an unquantified claim.**
   Text at fault: "a 1-point lead at p = 0.22 (Sec. 3.3) sits inside that bias<!--calc-->".
   Evidence: the size of the best-of-placements bias is not computed anywhere; only the placement count (10 to 58) is arithmetic. That count is correct against Table 1 (8x16 grids: 4,896 subgrids, 58 placements of a 4x8 block; 8x8: 1,296, 10; 10x10: 3,025, 42).
   Fix: keep `<!--calc-->` on the placement count; reword the second clause as an inference ("a maximum over 10 to 58 placements scored on about 12 trials can by itself exceed a 1-point lead") without the marker, or compute an expected maximum.

4. **minor: M12 and M05 use different denominators without a stated reason.**
   Text at fault: "Of the 24 earlier subset decoders through 2021 ..." (M12) vs "Of 41 earlier channel-subset speech decoders" (M05); Appendix "Of the earlier 24, 4 state a training-only subset choice ...".
   Evidence: the 17 priors first public 2021-12 to 2024-08 (including Duraivel 2023 and several HD-ECoG decoders) are not classified for selection data. Lesson: same denominators across slots or justify in the Appendix. M12 text also omits the 4 "other" so its counts sum to 20 of 24.
   Fix: classify the 17 for selection data, or state in the Appendix why M12 is counted on the 24 only and add "4 other" to the M12 sentence.

5. **minor: Kellis 2010 cited as precedent without its own selection flaw.**
   Text at fault: "A subset already beat a full array on spoken words: the five best of 16 micro-ECoG electrodes gained up to 20 points (48% on ten words) [5]".
   Evidence: the topic table records Kellis as "single-channel ranking (five best electrodes by accuracy); selection off test data: on scored data, stated" (Kellis Sec. 3.3: electrodes "with best overall accuracy"). It is one of the 2 "scored data" cases the M12 section counts against.
   Fix: add "chosen on the scored data" so the precedent does not read as a clean result.

6. **minor: "Each fold scores 12 trials (Sec. 2.5)".**
   Evidence: Sec. 2.2 says repetitions per word varied "between 7 and 12 for P1, P3, P7 and P8", so not every fold holds exactly 12 trials.
   Fix: "Each fold scores at most about 12 trials".

7. **minor: the size selection is also data-driven and is not raised.**
   Evidence: the 32-electrode size comes from the top ten of up to 4,896 subgrids per participant (Table 1), trained "without hyperparameter optimization", with no selection data named (Secs. 2.6, 3.3, Fig. 5); the RFE cap of 32 inherits it (Sec. 2.7). The review's "What survives is the electrode count" (Verdict) and "validation-selected feature elimination does support about 23 electrodes being enough" (LinkedIn) rest partly on this.
   Fix: one clause in the M12 section or "claims outrun" list noting that the 32-electrode cap was itself chosen on accuracy over all subgrids.

8. **minor: question already answerable from the paper.**
   Text at fault: "How many 4×8 placements did each participant's grid allow (Table 1)?"
   Evidence: Table 1 gives grid shapes and subgrid counts (P6 8x8, P7 10x10, others 8x16), from which the placements follow (10, 42, 58), as the review itself computes.
   Fix: drop the question or replace it with "Was each fold's subgrid chosen on the validation repetition or the test repetition?" merged into question 1 (already there).

Checked and correct: M05 count 2 of 41 contiguous sub-array sweeps (Salari 2019 searchlight "1 × 1, 2 × 2, 3 × 3 ..."; Duraivel 2023 "2 × 4 up to 8 × 16"), both prior, Duraivel not cited by the target; no further contiguous-footprint speech decoder found among wiki texts mentioning subgrids (the 2025 micro-ECoG coverage study is motor decoding). Numbers 76±16%, 75±17%, Z = -1.2, p = 0.22, 80±20%, 23±8, p = 0.04, 40-100%, 21% (P1), P7 tie, 325-561 mm²; quotes from Secs. 2.6, 3.3, 4; DOIs of [1]-[5]; prior/concurrent window (target first public 2025-03-13); body about 6,700 characters; English; no pipeline words before the Appendix. LinkedIn text otherwise matches the review.

8 findings: 2 major, 6 minor.
