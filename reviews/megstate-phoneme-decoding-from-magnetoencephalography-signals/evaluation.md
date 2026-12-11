Evaluator: a language model separate from the writer

# Evaluation: MEGState (arXiv:2512.17978)

Sources checked:
- Target text in the wiki (`papers/arxiv-2512.17978/source/text.txt`, arXiv v1, 19 Dec 2025, 5 pages). This is the target article itself.
- MEGConformer Odyssey text (`papers/isca-zuazo26-megconf`).
- MEGConformer arXiv:2512.01443v1 PDF, fetched 2026-12-11. Its Table 1 caption reads "These are preliminary results in the public leaderboard".
- Organisers' report: Elvers et al., "Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition", PMLR 276:69-89. Fetched 2026-12-11 from raw.githubusercontent.com/mlresearch/v276/main/assets/elvers26a/elvers26a.pdf, sha256 19b5c631320589126914b5545ca95b7b93d13d8a6da340f835dda5c46977c818.
- LibriBrain (2506.02098) and PNPL 2025 (2506.10165) texts.
- POSSM (2506.05320), MEBM-Phoneme (2603.02254) and Li et al. 2024 texts.
- arXiv abstract pages for first-public dates, and Crossref for the three DOIs.
- The MEGConformer work dir, including its review, verdict and eval.

Gate rerun: check_review.py gives 0 FAIL, 0 WARN, 6,964 body characters.

## Findings

1. **Major. The standing compares scores from two different holdout sets.**
   Text at fault (Verdict sentence 1, `short`, `standing.today`/`basis`, the M06 section and the M06/M03/M04 table cells): "the track winner, MEGConformer [concurrent], reached 73.6% with five-seed voting … still the best on this holdout", "Both headline figures are five-model votes, and the 5.19-point gap opens only after voting", "trailed the winning 73.6%", and "posted 18 days before the target with the same five-seed voting".
   Evidence:
   - MEGState's 55.74% and 68.41% are on "the LibriBrain leaderboard set" (Sec. 3.1, Sec. 4). This is the public-leaderboard holdout.
   - The organisers' report says submissions "were scored automatically against the public leaderboard holdout set … Final rankings were computed on an independent holdout set" (Elvers et al., p. 72).
   - MEGConformer's 73.6% is the final-ranking score (Odyssey Table 1; Elvers Table 1).
   - On that same final holdout, Elvers Table 1 lists BrainWatson second at 73%, and its reference list identifies BrainWatson's paper as MEGState ("Team: BrainWatson"). The organisers describe the 0.6-point gap and say "neural2speech and BrainWatson converged on similar approaches".
   - The MEGConformer version posted 18 days earlier (arXiv v1, 1 Dec 2025) reported 65.83% on the preliminary public leaderboard, not 73.6%. That is below MEGState's 68.41%. The public-leaderboard leader at that time stood at 73.82% (v1 Table 1).
   - So the 5.19-point gap compares two sets, and so does the claim that "the gap opens only after voting". On a shared set the gap is 0.6 points.

   Fix:
   - Rewrite Verdict sentence 1 and `standing` with both sets. On the public leaderboard: 68.41% (five models) and 55.74% (single model), against MEGConformer v1's 65.83% and an unnamed leader at 73.82% [concurrent].
   - On the independent final-ranking holdout: 73%, second to MEGConformer's 73.6% [Elvers et al. 2026, later].
   - Delete the 5.19-point sentence and "the same five-seed voting … posted 18 days before".
   - Change `short` to something like: "Second on the final 2025 LibriBrain phoneme ranking at 73%, 0.6 points behind a Conformer; single models are level, and test averaging is unstated."
   - Add Elvers et al. 2026 as a [later] reference. The MEGConformer review already cites it as PMLR 276:69-89, <https://proceedings.mlr.press/v276/elvers26a.html>.

2. **Major. `at_publication: "below the best"` contradicts `prior_best: null`, and the window boundary is wrong at day precision.**
   Text at fault: `"at_publication": "below the best"`, `"prior_best": null`, "no result on this task predates the dataset's June 2025 release", and the [concurrent] labels on [2] and [6].
   Evidence:
   - The target was first public on 19 Dec 2025. LibriBrain was first public on 2 Jun 2025 and PNPL 2025 on 11 Jun 2025 (arXiv abstract pages). Both are more than six months before the target, so at day precision they are prior.
   - The organisers' reference (60.39%, 100-sample averages, [2] Table 2) is then the best prior result on this task, and MEGState's 68.41% exceeds it.
   - If the review keeps whole-month binning instead, every earlier score is concurrent. "Below the best" then has no prior anchor, and the label should be "no shared measure", as in the MEGConformer review.
   - In both cases the current pairing of "below the best" with a null prior is inconsistent. "Below the best" here rests on a concurrent result, MEGConformer.

   Fix: choose one of these.
   - (a) Day precision, which the brief requires ("±6-month window using the first-public date"): label [2] and [6] as prior; set `prior_best` to "60.39% organisers' reference, 100-sample averages, split not stated [@landau2025pnpl]"; set `at_publication` to "above the best prior"; state the concurrent public-leaderboard context.
   - (b) Keep month binning, state it in the Appendix as the rule, and set `at_publication` to "no shared measure".
   The same boundary question applies to POSSM (finding 3).

