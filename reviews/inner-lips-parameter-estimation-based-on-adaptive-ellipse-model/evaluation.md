Evaluator: a language model separate from the writer

Evaluation of inner-lips-parameter-estimation-based-on-adaptive-ellipse-model.md (wiki pid isca-liu17_avsp, Liu, Feng, Beautemps, AVSP 2017, first public 2017-08-25).

Version check: the wiki source is the AVSP 2017 paper itself (isca-archive PDF, DOI 10.21437/AVSP.2017-15, pp. 78-83). Tables 1-2 are images. I checked them on the rendered page 5: the rows are labelled "mean" and "std". Not arXiv: the work dir has no linkedin.txt (correct).

Verified correct: 3.37/0.84 mm totals; CLNF std 8.55/1.99 mm and mean 13.02 mm (A); speaker 1 B mean -0.92 px (-0.48 mm), std 1.97 px (1.03 mm), and the RMSE of 1.14 mm<!--calc-->; 62.0% vs 59.8% (Table 3); 1.2 standard errors (0.022/0.0178)<!--calc-->; "[34]" in Sec. 1 with a 21-item reference list; Ming 2010 1.22 mm B on 759 held-out frames, A RMS 0.30 cm on the 811 modelling frames (Ming Table 1), 1.41 mm B with fingers; Reveret 1998 90 frames of one sentence, 3.5/4.5 mm; the Czap 2000 second-order moment image ellipse (Czap Sec. on moments, lines 157-237); Liu 2018 64x64 grey-scale crops. All 9 DOIs resolve to their titles (Crossref and ISCA). The body from Verdict to Appendix is 6,993 characters. No pipeline words appear before the Appendix, and `short` has no slot codes.

## Findings

1. **Major: the standing misses the same group's matched concurrent result on the same frames.**
   - Text at fault (Verdict, verdict.json standing): "was level with the best earlier marker-free estimate ... [2]". standing.basis: "no later study reports A or B error". standing.today: null.
   - Evidence: The target cites its own [18], Liu, Feng, Beautemps, "Automatic (dynamic template) tracking of inner lips based on CLNF", ICASSP 2017 (doi:10.1109/ICASSP.2017.7953134, March 2017, within 6 months, so concurrent). Sec. 4 says its results "are comparable to our previous work [18] which only addressed B parameter estimation". The journal extension is Liu, Feng, Beautemps, "Inner lips feature extraction based on CLNF with hybrid dynamic template for Cued Speech", EURASIP J. Image Video Proc. 2017:88 (doi:10.1186/s13640-017-0233-y, received 2017-04-12, published 2017-12-19, concurrent). It uses the same database: 50 French words, three speakers (one female CS speaker), first repetition, about 4,800 images, one expert's landmarks. It reports "total RMSE of one pixel (0.05 cm on average)" for B, i.e. 0.5 mm, against the target's 0.84 mm. It also reports a total A error falling from 2.12 cm to 0.35 cm on 927 round-lip images.
   - Consequence: On the closest matched condition (same speakers, same frames, same reference), the target's B is worse than its own group's concurrent tracker. Ming 2010 is a one-speaker, unmatched anchor. The verdict.json claim that no later study reports A or B error is false. The review never mentions [17]/[18], although the audit lists them as excluded from the recogniser count. Excluding them from a count of recognisers does not license leaving them out of the standing.
   - Fix: Make [18] and the JIVP paper the [concurrent] standing comparator. Possible wording: "B 0.84 mm against 0.5 mm for the same group's concurrent CLNF-plus-template tracker on the same three speakers' frames; A not comparable (round lips only there)". Set `today` from these results. Revise "far superior performance rests on a one-sentence 1998 result" to note that the same sentence claims comparability with [18] without numbers. Add a question asking why no number from [18] is given. Add [17] (JEP 2016, prior) as a same-group prior for marker-free B estimation.

