Evaluator: a language model separate from the writer

Target: arxiv-2003.09374 (Panachakel, Ramakrishnan, Ananthapadmanabha, "A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG"). Source checked: papers/arxiv-2003.09374/source/text.txt (arXiv v1, the target itself). Comparators checked in source: Nguyen 2017 (doi-10.1088-1741-2552-aa8235), Tates 2026 (essex-43678-riemann), Panachakel and Ganesan 2021 (doi-10.1109-access.2021.3116196), Sereshkeh thesis (oa-W3088488915), Suppes 1997 (pmc-25146-brainwave), Saha and Fels 2019 (arxiv-1904.04352), Saha 2019b/c (arxiv-1904.04358, arxiv-1904.05746); published review of Nguyen 2017 read via `git show origin/main:`; arXiv API for the target's comment; Crossref for DOIs.

Points the caller asked about, in brief:
- First-public date 2019-10 (AIBEC): defensible. The arXiv record's comment says "Preprint of the paper presented at IEEE AIBEC 2019, Austria", and conference listings give 20-21 October 2019, Vienna. No proceedings record was found, so the date rests on the authors' statement plus the conference dates. If the date were the arXiv v1 date (2020-03), only the concurrent labels would change: Saha 2019b/c (April 2019) would become prior, adding two deep-network decoders. The M06 vote count would not change.
- Standing: "below the best" (71.8 vs 77.6 on S1/S5/S8/S9) is correct. I found no stronger matched prior. But the discount the review takes from Tates et al. is not accurate (Finding 1).
- M06 "ahead by design": no counterexample found that votes over channels. The population is still incomplete, though, and one of the read priors already splits trials into sub-trial samples and votes (Findings 2-4).
- Known-item recall 0.4: the population is still incomplete (Finding 3).

## Findings

1. **major. The claim that Nguyen et al. split overlapping epochs across folds is wrong as stated, and so is the ~15-point discount drawn from Tates et al.**
   Text at fault:
   - Verdict: "The 5.8-point deficit is not like for like: Nguyen et al. partition overlapping epochs of the same trials at random [[2]](#ref-2), which inflates accuracy on this dataset by about 15 points [[4]](#ref-4)".
   - Claims bullet 5: "the Nguyen et al. rows of Table I come from folds that split overlapping epochs of the same trials [[2]](#ref-2). Grouping lowers the median on this dataset from 0.89 to 0.74 [[4]](#ref-4), so the 5.8-point deficit overstates the true gap".
   - verdict.json `standing.basis`: "the prior's folds split overlapping epochs of one trial, which inflates accuracy on this dataset by about 15 points".
   - slots.json M12 note: "Comparators copied from ungrouped folds."

   Evidence:
   - Nguyen Sec. 5.2 says the sets "were partitioned randomly" and then counts them in trials: "80% (160 trials) of data are used for training and 20% (40 trials) for testing". The epochs are cut from each trial after that. The text does not state that epochs of one trial were spread across folds.
   - Tates et al. never say Nguyen did so. Their 0.89 comes from their own re-implementation: filter-bank TS+LR, 1.4 s segments at a 0.1 s stride, Stratified CV (Sec. II-D). It is a pooled median over all pairwise contrasts in Fig. 1, not over in vs cooperate alone.
   - The published review of Nguyen 2017 in the same repository already says: "The 0.89 comes from the re-analysis's own 1.4 s segments ... not from this paper, which tests whole trials (270/30 and 160/40, §5.2)". This review contradicts it.
   - The Tates result is a different pipeline and a different statistic, so carrying the 15-point figure over to Nguyen's RVM is not supported.

   Fix:
   - Delete both "inflates ... by about 15 points" sentences and the "overstates the true gap" conclusion.
   - Say instead that Nguyen's partition unit is the trial (Sec. 5.2). Whether overlapping epochs of training trials served as separate training samples is not stated.
   - Cite Tates only for its own finding: under trial-grouped folds, a re-implemented tangent-space pipeline gives a median of about 0.75 on in vs cooperate (Fig. 2).
   - Reword `basis` and the M12 note to match. The standing stays "below the best".

