Evaluator: a language model separate from the writer

# Evaluation: The LightGBM-based classification algorithm for Chinese characters speech imagery BCI system (doi-10.1007-s11571-022-09819-w)

Sources checked: the target as stored in the collection (PMC10050290 article page; Tables 1-5 taken from article.xml, sha256 e6cfa836...), Van Dyck & Van Hulle 2026 (Research Square, Table 2, Results and Supplementary Tables 3-4), and the DOIs of all 14 references (registry lookup). Wang et al. 2013 (BSPC 8(6):901-908) is closed access and its abstract is not deposited. Its values could be checked only as the target reproduces them. A search of the collection and the web found no other paper reporting results on the Wang 2013 recordings. Tong et al. 2023 (J Med Biol Eng, 10.1007/s40846-023-00798-9) uses a different eight-subject Chinese silent-reading paradigm and is not a matched result.

Recomputed from the target's tables (all <!--calc-->):
- Table 2, Wang means: 83.97 / 83.22 / 66.87. These match the per-subject columns. Target means: 89.21 / 87.37 / 75.19.
- Tables 3-5 accuracy means: LightGBM 89.62 / 87.57 / 75.75. Best baselines: SVM 81.16, SVM 80.09 and ELM 69.46. Margins: 8.46 / 7.49 / 6.29.
- Smallest per-subject margin over the best baseline: 1.14 (left vs rest), 1.16 (one vs rest), 0.33 (left vs one, subject B5 against ELM).
- Gains over Wang: 5.24 / 4.15 / 8.32 points absolute, or 6.24 / 4.99 / 12.44 % relative.

## Findings

1. **Major. The M12 `behind` verdict rests on a figure that is cherry-picked and misapplied.**
   - Text at fault:
     - "The [later] 2026 benchmark finds that choosing settings on the scored folds adds up to 18.3 points on word pairs [3]"
     - "rests on mean margins of 6.29 to 8.46 points over the best baseline, within the range selection alone can add"
     - In the Verdict: "the margins are smaller than what tuning on scored folds is known to add"
     - The `short` makes the same claim.
   - Evidence:
     - In Van Dyck Table 2, 18.3 is the largest of 16 ∆ Oracle values. Values of 15 points or more occur only for Zhao 2015 and Dekker 2023, both near chance. The other rows run 0.9-5.2 (Coretto 4.3/5.2, Nguyen 0.9-2.9, BCI 2020 2.1, Nieto 4.5, Rekrut 3.3, Multitask 4.3, cross-category 1.4-2.9).
     - ∆ Oracle is the best oracle score over seven model families minus the best nested score. The source says "compact neural networks benefit most".
     - The same paper reports "Hyperparameter optimization yields limited and inconsistent gains": no model differed significantly between tuned and default settings.
     - So the source the review cites argues against the claim that tuning LightGBM but not the baselines would produce a 6-8 point gap at 75-90% accuracy.
     - The direction of the gap holds for 8 of 8 subjects in each task. A two-sided sign test gives p ≈ 0.008 per task <!--calc-->. The paper's "significantly improve" conclusion over its own baselines is therefore not undone by the missing test.
   - Fix:
     - Drop the 18.3-point argument from M12, the Verdict and `short`.
     - Keep the real gaps as findings: selection data are not named, the baseline settings are not given, and no test is reported.
     - Downgrade M12 to `standard` (incidental). It can stay `behind` only if a named conclusion is shown to fail. One candidate: SVM on the paper's features (81.16) scores below the SVM pipeline the paper credits to Wang (83.97), which suggests weak baselines. That holds only if Wang's classifier can be confirmed. Otherwise leave it as a question for the authors.