3. **Major. A state-space phoneme decoder missing from the M06 comparison.**
   Text at fault: "0 of the 2 use MEG, run the layer per sensor or classify phonemes", and "[concurrent] 2 besides the target" in the Appendix.
   Evidence:
   - Ryoo et al., arXiv:2506.05320v1 (5 Jun 2025, NeurIPS 2025), is in the audit as [concurrent], but it is 6.5 months before the target.
   - It decodes phoneme sequences from intracortical attempted speech with S4D and Mamba backbones (S4D PER 35.99%, Mamba 32.19%; POSSM-GRU 27.32%; Table 3, Sec. 3.3).
   - Under day precision it is a prior state-space speech decoder that outputs phonemes. Under month binning it is still a [concurrent] precedent that the body never names.

   Fix: add it to the M06 counts (prior 3 under day precision, or name it as [concurrent]). Change "classify phonemes 0 of 2" to "classify isolated phoneme windows 0 of 3; phoneme-sequence decoding with S4D/Mamba 1 of 3 (intracortical)". Cite it in the M06 Usual approach line. The verdict stays standard.

4. **Major. The M03 count is not a design count against a denominator.**
   Text at fault: "mixup of neural training windows appears in 1 earlier speech decoder [9] (Appendix)", the table cell "(1)", and slots.json `"n": 1, "matched": 1`.
   Evidence:
   - The Appendix population for this count is "23 records naming mixup in the main text". The included set is defined by using mixup, so "1 of 1" is circular.
   - The topic population of prior augmentation-using speech decoders (perturb or remix rule) is never counted. Without it, the table cannot say what the usual training augmentation is.
   - Brief: "A count in the table must be a design count: studies in the stated population that use the named usual design, with the denominator given".

   Fix:
   - Report "prior speech decoders that augment real training recordings: N; of these, mixup 1; class-averaged prototype mixup 0", with the unclassified number.
   - Alternatively, set `matched` to null and give the mixup figure as a mention count in prose.

5. **Major. The baseline discussion omits the organisers' final figure and mixes splits.**
   Text at fault: "the organisers report 60.39% for their reference on 100-sample averages [2], MEGConformer 6.10% for the official baseline on the holdout [3]".
   Evidence:
   - Elvers et al. give the reference baseline as 44% on the final holdout (p. 74).
   - MEGConformer's own v1 lists 60.39% for the same "Baseline" row that its Odyssey version lists at 6.10%. The MEGConformer review raises this three-way inconsistency.
   - The 60.39% figure has no named split in [2].
   - MEGState's 34.82% is on the local test split, which is not the holdout.

   Fix: write "MEGState's baseline row (34.82% on the test split, Table 1) has no stated training or averaging conditions. Reported holdout figures for the reference baseline range from 6.10% (MEGConformer, Odyssey Table 1) through 44% (organisers, final holdout) to 60.39% (competition description, split not stated)".

6. **Minor. The single-model tie uses a MEGConformer figure whose set is unknown.**
   Text at fault: "Single models differ by 0.65 points, inside MEGConformer's seed spread", "single models tie a Conformer" (`short`), and the M06 table cell "55.09% single".
   Evidence:
   - MEGConformer's 55.09 ± 1.77% has no named set (Odyssey Sec. 6). The MEGConformer review asks the authors which split it comes from.
   - MEGState's 55.74% is on the public leaderboard.

   Fix: add "(set not stated)" after 55.09 and soften "level" to "similar".

7. **Minor. "Vote" and "seed" wording go beyond the target text.**
   Text at fault: "a five-model vote that adds 12.67 points" and "MEGConformer … with the same five-seed voting" (`standing.basis`).
   Evidence: the target "selected the most probable label from predictions of five independently trained models" (Sec. 4). This may be probability-based, not majority voting. MEGConformer ensembles "the five best model seeds" with majority voting (Sec. 4.3), which adds a selection step.

   Fix: write "a five-model ensemble". Drop "the same".

8. **Minor. The 12.67-versus-6.29 comparison spans splits.**
   Text at fault: "adds 12.67 points, about twice the claimed architectural gain".
   Evidence: 12.67 is measured on the public leaderboard (55.74 to 68.41), and 6.29 on the test split.

   Fix: add "on a different split", or compare with the organisers' cross-team estimate of about +13 points from voting (Elvers p. 75), which matches.