2. **major. Three target-cited decoders are missing from the M06 population, including a deep-network prior that refutes the Abstract's "no DNN" claim more directly than Saha and Fels does.**
   Text at fault:
   - Appendix: "Target-time population: 22 prior unique studies ...". The named list (12 pids plus 10 names) has no Zhao and Rudzicz 2015, Balaji 2017 or Cooney 2018.
   - "deep network 2 (Saha and Fels 2019, Sree and Kavitha 2017)".
   - Claims bullet 1: "2 of 22 earlier decoders use deep networks".

   Evidence:
   - The target cites all three: ref. [9] Zhao and Rudzicz ICASSP 2015, ref. [6] Balaji EMBC 2017 ("Artificial Neural Network (ANN) was used as the classifier", Sec. II) and ref. [8] Cooney ISSC 2018.
   - Zhao and Rudzicz classify imagined-speech EEG (KaraOne) with a deep-belief network and report it beating SVM baselines.
   - The audit says these three are "counted with the population of the earlier table", but they are not in the 22 named studies. Lessons require every decoder the target cites to be included.

   Fix:
   - Add the three studies with labels: Zhao and Rudzicz is a deep network, with channels' features concatenated. Balaji is an ANN on PCA-reduced channel features. Cooney is MFCC+SVM.
   - Recount as 25 or more, with "deep network 3" or more.
   - Name Zhao and Rudzicz 2015 in claims bullet 1 next to Saha and Fels. It is the target's own reference, so the Abstract claim fails against the target's bibliography.

3. **major. The population is still incomplete. With a known-item recall of 0.4, "0 of 22" is not an exhaustive design count.**
   Text at fault: Appendix "Known-item recall of the topic pattern: 0.4 (2 of 5 seeds; Nguyen 2017, Min 2016 and Suppes 1997 were added from the population of the earlier topic table)", and "Usual design: ... 22 of 22; channels as separate samples with a vote, 0 of 22".

   Evidence:
   - Adding the three missed seeds repairs only the seeds. It does not repair the search that missed 60% of them. Nguyen's title contains "imagined speech using EEG", yet the topic pattern missed it, which suggests the ledger fields the pattern scans do not carry titles reliably.
   - Besides Finding 2, well-known pre-2019 scalp-EEG imagined-speech decoders are absent and undecided. Examples: Porbadnigk et al. 2009 (five unspoken words), D'Zmura et al. 2009 (imagined syllables), Matsumoto and Hori 2014 (imagined vowels), Jahangiri et al. 2018 (imagined phonemes), García-Salinas et al. 2018 (imagined Spanish words), and Sereshkeh et al. 2017 J. Neural Eng. (EEG+fNIRS yes/no).
   - Ten of the 22 are labelled only from secondary descriptions.
   - I found no counterexample with a per-channel vote, so the M06 direction probably survives, but the count is not exhaustive.

   Fix:
   - Run the pattern over titles as well as ledger fields, add the target-cited and the named priors with include/exclude decisions, and recompute known-item recall.
   - In the M06 section, phrase the absence as bounded: "none of N priors identified, M of them labelled from published descriptions".
   - The writer's admission of 0.4 is correct and should stay.

4. **minor. The "ahead" rationale omits that the main comparator already splits each trial into several samples and votes, so only the channel axis is new.**
   Text at fault: "Nguyen et al. classify covariance descriptors of all selected channels jointly [[2]](#ref-2)."

   Evidence:
   - Nguyen Sec. 5.2 cuts each trial into three overlapping 2 s epochs.
   - In Sec. 5.3 their baselines use "the same procedure to extract the time epoch ... as in our proposed approach ... The label of the tested trial is assigned by voting mechanism ... total nine predicted labels for each trial".
   - The target's stated motive (more samples per trial, then a vote per trial) therefore has a direct precedent along the time axis.

   Fix: Add one sentence noting that Nguyen et al. already multiply samples per trial by overlapping time epochs and vote over nine labels per trial (Sec. 5.2-5.3). The new element is using channels as the sample axis. Keep the verdict "ahead by design".

5. **minor. Wrong table number.**
   Text at fault: "Nguyen et al. report 80.1% over six participants for this task (Table 3)".
   Evidence: 80.1 ± 8.0 (S & L, Method 2; S1, S5, S8, S9, S10, S14) is in Nguyen's Table 2. Table 3 holds the re-implemented baselines.
   Fix: change it to "(Table 2)".

6. **minor. A false claim by the authors is missed, and the S8 point is weak.**
   Text at fault: "Table I shows a 10.9-point gap for S8 against the 'around 2 to 10%' in the text".
   Evidence:
   - 81.9 - 71.0 = 10.9, which is "around 10". The bullet's point is thin.
   - The stronger mismatch in Table I is a different one. The authors say "The proposed method gives a higher accuracy compared to other methods except 'Tangent + RVM Method (2)'" (Sec. V). Yet Tangent + RVM (Method 1) beats the proposed method on S5 (65.8 vs 64.5) and S8 (76.9 vs 71.0).
   Fix: replace the S8 sentence with the Method 1 counterexample, marked <!--calc-->.

