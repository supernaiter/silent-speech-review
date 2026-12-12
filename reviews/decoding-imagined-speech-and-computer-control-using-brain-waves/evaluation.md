Evaluator: a language model separate from the writer

Review evaluated: decoding-imagined-speech-and-computer-control-using-brain-waves.md, verdict.json, slots.json, audits, notes.json, plan.json (work dir /home/user/lw/decoding-imagined-speech-and-computer-control-using-brain-waves/). Sources checked: target arxiv-1911.04255 (v4 text; v1 abstract on arXiv has the same 11%/9% margins and 85%/94% figures), Nguyen et al. 2018 (doi-10.1088-1741-2552-aa8235), Saha and Fels 2019 (arxiv-1904.04352, text and PDF Fig. 2), Panachakel and Ganesan 2021, Tates et al. 2026 (essex-43678-riemann), Nguyen et al. 2019 PLOS ONE, Leuthardt et al. 2011, Rezazadeh Sereshkeh 2018 thesis, Wu et al. 2024, Park et al. 2025 (arxiv-2511.07936); DOIs checked in Crossref. Gate: check_review.py 0 FAIL, 1 WARN (read budget), body 6,891 characters.

## Findings

1. **Major. Standing: a prior same-dataset result above the target's vowel and short-word means is missed.**
   Text at fault: Verdict sentence 1, "the paper [1] reported the highest vowel and short-word means of its time, 58.6% and 60.35% against 49.0% and 50.1% [2]"; verdict.json `standing.basis` "Highest reported vowel and short-word means at the time"; `short` "Reported the best vowel and short-word accuracy on its dataset in 2019".
   Evidence: Saha and Fels [3] (AAAI, January 2019; arXiv April 2019, more than 6 months before 2019-11-08, so prior) evaluate on the same Nguyen et al. data and plot per-subject vowel and short-word accuracies in Fig. 2 ("Performance comparison for all subjects on vowels (left) and short words (right)"). Read from the figure, vowels are about 68–85% for S4–S15 (mean about 74%; about 73% on the target's six vowel subjects) and short words about 71–87% for S1–S12 (mean about 78%; about 80% on the target's five subjects). These are figure readings, but every subject is above the target's best subject (Table 5: vowels max 62.0, short words max 65.66). The review already uses the same paper and the same 80/20 split as the long-word comparator (80.0%), so leaving out its vowel and short-word figure is inconsistent. On its own terms the target was below the best prior on all four tasks.
   Fix: name Saha and Fels' Fig. 2 values (marked as figure readings, one 80/20 split, test unit not stated) as the prior best on vowels and short words. Then set `at_publication` to "below the best" (or keep "no shared measure", but drop "highest" from the Verdict, `basis` and `short`). Rewrite `short`, for example: "Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials, not online use."

2. **Major. M12: "undoes the margins" goes beyond the re-analysis, and its 15-point drop is compared across tasks.**
   Text at fault: "This undoes the abstract's 11% and 9% margins"; "The 9.6- and 10.25-point gains are smaller than the 15-point drop the re-analysis attributes to ungrouped folds<!--calc-->"; Verdict "a split that a [later] re-analysis of the same data shows inflates tangent-space accuracy"; M12 table cell "Trial-grouped vs stratified folds on the same data, median 0.74 vs 0.89".
   Evidence: Tates et al. [5] test only pairwise tasks (long vs short, 'in' vs 'out', /i/ vs /u/, the two long words; §II.A), with a TS + logistic-regression pipeline. They report one pooled median over all participants (0.89 stratified, 0.74 grouped; §III.A) on overlapping 1.4 s segments, with chance at 50%. The target's gains are on 3-class tasks (chance 33%), and its repetitions do not overlap. The two point differences are therefore not on the same task, class count or segmenting, so neither "smaller than" nor "undoes" follows. Tates et al. also read the 0.55 post-imagery result as showing that accuracy on this dataset is "driven by task-related SI" (§IV). The review lists 0.55 in the state-of-the-art line, where it reads as further proof of inflation. The cell is a methodological contrast, not a state-of-the-art result. The review's own `verification_status.open` concedes the magnitude is an estimate. What the evidence supports is this: the margins are not established, because the comparator values are copied from a whole-trial scheme on different subject sets, and the paired t-tests pair different fold schemes. The direction of the bias is known from [5]; its size is not.
   Fix: replace "This undoes" with "The margins are not established". Drop the 9.6/10.25-versus-15-point sentence, or state that the 15 points are pooled binary-task medians on overlapping segments. Set the M12 `sota` cell to "–" (or relabel it outside the state-of-the-art column). The M12 section stays, because it still names the abstract margins as the conclusion at stake. `behind` can stand on finding 9's basis.