2. **Major. The M06 `ahead` is argued against the wrong yardstick, and it contradicts the review's own M12 argument.**
   - Text at fault: "but on identical features LightGBM beats SVM, LDA and ELM for every subject and task (Tables 3-5), so M06 is ahead on this dataset", and "Verdict: ahead by result on matched data".
   - Evidence:
     - Rule (b) requires beating the best prior value on a matched condition, against prior work only. The SVM, LDA and ELM numbers are the authors' own baselines with unstated settings, not prior results.
     - The prior result on these data is Wang 2013. The paper beats it by 5.24 / 4.15 / 8.32 points. That is beyond the Table 2 SDs (about 1.2-2.2) and beyond the paper's own run-to-run differences (finding 5, at most 2.67). But Wang's protocol is unknown, which the review itself asks about in its last question.
     - Meanwhile M12 asserts that the same margins could come from selection alone. Both cannot stand: if the margins are within the selection effect, (b) is not met.
     - The XGBoost precedents (Saha 2019a/b) do not block `ahead`, because they come from a different dataset (KARA ONE) and the review rates the design as standard. No further boosted-tree imagined-speech decoder before 2021-12 was found in the collection. The keyword matches for XGBoost/LightGBM/AdaBoost/gradient boosting were checked: the hits are Saha, perception-evoked work and reviews.
   - Fix:
     - Ground `ahead (b)` on the system-level gain over Wang 2013 on the same recordings, named with both numbers. State that the protocol of the Wang values is unstated.
     - Use the same-feature baseline tables only as evidence that the classifier carries the gain, citing the 81.16 vs 83.97 point already made.
     - Resolve the conflict with M12 as in finding 1.

3. **Major. The state-of-the-art cells are not on the same task and condition.**
   - Text at fault:
     - M06 cell: "Within-category pairs, nested CV, best 62.7% (2026) [3]"
     - M12 cell: "Oracle vs nested selection up to 18.3 points (2026) [3]"
     - The M06 "State of the art:" line, which sets 62.7% beside the paper's left-vs-one task
   - Evidence:
     - Van Dyck scores balanced accuracy on other datasets (Zhao 2015, Coretto, Nguyen, BCI 2020 and others), with nested 5x5 CV and 0-2 s epochs. The target uses random 10-fold CV on the Chinese-character data, 2-6 s windows, and character vs rest for two of the three tasks.
     - The M12 cell is a methodological difference, not a result.
     - The review itself says "No later result exists on these data", so the rule requires "–".
   - Fix:
     - Set both cells to "–".
     - In the text, mention the Van Dyck benchmark only as context ("on other public datasets under nested CV, within-category pairs reach at most 62.7%"). Do not frame it as the state of the art for this task. The Verdict's first sentence does this acceptably; the table cells do not.

4. **Minor. The standing sentence is stated more flatly than the evidence allows.**
   - Text at fault: "were the best at publication, against 83.97%, 83.22% and 66.87% for the original study as Table 2 lists them; no later result exists on these data".
   - Evidence:
     - The prior numbers are correct as Table 2 lists them; the per-subject columns reproduce the means.
     - Wang 2013 is the only earlier result found on these recordings, and its split is unknown.
     - Per subject, the target is below Wang for B5 and B6 on both character-vs-rest tasks: left vs rest B5 82.98 vs 85.75 and B6 81.15 vs 87.65; one vs rest B5 78.47 vs 83.02 and B6 80.69 vs 84.18. Left vs one is a tie for B5 (70.07 vs 70.13).
     - Co-author Li Wang appears to be the first author of Wang 2013, which makes this a same-group comparison. Neither point is mentioned.
     - "No later result exists" is an absence claim without an Appendix basis.
   - Fix:
     - Write: "the best reported on these recordings at publication (mean over 8 subjects), above the only earlier result, the same group's Wang et al. 2013, whose split is unstated; two of eight subjects score lower than in 2013 on both character-vs-rest tasks".
     - Replace "no later result exists" with "no later result on these recordings was found (Appendix)", and add that statement to the Appendix.

5. **Minor. The Table 2 vs Tables 3-5 mismatch is general, not one subject, and the review mixes the two sources.**
   - Text at fault: "Subject B4, left vs rest, is 99.36% in Table 2 and 99.16% in Table 3". Also, the M06 section uses the Table 3-5 means (89.62 / 87.57 / 75.75) while the Verdict uses the Table 2 means (89.21 / 87.37 / 75.19).
   - Evidence:
     - LightGBM accuracy differs between Table 2 and Table 3 for 7 of 8 subjects; only A1 agrees, at 88.95. Examples: B3 92.43 vs 91.02, B6 83.37 vs 81.15.
     - In left vs one, Table 5 and Table 2 differ by up to 2.67 points (B4 72.00 vs 69.33; B1 78.26 vs 76.25).
     - So the two tables report different runs of the same method. This gives the paper's own run-to-run spread, which is the figure rule (b) needs.
   - Fix: Replace the B4 bullet with "LightGBM accuracies in Table 2 and Tables 3-5 differ for 7 of 8 subjects, by up to 2.67 points". Use that spread in M06, and say which table each mean comes from.