7. **minor. The state-of-the-art gap is computed against a floor, not a matched mean.**
   Text at fault: "The target's 71.8% is close to the second figure and about 18 points below the first<!--calc-->."
   Evidence: 18 points is 90 - 71.8, using a lower bound ("above 90%" for all six participants) against a four-participant mean.
   Fix: compute the 2021 mean over S1, S5, S8 and S9 from its Table 6 (Fig. 5). Otherwise write "at least 18 points below every participant's 2021 accuracy".
   Also note that the 2021 tests use whole held-out trials, with augmentation on training data only (Sec. IV). That matches the target's grouping, so the 2021 figure is protocol-comparable. Saying so strengthens the line.

8. **minor. The confound from the same re-analysis that bears on the task is not mentioned.**
   Text at fault: the M06 state of the art and the Verdict cite Tates only for fold grouping.
   Evidence:
   - Tates et al. report that in the short-versus-long condition "the contrasted words differ in duration and in the visual cue presented throughout the trial, so that both muscular and cortical signals separate the classes" (Abstract).
   - The target band-passes 8-70 Hz (Sec. III-A), and its T is 1 s for "in" versus 1.4 s for "cooperate".
   - Every number on this task, the target's included, may partly reflect duration, cue or EMG differences.
   Fix: add one sentence to the Verdict or to M06, citing Tates et al. and the target's own T values. Keep it as a caveat on the task, not on the method.

9. **minor. An inference is worded as fact.**
   Text at fault: "The channel count was chosen from 'the 10-fold cross-validation accuracy' of subject S9 (Fig. 1), whose folds also give S9's 86.2% (Table I)".
   Evidence: the paper does not say Fig. 1 and Table I use the same fold split. That is likely but inferred.
   Fix: "...of subject S9 (Fig. 1); nothing indicates separate selection data, so S9's 86.2% (Table I) is likely tuned on the same folds."

10. **minor. The cited source for the closest prior is not the one the target cites.**
    Text at fault: "Sereshkeh concatenates them from 62 electrodes into one 496-dimensional vector for a perceptron with one hidden layer of 10 units [[6]](#ref-6)", with ref. 6 being the 2018 PhD thesis.
    Evidence:
    - The target cites Sereshkeh et al., IEEE/ACM TASLP 25(12):2292-2300, 2017 (ref. [7]).
    - The figures (496 features, one hidden layer of 10 units) were checked in the thesis (lines on Secs. 3.3.6-3.3.7) and are correct there.
    - The reference text says "thesis containing the 2017 ... study", which is acceptable but indirect.
    Fix: cite the TASLP 2017 article (doi:10.1109/TASLP.2017.2758164) as the prior. Keep the thesis as the source in which the passage was checked, or state that the thesis chapter reproduces the article.

11. **minor. The matched tier label does not describe how the population was built.**
    Text at fault: slots.json M06 `"matched_tier": "pattern match (22 prior imagined-speech EEG decoders)"`.
    Evidence: per the audit, the 22 come from the earlier topic table, the target's Sec. II and published descriptions. Only 2 of 5 known items came from the pattern.
    Fix: use the tier the format provides for a hand-built population (as in other reviews), or leave it at "pattern match" but update n and matched after Findings 2-3.

12. **minor. The body is near the length cap.**
    Evidence: the body from Verdict to the Appendix is about 7,160 characters, table rows included. Without table rows it is about 5,470. If the checker counts table rows, the body exceeds 7,000.
    Fix: confirm against the gate. Fixing Findings 1 and 6 shortens the text, since claims bullet 5 can be cut.

Checked and correct:
- All target numbers and quotes: 65.5/64.5/71.0/86.2; 71.8 ± 8.6; 77.6 ± 5.7; the 77.9 row mean <!--calc-->; 9+9 channels; 24-dim samples; 4×40 network; hard voting; S10/S14 excluded; 8-70 Hz; 256 Hz.
- The quotes from Suppes, Saha and Fels, and the 2021 paper.
- The DOIs for Nguyen, Saha and Fels, INDICON, IEEE Access and PNAS match their titles.
- The INDICON paper is correctly labelled [concurrent].
- English only. No banned words before the Appendix or in the JSON. `short` has no slot codes. There is no M12 section.

Count: 12 findings (3 major, 9 minor).
