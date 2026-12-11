Evaluator: a language model separate from the writer

# Evaluation: stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr

Work dir: /home/user/lw/stochasticity-as-a-solution-for-overfitting-a-new-model-and-comparative-study-on-non-invasive-eeg-pr/ (local fallback). Sources checked: target text (wiki pmc-11802819-stochovf, PMC11802819.1, the published version, so the version check passes); the released notebook `eeg-inner-speech-classification-pipeline.ipynb` (raw.githubusercontent.com, main branch, read in a scratch folder); Gasparini et al. arXiv:2210.06472 text; Lopez-Bernal et al. 2024 text; Van Dyck and Van Hulle 2026 (Supplementary Table 4); Simistira Liwicki et al. 2022 (to check the exclusion); the published Gasparini review on origin/main; Crossref for all 14 DOIs; arXiv API for 3 ids. Gates: check_review.py gives 0 FAIL, 1 WARN (read budget 9 of 8), body 6,875 characters.

## What holds

- Test-trial selection. Sec. 2.3 does say "to find the best seed for test accuracy". The released `train_brute_search_extraTree` scores every fit on `X_test`/`y_test`, keeps it `if test_acc > best_acc`, and reports that same accuracy. There is no development split in the code or in the listed steps, although Sec. 2.3 twice says "development set". The review states all of this correctly.
- Chance-maximum arithmetic. My own computation uses the exact binomial expected maximum of N independent chance fits with p = 0.25:
  - n = 45: 47.3% for N = 1,000.
  - n = 67: 43.1% for N = 1,000.
  - n = 480: 31.6% for N = 2,500.
  
  So "43% to 47%" and "about 32%" are correct. Using the real per-participant counts (180–240 trials, from the notebook output) at 20% / 30% test gives 47.4% / 43.2% for N = 1,000, and 49.3% / 44.7% for N = 2,500. Using 1,000 fits is therefore the conservative choice. The notebook's own ten held-out-participant results (0.264–0.321 on 480 trials) sit at or below the chance maximum, which supports the review's argument.
- Comparator numbers:
  - Gasparini 36.1% (Sec. 5; Table 2 average 36.12%), with nested CV for the networks (Sec. 4.2).
  - Lopez-Bernal 59.55% SVM / 56.08% kNN with 5-fold CV. It was published 26 April 2024, so "four months before submission" (21 Aug 2024) is right.
  - Van Dyck nested-CV multiclass values for Nieto 2022: xDAWN 25.0, FB-CSP 23.7, FgMDM 24.1, PSD-RF 23.0, EEGNet 24.4, FBCNet 23.5, CTNet 25.2, chance 25.0. So "seven decoders at 23.0% to 25.2%" is exact.
- Target quotes. "surpasses the state-of-the-art", "significantly outperforms all other models", "was unstable and sometimes unreproducible", Table 2 ShallowFBCSPNet 0.29 and Table 3 van den Berg 0.297 all match.
- M12 `behind`:
  - It is justified by design: selecting on the reported test trials is worse than every earlier partition scheme.
  - The ≥3-earlier-works rule is met: [3], [4], [10] and [11] are all prior and were read.
  - It undoes named Abstract conclusions, so raising M12 is allowed.
- Exclusion check. Simistira Liwicki et al. 2022 ("Rethinking the methods…") is correctly excluded: it decodes the Coretto vowels/six words, not Thinking Out Loud.
- Citations. All DOIs and arXiv ids resolve to the stated titles, venues and years. Prior/concurrent/later labels are correct: Tasin, arXiv 2024-12-09, is concurrent; Abdulghani, IEEE Access 2024, is concurrent; Van Dyck (2026-05) and the dual-branch v3 are later.

## Findings

1. **major — Gasparini et al. is called a matched per-participant yardstick, but their four-class set very likely pools conditions.**
   - Text at fault: "their 36.1% is the matched per-participant yardstick, trailing 46.6% by less than the selection alone can add" (claims section). Also "the closest being Gasparini et al. with nested cross-validation on the same recordings" (Verdict).
   - Evidence: Gasparini Sec. 4.1 gives multiclass folds of 118–142 test plus 357–428 training trials per subject, which is 475–570 trials. Each participant has only 180–240 inner-speech trials: the target's notebook prints 200, 240, 180, 240, 240, 216, 240, 200, 240, 240. The published review of Gasparini et al. (silent-speech-review origin/main, reviews/inner-speech-recognition-through-electroencephalographic-signals/review.md) states that this four-class set "pools conditions" and asks "Which conditions … enter the four-class task?".
   - Why it matters: this review contradicts that published finding and presents 36.1% as like-for-like on inner speech.
   - Fix: write "their 36.1% is the nearest per-participant figure, though their 475 to 570 trials per subject (Sec. 4.1) exceed the 180 to 240 inner-speech trials per participant, so it likely pools conditions<!--calc-->". Keep Gasparini as the best comparable evaluation design for M12; the design comparison still holds. Cite the dataset paper [2] for trials per condition.