3. **Minor. The re-analysis carries a stronger point about the target's best task, and the review misses it.**
   Text at fault: none; this is an omission in "Where the claims outrun the evidence".
   Evidence: Tates et al. Fig. 2: "Classification accuracies for Long Words, Short Words, and Vowels tasks remain clustered near chance levels, whereas the Short-Long Words condition exhibits significantly elevated performance (median 0.75)". §IV attributes this to "duration-dependent physiological confounds" from word length. The target's interface, its 85% s9 headline and its rate argument all rest on short-versus-long or long-word-versus-rest contrasts.
   Fix: add one bullet saying that the binary contrast the state machine uses is the one a [later] re-analysis ties to word-duration confounds [5].

4. **Minor. Margin numbers and subject mismatch.**
   Text at fault: "claimed 9- and 11-point margins"; "The 9.6- and 10.25-point gains"; "for vowels, from eight subjects against six here (§3.1)".
   Evidence: the target's §1 gives its own subset-matched comparator means: "from 49.3% to 60.35%, 49.2 % to 58.61%". That makes the margins 11.05 and 9.4 points. The review's 9.6/10.25 come from Nguyen et al.'s means over eight vowel and six short-word subjects (Nguyen Table 2: vowels S4, S5, S8, S9, S11, S12, S13, S15; short words S1, S3, S5, S6, S8, S12). The subject mismatch also holds for short words (6 against 5) and long words (6 against 5), not only vowels.
   Fix: use the paper's 9.4- and 11.05-point margins, or say the review's values use Nguyen's full-subject means. Write "for all three multi-class and long-word tasks the comparator means cover more subjects (8/6/6 against 6/5/5)".

5. **Minor. Saha long-word comparator: own arithmetic over a different subject set.**
   Text at fault: "long words (69.43% against 80.0% on one 80/20 split [3])"; standing `prior_best` "80.0% long words on one 80/20 split".
   Evidence: Saha and Fels give only per-subject values (Table 1: S2 77.5, S3 90.7, S6 73.7, S7 86.8, S9 80.1, S11 71.1). 80.0 is the reviewer's mean over six subjects and includes S3, which the target rejected. On the five shared subjects the mean is 77.8%<!--calc-->. Their split is "80% of the data in the training set and the remaining 20% in the validation set", reported as test accuracy.
   Fix: give 77.8% over the shared subjects (or say 80.0% is a six-subject mean), keep it marked as the reviewer's arithmetic, and note that the reported accuracy is on a validation split.

6. **Minor. Leuthardt et al. number attributed to imagined phonemes.**
   Text at fault: "imagined phonemes moved an ECoG cursor at 68–91% final target accuracy [9]".
   Evidence: Leuthardt et al. tested "1) overt phoneme vs. phoneme (patients 1&2); and 2) imagined phoneme vs. rest (patients 3 & 4)". Table 2 gives 91% and 76% for the overt patients and 73% and 69% for the imagined ones. The 68–91% range spans both conditions.
   Fix: "imagined phoneme versus rest moved a one-dimensional ECoG cursor at 73% and 69% final accuracy in two patients (chance 46.2%) [9]".

7. **Minor. M13: the target's omission of all three earlier online studies is not stated.**
   Text at fault: "while 3 of 21 earlier imagined-speech decoders were used online (Appendix), one by the dataset's own authors [6]"; M13 section "The first-control claim (§1) holds for the state machine as a design only".
   Evidence: the target's reference list ([1]–[33]) has none of Leuthardt 2011, Sereshkeh 2017 or Nguyen et al. 2019. Nguyen et al. 2019 (PLOS ONE, published 6 March 2019, eight months before v1, so prior) is by the dataset's authors and runs imagined long and short words online, combined with motor imagery. Leuthardt patients 3–4 moved a computer cursor with imagined speech alone. That bears directly on §1's "first-ever approach for general-purpose computer control, which is based only on the IS signals".
   Fix: add one sentence saying that the paper cites none of the three earlier online studies, including the dataset authors' own [6], and that IS-only cursor control already existed in ECoG [9]. The `behind` rule is met with exactly three; say so ("three earlier online studies, the closest [6] read").