9. **Minor. The sample counts strengthen M04 but go unused.**
   Text at fault: "The paper gives 12,051 test samples (Sec. 3.1) but no averaging depth".
   Evidence:
   - The three split counts sum to 1,511,732 for 52.32 h, about 8.0 per second<!--calc-->. That matches one 0.5 s label per phoneme onset over single windows.
   - The test count is therefore a single-window count, while the 45.53% balanced accuracy is about eleven times LibriBrain's single-window 3.99%.

   Fix: state this as the reviewer's inference and mark the arithmetic with <!--calc-->.

10. **Minor. The organisers' description of BrainWatson conflicts with the paper's method.**
    Evidence: Elvers et al. (p. 75) say "The top two submissions addressed [class imbalance] with inverse-square-root or temperature-scaled class weighting in the loss function". MEGState's paper describes uniform label draws and plain cross-entropy (Sec. 2.2, 3.2).

    Fix: add a question for the authors, asking whether the final submission used loss weighting that the paper does not describe.

11. **Minor. An inference is stated as fact.**
    Text at fault: "the state-space design follows the group's Cortical-SSM for motor imagery [8]".
    Evidence: the target cites Cortical-SSM only in the Introduction, as an invasive-BCI advance that "enabled continuous speech reconstruction from intracranial recordings". That is a miscitation of a motor-imagery paper, and the review could flag it. The target never says MEGState follows that design.

    Fix: write "comes from the same group as Cortical-SSM, a motor-imagery state-space decoder [8], which the target cites for speech reconstruction".

12. **Minor. MEBM's 72% is given without its metric.**
    Text at fault: "MEBM-Phoneme reports a peak of up to 72% on the first half of the holdout".
    Evidence: MEBM says "peak decoding accuracy of up to 72% on the first half" of the "online test set". That is accuracy, not macro-F1.

    Fix: write "a peak accuracy (not macro-F1) of up to 72% on the first half of the online test set".

13. **Minor. Known-item recall of 1.0 is circular for M06 and M03.**
    Evidence: in the M06 audit the recall seeds are exactly the two included priors (`seeds: arxiv-2406.08644, arxiv-2501.10402`). POSSM, a state-space speech decoder in the collection, is not a seed.

    Fix: draw seeds independently of the included set (for example POSSM, DMF2Mel and SSM2Mel) and report the result.

14. **Minor. The Verdict links two unrelated points.**
    Text at fault: "test averaging is unstated, so the 6.29-point gain (Sec. 4) rests on a baseline of unknown strength".
    Evidence: the baseline presumably shares the test protocol. Unknown averaging affects comparability with other work, while the gain is weakened by the untrained-alike baseline (M03 point).

    Fix: write "test averaging is unstated, so no test figure in Table 1 can be compared with LibriBrain or competition results, and the baseline's training conditions are also unstated".

15. **Minor. linkedin.txt repeats finding 1.**
    Text at fault: "The track winner, MEGConformer, reached 73.6% with the same five-model voting, and its single models score 55.09% +/- 1.77%, level with MEGState."
    Evidence: as in findings 1, 6 and 7.

    Fix: write "On the final independent holdout, MEGState placed second at 73%, 0.6 points behind MEGConformer (73.6%); on the public leaderboard its five-model ensemble scored 68.41% and a single model 55.74%". Drop "the same". Add "(split not stated)" to 55.09%.

16. **Minor. Consistency with the MEGConformer review.**
    That review has `at_publication: "no shared measure"`, gives MEGState second at 73% on the final holdout, and gives the three baseline values and the unnamed split for 55.09. This review contradicts it on all three points. Applying fixes 1, 2, 5 and 6 aligns the pair.

Checked and correct:
- Figures: 68.41, 55.74, 45.53/54.19/41.11, +6.73/+8.48/+6.29, 34.82, 38.80, 45.71, 37.90†, 40.25, 37.18 ± 4.44 (3.93-point drop), 19 phonemes, 12,051 test samples, N′=100, α=0.5, L=2, 1/39 pure draws, 3.99% and ">60%" (LibriBrain Table 4, Fig. 7), 60.39% (PNPL Table 2), 73.6% and 55.09 ± 1.77 (Odyssey), and 6.10%.
- Quotes: "a lightweight convolutional neural", "both during model training and evaluation", "both modules contribute substantially" and "consistently surpasses baseline model".
- DOIs: 10.21437/Interspeech.2024-223 and 10.21437/Interspeech.2024-1662 match their titles. 10.21437/odyssey.2026-18 matches MEGConformer (Odyssey 2026).
- arXiv ids: 2512.17978, 2506.10165, 2506.02098, 2406.08644, 2501.10402, 2603.02254, 2510.15371 and 2512.01443 match their titles and dates.
- Format: English only, no banned wording before the Appendix, and `short` has no slot codes.

Count: 16 findings (5 major, 11 minor).