2. **minor — the held-out test-set size is wrong.**
   - Text at fault: "On two held-out participants, about 450 trials, the best of 2,500 is expected near 32%<!--calc-->."
   - Evidence: the notebook output shows `(1756, 1756) (480, 1756)` for every preprocessing, so the test set is 480 trials (two participants with 240 each, from `GroupShuffleSplit(test_size=0.2, random_state=42)`). The expected maximum is still about 32% (31.6% at n = 480).
   - Fix: write "480 trials (released notebook)".

3. **minor — the Verdict states test-trial selection for the 46.6% as fact, but the release covers only the held-out-participant run.**
   - Text at fault: "it is the best of 1,000-2,500 tree fits kept by their score on the same test trials (Sec. 2.3)".
   - Evidence: Sec. 2.3 states test-accuracy selection, but it also twice says "development set". The notebook has no per-participant run; the review's own Question 2 and the open_items field acknowledge this.
   - Fix: write "kept by test accuracy as Sec. 2.3 states and the released held-out-participant code does".

4. **minor — the authors' caveat is truncated in a way that strengthens it.**
   - Text at fault: the search "does not guarantee that the selected model will generalize" (Sec. 2.3).
   - Evidence: the full clause reads "While it does not guarantee that the selected model will generalize perfectly to unseen data, the brute-force exploration … ensuring that the approach is robust." Dropping "perfectly" makes the concession sound stronger than the authors made it, and the sentence goes on to claim robustness.
   - Fix: quote it in full, e.g. "does not guarantee that the selected model will generalize perfectly to unseen data", and note that the next words claim the approach is "robust".

5. **minor — two different "four" sets are presented as one count.**
   - Text at fault: in the Verdict, "four earlier imagined-speech decoders average over repeated partitions (Appendix)". In M12 Usual approach, "4 of 9 earlier decoders on these recordings average over repeated partitions".
   - Evidence: the Verdict's four are [3], [4], [10] and [11], two of them on other recordings. The count's four are [3], [4], [14] and [16], all on these recordings. The Appendix lists both.
   - Fix: in the Verdict write "4 of 8 classified earlier decoders on these recordings average over repeated partitions; with two 5-fold decoders on other recordings, four read works meet the rule".

6. **minor — repeated partitions are labelled the usual approach although they hold only half of the classified priors.**
   - Text at fault: table cell "Of 9 prior here: repeated partitions (4)".
   - Evidence: the Appendix gives repeated partitions 4, one hold-out 2, no unit stated 2, and 1 unclassified. That is 4 of 8, not a majority.
   - Fix: write "repeated partitions 4 of 8 classified (one split or none stated 4)" so the reader sees the split.

7. **minor — inferences are stated as facts.**
   - Text at fault: "Competitors are fitted once each (Sec. 2.3)" and "the network scores 0.29 from one training run (Table 2)".
   - Evidence: Sec. 2.3 says only "Train each of the ML models separately on the data and report train and test metrics". Neither Table 2 nor the text states the number of runs.
   - Fix: write "Sec. 2.3 reports one fit per competing model" and "the network's 0.29 (Table 2), with no repeated runs reported".

8. **minor — the M06 state-of-the-art cell shows only the near-chance nested-CV floor.**
   - Text at fault: the M06 table cell "Nested CV: 23.0-25.2%, chance 25% [5] [later]".
   - Evidence: the prose gives 90.23% (5-fold, later) as the best per-participant figure. A state-of-the-art cell should name the best result with its condition. The nested-CV benchmark is the strictest protocol, not the best result.
   - Fix: write "90.23%, 5-fold [8] [later]; under nested CV 23.0-25.2%, chance 25% [5] [later]", or label the cell explicitly as the nested-CV benchmark.

9. **minor — a claim is credited to the authors that they did not make.**
   - Text at fault: "The per-participant pretrain-and-tune paradigm rests on the 46.6% alone, which the authors concede in Sec. 3.3."
   - Evidence: Sec. 3.3 concedes only that the subject-dependent route being more practical "cannot be stated with certainty". It does not concede that the paradigm rests on one number.
   - Fix: write "rests on the 46.6% alone; the authors themselves say its practicality 'cannot be stated with certainty' (Sec. 3.3)".

10. **minor — two pieces of process-flavoured or uncited wording in published text.**
    - Text at fault: the reference 17 note "lists the earlier decoders on these recordings that have no record here"; the Appendix phrase "five earlier decoders with no record are added"; and the Appendix "Sun 2024", which has no reference entry or DOI.
    - Evidence: "no record here" describes the collection, not the field. "Sun 2024" is listed as a prior with nothing the reader can follow.
    - Fix: change the reference 17 note to "its Table 4 lists earlier decoders on these recordings", and the Appendix to "five earlier decoders are added from the paper's Sec. 1 and from Table 4 of [17]". Add a reference for Sun 2024 (doi:10.54254/2755-2721/42/20230786) or name its venue.

11. **minor — the selection of preprocessing on the test split is not mentioned.**
    - Text at fault: the M12 section, which counts only seed selection.
    - Evidence: Table 3 lists BruteExtraTree "PCA 0.32" for held-out participants, which is the best of seven preprocessing variants (Sec. 3.2.1). All variants are scored on the same 480 test trials in the notebook. This is a second maximum over the test set, on top of the seed search.
    - Fix: add one clause: "and the 32% is also the best of seven preprocessing variants on the same test trials (Sec. 3.2.1)".

Count: 11 findings (1 major, 10 minor).