6. **Minor. "On the same wavelet-packet features and folds".**
   - Evidence: The paper says the comparison uses the extracted features (§ Comparison with traditional classifiers). It never says the baselines used the same folds or the same 20 repeats.
   - Fix: Delete "and folds", or write "on the same features (folds not stated)".

7. **Minor. "beats SVM, LDA and ELM for every subject and task" overstates what the per-subject results show.**
   - Evidence: For left vs one, B5, the margin is 0.33 points over ELM (70.33 vs 70.00), below the Table 2 SDs and the run spread in finding 5.
   - Fix: Write "higher for every subject, by 0.33 to 15.9 points" <!--calc-->, or "by more than the reported spread for 7 of 8 subjects in left vs one".

8. **Minor. The unit mixing in the abstract is described incompletely.**
   - Text at fault: "5.24 is absolute, 12.44 is 8.32 points relative to 66.87%, and the one-vs-rest means differ by 4.15 points".
   - Evidence:
     - 5.24 is absolute (its relative value would be 6.24%), and 12.44 is relative. The figure 4.90 matches neither the absolute difference (4.15) nor the relative one (4.99) <!--calc-->.
     - The Conclusions give one vs rest as 87.28%, while Table 2 gives 87.37% (notes entry t4 has this, but the review drops it).
   - Fix: Write "4.90 matches neither the absolute (4.15) nor the relative (4.99%) difference", and add the 87.28 vs 87.37 inconsistency to the same bullet. Also fix "12.44 is 8.32 points relative to 66.87%", which reads awkwardly: write "12.44 is the relative gain (8.32 points over 66.87%)".

9. **Minor. The learning-rate point is correct, but the leaf bound rests on an assumed trial count.**
   - Verified: Table 1 lists Learning_rate 0.01, and the text says "learning_rate =0.1 is set". Min_data_in_leaf is 20 and num_leaves is 500.
   - Text at fault: "with min_data_in_leaf of 20 and at most 135 training trials, a tree holds at most 6 leaves".
   - Evidence: 135 assumes one rest segment from each of the 75 trials of one character. The review's own question asks how many rest segments enter. If rest is taken from all 150 trials, left vs rest has 225 samples, 202 of them for training, so at most 10 leaves <!--calc-->.
   - Fix: Write "at most about 135-200 training samples, so at most 6-10 leaves; num_leaves of 500 never binds". The conclusion holds either way.

10. **Minor. The header and the reference list disagree on the year.**
    - Text at fault: The header says "*Cognitive Neurodynamics*, 2022 (online 2022-06-26)". Reference 1 says "2023, 17(2), 373–384".
    - Evidence: The registry has the online date 2022-06-26 and the issue 17(2), 2023.
    - Fix: Use one convention, for example "2023, 17(2), 373–384 (online 2022-06-26)" in both places.

11. **Minor. There is a process note in the JSON.**
    - Text at fault: In `<slug>.json` verification_status: "the original article is not open access and its split is not restated by the target."
    - Evidence: The note describes access to the source, not a property of the paper.
    - Fix: Write "Wang et al. 2013 values as listed in the target's Table 2; the split behind them is not stated in the target."

12. **Minor. The table counts are missing although design counts exist.**
    - Evidence: M06 and M12 have audits with design counts (47 of 54 with no boosted classifier; 31 of 38 with no selection data named), but slots.json sets `matched: null`, so the table shows no count.
    - Fix: Set M06 to matched 47, n 54 and M12 to matched 31, n 38, with the Appendix denominators (M12 labelled as an upper bound from keyword matches). Alternatively, explain in the Appendix why they are left out.

Checked without finding a fault:
- All 14 DOIs or URLs match their titles, venues and years. Jahangiri 2019 was issued online 2018-12 in volume 43 (2019).
- Saha 2019a and 2019b are not cited by the target. Its "Saha" reference is Mohanchandra & Saha 2016.
- The prior, [concurrent] and [later] window is correct (2021-12-26 to 2022-12-26).
- The body is 6,512 characters.
- There is no banned or pipeline wording before the Appendix, and `short` has no slot codes.
- The M06 design counts add up: 2 + 1 + 47 + 4 = 54.

Count: 12 findings (3 major, 9 minor).