2. **Minor: "level" with Ming 2010 is a call across unmatched conditions, and "marker-free" is not exact.**
   - Text at fault: "level with the best earlier marker-free estimate" (Verdict, `short`, standing.at_publication).
   - Evidence: Ming 2010 differs on several conditions:
     - one female speaker;
     - a speaker-dependent linear regression fitted on 811 frames of the same session;
     - true RMSE, with A reported only on modelling frames;
     - a blue mark between the eyebrows to place the ROI (Ming Secs. 2, 3.1).
     The target has three speakers, no held-out frames, a tuned scale factor and an error SD. The body does say "on other speakers and frames", but the Verdict and `short` state "level" without qualification. The best A in Ming Table 1 is 0.29 cm (square mask, side 11), not 0.30.
   - Fix: Describe Ming as an earlier unmatched reference ("B lower, A similar, under different speakers and training"). Write "unpainted lips" instead of "marker-free". After finding 1, standing should rest on the matched concurrent result.

3. **Minor: the RMSE-as-SD point is presented as the review's own discovery and oversold.**
   - Text at fault: "The headline 'RMSE' is the error SD (Sec. 4)."
   - Evidence: The authors themselves write "Mean values and RMSE (std) of A and B parameters" (Sec. 4), and the table rows are labelled "std". The point is correct, and the 1.14 mm figure is right. But the totals barely move: A sqrt(3.37²+0.31²)=3.38 mm, B 0.84 mm<!--calc-->. So it undoes no named conclusion. One consistent consequence is that the comparison with Reveret's "standard deviation 4.5 mm" is SD against SD.
   - Fix: Credit the label to the authors ("tabulated as 'RMSE (std)'"). State that the totals are unchanged, and keep only the per-speaker point. Alternatively, cut the bullet.

4. **Minor: the M12 row verdict "not reported" mislabels a reported evaluation.**
   - Text at fault: M12 row "... | not reported".
   - Evidence: The evaluation is reported (Tables 1-3). What is missing is a held-out set and an interval. "not reported" is the code for an absent component.
   - Fix: Use "standard", with the note "no held-out frames; recognition split not given". "behind" would need three comparable earlier evaluations with the best one read.

5. **Minor: an internal inconsistency was missed.**
   - Evidence: The Abstract says the ellipse features give accuracy "comparable to that using raw lips ROI". Sec. 4 says the result "confirms the high precision", and Sec. 5 says "34 French phonemes based CS recognition also confirms the superior performance".
   - Fix: Add one clause to the first bullet of "Where the claims outrun the evidence": the paper's own abstract calls the 62.0 vs 59.8% result "comparable".

6. **Minor: the question about reference 34 has its answer in the paper.**
   - Text at fault: "which work is the reference numbered 34?" and "Sec. 1 credits these figures to a reference numbered 34, absent from a list ending at 21."
   - Evidence: Sec. 4 gives the same figures (3.5/4.5 mm A, 1.0/1.0 mm B) to [5], Revéret and Benoît 1998. "[34]" is a misnumbered [5].
   - Fix: Drop the question. If kept, phrase it as "cited as [34] in Sec. 1 and [5] in Sec. 4".

7. **Minor: the usual-approach count drops a known recogniser for lack of source text.**
   - Text at fault: "All 4 earlier cued speech recognisers took lip contour parameters from lips painted blue ..., as did the recogniser the paper cites first [10]". The table reads "(4)".
   - Evidence: The audit excludes Heracleous 2010 (Speech Communication) only because there is "no source text in the collection". The lessons say to count such studies as having no source text. Target Sec. 1 itself states the paint.
   - Fix: Make it 5 of 5, with one of them without source text. Alternatively, justify the merge as the same experiments as Heracleous 2009.

Points checked without a finding:
- The 34-phoneme HMM-GMM test (Table 3) correctly makes the paper a member of the cued speech recogniser population.
- M06 "standard" is defensible: Czap 2000 uses moment-based image ellipses, and the adaptive growth is shown once. It stays standard, and is weaker still after finding 1.
- Prior/later labels are right for Ming 2010 (prior) and Liu 2018 (later, 2018-09).

Count: 7 findings (1 major, 6 minor).