8. **Minor. M13 state-of-the-art pick is not the strongest later online EEG result.**
   Text at fault: "A 2024 [later] study ran binary syllable-imagery control online with 20 participants at 55.7% [8]"; M13 table cell.
   Evidence: Wu et al. 55.7% is binary (chance 50%; kappa about 0.11<!--calc-->). Park et al. 2025 (arxiv-2511.07936, [later]) report a real-time imagined-speech EEG system with "an overall 4-class accuracy of 62.00 % on a wired device" (chance 25%; kappa about 0.49<!--calc-->).
   Fix: compare the two candidates by kappa or chance-corrected accuracy, name chance in the cell, and take the stronger one, or justify the binary-control choice (number of participants, closed-loop control rather than classification).

9. **Minor. M12 count: the denominator hides unclassified studies, and the "usual approach" is a minority.**
   Text at fault: "4 of the 21 earlier decoders are confirmed to test whole trials or separate online runs (Appendix)"; table cell "Whole trials or separate runs held out (4)"; Appendix "Test unit confirmed as whole trials or separate online runs in 4 of 21."
   Evidence: the audit `design_counts_prior` lists only the 4 confirmed studies and one segment-sample study ("fold unit not checked"). The other 16–17 are not classified for test unit, but the text does not say so. Three of the four are online studies on other tasks; only Nguyen et al. 2017 is an offline whole-trial cross-validation. A 4-of-21 count is not the field's usual approach.
   Fix: state "4 confirmed, 1 with segment samples, 16 with the test unit not stated in the paper". Either set `matched` to null or relabel the cell ("whole trials or runs, where stated"). In the M12 section, say explicitly that the `behind` rule's three studies are the online-run studies [6], [9], [10] plus the comparator [2], with [2] as the best one read.

10. **Minor. The M06 usual-approach sentence adds a condition that was not counted.**
   Text at fault: "16 of 21 earlier imagined-speech decoders use per-channel, CSP or source features without a covariance descriptor and a shallow classifier (Appendix)"; table cell "No covariance descriptor, shallow classifier (16)".
   Evidence: the Appendix counts only "no covariance descriptor 16". Classifier depth is not counted, and 5 of 21 use neural-network classifiers.
   Fix: "16 of 21 earlier imagined-speech decoders use no covariance descriptor (Appendix)", and drop "shallow classifier" from the count cell.

11. **Minor. A visible estimate tag in the JSON is also wrong.**
   Text at fault: verdict.json `position` "against about 0.38 here (reviewer estimate)".
   Evidence: 0.382 is the target's own Table 8 kappa (ts+ann, vowels), not an estimate. The visible "(reviewer estimate)" also departs from the invisible-marker convention.
   Fix: "against 0.38 here (Table 8)", and remove the tag.

12. **Minor. Citations.**
   Text at fault: ref 10 "Rezazadeh Sereshkeh, A. ... PhD thesis, University of Toronto, 2018"; ref 8 "Giraud, A.".
   Evidence: the online EEG yes/no study is published as Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T., "Online EEG Classification of Covert Speech for Brain–Computer Interfacing", International Journal of Neural Systems 27(8), 2017, doi:10.1142/S0129065717500332 (Crossref). Crossref gives the third author of ref 8 as Anne-Lise Giraud. The other DOIs (1–4, 6–9) resolve to the stated titles, venues and years.
   Fix: cite the 2017 journal article (the thesis can stay as the source text), and write "Giraud, A.-L.".

13. **Minor. Process wording in the Appendix.**
   Text at fault: "Design counts are pattern match over the main text, each hit checked in context"; "DaSalla et al. 2009 among them without source text"; "(the two cited decoders with source text, Nguyen et al. 2017 and Min et al. 2016, enter through the extension; the topic table's earlier value, 0.25, used other seeds)"; the M13 counterpart "(the topic table's earlier value, 0.5, used other seeds)".
   Evidence: these describe our search process rather than the literature, and are close to the banned "read in context" and "without text".
   Fix: "Design counts: keyword matches over the main text, each classified"; "DaSalla et al. 2009 included on the account given by the target and by Nguyen et al." (avoid "classified from", which is also banned); drop the parentheticals about earlier recall values and seeds.

Count: 13 findings, 2 major, 11 minor.
