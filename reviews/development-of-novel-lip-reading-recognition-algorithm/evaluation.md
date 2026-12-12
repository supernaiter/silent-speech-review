Evaluator: a language model separate from the writer

# Evaluation: development-of-novel-lip-reading-recognition-algorithm

Target checked against the version of record (wiki `source/sc_text.txt`, sha256 in manifest matches `component_review.sha256`), with Tables 1-4 checked on PDF pages 4-6. Priors checked: Watanabe and Kohda 1990 (Sec. II, Table 4), Suh et al. 2004 (Sec. 2, 3.2, Table 4), KUCHIMOJI 2026 (Sec. 5.1, 5.1.2). DOIs of refs 2, 3, 5, 7 checked against the DOI agency: all match title, venue and pages.

What holds:
- Standing "no shared measure" is right: own corpus, frame-level scoring with a silence class, no earlier result on the same data or scorer. The per-utterance prior figures are labelled per utterance and the KUCHIMOJI gap is explicitly said not to rank the classifiers.
- Watanabe 1990 numbers are right (Table 4, "+<5-A>": subject X testing 94, subject Y testing 80; speaker-dependent, first 20 sets train, second 20 test).
- KUCHIMOJI 91.2% is right (Sec. 5.1.2), six frame classes, participant-dependent five-fold CV over recording sets.
- Table 1 vs Table 2 contradiction is real: TN+FN = 584+444 = 1028 predicted silence frames vs 788 in Table 1; 824 actual silence frames vs at most TN+FP = 740. Both tables total 3109 frames and Table 1's caption says "in three conditions", so they describe the same frames.
- Suh 2004 is a valid precedent for a single-frame, closed-mouth-referenced geometric vowel classifier, and it is absent from the target's reference list.

## Findings

1. **Major. Suh 2004's 75% is a closed-set figure, but the review sets it beside held-out results.** Text at fault: Verdict "against earlier per-utterance results of 94% and 80% ... and 75% for five Korean vowels [3]"; `standing.prior_best` "75% visual-only for five Korean vowels"; M06 "reached 75% visual-only". Evidence: Suh Sec. 3.2: "We use the (visual) database for 10 subjects for training the network ... For each of 200 video streams in the database"; Table 4 is "the visual part of the same test set", 40 streams of two of those ten subjects. The eight ratios were also selected "on a database ... which is also used in experiment" (Sec. 2). So the test streams were in the training data. notes.json p8 records this, but the review never says it. Fix: add "with the test streams among the training data" (or "closed-set") wherever the 75% appears, in the Verdict, the M06 section and `standing.prior_best`.

2. **Major. TPR is described wrongly.** Text at fault: "TPR does not score vowel identity ... so the 81.26% TPR measures vowel-versus-silence detection." Evidence: §II.C defines TP as "a specific vowel was correctly detected as the specific vowel", so TP does require the right vowel. The real defect is that vowel-for-vowel substitutions are counted as FP and are left out of TPR's denominator TP+FN, so TPR is a recall that ignores substitutions and is inflated. It is not a vowel-versus-silence detection rate. Fix: "TPR leaves vowel-for-vowel substitutions out of its denominator (they count only as FP, §II.C), so 81.26% overstates vowel recall; only ACC counts every frame once."

3. **Major. Novelty is credited to the paper for features it did not introduce.** Text at fault (M06): "contour-point count and width/height ratio are its additions." Evidence: the target itself (§IV) credits Ibrahim et al. 2012 with "lip height, lip width and lip ratio" and with a five-feature set including "lip area, lip perimeter and lip ratio". Suh 2004 uses ratios of lip distances. Fix: "all five parameters, ratio and perimeter included, appear in work the paper itself cites (Ibrahim et al. 2012, §IV)". Delete the "additions" clause.

4. **Minor. The M06 count includes a study that fails the review's own inclusion rule.** Text at fault: "7 of the 10 earlier machine vowel classifiers used geometric lip measurements" (Verdict, M06, table, Appendix). Evidence: the inclusion rule requires a visual-only vowel result, but the audit decision for isca-mori98b_icslp says "vowel score reported for acoustic and combined features only". Without it the count is 6 of 9 geometric, all 9 trained. Also, the Appendix counts Han et al. 2016 as included but unclassified, so the population is 11. Fix: drop Mori 1998 or justify keeping it, give "6 of 9 classified (10 with one unclassified)", and use the same denominator in the Verdict.

5. **Minor. The M03 cell omits the paper's one per-user step and misstates what is missing.** Text at fault: M03 "No per-user training reported; vowel vectors of unstated source", and Verdict "vowel feature vectors whose source and size the paper does not give (§II.A)". Evidence: §II.A and §II.B report a per-user calibration, five closed-mouth images captured at start ("Close your mouth to initialize!") and used to normalise all parameters. The vector size is given: five parameters (w, h, a, p, r). Only the origin of the vowel vectors is unreported. Fix: M03 cell "Per-user calibration from five closed-mouth images; origin of the vowel vectors not reported". Keep `not reported` with the reason "template origin". Verdict: "whose source (speakers, utterances) the paper does not give". Give the usual-approach count from the audit (trained classifier 10 of 10).

6. **Minor. The contradiction finding can be made watertight and linked to the headline.** Text at fault: "The frame counts do not reconcile." Fix: cite Table 1's caption ("in three conditions") and the equal 3109 totals, so the two tables cannot be different subsets. Add the vowel-side check: TP+FN = 2369 exceeds the 2285 actual vowel frames of Table 1<!--calc-->. Say in one clause that the 80.70% headline rests on Table 2 counts that Table 1 contradicts.

7. **Minor. The KUCHIMOJI comparison omits a condition that makes its task easier.** Text at fault (M06 State of the art): "trained and tested per participant on separate recording sets". Evidence: KUCHIMOJI Sec. 5.1: "Participants were instructed to pronounce each vowel separately with a closed-lip state inserted at the beginning, end, and between vowels". Fix: add "with vowels separated by deliberate lip closure".

8. **Minor. The M06 `standard` verdict does not say why design rule (a) fails.** The training-free correlation matching is absent from all included priors, which all train their classifier. The review dismisses it because the template origin is undocumented, which is reasonable, but the rule step is implicit. Fix: one clause, "no design credit: the departure cannot be checked while the vectors' origin is unstated (§II.A)".

9. **Minor. Process notes in JSON.** Text at fault: `verification_status` "they were read from the page images"; "has no accessible text". Fix: "Table 1 to Table 4 values are taken from the printed tables"; "is counted as included but unclassified."

10. **Minor. Body length sits at the cap.** The body from Verdict to Appendix is 6,998 characters, against a 7,000 limit that is not a target. Fixes 1-7 add text, so trim elsewhere, for example the "Each English vowel" bullet or the M01 bullet in "What the field needs next".

Count: 10 findings (3 major, 7 minor).
